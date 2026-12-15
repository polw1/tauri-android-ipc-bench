#!/usr/bin/env bash
# Linux (WebKitGTK) study with the macOS schedule (json-results/macos/README.md, "Reproduce").
# Usage: linux_study.sh <results dir>
# Builds must already exist (cutsweep.py build --platform linux --variant ...).
set -u
export RUSTUP_TOOLCHAIN=1.95.0
here=$(dirname "$(readlink -f "$0")")
harness=$(readlink -f "$here/../../../harness")
mkdir -p "${1:?usage: linux_study.sh <results dir>}"
out=$(readlink -f "$1")
L=linux-4800h
cd "$harness"
phase() { echo "PHASE_START $(date +%H:%M:%S) $*"; python3 cutsweep.py "$@" && echo "PHASE_OK $1 ${*: -1}" || echo "PHASE_FAILED $*"; }

phase matrix --platform linux --label $L --out "$out/batched" batch=10
phase matrix --platform linux --variants debug-opt,release --phases full,lt,ltanim --label $L --out "$out/full" batch=1
phase matrix --platform linux --label $L --out "$out/boundary" \
  sizes=28672,30720,32768,65536,73728,81920,90112,98304 routes=direct,fetch rounds=5 batch=1
phase run --platform linux --variant release --label $L-release-compare --out "$out/compare" \
  sizes=32768,49152,57344,65535,65536 routes=direct,fetch rounds=3 lt=1 ltAnim=1 ltSizes=32768,49152,65536 sparse=1 ui=0 batch=1
phase matrix --platform linux --label $L --out "$out" batch=1
phase matrix --platform linux --variants debug-opt,release --label $L --out "$out/small-boundary" \
  sizes=8192,9216,10239,10240,11264,12287,12288,14336,16383,16384 rounds=5 routes=direct,fetch batch=32
# Memory: 729 rounds x 45 calls x 64 KiB = 2 GiB per route, as on macOS.
for route in direct fetch; do
  echo "PHASE_START $(date +%H:%M:%S) memory $route"
  bash "$here/linux_memroute.sh" release "$route" 65536 729 "$out/memory"
done
echo "STUDY_DONE $(date +%H:%M:%S)"
