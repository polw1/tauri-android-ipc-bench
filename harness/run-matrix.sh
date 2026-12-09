#!/bin/bash
# Runs the three phases of the study on one target and writes <label>.log, <label>-lt.log and <label>-ltanim.log.
#   run-matrix.sh --serial <device-serial> <label>
#   run-matrix.sh --avd <avd-name> <label>
# Phases:
#   main    latency sweep 8 KiB–1 MiB, routes direct/parse/fetch/binary, Android UI-thread phase, spaced calls
#   lt      32/64 KiB, direct vs fetch: JS long tasks, longest JS task, dropped frames, Android Looper
#   ltanim  same as lt with a main-thread CSS animation running during the calls
set -euo pipefail
cd "$(dirname "$0")"
[ $# -eq 3 ] || { sed -n 2,4p "$0"; exit 2; }
target=("$1" "$2"); label=$3
OUT=${OUT:-../raw}
python3 run.py "${target[@]}" --label "$label" --out "$OUT" --timeout 7200
python3 run.py "${target[@]}" --label "$label-lt" --out "$OUT" rounds=0 ui=0 sparse=0 lt=1 sizes=32768,65536 routes=direct,fetch
python3 run.py "${target[@]}" --label "$label-ltanim" --out "$OUT" rounds=0 ui=0 sparse=0 lt=1 ltAnim=1 sizes=32768,65536 routes=direct,fetch
