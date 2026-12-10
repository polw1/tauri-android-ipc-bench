# iPhone IPC threshold study

**Recommend a 10 KiB threshold for JSON channel messages on this iPhone 15 Pro Max.** Raising the current cut from 8,192 to 10,240 bytes would switch messages from 8,192 through 10,239 bytes to direct delivery. A message of exactly 10,240 bytes would still use fetch.

At the three measured sizes within this range (8 KiB, 9 KiB and 10,239 bytes), direct delivery won all five rounds for both payload shapes in each optimized profile. At 10,239 bytes, the median paired gain in release was 0.03 ms per call for records and 0.22 ms for strings. The record gain here is approximately one timer tick across a batch of 32 calls. At 11 KiB, the paired record gain rounded to 0.00 ms in both profiles. Fetch won the majority of rounds for records at 14 KiB in both builds. This makes 10 KiB a conservative choice for a single threshold across both shapes on this device. [Fine boundary results](small-boundary/analysis.md) · [CSV](small-boundary/summary.csv)

With a 64 KiB threshold, 48 KiB records would go through direct delivery. That cost 0.80 ms per call in the batched release sweep, even though strings of the same size still benefited from direct delivery. [Batched profile results](batched/analysis.md)

## Device and method

The device was an iPhone 15 Pro Max (iPhone16,2) running iOS 26.6.1 with WKWebView 8624.5.1.10.3. The host used Xcode 26.3, Rust 1.95.0 and Tauri 2.13.0. The signed app ran on the physical phone. It sent exact-size JSON strings and arrays of records through `Channel::send`. Its on-device checks verified the delivery route at 8,191 and 8,192 bytes and the received payloads.

The 13 primary runs match the Windows schedule with 71,592 measured calls, excluding controls and warm-ups. In the full study, the per-cell counts for latency, large-payload frames, spaced calls and CSS also match the Galaxy logs. The primary schedule times one call per latency sample. The supplementary profile and fine boundary runs average 10 and 32 calls respectively because the measured WebKit timer step was 1 ms. Each batch waits for the command acknowledgement between messages. Frame and CSS runs time individual calls.

During the initial continuous full sweep, iOS terminated the foreground WebContent process at its 2 GiB memory limit and WebKit reloaded the page. The harness therefore checkpoints completed cells in the native process after writing their log records, outside the timed loop. After a renderer reload it records `WEBVIEW_RESUME`, restores the seed and counters, and repeats the interrupted cell from its warm-ups. The order of cells and the per-route sample counts are preserved. Latency near a reload can reflect a fresh renderer. The 18 validated logs contain seven renderer resumes in total, including one in each full latency sweep. The initial interrupted sweep is excluded.

## Coverage

| Schedule | Rust profiles | Timed calls |
|---|---|---:|
| [8–128 KiB latency](analysis.md) | debug, debug-opt, release | 19,440 |
| [28–96 KiB around the Windows cutoff](boundary/analysis.md) | debug, debug-opt, release | 19,200 |
| [8 KiB–1 MiB latency, frames, idle calls, CSS off/on](full/analysis.md) | debug-opt, release | 29,808 |
| [32 vs 64 KiB comparison](compare/analysis.md), including 65,535 bytes | release | 3,144 |

## Renderer measurements

In the release latency sweep at 1 MiB, records took a median 51.5 ms with literal direct delivery, 11 ms with optional parse, 4 ms with JSON fetch and 3 ms as binary. The separate frame sweep measured a median longest frame interval of 65 ms for direct delivery and 16 ms for fetch. Spaced release fetches of 16 and 64 KiB strings took medians of 5.5 and 6 ms respectively after 6.5 seconds idle.

Across release and optimized debug, the four 32/64 KiB blocking runs recorded zero calls with dropped frames across 1,920 timed calls. CSS movement was confirmed in both animated runs. The idle frame interval was 17 ms. WKWebView reported the Long Tasks API as unsupported. For 64 KiB record arrays the median largest JS tick gap was 1 ms on both routes in all four runs. [Full results](full/analysis.md) · [Latency CSV](full/summary.csv)

## Reproduce

Start in `harness/` on macOS with Xcode, xcodegen, CocoaPods and a paired iPhone in Developer Mode. Set `APPLE_DEVELOPMENT_TEAM` to the intended signing team and `device` to the connected iPhone's identifier from `xcrun devicectl list devices`. For a new personal team, let Xcode register the selected iPhone for development. Trust the developer on the iPhone when prompted. Keep the device unlocked with CutSweep visible.

```sh
export RUSTUP_TOOLCHAIN=1.95.0
rustup target add --toolchain 1.95.0 aarch64-apple-ios
out=$(mktemp -d ../iphone-study.XXXXXX)
python3 cutsweep.py setup --platform ios
matrix() { python3 cutsweep.py matrix --platform ios --device "$device" --keep --label iphone15promax "$@"; }
for variant in release debug-opt debug; do
  python3 cutsweep.py build --platform ios --variant "$variant"
done
matrix --variants release,debug-opt --phases full,lt,ltanim --out "$out/full" batch=1
matrix --out "$out" batch=1
matrix --out "$out/boundary" sizes=28672,30720,32768,65536,73728,81920,90112,98304 routes=direct,fetch rounds=5 batch=1
python3 cutsweep.py run --platform ios --device "$device" --keep --variant release --label iphone15promax-release-compare --out "$out/compare" sizes=32768,49152,57344,65535,65536 routes=direct,fetch rounds=3 lt=1 ltAnim=1 ltSizes=32768,49152,65536 sparse=1 ui=0 batch=1
matrix --out "$out/batched" batch=10
matrix --variants debug-opt,release --out "$out/small-boundary" sizes=8192,9216,10239,10240,11264,12287,12288,14336,16383,16384 rounds=5 routes=direct,fetch batch=32
python3 cutsweep.py check "$out"/*.log "$out"/*/*.log
python3 analyze.py "$out/full" --csv "$out/full/summary.csv" > "$out/full/analysis.md"
for dir in "$out" "$out/batched" "$out/boundary" "$out/compare" "$out/small-boundary"; do
  python3 profiles.py "$dir" --csv "$dir/summary.csv" > "$dir/analysis.md"
done
```
