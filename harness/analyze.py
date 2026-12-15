"""Summarizes the benchmark logs and evaluates candidate cuts.

Usage: python3 analyze.py ../json-results --csv ../json-results/summary.csv --md ../json-results/analysis.md

Raw-cut study: logs whose routes are `rawdirect,rawfetch` (MAX_RAW_DIRECT_EXECUTE_THRESHOLD, 1,024 bytes) get the
same tables, with the routes named `direct` and `fetch`, the shapes `rand` and `rows`, cases from 1,024 bytes and
candidate cuts of 2 to 64 KiB.

Estimators. Chromium timers (Android, WebView2) resolve 0.1 ms or better: each cell uses the median of the
per-round medians and the rounds won. WebKit rounds performance.now() to 1 ms (`timerMs` in ENV.cfg >= 0.5).
There a median of single calls collapses to whole ticks (0 or 1 ms), while the mean of the quantized
intervals stays unbiased because calls start at random phases of the tick. WebKit cells therefore use the
mean of the per-round means, and the paired difference carries a 95% t-interval over rounds. A route is
called faster only when that interval excludes zero.
"""
import argparse
import csv
import json
import math
import sys
from pathlib import Path
from statistics import mean, median, stdev

CANDIDATES = [16384, 32768, 65536, 131072, 262144, 524288]
# The JSON study (MAX_JSON_DIRECT_EXECUTE_THRESHOLD) and the raw-cut study (MAX_RAW_DIRECT_EXECUTE_THRESHOLD):
# current cut, candidate cuts and payload shapes. main() picks one from the logs.
STUDIES = {
    "json": {"base": 8192, "candidates": CANDIDATES, "shapes": ["str", "rows"], "spaced": "str"},
    "raw": {"base": 1024, "candidates": [c // 8 for c in CANDIDATES], "shapes": ["rand", "rows"], "spaced": "rand"},
}
STUDY = STUDIES["json"]
RAW_NAMES = {"rawdirect": "direct", "rawfetch": "fetch"}
ORDER = ["realme", "galaxy", "api27", "api29", "api31", "api33", "api35", "api36"]
ROUTES = ["direct", "parse", "fetch", "binary"]
# Two-sided 95% Student t quantiles by degrees of freedom.
T95 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228}


def q(values, p):
    values = sorted(values)
    return values[min(len(values) - 1, int(round(p * (len(values) - 1))))]


def quantized(data):
    """True for logs whose timer step is 1 ms (WebKit)."""
    return data.get("env", {}).get("cfg", {}).get("timerMs", 0) >= 0.5


def center_for(data):
    return mean if quantized(data) else median


def interval(values):
    """95% t-interval of the mean of per-round values; None with fewer than two rounds."""
    if len(values) < 2:
        return None
    half = T95.get(len(values) - 1, 1.96) * stdev(values) / math.sqrt(len(values))
    return mean(values) - half, mean(values) + half


def verdict(row, route="direct"):
    """`route`, `fetch` or the undecided label for one cell of a latency table."""
    if row.get("estimator") == "mean":
        low, high = row.get(f"fetch-{route}_lo"), row.get(f"fetch-{route}_hi")
        if low is None:
            return "inconclusive"
        return route if low > 0 else "fetch" if high < 0 else "inconclusive"
    if row[f"{route}<fetch"] * 2 > row["rounds"]:
        return route
    if row.get(f"fetch<{route}", 0) * 2 > row["rounds"]:
        return "fetch"
    return "no majority"


def digits(row):
    return 3 if row.get("estimator") == "mean" else 2


def span(row, key):
    low, high = row.get(key + "_lo"), row.get(key + "_hi")
    return "—" if low is None else f"{low:+.3f} … {high:+.3f}"


def load(path):
    data = {"lat": [], "ui": [], "sparse": [], "routes": [], "lt": [], "stream": []}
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
        elif tag == "STREAM":
            data["stream"].extend(dict(row, total=record["total"]) for row in record["rows"])
        elif tag == "STREAM_IDLE":
            data["stream_idle"] = record
        elif tag == "UI_IDLE":
            data["idle"] = record["frameMs"]
        elif tag == "SPARSE":
            data["sparse"].append(record)
        elif tag == "ROUTE":
            data["routes"].append(record)
        elif tag in ("DONE", "FAILED"):
            data["end"] = tag
    routes = data.get("env", {}).get("cfg", {}).get("routes", [])
    if routes and set(routes) <= set(RAW_NAMES):
        rename_raw(data)
    return data


def rename_raw(data):
    """Raw-cut study logs: `rawdirect` / `rawfetch` become `direct` / `fetch`, so the JSON tables apply."""
    data["raw"] = True
    for rec in data["lat"] + data["sparse"]:
        rec["times"] = {RAW_NAMES[k]: v for k, v in rec["times"].items()}
    for rec in data["ui"]:
        rec["rows"] = {RAW_NAMES[k]: v for k, v in rec["rows"].items()}
    for row in data["lt"] + data["stream"]:
        row["route"] = RAW_NAMES[row["route"]]


def stream_section(logs, labels):
    """Raw streaming: one payload sent as consecutive Channel messages (bench.ts `stream`)."""
    stream_labels = [l for l in labels if logs[l]["stream"]]
    if not stream_labels:
        return
    total = logs[stream_labels[0]]["stream"][0]["total"]
    print(f"\n## Streaming: {size_label(total)} sent as consecutive Channel messages\n")
    print("Rust sends the payload in chunks without waiting; the time runs from `invoke` to the last chunk. Direct "
          "delivery evaluates every chunk; fetch requests every chunk of 1,024 bytes or more. Time: median of the "
          "per-round medians, paired fetch − direct and rounds won by direct. Per stream, the median of: dropped "
          "frames, the longest frame interval and the largest JS tick gap. Long tasks (>= 50 ms): affected streams.\n")
    print("| Log | CSS animation | Chunk | Chunks | direct ms | fetch ms | fetch − direct | direct faster | "
          "Dropped frames, direct / fetch | Longest frame ms, direct / fetch | Largest JS tick gap ms, direct / fetch | "
          "Long tasks, direct / fetch |")
    print("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for label in stream_labels:
        rows = logs[label]["stream"]
        anim = "yes" if logs[label].get("stream_idle", {}).get("cssAnimation") else "no"
        for chunk in sorted({r["chunk"] for r in rows}):
            sel = [r for r in rows if r["chunk"] == chunk]
            rounds = sorted({r["round"] for r in sel})
            per_round, diffs, wins = {"direct": [], "fetch": []}, [], 0
            for rnd in rounds:
                ms = {route: [r["ms"] for r in sel if r["round"] == rnd and r["route"] == route] for route in per_round}
                for route in per_round:
                    per_round[route].append(median(ms[route]))
                diffs.append(median(f - d for d, f in zip(ms["direct"], ms["fetch"])))
                wins += median(ms["direct"]) < median(ms["fetch"])
            pick = lambda route, key: [r[key] for r in sel if r["route"] == route]
            pair = lambda key, digits=1: " / ".join(fmt(median(pick(route, key)), digits) for route in ("direct", "fetch"))
            tasks = " / ".join(f'{sum(1 for v in pick(route, "longTasks") if v)}/{len(pick(route, "longTasks"))}'
                               for route in ("direct", "fetch"))
            print(f"| {label} | {anim} | {size_label(chunk)} | {-(-total // chunk)} | {fmt(median(per_round['direct']), 1)} | "
                  f"{fmt(median(per_round['fetch']), 1)} | {fmt(median(diffs), 1)} | {wins}/{len(rounds)} | "
                  f"{pair('dropped', 0)} | {pair('rafMaxMs')} | {pair('jsMaxMs')} | {tasks} |")


def sizes_text(sizes):
    """`32 and 64 KiB` for the per-call blocking sizes."""
    sizes = sorted(sizes)
    if all(n % 1024 == 0 and n < 1 << 20 for n in sizes):
        return " and ".join(str(n // 1024) for n in sizes) + " KiB"
    return " and ".join(size_label(n) for n in sizes)


def latency_table(data):
    """Per (shape, size): per-route statistics and paired comparisons."""
    center = center_for(data)
    cases = {}
    for rec in data["lat"]:
        cases.setdefault((rec["shape"], rec["n"]), []).append(rec)
    out = {}

    def paired(row, key, recs, slow, fast):
        per_round = [center([s - f for f, s in zip(r["times"][fast], r["times"][slow])]) for r in recs]
        row[key] = center(per_round)
        if center is mean:
            row[key + "_lo"], row[key + "_hi"] = interval(per_round) or (None, None)

    for (shape, n), recs in sorted(cases.items()):
        routes = list(recs[0]["times"])
        row = {"rounds": len(recs), "estimator": "mean" if center is mean else "median"}
        for route in routes:
            row[route] = center([center(r["times"][route]) for r in recs])
            row[route + "_p95"] = median(q(r["times"][route], .95) for r in recs)
        for other in [r for r in routes if r != "direct"]:
            paired(row, f"{other}-direct", recs, other, "direct")
            row[f"direct<{other}"] = sum(1 for r in recs if center(r["times"]["direct"]) < center(r["times"][other]))
        if "fetch" in routes and "direct" in routes:
            row["fetch<direct"] = sum(center(r["times"]["fetch"]) < center(r["times"]["direct"]) for r in recs)
        if "parse" in routes:
            paired(row, "fetch-parse", recs, "fetch", "parse")
            row["parse<fetch"] = sum(1 for r in recs if center(r["times"]["parse"]) < center(r["times"]["fetch"]))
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
    print(f"| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `{route}` is not faster |")
    print("|---|---:|---:|---:|---|")
    for cut in STUDY["candidates"]:
        cases = [(l, shape, n, row) for l in envs for (shape, n), row in tables[l].items() if STUDY["base"] <= n < cut]
        if not cases:
            continue
        gains = sorted(row[gain_key] for *_, row in cases)
        worst = min(cases, key=lambda c: c[3][gain_key])
        d = digits(worst[3])
        losses = [f"{l}/{shape}/{size_label(n)}" for l, shape, n, row in cases if verdict(row, route) != route]
        print(f"| {size_label(cut)} | {len(cases)} | {fmt(median(gains), d)} | {fmt(worst[3][gain_key], d)} "
              f"({worst[0]}/{worst[1]}/{size_label(worst[2])}) | {', '.join(losses) or '—'} |")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("dir")
    parser.add_argument("--csv")
    parser.add_argument("--md", help="write the report to this file (UTF-8) instead of stdout")
    args = parser.parse_args()
    # UTF-8 whatever the console or shell: Windows PowerShell 5.1 `>` would write UTF-16.
    if args.md:
        sys.stdout = open(args.md, "w", encoding="utf-8")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
    logs = {p.stem: load(p) for p in Path(args.dir).glob("*.log")
            if not p.name.startswith(".") and not p.name.endswith(".rejected.log")}
    labels = sorted(logs, key=lambda l: (ORDER.index(l.split("-")[0]) if l.split("-")[0] in ORDER else 99, l))
    tables = {label: latency_table(logs[label]) for label in labels}
    global STUDY
    raw = bool(logs) and all(d.get("raw") for d in logs.values())
    STUDY = STUDIES["raw" if raw else "json"]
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
        # cutsweep.py logs keep the device under `device`; the original Android scripts wrote it at the top level.
        info = dev if "model" in dev else dev.get("device", {})
        thermal = f'{info.get("thermal")} → {dev.get("after", {}).get("thermal")}'
        print(f'| {label} | {info.get("model")} | {info.get("sdk")} | {webview(logs, label)} | {d.get("end")} | {rounds} | {thermal} |')

    webkit = bool(labels) and all(quantized(logs[l]) for l in labels)
    center = mean if webkit else median
    word = "mean" if webkit else "median"
    if webkit:
        print("\nWebKit rounds `performance.now()` to 1 ms. Latencies are means of the per-round means, and the paired "
              "difference carries a 95% t-interval over rounds. A route counts as faster only when that interval "
              "excludes zero. Frame, JS-gap and spaced-call columns use the mean where they say so.\n")

    rows_csv = []
    for label in labels:
        table = tables[label]
        if not table:
            continue
        sizes = sorted({n for _, n in table})
        print(f"\n## {label} · WebView {webview(logs, label)}\n")
        for shape in sorted({s for s, _ in table}):
            routes = [r for r in ROUTES if r in table[(shape, sizes[0])]]
            print(f"\n### `{shape}` · {word} of the per-round {word}s (ms)\n")
            ci_head = " 95% interval |" if webkit else ""
            parse_head = "" if raw else " parse < fetch |"
            print(f"| Size | {' | '.join(routes)} | fetch − direct (paired) |{ci_head} direct < fetch |{parse_head}")
            print("|---|" + "---:|" * (len(routes) + 2 + (not raw) + bool(webkit)))
            for n in sizes:
                row = table[(shape, n)]
                d = digits(row)
                cells = " | ".join(fmt(row[r], d) for r in routes)
                parse = f'{row["parse<fetch"]}/{row["rounds"]}' if "parse<fetch" in row else "—"
                ci = f" {span(row, 'fetch-direct')} |" if webkit else ""
                parse = "" if raw else f" {parse} |"
                print(f'| {size_label(n)} | {cells} | {fmt(row["fetch-direct"], d)} |{ci} {row["direct<fetch"]}/{row["rounds"]} |{parse}')
                rows_csv.append({"environment": label, "webview": webview(logs, label), "shape": shape, "bytes": n, **row})

        if logs[label]["ui"]:
            title = f"{renderer} frames" if profile_study else "Android UI thread and frames"
            print(f"\n### {title} (latency {word} / max, rAF median / max) · idle frame {fmt(logs[label].get('idle', 0), 1)} ms\n")
            print("| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |")
            print("|---|---|---|---:|---:|---:|")
            for rec in logs[label]["ui"]:
                for route, samples in rec["rows"].items():
                    ms = [s["ms"] for s in samples]
                    main_ms = [s["mainUs"] / 1000 for s in samples]
                    raf = [s["rafMs"] for s in samples]
                    native = "N/A" if profile_study else f'{fmt(median(main_ms))} / {fmt(max(main_ms))}'
                    print(f'| {rec["shape"]} | {size_label(rec["n"])} | {route} | {fmt(center(ms))} | '
                          f'{native} | {fmt(median(raf))} / {fmt(max(raf))} |')

    main_labels = [l for l in labels if tables[l] and not l.endswith("-parse")]
    print("\n## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)\n")
    for shape in STUDY["shapes"]:
        sizes = sorted({n for l in main_labels for s, n in tables[l] if s == shape})
        print(f"\n### `{shape}`\n")
        print("| Size | " + " | ".join(f"{l} ({webview(logs, l)})" for l in main_labels) + " |")
        print("|---|" + "---:|" * len(main_labels))
        for n in sizes:
            cells = []
            for label in main_labels:
                row = tables[label].get((shape, n))
                diff = fmt(row["fetch-direct"], 3 if webkit else 1) if row else ""
                cells.append(f'{row["direct<fetch"]}/{row["rounds"]} ({diff})' if row else "—")
            print(f"| {size_label(n)} | " + " | ".join(cells) + " |")

    lt_labels = [l for l in labels if logs[l]["lt"]]
    if lt_labels:
        lt_sizes = sorted({r["n"] for l in lt_labels for r in logs[l]["lt"]})
        at, top = sizes_text(lt_sizes), size_label(lt_sizes[-1])
        def anim(label):
            return "yes" if logs[label].get("lt_idle", {}).get("cssAnimation") else "no"

        if profile_study:
            print(f"\n## {renderer} per-call blocking at {at}\n")
            print(f"Android Looper timing is unavailable on {platform}. The frame and JS measurements cover the WebView renderer.\n")
        else:
            print(f"\n## Per-call blocking at {at}: long tasks, JS thread, frames and Android UI thread\n")
        metrics = "and dropped frames (rAF)" if profile_study else "dropped frames (rAF) and longest Android main Looper message"
        print("Per call: largest gap between MessageChannel ticks on the JS thread, JS long tasks "
              f"(PerformanceObserver, >= 50 ms), {metrics}. "
              "With the CSS animation, 12 elements animate `left` and `background-color` on the main thread during the calls.\n")
        print("### Summary\n")
        print(f"Long tasks and dropped frames: affected calls / total, over {at} and both shapes. "
              f"The JS tick gap is the {word} of the per-call maxima for `rows` at {top}.\n")
        print("| Log | WebView | CSS animation | Long tasks direct | Long tasks fetch | Dropped frames direct | Dropped frames fetch | "
              f"{word.capitalize()} largest JS tick gap for `rows` at {top}, direct / fetch |")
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
                sel = [r["jsMaxMs"] for r in rows if r["route"] == route and r["shape"] == "rows" and r["n"] == lt_sizes[-1]]
                js.append(fmt(center(sel)) if sel else "—")
            print(f"| {label} | {webview(logs, label)} | {anim(label)} | {cells[0]} | {cells[1]} | {cells[2]} | {cells[3]} | {js[0]} / {js[1]} |")

        print("\n### Detail\n")
        print(f"{word.capitalize()} / p95 / max in ms; long tasks and dropped frames as affected calls / total.\n")
        print(f"| Log | WebView | CSS animation | Idle JS tick gap {word} / max | Shape | Size | Route | Largest JS tick gap | Long tasks | Dropped frames | Android Looper |")
        print("|---|---|---|---|---|---|---|---|---:|---:|---|")
        for label in lt_labels:
            rows = logs[label]["lt"]
            gaps = logs[label].get("lt_idle", {}).get("jsMaxMs", [0])
            idle_cell = f"{fmt(center(gaps))} / {fmt(max(gaps))}"
            for shape in STUDY["shapes"]:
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
                              f"{fmt(center(js))} / {fmt(q(js, .95))} / {fmt(max(js))} | {lt} | {dr}/{len(sel)} | "
                              f"{native} |")

    stream_section(logs, labels)

    sparse_labels = [l for l in labels if logs[l]["sparse"]]
    if sparse_labels:
        print(f"\n## Calls spaced 6.5 s apart (`{STUDY['spaced']}`, {word} of 6 calls)\n")
        if not profile_study:
            print("The CORS preflight of the channel fetch is cached for 5 s, so spaced calls pay it again.\n")
        print("| Log | WebView | Size | direct | spaced fetch | back-to-back fetch | extra cost of spaced fetch |")
        print("|---|---|---|---:|---:|---:|---:|")
        for label in sparse_labels:
            for rec in logs[label]["sparse"]:
                # A follow-up run may space calls at sizes its latency sweep did not measure back-to-back.
                row = tables[label].get((STUDY["spaced"], rec["n"]))
                f = center(rec["times"]["fetch"])
                seq, extra = (fmt(row["fetch"]), fmt(f - row["fetch"])) if row else ("—", "—")
                print(f'| {label} | {webview(logs, label)} | {size_label(rec["n"])} | {fmt(center(rec["times"]["direct"]))} | '
                      f'{fmt(f)} | {seq} | {extra} |')

    print("\n## Candidate cuts by build\n" if profile_study else "\n## Candidate cuts over every environment\n")
    print(f"A case is one environment × shape × measured size where `{STUDY['base']:,} ≤ n < cut` in bytes. "
          f"Gain is the {word} of the per-round {word}s of the paired differences (fetch − route)"
          + (", and a route is faster only when its 95% interval excludes zero." if webkit else "."))
    if profile_study:
        for label in main_labels:
            print(f"\n## Candidate cuts · {label}")
            for route in ("direct",) if raw else ("direct", "parse"):
                cross_cuts({label: tables[label]}, route)
    else:
        cross_cuts(tables, "direct")
        if not raw:
            cross_cuts(tables, "parse")

    if args.csv:
        keys = sorted({k for r in rows_csv for k in r}, key=lambda k: (k not in ("environment", "webview", "shape", "bytes"), k))
        with open(args.csv, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(rows_csv)


if __name__ == "__main__":
    main()
    sys.stdout.flush()
