"""Summarizes the benchmark logs and evaluates candidate cuts.

Usage: python3 analyze.py ../raw --csv ../raw/summary.csv > ../raw/analysis.md
"""
import argparse
import csv
import json
from pathlib import Path
from statistics import median

CANDIDATES = [16384, 32768, 65536, 131072, 262144, 524288]
ORDER = ["realme", "galaxy", "api27", "api29", "api31", "api33", "api35", "api36"]
ROUTES = ["direct", "parse", "fetch", "binary"]


def q(values, p):
    values = sorted(values)
    return values[min(len(values) - 1, int(round(p * (len(values) - 1))))]


def load(path):
    data = {"lat": [], "ui": [], "sparse": [], "routes": [], "lt": []}
    for line in path.read_text(encoding="utf-8").splitlines():
        tag, _, body = line.partition(" ")
        if not body.startswith("{"):
            continue
        record = json.loads(body)
        if tag == "DEVICE":
            data["device"] = record
        elif tag == "ENV":
            data["env"] = record
        elif tag == "LAT":
            data["lat"].append(record)
        elif tag == "UI":
            data["ui"].append(record)
        elif tag == "LT":
            data["lt"].extend(record["rows"])
        elif tag == "LT_IDLE":
            data["lt_idle"] = record
        elif tag == "UI_IDLE":
            data["idle"] = record["frameMs"]
        elif tag == "SPARSE":
            data["sparse"].append(record)
        elif tag == "ROUTE":
            data["routes"].append(record)
        elif tag in ("DONE", "FAILED"):
            data["end"] = tag
    return data


def latency_table(data):
    """Per (shape, size): per-route statistics and paired comparisons."""
    cases = {}
    for rec in data["lat"]:
        cases.setdefault((rec["shape"], rec["n"]), []).append(rec)
    out = {}
    for (shape, n), recs in sorted(cases.items()):
        routes = list(recs[0]["times"])
        row = {"rounds": len(recs)}
        for route in routes:
            row[route] = median(median(r["times"][route]) for r in recs)
            row[route + "_p95"] = median(q(r["times"][route], .95) for r in recs)
        for other in [r for r in routes if r != "direct"]:
            row[f"{other}-direct"] = median(median(o - d for o, d in zip(r["times"][other], r["times"]["direct"])) for r in recs)
            row[f"direct<{other}"] = sum(1 for r in recs if median(r["times"]["direct"]) < median(r["times"][other]))
        if "fetch" in routes and "direct" in routes:
            row["fetch<direct"] = sum(median(r["times"]["fetch"]) < median(r["times"]["direct"]) for r in recs)
        if "parse" in routes:
            row["fetch-parse"] = median(median(f - p for p, f in zip(r["times"]["parse"], r["times"]["fetch"])) for r in recs)
            row["parse<fetch"] = sum(1 for r in recs if median(r["times"]["parse"]) < median(r["times"]["fetch"]))
        out[(shape, n)] = row
    return out


def fmt(value, digits=2):
    return f"{value:.{digits}f}"


def size_label(n):
    if n % 1024:
        return f"{n:,} B"
    return f"{n // 1024} KiB" if n < 1 << 20 else f"{n >> 20} MiB"


def webview(logs, label):
    env = logs[label].get("env", {})
    return env.get("build", {}).get("webview_version") or env.get("webview", "").split(" ")[-1]


def cross_cuts(tables, route):
    """Summary of each candidate cut over every environment that measured the route."""
    gain_key, win_key = f"fetch-{route}", f"{route}<fetch"
    envs = [l for l, t in tables.items() if any(win_key in row for row in t.values())]
    if route == "direct":
        envs = [l for l in envs if not l.endswith("-parse")]
    print(f"\n### `{route}` vs `fetch` · environments: {', '.join(envs)}\n")
    print("| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases without a majority of round wins |")
    print("|---|---:|---:|---:|---|")
    for cut in CANDIDATES:
        cases = [(l, shape, n, row) for l in envs for (shape, n), row in tables[l].items() if 8192 <= n < cut]
        if not cases:
            continue
        gains = sorted(row[gain_key] for *_, row in cases)
        worst = min(cases, key=lambda c: c[3][gain_key])
        losses = [f"{l}/{shape}/{size_label(n)}" for l, shape, n, row in cases if row[win_key] <= row["rounds"] // 2]
        print(f"| {size_label(cut)} | {len(cases)} | {fmt(median(gains))} | {fmt(worst[3][gain_key])} "
              f"({worst[0]}/{worst[1]}/{size_label(worst[2])}) | {', '.join(losses) or '—'} |")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("dir")
    parser.add_argument("--csv")
    args = parser.parse_args()
    logs = {p.stem: load(p) for p in Path(args.dir).glob("*.log")
            if not p.name.startswith(".") and not p.name.endswith(".rejected.log")}
    labels = sorted(logs, key=lambda l: (ORDER.index(l.split("-")[0]) if l.split("-")[0] in ORDER else 99, l))
    tables = {label: latency_table(logs[label]) for label in labels}
    platforms = {d["device"].get("platform") for d in logs.values()}
    profile_study = platforms in ({"windows"}, {"macos"}, {"ios"})
    platform, renderer = ("macOS", "WKWebView") if platforms == {"macos"} else ("Windows", "WebView2")

    if platforms == {"ios"}:
        platform, renderer = "iOS", "WKWebView"

    print("## Environments\n")
    if profile_study:
        print(f"| Log | {platform} host | Architecture | Profile | {renderer} | End | Latency rounds |")
        print("|---|---|---|---|---|---|---:|")
    else:
        print("| Log | Model | API | WebView | End | Latency rounds | Thermal before → after |")
        print("|---|---|---:|---|---|---:|---|")
    for label in labels:
        d = logs[label]
        dev = d.get("device", {})
        rounds = max((r["round"] for r in d["lat"]), default=0)
        if profile_study:
            device = dev["device"]
            host = device.get("host") or device.get("simulator") or " ".join(
                str(device[k]) for k in ("model", "os_version") if k in device) or "iOS device"
            print(f'| {label} | {host} | {d["env"]["build"]["arch"]} | {dev["variant"]} | '
                  f'{webview(logs, label)} | {d.get("end")} | {rounds} |')
            continue
        thermal = f'{dev.get("thermal")} → {dev.get("after", {}).get("thermal")}'
        print(f'| {label} | {dev.get("model")} | {dev.get("sdk")} | {webview(logs, label)} | {d.get("end")} | {rounds} | {thermal} |')

    rows_csv = []
    for label in labels:
        table = tables[label]
        if not table:
            continue
        sizes = sorted({n for _, n in table})
        print(f"\n## {label} · WebView {webview(logs, label)}\n")
        for shape in sorted({s for s, _ in table}):
            routes = [r for r in ROUTES if r in table[(shape, sizes[0])]]
            print(f"\n### `{shape}` · median of the per-round medians (ms)\n")
            print(f"| Size | {' | '.join(routes)} | fetch − direct (paired) | direct < fetch | parse < fetch |")
            print("|---|" + "---:|" * (len(routes) + 3))
            for n in sizes:
                row = table[(shape, n)]
                cells = " | ".join(fmt(row[r]) for r in routes)
                parse = f'{row["parse<fetch"]}/{row["rounds"]}' if "parse<fetch" in row else "—"
                print(f'| {size_label(n)} | {cells} | {fmt(row["fetch-direct"])} | {row["direct<fetch"]}/{row["rounds"]} | {parse} |')
                rows_csv.append({"environment": label, "webview": webview(logs, label), "shape": shape, "bytes": n, **row})

        if logs[label]["ui"]:
            title = f"{renderer} frames" if profile_study else "Android UI thread and frames"
            print(f"\n### {title} (median / max) · idle frame {fmt(logs[label].get('idle', 0), 1)} ms\n")
            print("| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |")
            print("|---|---|---|---:|---:|---:|")
            for rec in logs[label]["ui"]:
                for route, samples in rec["rows"].items():
                    ms = [s["ms"] for s in samples]
                    main_ms = [s["mainUs"] / 1000 for s in samples]
                    raf = [s["rafMs"] for s in samples]
                    native = "N/A" if profile_study else f'{fmt(median(main_ms))} / {fmt(max(main_ms))}'
                    print(f'| {rec["shape"]} | {size_label(rec["n"])} | {route} | {fmt(median(ms))} | '
                          f'{native} | {fmt(median(raf))} / {fmt(max(raf))} |')

    main_labels = [l for l in labels if tables[l] and not l.endswith("-parse")]
    print("\n## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)\n")
    for shape in ["str", "rows"]:
        sizes = sorted({n for l in main_labels for s, n in tables[l] if s == shape})
        print(f"\n### `{shape}`\n")
        print("| Size | " + " | ".join(f"{l} ({webview(logs, l)})" for l in main_labels) + " |")
        print("|---|" + "---:|" * len(main_labels))
        for n in sizes:
            cells = []
            for label in main_labels:
                row = tables[label].get((shape, n))
                cells.append(f'{row["direct<fetch"]}/{row["rounds"]} ({fmt(row["fetch-direct"], 1)})' if row else "—")
            print(f"| {size_label(n)} | " + " | ".join(cells) + " |")

    lt_labels = [l for l in labels if logs[l]["lt"]]
    if lt_labels:
        def anim(label):
            return "yes" if logs[label].get("lt_idle", {}).get("cssAnimation") else "no"

        if profile_study:
            print(f"\n## {renderer} per-call blocking at 32 and 64 KiB\n")
            print(f"Android Looper timing is unavailable on {platform}. The frame and JS measurements cover the WebView renderer.\n")
        else:
            print("\n## Per-call blocking at 32 and 64 KiB: long tasks, JS thread, frames and Android UI thread\n")
        metrics = "and dropped frames (rAF)" if profile_study else "dropped frames (rAF) and longest Android main Looper message"
        print("Per call: largest gap between MessageChannel ticks on the JS thread, JS long tasks "
              f"(PerformanceObserver, >= 50 ms), {metrics}. "
              "With the CSS animation, 12 elements animate `left` and `background-color` on the main thread during the calls.\n")
        print("### Summary\n")
        print("Long tasks and dropped frames: affected calls / total, over 32 and 64 KiB and both shapes. "
              "The JS tick gap is the median of the per-call maxima for `rows` at 64 KiB.\n")
        print("| Log | WebView | CSS animation | Long tasks direct | Long tasks fetch | Dropped frames direct | Dropped frames fetch | Median largest JS tick gap for `rows` at 64 KiB, direct / fetch |")
        print("|---|---|---|---:|---:|---:|---:|---:|")
        for label in lt_labels:
            rows = logs[label]["lt"]
            cells = []
            for key in ("longTasks", "dropped"):
                for route in ("direct", "fetch"):
                    sel = [r for r in rows if r["route"] == route]
                    if key == "longTasks" and not logs[label]["lt_idle"].get("longtaskSupported", True):
                        cells.append("N/A")
                    else:
                        cells.append(f"{sum(1 for r in sel if r[key])}/{len(sel)}")
            js = []
            for route in ("direct", "fetch"):
                sel = [r["jsMaxMs"] for r in rows if r["route"] == route and r["shape"] == "rows" and r["n"] == 65536]
                js.append(fmt(median(sel)) if sel else "—")
            print(f"| {label} | {webview(logs, label)} | {anim(label)} | {cells[0]} | {cells[1]} | {cells[2]} | {cells[3]} | {js[0]} / {js[1]} |")

        print("\n### Detail\n")
        print("Median / p95 / max in ms; long tasks and dropped frames as affected calls / total.\n")
        print("| Log | WebView | CSS animation | Idle JS tick gap median / max | Shape | Size | Route | Largest JS tick gap | Long tasks | Dropped frames | Android Looper |")
        print("|---|---|---|---|---|---|---|---|---:|---:|---|")
        for label in lt_labels:
            rows = logs[label]["lt"]
            gaps = logs[label].get("lt_idle", {}).get("jsMaxMs", [0])
            idle_cell = f"{fmt(median(gaps))} / {fmt(max(gaps))}"
            for shape in ["str", "rows"]:
                for n in sorted({r["n"] for r in rows}):
                    for route in ["direct", "fetch"]:
                        sel = [r for r in rows if r["shape"] == shape and r["n"] == n and r["route"] == route]
                        if not sel:
                            continue
                        js = [r["jsMaxMs"] for r in sel]
                        main_ms = [r["mainUs"] / 1000 for r in sel]
                        lt = (f"{sum(1 for r in sel if r['longTasks'])}/{len(sel)}"
                              if logs[label]["lt_idle"].get("longtaskSupported", True) else "N/A")
                        dr = sum(1 for r in sel if r["dropped"])
                        native = "N/A" if profile_study else f"{fmt(median(main_ms))} / {fmt(q(main_ms, .95))} / {fmt(max(main_ms))}"
                        print(f"| {label} | {webview(logs, label)} | {anim(label)} | {idle_cell} | {shape} | {size_label(n)} | {route} | "
                              f"{fmt(median(js))} / {fmt(q(js, .95))} / {fmt(max(js))} | {lt} | {dr}/{len(sel)} | "
                              f"{native} |")

    sparse_labels = [l for l in labels if logs[l]["sparse"]]
    if sparse_labels:
        print("\n## Calls spaced 6.5 s apart (`str`, median of 6 calls)\n")
        if not profile_study:
            print("The CORS preflight of the channel fetch is cached for 5 s, so spaced calls pay it again.\n")
        print("| Log | WebView | Size | direct | spaced fetch | back-to-back fetch | extra cost of spaced fetch |")
        print("|---|---|---|---:|---:|---:|---:|")
        for label in sparse_labels:
            for rec in logs[label]["sparse"]:
                seq = tables[label][("str", rec["n"])]["fetch"]
                f = median(rec["times"]["fetch"])
                print(f'| {label} | {webview(logs, label)} | {size_label(rec["n"])} | {fmt(median(rec["times"]["direct"]))} | '
                      f'{fmt(f)} | {fmt(seq)} | {fmt(f - seq)} |')

    print("\n## Candidate cuts by build\n" if profile_study else "\n## Candidate cuts over every environment\n")
    print("A case is one environment × shape × measured size where `8,192 ≤ n < cut` in bytes. "
          "Gain is the median of the per-round medians of the paired differences (fetch − route).")
    if profile_study:
        for label in main_labels:
            print(f"\n## Candidate cuts · {label}")
            for route in ("direct", "parse"):
                cross_cuts({label: tables[label]}, route)
    else:
        cross_cuts(tables, "direct")
        cross_cuts(tables, "parse")

    if args.csv:
        keys = sorted({k for r in rows_csv for k in r}, key=lambda k: (k not in ("environment", "webview", "shape", "bytes"), k))
        with open(args.csv, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(rows_csv)


if __name__ == "__main__":
    main()
