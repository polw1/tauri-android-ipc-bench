"""Summarizes Linux single-route memory runs: RSS per process and latency over the run.

Usage: python3 linux_memsum.py <memory dir>
Each <label>.log has a <label>.rss.txt next to it (time pid ppid rss_kib name, every 2 s).
WebKit rounds timers to 1 ms, so latency uses means of the per-round means, not medians.
"""
import glob
import json
import os
import sys
from collections import defaultdict
from statistics import mean

for log in sorted(glob.glob(os.path.join(sys.argv[1], "*memory*.log"))):
    if log.endswith(".rejected.log"):
        continue
    base = log[:-4]
    route = "direct" if "-direct-" in log else "fetch"
    lat = [json.loads(l.split(" ", 1)[1]) for l in open(log, encoding="utf-8") if l.startswith("LAT ")]
    means = [mean(r["times"][route]) for r in lat]
    n = len(means)
    step = max(1, n // 8)
    size = lat[0]["n"]
    calls = n * 45  # 5 warm-ups + 40 timed calls per round
    hdr = json.loads(open(log, encoding="utf-8").readline().split(" ", 1)[1])
    print(f"{os.path.basename(base)}: {calls} calls, {calls * size / 2**30:.2f} GiB, "
          f"{hdr['started'][11:]}–{hdr['finished'][11:]}, whole-run mean {mean(v for r in lat for v in r['times'][route]):.2f} ms")
    rss = defaultdict(list)  # name -> [MiB per sample, in time order]
    for line in open(base + ".rss.txt", encoding="utf-8"):
        parts = line.split()
        if len(parts) >= 5:
            rss[parts[4]].append(int(parts[3]) / 1024)
    for name, values in rss.items():
        print(f"   {name:16s} RSS MiB: first {values[0]:7.1f}  max {max(values):7.1f}  last {values[-1]:7.1f}  samples {len(values)}")
    print("   per-round mean ms over time:", " ".join(f"{mean(means[i:i + step]):.2f}" for i in range(0, n, step)))
