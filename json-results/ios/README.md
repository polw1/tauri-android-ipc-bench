# iPhone IPC threshold study

> These recommendations apply to the device used in the test: an iPhone 15 Pro Max with iOS 26.6.1. Other iPhones and iOS versions were not measured and may favor a different cut.

**Keep the 8 KiB cut for JSON channel messages. A 64 KiB cut would slow record arrays.** Between 8 and 16 KiB the choice changes a call by at most 0.12 ms for records and about 0.2 ms for strings. With a 64 KiB cut, 32 KiB records would take 0.43 ms longer per call and 48 KiB records 0.83 ms longer in the batched release sweep. Strings of those sizes would gain 0.17 and 0.11 ms. [Profile sweep, ten calls per sample](batched/analysis.md)

Moving the cut from 8 to 10 KiB is not worth a change. Records from 8,192 to 10,239 bytes would gain 0.03–0.07 ms per call.

The iPhone matches the [Apple M1 study](../macos/README.md): the JSON fetch path in WKWebView costs about 0.2 ms more than direct delivery, and evaluating record-array literals grows by about 0.03 ms per KiB. Records cross over between 11 and 16 KiB. Strings favor direct delivery up to at least 48 KiB and lose that advantage between 64 and 128 KiB.

## Boundary

Paired `fetch − direct` in ms for the release build: mean of the per-round means with a 95% t-interval over rounds. A positive value means direct delivery was faster. A route counts as faster only when the interval excludes zero.

| JSON size | Records | Strings | Faster for records, release / debug-opt |
|---|---:|---:|---|
| 8 KiB | +0.074 (+0.066 … +0.082) | +0.221 | direct / direct |
| 9 KiB | +0.053 (+0.044 … +0.062) | +0.224 | direct / direct |
| 10,239 bytes | +0.029 (+0.013 … +0.044) | +0.192 | direct / inconclusive |
| 11 KiB | +0.039 (−0.039 … +0.117) | +0.227 | inconclusive / inconclusive |
| 12 KiB | +0.016 (−0.037 … +0.069) | +0.220 | inconclusive / fetch |
| 14 KiB | −0.001 (−0.114 … +0.112) | +0.206 | inconclusive / fetch |
| 16 KiB | −0.115 (−0.178 … −0.053) | +0.185 | fetch / fetch |

Five paired rounds, 40 samples per route and round, 32 sequential calls per sample. [Fine boundary](small-boundary/analysis.md) · [CSV](small-boundary/summary.csv)

| JSON size | Records | Strings |
|---|---:|---:|
| 24 KiB | −0.275 (−0.286 … −0.264) | +0.202 (−0.019 … +0.422) |
| 32 KiB | −0.433 (−0.486 … −0.379) | +0.173 (−0.021 … +0.368) |
| 48 KiB | −0.826 (−0.948 … −0.703) | +0.108 (+0.052 … +0.165) |
| 64 KiB | −1.163 (−1.368 … −0.957) | +0.043 (−0.094 … +0.181) |
| 96 KiB | −1.887 (−1.974 … −1.801) | +0.049 (−0.164 … +0.262) |
| 128 KiB | −2.822 (−3.142 … −2.501) | −0.072 (−0.100 … −0.043) |

Release, three paired rounds, ten calls per sample. [Profile sweep](batched/analysis.md)

In the single-call follow-up, records took 0.53 ms longer through direct delivery at 48 KiB (interval 0.46–0.61) and 0.93 ms longer at 65,535 bytes (0.65–1.20). Strings gained 0.11 ms at 48 KiB; at 65,535 bytes the interval included zero. [32 vs 64 KiB follow-up](compare/analysis.md)

## Device and method

The device was an iPhone 15 Pro Max (iPhone16,2) running iOS 26.6.1 with WKWebView 8624.5.1.10.3. The host used Xcode 26.3, Rust 1.95.0 and Tauri 2.13.0. The signed app ran on the physical phone. It sent exact-size JSON strings and arrays of records through `Channel::send`, the only IPC path on iOS that consults `MAX_JSON_DIRECT_EXECUTE_THRESHOLD`. Invoke responses are always evaluated, whatever their size (`ipc/protocol.rs`). On-device checks verified the delivery route at 8,191 and 8,192 bytes and every received payload.

The 13 primary runs match the Windows schedule with 71,592 timed samples, excluding controls and warm-ups. In the full study, the per-cell counts for latency, large-payload frames, spaced calls and CSS also match the Galaxy logs. Every log passes `cutsweep.py check`.

**Timer and estimators.** WKWebView rounds `performance.now()` to 1 ms, so a single sub-millisecond call measures as 0 or 1 ms. The reports therefore use means, which stay unbiased because calls start at random phases of the tick, and a 95% t-interval over rounds. The primary schedule times one call per sample. Its intervals are too wide to place the boundary below 16 KiB. The batched runs time 10 or 32 sequential calls. Each call in a batch also waits for its command response, which adds a small wait to direct delivery only. Across the 54 cells measured both ways, no cell changed sides. The batched difference was 0.03 ms lower for direct delivery in the median cell, so the crossover measured in batches is a lower bound. Frame and CSS runs time individual calls.

## Memory

During long runs iOS terminated the WebContent process when it passed its 2 GiB limit (`exceeded mem limit: ActiveHard 2048 MB` in the device log). WebKit then reloaded the page. The harness checkpoints completed cells in the native process after writing their log records, outside the timed loop. After a reload it records `WEBVIEW_RESUME`, restores the seed and counters, and repeats the interrupted cell from its warm-ups. The order of cells and the per-route sample counts are preserved. The first continuous full sweep, which had no checkpoints, is excluded. The 18 study logs contain seven resumes, one in each batched and fine-boundary run and in each full latency sweep.

Each reload came after about 1.6–2.5 GiB of delivered payload, whatever the mix of sizes. Two runs tested whether the delivery route matters. Each delivered 3 GiB of 64 KiB record arrays through a single route in release:

| Route | Calls before the reload | Payload before the reload | Reloads in 3 GiB |
|---|---:|---:|---:|
| direct | 26,463 | 1.62 GiB | 1 |
| fetch | 26,733 | 1.63 GiB | 1 |

Both routes retained memory at the same rate, so the cut does not change it. The same load on the M1 did not grow WebContent memory ([macOS memory](../macos/README.md#memory)). The cause on iOS is not identified.

The growth also slows calls. In the single-route runs, the mean call time rose from 1.41 to 1.66 ms on direct delivery and from 0.59 to 0.89 ms on fetch before the reload, and fell back after it. Both routes slowed by a similar absolute amount, and the routes alternate within every cell, so the paired differences are preserved. Absolute latencies late in a run are inflated by up to about 0.3 ms. [Memory logs](memory/)

## Coverage

| Schedule | Rust profiles | Timed samples |
|---|---|---:|
| [8–128 KiB latency](analysis.md) | debug, debug-opt, release | 19,440 |
| [28–96 KiB around the Windows cutoff](boundary/analysis.md) | debug, debug-opt, release | 19,200 |
| [8 KiB–1 MiB latency, frames, idle calls, CSS off/on](full/analysis.md) | debug-opt, release | 29,808 |
| [32 vs 64 KiB comparison](compare/analysis.md), including 65,535 bytes | release | 3,144 |
| [8–128 KiB, ten calls per sample](batched/analysis.md) | debug, debug-opt, release | 19,440 |
| [8–16 KiB boundary, 32 calls per sample](small-boundary/analysis.md) | debug-opt, release | 16,000 |
| [Single-route memory runs](memory/), 3 GiB each | release | 87,440 |

## Renderer measurements

In the release latency sweep at 1 MiB, records took 53.6 ms with direct delivery, 11.6 ms with the optional parse route, 4.7 ms with JSON fetch and 3.2 ms as binary (means). The separate frame sweep measured a median longest frame interval of 65 ms for direct delivery and 16 ms for fetch. Release fetches of 16 and 64 KiB strings took 6.17 and 5.67 ms after 6.5 seconds idle, against 0.33 and 0.42 ms back to back.

Across release and optimized debug, the four 32/64 KiB blocking runs recorded zero calls with dropped frames across 1,920 timed calls. CSS movement was confirmed in both animated runs. The idle frame interval was 17 ms. WKWebView reported the Long Tasks API as unsupported. For 64 KiB record arrays, the largest JS tick gap averaged 1.33 ms per call on direct delivery and 1.00 ms on fetch in release. [Full results](full/analysis.md) · [Latency CSV](full/summary.csv)

## Provenance

The study logs and the memory logs were collected with harness sources `2147558afb5c…` (`sources_sha256` in each `DEVICE` line), committed as `bd71d7d`. The reports were generated with the scripts of the commit that contains this README.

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
for route in direct fetch; do
  python3 cutsweep.py run --platform ios --device "$device" --keep --variant release --label "iphone15promax-release-memory-$route-rows-64k" --out "$out/memory" shapes=rows sizes=65536 routes="$route" rounds=1093 ui=0 sparse=0 lt=0 batch=1
done
python3 cutsweep.py check "$out"/*.log "$out"/*/*.log
python3 analyze.py "$out/full" --csv "$out/full/summary.csv" > "$out/full/analysis.md"
for dir in "$out" "$out/batched" "$out/boundary" "$out/compare" "$out/small-boundary"; do
  python3 profiles.py "$dir" --csv "$dir/summary.csv" > "$dir/analysis.md"
done
```
