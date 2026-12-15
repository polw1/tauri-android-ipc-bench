# Windows 11 IPC threshold

> These recommendations apply to the machine used in the test: an AMD Ryzen 7 4800H with Windows 11 Pro and WebView2 158. Other hardware and WebView versions were not measured and may favor a different cut.

**64 KiB is the better production default of the 32 and 64 KiB candidates.** It gives optimized builds the gains from direct delivery for JSON messages of 32 KiB up to 65,535 bytes. At exactly 64 KiB, both cuts use `fetch`. If gains in unoptimized debug are also required, the measurements favor 32 KiB. An 80 KiB cut is a local latency candidate for optimized builds, with a smaller margin at 72 KiB.

The benchmark ran on an AMD Ryzen 7 4800H, Windows 11 Pro build 26200 x86-64, WebView2 158.0.4370.61, Tauri 2.13.0 and Rust 1.95.0 MSVC. It measured sequential JSON messages sent through `Channel::send`, the Windows IPC path affected by this constant. The Android study measured invoke responses. The Windows latency and animation results cover one host and two JSON shapes.

## Method and test coverage

The full study recorded **29,808 measured calls** across six validated logs, excluding controls and warm-ups. Sample counts match the Android Galaxy logs for each phase, size, payload shape, round and route. The Windows `debug-opt` build matches the Rust optimization settings used on Android. The second build uses the release profile. Both use a long string and an array of small records with accented text, serialized to an exact byte length.

| Test in the Android report | Windows measurement per build |
|---|---|
| Latency | 14 sizes from 8 KiB to 1 MiB, two shapes, four routes. Three paired rounds with five warm-ups and 40 timed iterations per cell (13,440 timed calls). |
| Direct JSON, parsed JSON, fetch and binary | Direct eval of the object literal, Tauri's optional `JSON.parse` formatting above 10 KiB, JSON via channel fetch, and raw bytes decoded and parsed in JS. Every call checks the seed and payload outside the timer. |
| Frame intervals during large messages | 16, 64, 256 and 1,024 KiB. Fifteen calls per shape, size and route (480 calls), recording latency and the longest interval between animation frames. |
| Calls after an idle period | 16 and 64 KiB strings, six calls per route and size with 6.5 seconds before each call (24 calls). |
| Per-call blocking, without and with CSS | Two separate runs at 32 and 64 KiB. Each uses both shapes, direct and fetch, three rounds of 20 timed calls per cell (480 calls per run). The animated run checks that 12 elements animating `left` and `background-color` are moving. |
| Renderer and native measurements | JS long tasks ≥50 ms, maximum interval between `MessageChannel` ticks, and dropped frames from `requestAnimationFrame`. The Android main Looper is platform-specific. Native Windows UI-thread message duration is unmeasured. |

The harness counts actual channel fetches before timing, including the 8,191 / 8,192 byte boundary. Separate controls count payload parses during direct and experimental parse delivery. The timing loop rotates route order and reverses the size/shape order in the second round. Route latency is the median of the three round medians. Gains are computed from within-iteration pairs before taking medians. A round win compares the route medians in that round.

## Why 64 KiB

Each case below a candidate cut is one shape and one measured size in the range `8,192 ≤ n < cut`. A positive gain means that direct delivery was faster. The last column counts cases where direct delivery won at most one of the three rounds.

| Cut | Cases per build | Debug-opt median / worst gain (ms) | Release median / worst gain (ms) | Cases without a majority, debug-opt / release |
|---|---:|---:|---:|---:|
| 16 KiB | 4 | +2.20 / +1.90 | +2.22 / +2.00 | 0 / 0 |
| 32 KiB | 8 | +2.12 / +1.65 | +2.20 / +1.60 | 0 / 0 |
| **64 KiB** | **12** | **+2.10 / +0.95** | **+2.12 / +1.10** | **0 / 0** |
| 128 KiB | 16 | +2.05 / −0.70 | +2.05 / −0.35 | 1 / 1 |
| 256 KiB | 20 | +1.88 / −3.95 | +1.90 / −3.60 | 3 / 3 |
| 512 KiB | 24 | +1.68 / −10.75 | +1.60 / −10.95 | 6 / 6 |

The four cases added by moving from 32 to 64 KiB all favored direct delivery. At 32 and 48 KiB, release gained 1.60 and 1.10 ms for arrays of records, and 2.20 and 2.10 ms for strings. At 96 KiB, records favored fetch in all three rounds in both builds. Strings continued to favor direct delivery through 256 KiB and favored fetch at 384 KiB.

The optional parse route used Tauri's existing JSON formatter. Across 16–64 KiB in release it saved 0.10–0.35 ms on records and added 0.10–0.20 ms on strings relative to literal eval. At 96 KiB on records it beat fetch in two of three rounds in both builds. The candidate-cut table above uses the existing literal path.

The large-message frame sweep illustrates the difference between end-to-end latency and the gaps visible to the renderer. At 1 MiB in release, the median call for records took 58.2 ms direct, 46.0 ms with parse, 21.8 ms with fetch and 20.3 ms as binary. The median largest frame interval per call was 7.0–7.1 ms across those routes. For a 1 MiB string, the largest single frame interval observed with fetch was 21.0 ms. [All size, route and frame tables](full/analysis.md) · [Latency statistics as CSV](full/summary.csv)

## UI blocking with and without CSS

Each row covers 240 calls per route, split equally between long strings and records at 32 and 64 KiB. Long tasks and dropped frames are counts of affected calls. The tick gap is the largest gap within each call, summarized here for 64 KiB records. The idle frame interval was 6.9 ms in all four runs.

| Build | CSS | Long tasks, direct / fetch | Dropped frames, direct / fetch | Median JS tick gap, direct / fetch | p95 JS tick gap, direct / fetch |
|---|---|---:|---:|---:|---:|
| Debug-opt | Off | 0 / 0 | 0 / 0 | 1.30 / 0.80 ms | 7.90 / 1.00 ms |
| Debug-opt | On | 0 / 0 | 0 / 0 | 1.30 / 1.20 ms | 5.20 / 1.60 ms |
| Release | Off | 0 / 0 | 0 / 0 | 1.30 / 0.80 ms | 6.00 / 4.20 ms |
| Release | On | 0 / 0 | 0 / 0 | 1.35 / 1.10 ms | 4.40 / 1.50 ms |

Both animated runs confirmed movement of the CSS elements. At exactly 64 KiB, forcing direct delivery produced longer p95 JS tick gaps for records in both builds. The proposed cut uses fetch at that boundary. The measured frame intervals showed no dropped frames during these 1,920 calls. [Per-shape UI results](full/analysis.md#webview2-per-call-blocking-at-32-and-64-kib)

## Spaced calls

Median release fetch latency for a 16 KiB string rose from 4.40 ms back-to-back to 7.20 ms after a 6.5-second wait. At 64 KiB it rose from 4.90 to 7.35 ms. Direct delivery after the same wait took 3.70 and 4.85 ms respectively. Both cuts already deliver 16 KiB directly, and both fetch at exactly 64 KiB.

## Profile sensitivity in the earlier sweeps

| Build | Evidence for the cut |
|---|---|
| Unoptimized debug | With record arrays, eval won all five rounds at 28 and 30 KiB. At 32 KiB the two sweeps disagreed (0/3 and 3/5 rounds for eval). At 48 KiB, eval cost 1.20 ms more than fetch. |
| Optimized debug | With record arrays, eval saved 0.50 ms at 72 KiB and won 5/5 rounds. At 80 KiB it cost 0.10 ms more and won 1/5. |
| Release | With record arrays, eval saved 0.75 ms at 64 KiB and 0.25 ms at 72 KiB. At 80 KiB the paired result was within one timer tick of zero (−0.05 ms, 3/5 rounds for eval). At 88 KiB fetch saved 0.65 ms and won 5/5. Long strings still favored eval at 128 KiB, the largest size in the initial sweep. |

Gains are median paired differences (`fetch − direct`). The initial sweep collected 19,440 timed calls across three builds, nine sizes (8–128 KiB), two shapes and three routes. A second sweep collected 19,200 timed calls across the same builds, focusing on the two JSON routes near the crossover sizes. All six logs passed the runner checks, including the route controls at 8,191 and 8,192 bytes. The timed runs used a batch size of one and a 0.1 ms timer.

- [Initial sweep](analysis.md) · [CSV](summary.csv)
- [Boundary sweep](boundary/analysis.md) · [CSV](boundary/summary.csv)

## Comparing the 32 and 64 KiB cuts

Android used optimized Rust. The larger cut covered 32 additional measured cases across eight environments. Direct delivery had a positive paired gain in all 32 and won most rounds in 31. On Windows the initial sweep measured four such cases (strings and record arrays at 32 and 48 KiB). Direct delivery won all three rounds in all four cases in both optimized builds. In unoptimized debug, fetch won a majority of rounds in two of those four cases (strings and records at 48 KiB). Records at 32 KiB had no majority: two of the three rounds tied. [Android report](../android/README.md#why-64-kib)

A follow-up with the same release binary measured 2,400 sequential calls. The table shows the paired gain from direct delivery for the sizes that switch routes. Direct delivery won all three rounds in each cell.

| JSON size | Record arrays | Long strings |
|---|---:|---:|
| 32 KiB | +1.90 ms | +2.50 ms |
| 48 KiB | +1.20 ms | +2.50 ms |
| 56 KiB | +1.00 ms | +2.40 ms |
| 65,535 bytes | +0.70 ms | +2.30 ms |

With the main-thread CSS animation running at 32, 48 and 64 KiB, all 720 measured calls completed without an observed JS long task (≥50 ms). One call out of 360 on each route had a dropped frame. For 48 KiB records the median largest JS tick gap was 1.2 ms on direct delivery and 1.1 ms on fetch, against a 6.9 ms idle frame interval.

Spaced calls were a smaller effect here than on the realme. For 16 KiB strings on Windows, median release fetch latency was 5.35 ms in the initial back-to-back sweep and 6.85 ms across six calls spaced by 6.5 seconds. On the realme the corresponding values were 6.0 and 35.5 ms. Both thresholds use direct delivery at 16 KiB. [Windows follow-up log](compare/win11-4800h-release-compare.log)

## Provenance

The harness hashes the app sources as checked out on Windows, with CRLF line endings. The earlier profile, boundary and comparison logs (`sources_sha256` `6fced2de4bb1…`) match commit `f59c1db`. The full-study logs (`a33c62f04c4b…`) match commit `929e46b`. Their `DEVICE` lines name `f59c1db` with uncommitted changes, because they were collected before that commit.

## Reproduce

From the repository root in PowerShell, run `py run_windows.py`. The launcher performs setup, builds both optimized profiles, runs all three phases, verifies the six logs and prints the paths to the Markdown report and CSV in a new directory under `raw-profiles/windows/`.

For individual steps, use the following commands from `harness/` with the MSVC toolchain installed.

```powershell
$env:RUSTUP_TOOLCHAIN = '1.95.0-x86_64-pc-windows-msvc'
py -X utf8 cutsweep.py setup --platform windows
py -X utf8 cutsweep.py matrix --platform windows --build --variants debug-opt,release --phases full,lt,ltanim --out-dir build/out-study --label win-local --out ../raw-profiles/full
$logs = (Get-ChildItem ../raw-profiles/full -Filter *.log).FullName
py -X utf8 cutsweep.py check $logs
py -X utf8 analyze.py ../raw-profiles/full --csv ../raw-profiles/full/summary.csv --md ../raw-profiles/full/analysis.md
```

The earlier profile, boundary and release follow-up sweeps used these settings.

```powershell
py -X utf8 cutsweep.py matrix --platform windows --build --label win-local
py -X utf8 cutsweep.py matrix --platform windows --label win-local --out ../raw-profiles/boundary sizes=28672,30720,32768,65536,73728,81920,90112,98304 routes=direct,fetch rounds=5
py -X utf8 cutsweep.py run --platform windows --variant release --label win-local-release-compare --out ../raw-profiles/compare sizes=32768,49152,57344,65535,65536 routes=direct,fetch rounds=3 lt=1 ltAnim=1 ltSizes=32768,49152,65536 sparse=1 ui=0
py -X utf8 profiles.py ../raw-profiles --csv ../raw-profiles/summary.csv
py -X utf8 profiles.py ../raw-profiles/boundary --csv ../raw-profiles/boundary/summary.csv
```
