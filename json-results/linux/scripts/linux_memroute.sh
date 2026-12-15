#!/usr/bin/env bash
# Long single-route run on Linux (WebKitGTK) with RSS sampling of the app and its WebKit processes.
# Usage: linux_memroute.sh <variant> <route> <size> <rounds> <outdir>
# Each round delivers (5 warm-ups + 40 timed calls) x size bytes, as in memprobe.py on macOS.
set -u
variant=$1 route=$2 size=$3 rounds=$4
mkdir -p "$5"
out=$(readlink -f "$5")
harness=$(readlink -f "$(dirname "$(readlink -f "$0")")/../../../harness")
label="linux-4800h-$variant-memory-$route-rows-$size"
rss="$out/$label.rss.txt"
: > "$rss"
export RUSTUP_TOOLCHAIN=1.95.0
cd "$harness"
python3 cutsweep.py run --platform linux --variant "$variant" --label "$label" --out "$out" \
  shapes=rows sizes="$size" routes="$route" rounds="$rounds" ui=0 sparse=0 lt=0 batch=1 &
runner=$!
bin="$harness/build/out/linux-$variant/cutsweep"
descendants() { local c; for c in $(pgrep -P "$1"); do echo "$c"; descendants "$c"; done; }
while kill -0 "$runner" 2>/dev/null; do
  app=$(pgrep -f "^$bin log=" | head -1)
  if [ -n "$app" ]; then
    now=$(date +%H:%M:%S)
    # The app and every process below it (WebKitWebProcess, WebKitNetworkProcess, ...): time pid ppid rss_kib name
    for p in $app $(descendants "$app"); do
      ps -o pid=,ppid=,rss=,comm= -p "$p" 2>/dev/null | awk -v t="$now" '{print t, $0}'
    done >> "$rss"
  fi
  sleep 2
done
wait "$runner"
echo "MEMRUN_DONE $label exit=$?"
