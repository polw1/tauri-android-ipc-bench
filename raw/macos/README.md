# macOS IPC threshold on Apple M1

**Recommend a conservative 10 KiB cut (10,240 bytes) for JSON channel messages on this M1.** Compared with 8 KiB, this moves 8,192 through 10,239 bytes to direct delivery. At exactly 10,240 bytes the channel uses fetch. A 64 KiB cut would also move 32 and 48 KiB records to direct delivery, costing 0.50 and 0.90 ms per call in the batched release sweep. Long strings still benefited at those sizes. [Profile sweep with ten calls per sample](batched/analysis.md)

The finer sweep covers both optimized profiles, ten sizes, five paired rounds and 32 sequential calls per latency sample. It resolves sub-millisecond differences that the single-call timer rounds away. Across the three measured sizes newly covered by 10 KiB, direct delivery won a majority of rounds for both shapes in both builds. Its smallest paired gain was about 0.03 ms. Close to the crossover, that is one 1 ms timer tick spread over 32 calls.

| JSON size | Release paired gain for records (fetch − direct) | Release rounds won by direct | Release paired gain for strings |
|---|---:|---:|---:|
| 8 KiB | +0.06 ms | 5/5 | +0.22 ms |
| 9 KiB | +0.03 ms | 5/5 | +0.22 ms |
| 10,239 bytes | +0.03 ms | 4/5 | +0.22 ms |
| 11 KiB | 0.00 ms | 1/5 | +0.22 ms |
| 12 KiB | −0.03 ms | 0/5 | +0.22 ms |
| 16 KiB | −0.12 ms | 0/5 | +0.19 ms |

The exact crossover depends on the shape. At 11 KiB the paired advantage for records vanished in both optimized builds. At 14 KiB fetch won a majority of rounds in both. The recommendation uses a tested last-direct byte and applies to this host and WebKit build. [Fine boundary measurements](small-boundary/analysis.md) · [CSV](small-boundary/summary.csv)

## Measurement

The benchmark uses Tauri 2.13.0 on an Apple M1 with 8 GiB RAM, macOS 15.7.4 (24G517), WKWebView 20621.3.11.11.3 and Rust 1.95.0. Each command sends one payload through `Channel::send`. This is the desktop IPC path that consults `MAX_JSON_DIRECT_EXECUTE_THRESHOLD`. Android measured invoke responses through the same routing decision. The control probes count channel fetches on either side of 8,192 bytes and check the optional parse route before timing.

The primary runs use one call per latency sample to match Windows. WKWebView reported a 1 ms timer step. A supplementary run of the initial size sweep uses the harness's automatic batch size of ten. Each batched sample includes waiting for the command acknowledgement between messages and reports average time per call. The frame, CSS and spaced-call measurements always time individual messages. The reports mark unavailable renderer long-task and Android Looper measurements as N/A.

## Coverage

The 13 primary logs match the Windows profiles, settings, route controls and per-cell sample counts. They contain 71,592 timed calls excluding controls and warm-ups.

| Schedule | Profiles | Timed calls |
|---|---|---:|
| [8–128 KiB latency sweep](analysis.md) | debug, debug-opt, release | 19,440 |
| [28–96 KiB boundary sweep](boundary/analysis.md) | debug, debug-opt, release | 19,200 |
| [8 KiB–1 MiB latency, frames, spaced calls, CSS off/on](full/analysis.md) | debug-opt, release | 29,808 |
| [32 vs 64 KiB follow-up](compare/analysis.md) including 65,535 bytes, spaced calls and CSS | release | 3,144 |

In the single-call release follow-up, fetch won all three rounds on record arrays at 48 KiB, 56 KiB and 65,535 bytes, with a median paired advantage of 1 ms. Strings favored direct delivery in all three rounds at those sizes. At exactly 65,536 bytes both candidate cuts use fetch.

## Frames, parsing and idle calls

Across the two optimized builds the harness observed zero calls with dropped frames in 1,920 calls at 32 and 64 KiB, with CSS off and on. Both animated runs confirmed movement. For 64 KiB records, the median largest JS tick gap was 2 ms on direct delivery and 1 ms on fetch in all four runs.

For 1 MiB records in the release latency sweep, median direct delivery took 76 ms, optional parse took 13 ms, JSON fetch took 5 ms and binary took 4 ms. During the separate frame sweep, the median largest frame interval per call was 82 ms for direct delivery and 17 ms for fetch. For strings after 6.5 s idle, release fetch rose from 1 ms back-to-back to 4 ms at 16 KiB and 5 ms at 64 KiB. [Full results](full/analysis.md) · [Latency CSV](full/summary.csv)

## Reproduce

From `harness/` with Rust 1.95.0 installed, keep the application window visible during collection. The commands create a fresh results directory. All three builds finish before measurement starts.

```sh
export RUSTUP_TOOLCHAIN=1.95.0
out=$(mktemp -d ../macos-study.XXXXXX)
python3 cutsweep.py setup --platform macos
python3 cutsweep.py matrix --platform macos --build --label mac-m1 --out "$out/batched"
python3 cutsweep.py matrix --platform macos --variants debug-opt,release --phases full,lt,ltanim --label mac-m1 --out "$out/full" batch=1
python3 cutsweep.py matrix --platform macos --label mac-m1 --out "$out/boundary" sizes=28672,30720,32768,65536,73728,81920,90112,98304 routes=direct,fetch rounds=5 batch=1
python3 cutsweep.py run --platform macos --variant release --label mac-m1-release-compare --out "$out/compare" sizes=32768,49152,57344,65535,65536 routes=direct,fetch rounds=3 lt=1 ltAnim=1 ltSizes=32768,49152,65536 sparse=1 ui=0 batch=1
python3 cutsweep.py matrix --platform macos --label mac-m1 --out "$out" batch=1
python3 cutsweep.py matrix --platform macos --variants debug-opt,release --label mac-m1 --out "$out/small-boundary" sizes=8192,9216,10239,10240,11264,12287,12288,14336,16383,16384 rounds=5 routes=direct,fetch batch=32
python3 cutsweep.py check "$out"/*.log "$out"/*/*.log
python3 analyze.py "$out/full" --csv "$out/full/summary.csv" > "$out/full/analysis.md"
for dir in "$out" "$out/batched" "$out/boundary" "$out/compare" "$out/small-boundary"; do
  python3 profiles.py "$dir" --csv "$dir/summary.csv" > "$dir/analysis.md"
done
```
