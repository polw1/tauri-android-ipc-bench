#!/usr/bin/env python3
"""Compares the build variants (debug, debug-opt, release) per environment, shape and size.

Usage: python3 profiles.py ../raw-profiles --csv ../raw-profiles/summary.csv > ../raw-profiles/analysis.md

Reads the latency logs written by `cutsweep.py run/matrix` (<label>.log; *.rejected.log are ignored),
re-checks each one and excludes any whose reported profile, run id, DONE line or sample count is wrong.
Per cell: median of the per-round medians for eval (`direct`) and `fetch`, the paired difference
`fetch − direct` (median over rounds of the per-iteration median) and the rounds won by eval.
Logs with a 1 ms timer (WebKit) use means and a 95% t-interval over rounds instead; see analyze.py.
"""
import argparse
import csv
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze import latency_table, fmt, size_label, verdict, digits, span, quantized  # noqa: E402
from cutsweep import VARIANTS, verify  # noqa: E402

CUT = 65536


def load(path):
    text = path.read_text(encoding="utf-8")
    first, _, rest = text.partition("\n")
    tag, _, body = first.partition(" ")
    if tag != "DEVICE":
        return None, ["no DEVICE header"]
    header = json.loads(body)
    if "build" not in header:
        return None, ["not written by cutsweep.py (no build record)"]
    problems = verify(rest, header["build"], header.get("run"))
    data = {"header": header, "lat": []}
    for line in rest.splitlines():
        tag, _, body = line.partition(" ")
        if tag == "ENV":
            data["env"] = json.loads(body)
        elif tag == "LAT":
            data["lat"].append(json.loads(body))
    return data, problems


def environment(header):
    """Label without the variant and repetition suffixes: realme-debug-opt-r2 -> realme."""
    label = header["label"].replace(f"-{header['variant']}", "", 1)
    return label.rsplit("-r", 1)[0] if label.rsplit("-r", 1)[-1].isdigit() else label


def webview(data):
    env = data["env"]
    return env.get("build", {}).get("webview_version") or env.get("webview", "").split(" ")[-1] or "?"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+", help="log files or directories")
    parser.add_argument("--csv")
    args = parser.parse_args()
    files = []
    for p in map(Path, args.paths):
        files += sorted(p.glob("*.log")) if p.is_dir() else [p]
    files = [f for f in files if not f.name.endswith(".rejected.log")]

    groups, excluded = {}, []
    for f in files:
        data, problems = load(f)
        if data is None or problems:
            excluded.append((f.name, problems))
            continue
        if not data["lat"]:
            continue  # lt / ltanim phases
        h = data["header"]
        key = (environment(h), h["platform"], data["env"]["cfg"]["mode"])
        slot = groups.setdefault(key, {}).setdefault(h["variant"], {"lat": [], "webview": set(), "files": [],
                                                                     "env": data["env"]})
        if quantized({"env": slot["env"]}) != quantized(data):
            sys.exit(f"{f.name}: timer resolution differs from the other logs of {key}")
        slot["lat"] += data["lat"]
        slot["webview"].add(webview(data))
        slot["files"].append(f.name)

    print("# Build variants: eval (`direct`) vs `fetch`\n")
    print("Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. "
          "A positive difference means eval was faster.\n")
    if any(quantized(slot) for variants in groups.values() for slot in variants.values()):
        print("Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval "
              "over rounds after the paired difference. There a route is faster only when the interval excludes zero; "
              "otherwise the cell is inconclusive.\n")
    if excluded:
        print("## Excluded logs\n")
        for name, problems in excluded:
            print(f"- `{name}`: {'; '.join(problems)}")
        print()

    rows_csv, flips, cut_summary = [], [], []
    for (env, platform, mode), variants in sorted(groups.items()):
        present = [v for v in VARIANTS if v in variants]
        tables = {v: latency_table({"lat": variants[v]["lat"], "env": variants[v]["env"]}) for v in present}
        webviews = sorted(set().union(*(variants[v]["webview"] for v in present)))
        print(f"## {env} · {platform} · WebView {', '.join(webviews)} · mode `{mode}`\n")
        if any(quantized(variants[v]) for v in present):
            print("Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` "
                  "(95% interval) · rounds won by eval.\n")
        print("Logs: " + ", ".join(f"`{n}`" for v in present for n in variants[v]["files"]) + "\n")
        print("| Shape | Size | " + " | ".join(present) + " | Faster route |")
        print("|---|---|" + "---|" * len(present) + "---|")
        cases = sorted({c for v in present for c in tables[v]})
        for shape, n in cases:
            cells, winners = [], []
            for v in present:
                row = tables[v].get((shape, n))
                if not row or "fetch-direct" not in row:
                    cells.append("—")
                    continue
                won, d = row["direct<fetch"], digits(row)
                ci = f" ({span(row, 'fetch-direct')})" if row["estimator"] == "mean" else ""
                cells.append(f"{fmt(row['direct'], d)} / {fmt(row['fetch'], d)} · {row['fetch-direct']:+.{d}f}{ci} · "
                             f"{won}/{row['rounds']}")
                winners.append({"direct": "eval"}.get(verdict(row), verdict(row)))
                rows_csv.append({"environment": env, "platform": platform, "webview": " ".join(webviews), "mode": mode,
                                 "variant": v, "shape": shape, "bytes": n, **row})
            changed = len(set(winners)) > 1
            if changed:
                flips.append(f"{env}/{mode}/{shape}/{size_label(n)}: " +
                             ", ".join(f"{v} {w}" for v, w in zip(present, winners)))
            print(f"| {shape} | {size_label(n)} | " + " | ".join(cells) + f" | {'**changes**: ' if changed else ''}"
                  f"{', '.join(winners) if changed else (winners[0] if winners else '—')} |")
        print()
        for v in present:
            below = [(c, r) for c, r in tables[v].items() if 8192 <= c[1] < CUT and "fetch-direct" in r]
            above = [(c, r) for c, r in tables[v].items() if c[1] >= CUT and "fetch-direct" in r]
            if not below:
                continue
            worst = min(below, key=lambda cr: cr[1]["fetch-direct"])
            losses = [f"{s}/{size_label(n)}" for (s, n), r in below if verdict(r) != "direct"]
            still = [f"{s}/{size_label(n)}" for (s, n), r in above if verdict(r) == "direct"]
            cut_summary.append(f"| {env} | {platform} | {mode} | {v} | {len(below)} | "
                               f"{worst[1]['fetch-direct']:+.{digits(worst[1])}f} ({worst[0][0]}/{size_label(worst[0][1])}) | "
                               f"{', '.join(losses) or '—'} | {', '.join(still) or '—'} |")

    print("## 64 KiB cut per environment and variant\n")
    print("Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.\n")
    print("| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |")
    print("|---|---|---|---|---:|---|---|---|")
    for line in cut_summary:
        print(line)
    print("\n## Where the variant changes the faster route\n")
    for line in flips or ["None."]:
        print(f"- {line}")

    if args.csv and rows_csv:
        first = ["environment", "platform", "webview", "mode", "variant", "shape", "bytes", "rounds"]
        fields = first + sorted({k for r in rows_csv for k in r} - set(first))
        with open(args.csv, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows_csv)


if __name__ == "__main__":
    main()
