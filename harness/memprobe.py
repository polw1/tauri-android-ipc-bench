#!/usr/bin/env python3
"""Measures WebKit memory while a single route delivers many channel messages (macOS).

The iPhone runs ended when iOS killed the WebContent process at its 2 GiB limit, each time after about
2 GiB of delivered payload. This probe runs the macOS benchmark binary with one route, shape and size,
and samples `phys_footprint` of the app and of the WebKit processes it is responsible for. It reports
how much each process grows per GiB of delivered JSON.

Usage:
  python3 memprobe.py --variant release --route direct --shape rows --size 65536 --gib 1.5 \
      --out ../json-results/macos/memory --label mac-m1-release-direct-rows-64k

Writes <label>.mem.json (build record, settings, samples, summary) and <label>.bench.txt (the app log).
Keep the window visible during the run.
"""
import argparse
import ctypes
import json
import math
import os
import subprocess
import time
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUSAGE_INFO_V2 = 2
WARM, ITERS = 5, 40

libc = ctypes.CDLL("/usr/lib/libSystem.B.dylib")
libc.responsibility_get_pid_responsible_for_pid.restype = ctypes.c_int
libc.responsibility_get_pid_responsible_for_pid.argtypes = [ctypes.c_int]


def footprint(pid):
    """phys_footprint in bytes, the figure jetsam compares with the iOS limit; None once the process is gone."""
    info = (ctypes.c_uint64 * 64)()
    if libc.proc_pid_rusage(pid, RUSAGE_INFO_V2, ctypes.byref(info)) != 0:
        return None
    return info[9]


def webkit_processes():
    out = subprocess.run(["pgrep", "-fl", r"com\.apple\.WebKit\."], capture_output=True, text=True).stdout
    found = {}
    for line in out.splitlines():
        pid_text, _, command = line.partition(" ")
        found[int(pid_text)] = command.split("com.apple.WebKit.")[-1].split(".")[0]
    return found


def responsible(pid):
    return libc.responsibility_get_pid_responsible_for_pid(pid)


def slope(points):
    """Least-squares growth in MiB per GiB of delivered payload."""
    if len(points) < 2:
        return None
    xs, ys = zip(*points)
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    den = sum((x - mx) ** 2 for x in xs)
    return None if den == 0 else sum((x - mx) * (y - my) for x, y in points) / den / 2**20 * 2**30


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", default="release")
    parser.add_argument("--route", required=True, choices=["direct", "fetch", "parse", "binary"])
    parser.add_argument("--shape", default="rows", choices=["rows", "str"])
    parser.add_argument("--size", type=int, default=65536)
    parser.add_argument("--gib", type=float, default=1.5, help="payload to deliver, GiB")
    parser.add_argument("--interval", type=float, default=0.5)
    parser.add_argument("--hold", type=float, default=15, help="seconds to keep sampling the idle page after DONE")
    parser.add_argument("--out", required=True)
    parser.add_argument("--label", required=True)
    args = parser.parse_args()

    build_dir = HERE / "build" / "out" / f"macos-{args.variant}"
    artifact = build_dir / "cutsweep"
    build = json.loads((build_dir / "build.json").read_text())
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    log = (out / f".{args.label}.part.log").resolve()
    log.unlink(missing_ok=True)

    per_round = WARM + ITERS
    rounds = math.ceil(args.gib * 2**30 / (args.size * per_round))
    run = uuid.uuid4().hex[:12]
    settings = {"mode": "channel", "shapes": args.shape, "sizes": str(args.size), "routes": args.route,
                "rounds": str(rounds), "iters": str(ITERS), "warm": str(WARM), "batch": "1",
                "ui": "0", "sparse": "0", "lt": "0", "run": run}
    argv = [str(artifact), f"log={log}", "exit=0"] + [f"{k}={v}" for k, v in settings.items()]
    print("$", " ".join(argv), flush=True)

    # An unbundled binary does not own its WebKit helpers: macOS makes them the responsibility of the
    # app that launched this script. Helpers that appear after the launch with that same responsible
    # process belong to the benchmark.
    before = set(webkit_processes())
    owner = responsible(os.getpid())
    started = time.time()
    proc = subprocess.Popen(argv)
    samples, names, done_at = [], {}, None
    try:
        while proc.poll() is None:
            text = log.read_text(encoding="utf-8") if log.exists() else ""
            if done_at is None and "\nDONE " in text:
                done_at = time.time()
            if done_at is not None and time.time() - done_at > args.hold:
                break
            done = text.count("\nROUND_DONE ")
            sample = {"t": round(time.time() - started, 2), "phase": "run" if done_at is None else "hold",
                      "rounds_done": done, "delivered": done * per_round * args.size, "app": footprint(proc.pid)}
            for pid, name in webkit_processes().items():
                if pid in before or (pid not in names and responsible(pid) != owner):
                    continue
                names[pid] = name
                sample[f"{name}:{pid}"] = footprint(pid)
            samples.append(sample)
            time.sleep(args.interval)
        text = log.read_text(encoding="utf-8") if log.exists() else ""
    finally:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
        log.unlink(missing_ok=True)

    finished = done_at is not None
    summary = {}
    for key in ["app"] + [f"{name}:{pid}" for pid, name in names.items()]:
        series = [(s["delivered"], s[key]) for s in samples if s.get(key) is not None and s["phase"] == "run"]
        hold = [s[key] for s in samples if s.get(key) is not None and s["phase"] == "hold"]
        if not series:
            continue
        values = [v for _, v in series]
        mib = lambda v: round(v / 2**20, 1)
        summary[key] = {"start_mib": mib(values[0]), "peak_mib": mib(max(values + hold)), "end_of_run_mib": mib(values[-1]),
                        "after_idle_mib": mib(hold[-1]) if hold else None,
                        "mib_per_gib_delivered": round(slope([p for p in series if p[0] > 0]) or 0, 1)}
    record = {"label": args.label, "build": build, "settings": settings, "rounds": rounds, "helpers": names,
              "hold_s": args.hold, "host": subprocess.run(["sw_vers", "-productVersion"], capture_output=True,
                                                           text=True).stdout.strip(),
              "delivered_gib": round(rounds * per_round * args.size / 2**30, 3), "finished": finished, "summary": summary, "samples": samples}
    (out / f"{args.label}.mem.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    (out / f"{args.label}.bench.txt").write_text(text, encoding="utf-8")
    print(json.dumps({"label": args.label, "finished": finished,
                      "delivered_gib": record["delivered_gib"], "summary": summary}, indent=1))
    if not finished:
        raise SystemExit("the benchmark did not reach DONE")


if __name__ == "__main__":
    main()
