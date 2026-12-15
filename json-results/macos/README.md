# macOS IPC threshold on Apple M1

> These recommendations apply to the device used in the test: an Apple M1 with macOS 15.7.4 and WKWebView. Other Macs and macOS versions were not measured and may favor a different cut.

**Keep the 8 KiB cut for JSON channel messages. A 64 KiB cut would slow record arrays.** Between 8 and 16 KiB the choice changes a call by at most 0.13 ms for records and about 0.2 ms for strings. With a 64 KiB cut, 32 KiB records would take 0.49 ms longer per call and 48 KiB records 0.91 ms longer in the batched release sweep. Strings of those sizes would gain 0.17 and 0.16 ms. [Profile sweep, ten calls per sample](batched/analysis.md)

Moving the cut from 8 to 10 KiB is not worth a change. Records from 8,192 to 10,239 bytes would gain 0.02–0.06 ms per call.

## Why WKWebView differs from Android and Windows

The JSON fetch path is cheap in WKWebView. For 8 KiB strings in release, fetch took 0.50 ms and direct delivery 0.29 ms, a fixed difference of about 0.2 ms. On the Windows host the same comparison differed by 2.6 ms. Direct delivery evaluates the payload as a JavaScript literal. For record arrays its cost grew by about 0.03 ms per KiB, from 0.48 ms at 8 KiB to 2.11 ms at 64 KiB. Fetch grew by about 0.005 ms per KiB. Records therefore cross over near 11 KiB. A long string literal stays cheap to evaluate, so strings favor direct delivery up to 128 KiB.

## Boundary

Paired `fetch − direct` in ms for the release build: mean of the per-round means with a 95% t-interval over rounds. A positive value means direct delivery was faster. A route counts as faster only when the interval excludes zero.

| JSON size | Records | Strings | Faster for records |
|---|---:|---:|---|
| 8 KiB | +0.059 (+0.056 … +0.061) | +0.211 | direct |
| 9 KiB | +0.041 (+0.037 … +0.046) | +0.205 | direct |
| 10,239 bytes | +0.020 (+0.014 … +0.025) | +0.209 | direct |
| 11 KiB | +0.000 (−0.009 … +0.010) | +0.207 | inconclusive |
| 12 KiB | −0.027 (−0.035 … −0.020) | +0.204 | fetch |
| 14 KiB | −0.069 (−0.077 … −0.062) | +0.204 | fetch |
| 16 KiB | −0.130 (−0.146 … −0.114) | +0.194 | fetch |

Five paired rounds, 40 samples per route and round, 32 sequential calls per sample. The optimized debug build gave the same verdicts at every size. [Fine boundary](small-boundary/analysis.md) · [CSV](small-boundary/summary.csv)

| JSON size | Records | Strings |
|---|---:|---:|
| 24 KiB | −0.308 (−0.339 … −0.278) | +0.183 (+0.149 … +0.218) |
| 32 KiB | −0.485 (−0.526 … −0.444) | +0.174 (+0.145 … +0.204) |
| 48 KiB | −0.914 (−0.962 … −0.866) | +0.157 (+0.153 … +0.160) |
| 64 KiB | −1.305 (−1.324 … −1.286) | +0.131 (+0.113 … +0.149) |
| 96 KiB | −2.138 (−2.208 … −2.067) | +0.087 (+0.043 … +0.131) |
| 128 KiB | −3.157 (−3.271 … −3.044) | +0.058 (+0.049 … +0.068) |

Release, three paired rounds, ten calls per sample. [Profile sweep](batched/analysis.md)

The single-call follow-up at the proposed 64 KiB cut agrees. In release, records took 0.81 ms longer through direct delivery at 48 KiB (interval 0.68–0.94), 0.97 ms longer at 56 KiB and 1.18 ms longer at 65,535 bytes. Strings gained 0.18–0.22 ms at those sizes. At exactly 65,536 bytes both candidate cuts use fetch. [32 vs 64 KiB follow-up](compare/analysis.md)

## Measurement

The benchmark used Tauri 2.13.0 on an Apple M1 with 8 GiB RAM, macOS 15.7.4 (24G517), WKWebView 20621.3.11.11.3 and Rust 1.95.0. Each command sends one payload through `Channel::send`. On macOS and iOS this is the only IPC path that consults `MAX_JSON_DIRECT_EXECUTE_THRESHOLD`. Invoke responses are always evaluated, whatever their size (`ipc/protocol.rs`). The control probes count channel fetches on either side of 8,192 bytes and check the optional parse route before timing.

**Timer and estimators.** WKWebView rounds `performance.now()` to 1 ms, so a single sub-millisecond call measures as 0 or 1 ms. A median of such samples can only take a few values, and paired medians round to zero. These reports therefore use means. Calls start at random phases of the 1 ms tick, so the mean of the quantized intervals is unbiased. Each paired difference carries a 95% t-interval over rounds.

**Single calls and batches.** The primary runs time one call per sample to match Windows. Their 95% intervals reach 0.1–0.7 ms on either side of the mean, too wide to place the boundary below 16 KiB. The batched runs time 10 or 32 sequential calls and divide. Inside a batch, each call also waits for its command response. On direct delivery that response arrives after the message, so batching adds a small wait to direct delivery only. Across the 54 cells measured both ways, no cell changed sides. The batched difference was 0.07 ms lower for direct delivery in the median cell. The record crossover measured in batches is therefore a lower bound.

The frame, CSS and spaced-call measurements time individual messages. WKWebView does not support the Long Tasks API, and Android Looper timing does not exist on macOS. The reports mark both as N/A.

## Coverage

The 13 primary logs match the Windows profiles, settings, route controls and per-cell sample counts. They contain 71,592 timed samples excluding controls and warm-ups. Every log passes `cutsweep.py check`.

| Schedule | Profiles | Timed samples |
|---|---|---:|
| [8–128 KiB latency sweep](analysis.md) | debug, debug-opt, release | 19,440 |
| [28–96 KiB boundary sweep](boundary/analysis.md) | debug, debug-opt, release | 19,200 |
| [8 KiB–1 MiB latency, frames, spaced calls, CSS off/on](full/analysis.md) | debug-opt, release | 29,808 |
| [32 vs 64 KiB follow-up](compare/analysis.md) including 65,535 bytes, spaced calls and CSS | release | 3,144 |
| [8–128 KiB, ten calls per sample](batched/analysis.md) | debug, debug-opt, release | 19,440 |
| [8–16 KiB boundary, 32 calls per sample](small-boundary/analysis.md) | debug-opt, release | 16,000 |

## Frames, parsing and idle calls

The two optimized builds recorded zero calls with dropped frames in 1,920 calls at 32 and 64 KiB, with CSS animation off and on. Both animated runs confirmed movement. For 64 KiB records, the largest gap between JS ticks averaged 1.55 ms per call on direct delivery and 1.00 ms on fetch in release. The gaps are whole milliseconds, so the mean of 1.55 ms means that about half of the direct calls produced a 2 ms gap instead of 1 ms.

For 1 MiB records in the release latency sweep, direct delivery took 76.2 ms, the optional parse route 13.4 ms, JSON fetch 5.7 ms and binary 3.9 ms (means). In the separate frame sweep, the median longest frame interval was 82 ms for direct delivery and 17 ms for fetch.

After 6.5 s idle, release fetch of a 16 KiB string took 4.33 ms and of a 64 KiB string 4.67 ms, against 0.63 ms back to back. Direct delivery after the same idle took 3.33 and 4.17 ms. [Full results](full/analysis.md) · [Latency CSV](full/summary.csv)

## Memory

On the iPhone, iOS terminated the WebContent process at its 2 GiB limit during long runs ([iOS study](../ios/README.md#memory)). `harness/memprobe.py` repeated the load on the M1 with the release binary and sampled `phys_footprint` every 0.5 s. Each run delivered 2 GiB of 64 KiB record arrays through a single route. Afterwards the page stayed idle for 15 s.

| Route | WebContent start | Peak | End of run | After 15 s idle | Growth per GiB delivered |
|---|---:|---:|---:|---:|---:|
| direct | 80.5 MiB | 458.4 MiB | 126.5 MiB | 67.3 MiB | none (−57.6 MiB) |
| fetch | 7.1 MiB | 134.8 MiB | 117.2 MiB | 42.8 MiB | none (−1.7 MiB) |

WebContent memory rose and fell with garbage collection and did not grow with the delivered volume. The app, GPU and network processes stayed below 21 MiB. On macOS neither route retains payloads. [Samples](memory/)

## Provenance

The logs were collected with harness sources `373c6872b375…` (`sources_sha256` in each `DEVICE` line), committed as `f69dbc2`. The reports were generated with the scripts of the commit that contains this README.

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
for route in direct fetch; do
  python3 memprobe.py --route "$route" --shape rows --size 65536 --gib 2 --out "$out/memory" --label "mac-m1-release-$route-rows-64k"
done
python3 cutsweep.py check "$out"/*.log "$out"/*/*.log
python3 analyze.py "$out/full" --csv "$out/full/summary.csv" > "$out/full/analysis.md"
for dir in "$out" "$out/batched" "$out/boundary" "$out/compare" "$out/small-boundary"; do
  python3 profiles.py "$dir" --csv "$dir/summary.csv" > "$dir/analysis.md"
done
```
