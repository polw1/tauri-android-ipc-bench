# Linux IPC threshold on WebKitGTK

> These recommendations apply to the machine used in the test: an Acer Nitro AN515-44 with a Ryzen 7 4800H, Arch Linux and WebKitGTK 2.52.3. Other hardware, distributions and WebKitGTK versions were not measured and may favor a different cut.

**Keep the 8 KiB cut for JSON channel messages. A 64 KiB cut would slow record arrays.** With a 64 KiB cut, 32 KiB records would take 0.86 ms longer per call and 48 KiB records 1.58 ms longer in the batched release sweep. Single calls showed the same direction: 0.68 and 1.01 ms longer. Strings of those sizes would gain 0.24–0.26 ms. [Profile sweep, ten calls per sample](batched/analysis.md)

Between 8 and 16 KiB the choice changes a call by at most about 0.4 ms in the optimized builds. Batched runs favored fetch for records from 8 KiB. Single calls could not separate the routes below 16 KiB. The sweep starts at 8 KiB, so it does not show whether a lower cut would help.

## Why WebKitGTK differs from Android and Windows

The JSON fetch path is cheap in WebKitGTK, as in WKWebView. For 8 KiB strings in release, fetch took 0.58 ms and direct delivery 0.40 ms, a difference of about 0.2 ms. The Windows study used the same CPU model, a Ryzen 7 4800H. There, WebView2's fetch path added 2.2–2.6 ms at 8 KiB. On the same CPU model, the WebView therefore sets the fixed cost of fetch.

Direct delivery evaluates the payload as a JavaScript literal. For record arrays its cost grew by about 0.06 ms per KiB, from 0.86 ms at 8 KiB to 4.17 ms at 64 KiB. That is about twice the slope measured on the Apple M1. Fetch grew by about 0.02 ms per KiB. Records therefore favor fetch from 8 KiB in batches. A long string literal stays cheap to evaluate, so strings favor direct delivery up to 128 KiB.

## Boundary

Paired `fetch − direct` in ms for the release build, as the mean of the per-round means with a 95% t-interval over rounds. A positive value means direct delivery was faster. A route counts as faster only when the interval excludes zero.

| JSON size | Records | Strings | Faster for records |
|---|---:|---:|---|
| 8 KiB | −0.084 (−0.127 … −0.041) | +0.141 | fetch |
| 9 KiB | −0.111 (−0.180 … −0.042) | +0.143 | fetch |
| 10,239 bytes | −0.130 (−0.194 … −0.065) | +0.148 | fetch |
| 11 KiB | −0.158 (−0.210 … −0.105) | +0.168 | fetch |
| 12 KiB | −0.224 (−0.262 … −0.186) | +0.178 | fetch |
| 14 KiB | −0.273 (−0.341 … −0.205) | +0.163 | fetch |
| 16 KiB | −0.327 (−0.443 … −0.211) | +0.174 | fetch |

These rows come from five paired rounds, with 40 samples per route and round and 32 sequential calls per sample. Every string interval excluded zero. The optimized debug build gave the same verdicts at every size. [Fine boundary](small-boundary/analysis.md) · [CSV](small-boundary/summary.csv)

| JSON size | Records | Strings |
|---|---:|---:|
| 24 KiB | −0.618 (−0.750 … −0.487) | +0.211 (+0.122 … +0.300) |
| 32 KiB | −0.859 (−0.875 … −0.844) | +0.237 (+0.186 … +0.287) |
| 48 KiB | −1.577 (−1.747 … −1.408) | +0.256 (+0.199 … +0.312) |
| 64 KiB | −2.375 (−3.071 … −1.679) | +0.267 (+0.239 … +0.295) |
| 96 KiB | −3.755 (−4.137 … −3.373) | +0.422 (+0.354 … +0.490) |
| 128 KiB | −5.146 (−5.513 … −4.778) | +0.420 (+0.348 … +0.492) |

Release build, three paired rounds, ten calls per sample. [Profile sweep](batched/analysis.md)

The single-call follow-up at the proposed 64 KiB cut agrees. In release, direct delivery made records 1.23 ms slower at 48 KiB (interval 0.45–2.00), 1.33 ms slower at 56 KiB and 1.73 ms slower at 65,535 bytes. Strings gained 0.33–0.44 ms at those sizes. At exactly 65,536 bytes both candidate cuts use fetch. [32 vs 64 KiB follow-up](compare/analysis.md)

## Measurement

The benchmark used Tauri 2.13.0 on an Acer Nitro AN515-44. The machine has an AMD Ryzen 7 4800H with 16 threads and 38.5 GiB of RAM visible to the OS. It ran Arch Linux (kernel 7.0.8) under sway on Wayland, with webkit2gtk-4.1 2.52.3 and Rust 1.95.0. It was on AC power with the `schedutil` governor. The runs took place on 11 December 2026 from 08:00 to 08:34.

Each command sends one payload through `Channel::send`. On Linux, invoke responses travel in the body of the `ipc://` request, as on Windows, so the cut affects only channels. The control probes count channel fetches on either side of 8,192 bytes and check the optional parse route before timing.

**Timer and estimators.** WebKitGTK rounds `performance.now()` to 1 ms, as WKWebView does. These reports therefore use the mean of the per-round means with a 95% t-interval over rounds, as on macOS and iOS. [Estimators](../macos/README.md#measurement)

**Single calls and batches.** The primary runs time one call per sample to match Windows. Their intervals are too wide to place the record boundary below 16 KiB. In release, records at 8 and 12 KiB were inconclusive in single calls. At 16 KiB they favored fetch in the full phase and were inconclusive in the latency sweep. The batched runs time 10 or 32 sequential calls per sample. Inside a batch each call also waits for its command response. With direct delivery that response arrives after the message, so batching adds a small wait to direct delivery only. Across the 54 cells measured both ways, no cell changed sides. In the median cell the batched difference was 0.19 ms lower for direct delivery, more than the 0.07 ms on macOS. The record crossover measured in batches is therefore a lower bound. From 28 KiB, every run in every profile favored fetch for records. At 24 KiB, three of the four optimized single-call runs did.

The frame, CSS and spaced-call measurements time individual messages. WebKitGTK does not support the Long Tasks API, and Android Looper timing does not exist on Linux. The reports mark both as N/A.

## Coverage

The 13 primary logs match the macOS and Windows profiles, settings, route controls and per-cell sample counts. They contain 71,592 timed samples, excluding controls and warm-ups. All 20 logs pass `cutsweep.py check`.

| Schedule | Profiles | Timed samples |
|---|---|---:|
| [8–128 KiB latency sweep](analysis.md) | debug, debug-opt, release | 19,440 |
| [28–96 KiB boundary sweep](boundary/analysis.md) | debug, debug-opt, release | 19,200 |
| [8 KiB–1 MiB latency, frames, spaced calls, CSS off/on](full/analysis.md) | debug-opt, release | 29,808 |
| [32 vs 64 KiB follow-up](compare/analysis.md), including 65,535 bytes, spaced calls and CSS | release | 3,144 |
| [8–128 KiB, ten calls per sample](batched/analysis.md) | debug, debug-opt, release | 19,440 |
| [8–16 KiB boundary, 32 calls per sample](small-boundary/analysis.md) | debug-opt, release | 16,000 |
| [2 GiB of 64 KiB records per route](memory/) | release | 58,320 |

In unoptimized debug, the single-call sweep favored direct delivery for 12 KiB records (+0.18 ms). The other debug cells below 28 KiB were inconclusive in single calls and favored fetch in batches from 16 KiB.

## Frames, parsing and idle calls

The two optimized builds recorded zero calls with dropped frames in 1,920 calls at 32 and 64 KiB, with CSS animation off and on. Both animated runs confirmed movement. For 64 KiB records in release without animation, the largest gap between JS ticks averaged 3.60 ms per call on direct delivery and 1.05 ms on fetch. The p95 values were 7 and 1 ms. With animation the averages were 3.37 and 1.33 ms. The idle tick gap was 1.05–1.10 ms.

For 1 MiB records in the release latency sweep, the means were 93.4 ms for direct delivery, 22.4 ms for the optional parse route, 15.0 ms for JSON fetch and 11.3 ms for binary. In the separate frame sweep, the median longest frame interval was 95 ms during a direct call and 16 ms during fetch.

In release at 16–64 KiB, `JSON.parse` saved up to 1.52 ms on records compared with literal eval, and it changed strings by at most 0.09 ms. For records, fetch matched the parse route at 48 KiB and beat it at 64 KiB.

After 6.5 s idle, release fetch took 3.33 ms for both a 16 KiB and a 64 KiB string, against 0.68 and 0.88 ms back to back. Direct delivery after the same idle took 3.00 and 2.17 ms. [Full results](full/analysis.md) · [Latency CSV](full/summary.csv)

## Memory

On the iPhone, iOS terminated the WebContent process at its 2 GiB limit during long runs ([iOS study](../ios/README.md#memory)). `scripts/linux_memroute.sh` repeated the macOS load with the release binary. Each run delivered 2 GiB of 64 KiB record arrays through a single route: 729 rounds of 5 warm-up and 40 timed calls. The script recorded the resident set size (RSS) of the app and of every WebKit process below it every 2 s. RSS includes shared pages, so these values cannot be compared with the macOS `phys_footprint`.

| Route | WebKitWebProcess start | Peak | End of run | Growth per GiB delivered | Mean latency |
|---|---:|---:|---:|---:|---:|
| direct | 494.2 MiB | 760.0 MiB | 748.4 MiB | +37 MiB | 3.84 ms |
| fetch | 399.1 MiB | 401.3 MiB | 398.7 MiB | none (−0.6 MiB) | 1.59 ms |

The growth is a least-squares slope over the run. The samples are evenly spaced and the latency stayed flat, so elapsed time stands in for delivered volume. With direct delivery, RSS rose and fell between 545 and 760 MiB as garbage collection ran. The peak stayed at 744–760 MiB in every quarter of the run. The quarter means were 643, 650, 661 and 710 MiB. Per-round latency stayed at 3.71–3.90 ms from start to finish. Fetch stayed flat at about 400 MiB. The app process (338 MiB) and the WebKit network process (59 MiB) did not change.

Neither route approached a limit in 2 GiB. The harness exits when the run ends, so the logs do not show whether direct delivery returns the late rise when the page is idle. [Samples](memory/) · [Summary script](scripts/linux_memsum.py)

## Provenance

The logs were collected with harness sources `2147558afb5c…` (`sources_sha256` in each `DEVICE` line), from a clean checkout of commit `6d2020a`. They were written to `raw-profiles/linux-20261211/`, as each `ENV` line records, and moved here unchanged. Regenerating every `analysis.md` and `summary.csv` from the moved logs gave identical files. In the committed scripts, the paths are now derived from each script's location instead of being absolute. The commands are otherwise those that ran.

## Reproduce

Run these commands from `harness/` in a graphical session, with Rust 1.95.0 and `webkit2gtk-4.1` installed. Keep the application window visible during collection. The study script labels its logs `linux-4800h`; change `L=` in it for another machine.

```sh
export RUSTUP_TOOLCHAIN=1.95.0
out=$(mktemp -d ../linux-study.XXXXXX)
python3 cutsweep.py setup --platform linux
for variant in debug debug-opt release; do
  python3 cutsweep.py build --platform linux --variant "$variant"
done
bash ../raw/linux/scripts/linux_study.sh "$out"
python3 cutsweep.py check "$out"/*.log "$out"/*/*.log
python3 analyze.py "$out/full" --csv "$out/full/summary.csv" > "$out/full/analysis.md"
for dir in "$out" "$out/batched" "$out/boundary" "$out/compare" "$out/small-boundary"; do
  python3 profiles.py "$dir" --csv "$dir/summary.csv" > "$dir/analysis.md"
done
python3 ../raw/linux/scripts/linux_memsum.py "$out/memory"
```

`linux_study.sh` runs the same schedule as the [macOS study](../macos/README.md#reproduce), in the same order. Its last step calls `linux_memroute.sh` once per route.
