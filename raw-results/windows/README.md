# Windows 11 raw IPC threshold

> These recommendations apply to the machine used in the test: an AMD Ryzen 7 4800H with Windows 11 Pro and WebView2 158. Other hardware and WebView versions were not measured and may favor a different cut.

**16 KiB is the largest threshold with no losses in optimized builds; 32 KiB makes some messages slower.** It gives raw messages from 1,024 to 16,383 bytes the gains from direct delivery. Unoptimized debug builds favor 4 KiB.

The benchmark ran on an AMD Ryzen 7 4800H, Windows 11 Pro build 26200 x86-64, WebView2 158.0.4370.61, Tauri 2.13.0 and Rust 1.95.0 MSVC. It is the raw-bytes counterpart of the [JSON Windows study](../../json-results/windows/README.md), with the same tests and every size scaled by 1,024 / 8,192.

## Where the raw cut applies on Windows

On Windows an invoke response travels in the body of the `ipc://` request, whatever its size. `MAX_RAW_DIRECT_EXECUTE_THRESHOLD` applies only to raw messages sent through `Channel::send`, so the benchmark measured `Channel` messages. The fs and http plugins return their bytes as invoke responses ([Android study](../android/README.md#what-raw-delivery-carries)), so on Windows the cut does not change them. It affects apps that stream bytes through a `Channel`, as in the `InvokeResponseBody::Raw` example in Tauri's `Channel` documentation; the [streaming test](#streaming) measures that case.

## Method and test coverage

The full study recorded **15,888 measured calls** across six validated logs, excluding controls and warm-ups. Sample counts match the Android phone logs for each phase, size, content, round and route. The Windows `debug-opt` build matches the Rust optimization settings used on Android. The second build uses the release profile. Both use pseudo-random bytes (`rand`, like compressed files and media) and the UTF-8 bytes of a JSON document with many small records (`rows`), at exact byte lengths.

| Test in the Android report | Windows measurement per build |
|---|---|
| Latency | 14 sizes from 1 KiB to 128 KiB, two contents, two routes. Three paired rounds with five warm-ups and 40 timed iterations per cell (6,720 timed calls). |
| Direct and fetched bytes | `rawdirect`: the raw cut is set above the size, so Tauri evaluates `new Uint8Array([…]).buffer`. `rawfetch`: Tauri's 1,024-byte cut, so the WebView fetches the bytes. Every call checks every byte outside the timer. |
| Frame intervals during large messages | 2, 8, 32 and 128 KiB. Fifteen calls per content, size and route (240 calls), recording latency and the longest interval between animation frames. |
| Calls after an idle period | 2 and 8 KiB of `rand`, six calls per route and size with 6.5 seconds before each call (24 calls). |
| Per-call blocking, without and with CSS | Two separate runs at 8 and 16 KiB. Each uses both contents, direct and fetch, three rounds of 20 timed calls per cell (480 calls per run). The animated run checks that 12 elements animating `left` and `background-color` are moving. |
| Renderer and native measurements | JS long tasks ≥50 ms, maximum interval between `MessageChannel` ticks, and dropped frames from `requestAnimationFrame`. The Android main Looper is platform-specific. Native Windows UI-thread message duration is unmeasured. |

The harness counts actual channel fetches before timing, including the 1,023 / 1,024 byte boundary of the default cut. The timing loop rotates route order and reverses the size/content order in the second round. Route latency is the median of the three round medians. Gains are computed from within-iteration pairs before taking medians. A round win compares the route medians in that round.

## Why 16 KiB

Each case below a candidate cut is one content and one measured size in the range `1,024 ≤ n < cut`. A positive gain means that direct delivery was faster. The last column counts cases where direct delivery won at most one of the three rounds.

| Cut | Cases per build | Debug-opt median / worst gain (ms) | Release median / worst gain (ms) | Cases without a majority, debug-opt / release |
|---|---:|---:|---:|---:|
| 2 KiB | 4 | +1.93 / +1.90 | +2.02 / +1.90 | 0 / 0 |
| 4 KiB | 8 | +1.85 / +1.75 | +1.95 / +1.70 | 0 / 0 |
| 8 KiB | 12 | +1.80 / +1.50 | +1.80 / +1.60 | 0 / 0 |
| **16 KiB** | **16** | **+1.73 / +0.70** | **+1.75 / +1.00** | **0 / 0** |
| 32 KiB | 20 | +1.55 / −0.60 | +1.65 / −0.20 | 2 / 2 |
| 64 KiB | 24 | +1.45 / −2.95 | +1.53 / −3.00 | 6 / 6 |

A fetch cost 3.2–4.0 ms up to 16 KiB in both optimized builds. Direct delivery cost 1.3–1.5 ms at 1 KiB and grew by about 0.12 ms per KiB, about the same for both contents. At 32 KiB fetch was faster for both contents in all rounds of both builds.

The large-message frame sweep shows the latency without visible frame gaps on this machine. At 128 KiB in release, the median call took 19.4 ms direct and 6.2 ms with fetch for `rand`, and 17.8 and 6.4 ms for `rows`. In release, the longest frame interval of any call in the sweep was 7.5 ms, against an idle frame of 6.9 ms. [All size, route and frame tables](full/analysis.md) · [Latency statistics as CSV](full/summary.csv)

## UI blocking with and without CSS

Each row covers 240 calls per route, split equally between the two contents at 8 and 16 KiB. Long tasks and dropped frames are counts of affected calls. The tick gap is the largest gap within each call, summarized here for 16 KiB `rows`. The idle frame interval was 6.9 ms in all four runs.

| Build | CSS | Long tasks, direct / fetch | Dropped frames, direct / fetch | Median JS tick gap, direct / fetch | p95 JS tick gap, direct / fetch |
|---|---|---:|---:|---:|---:|
| Debug-opt | Off | 0 / 0 | 0 / 0 | 1.10 / 0.80 ms | 5.20 / 1.10 ms |
| Debug-opt | On | 0 / 0 | 0 / 0 | 1.10 / 1.00 ms | 1.80 / 1.20 ms |
| Release | Off | 0 / 0 | 0 / 0 | 1.00 / 0.70 ms | 1.40 / 0.90 ms |
| Release | On | 0 / 0 | 0 / 0 | 1.00 / 1.00 ms | 2.50 / 1.30 ms |

Both animated runs confirmed movement of the CSS elements. The measured frame intervals showed no dropped frames and no long tasks during these 1,920 calls. [Per-content UI results](full/analysis.md#webview2-per-call-blocking-at-8-and-16-kib)

## Spaced calls

Median release fetch latency for 2 KiB of `rand` rose from 3.60 ms back-to-back to 6.15 ms after a 6.5-second wait. At 8 KiB it rose from 3.90 to 6.25 ms. Direct delivery after the same wait took 3.40 and 4.05 ms respectively. The realme paid much more for the same wait (6.1 → 41.0 ms at 2 KiB).

## Profile sensitivity

| Build | Evidence for the cut |
|---|---|
| Unoptimized debug | **4 KiB.** Direct delivery won all rounds at 4 KiB (+0.40 ms for both contents) and lost all rounds at 8 KiB (−1.40 ms for both). At 16 KiB it cost 4.6–5.3 ms more than fetch. |
| Optimized debug | **16 KiB.** Direct delivery won all rounds at 16 KiB (+0.55 and +0.80 ms) and lost all rounds at 32 KiB (−1.00 and −0.85 ms). |
| Release | **16 KiB.** Direct delivery won all rounds at 16 KiB (+0.55 and +0.80 ms) and lost all rounds at 32 KiB (−1.10 and −0.80 ms). |

Only the Rust code differs between the builds: the WebView, the JS and the fetch route are the same. Unoptimized Rust writes the script, one decimal number per byte, about three times slower: direct delivery of 16 KiB took 9.2–9.8 ms in debug and 3.1–3.3 ms in the optimized builds, while a fetch took 4.4–4.6 and 3.8–4.0 ms.

The profile sweep collected 20,160 timed calls across the three builds with the 14 sizes of the full study, `rand` first and `rows` second in each pair above. All logs passed the runner checks, including the route controls at 1,023 and 1,024 bytes. The timed runs used a batch size of one and a 0.1 ms timer.

[Profile sweep](analysis.md) · [CSV](summary.csv)

## Just below the 16 KiB cut

A follow-up with the same release binary measured 3,144 calls. The table shows the paired gain from direct delivery for the sizes just below the proposed cut, and at 16 KiB, which the cut still sends through fetch. Direct delivery won all three rounds in each cell.

| Raw size | `rand` | `rows` |
|---|---:|---:|
| 8 KiB | +1.30 ms | +1.55 ms |
| 12 KiB | +0.90 ms | +1.00 ms |
| 14 KiB | +0.75 ms | +1.10 ms |
| 16,383 bytes | +0.55 ms | +0.95 ms |
| 16 KiB | +0.50 ms | +0.80 ms |

With the main-thread CSS animation running at 8, 12 and 16 KiB, all 720 measured calls completed without an observed JS long task (≥50 ms). One direct call out of 360 had a dropped frame, with 16 KiB `rows`; no fetch call did. For 16 KiB `rows` the median largest JS tick gap was 1.2 ms on both routes, against a 6.9 ms idle frame interval. Spaced fetch calls took 6.15 and 6.20 ms at 2 and 8 KiB, against 3.20 and 4.15 ms for direct delivery after the same wait. [Windows follow-up log](compare/win11-4800h-release-compare.log)

## Streaming

A stream sends one payload as consecutive `Channel` messages without waiting for the WebView, like the file read in blocks of Tauri's `Channel` example. Rust sent a 1 MiB `rand` file in 4, 8, 16 or 32 KiB messages, 3 rounds of 5 streams per route and message size, without and with the CSS animation, in both optimized builds (480 streams). The time runs from `invoke` to the last message; every byte was checked. Time for the whole 1 MiB, paired `fetch − direct` and rounds won by direct delivery, without the animation:

| Message size | Debug-opt: direct / fetch | Debug-opt: gain | Release: direct / fetch | Release: gain |
|---|---:|---:|---:|---:|
| 4 KiB (256 messages) | 64.8 / 177.2 ms | +112.6 ms · 3/3 | 64.5 / 209.3 ms | +145.5 ms · 3/3 |
| 8 KiB (128 messages) | 61.2 / 99.3 ms | +35.0 ms · 3/3 | 66.1 / 100.6 ms | +36.5 ms · 3/3 |
| 16 KiB (64 messages) | 66.8 / 54.5 ms | −11.2 ms · 0/3 | 61.8 / 53.9 ms | −7.8 ms · 0/3 |
| 32 KiB (32 messages) | 65.8 / 32.9 ms | −30.8 ms · 0/3 | 63.9 / 30.8 ms | −32.2 ms · 0/3 |

- Direct delivery of 1 MiB took 61–70 ms at every message size. Fetch cost 0.8–1.0 ms per message, against 3.2–4.0 ms for a single message, because the fetches of a stream overlap. Streams therefore cross over between 8 and 16 KiB messages.
- With a 16 KiB cut, 4 and 8 KiB messages use direct delivery, which won every round, and 16 KiB messages keep `fetch`, which won there. Today all of them are fetched, so a stream in 4 KiB messages takes about three times as long.
- With the CSS animation the gains were +122 / +38 / −9 / −33 ms in debug-opt and +124 / +39 / −10 / −38 ms in release, with the same winners.
- No stream had a JS long task. In release without the animation, the median of dropped frames per stream under direct delivery / fetch was 3 / 23 with 4 KiB messages, 3 / 9 with 8 KiB, 2 / 4 with 16 KiB and 2 / 1 with 32 KiB.

[Streaming results](stream/analysis.md)

## Provenance

The harness hashes the app sources as checked out on Windows, with CRLF line endings. The latency, UI, profile, follow-up and Android `Channel` logs have `sources_sha256` `aa483d3b1df9…` and name commit `7dbb3e2` with uncommitted changes: the raw-cut harness changes, committed later in `a772b8c`. The streaming logs, Windows and Android, have `2c06973fbca0…` and name `a772b8c` with uncommitted changes: the same harness plus the streaming test.

## Reproduce

From `harness/` with the MSVC toolchain installed, in PowerShell:

```powershell
$env:RUSTUP_TOOLCHAIN = '1.95.0-x86_64-pc-windows-msvc'
py -X utf8 cutsweep.py setup --platform windows
foreach ($v in 'debug','debug-opt','release') { py -X utf8 cutsweep.py build --platform windows --variant $v --out-dir build/out-rawstudy }
cd ..
py -X utf8 raw-results/windows/scripts/run_windows.py --profile --compare --stream
py -X utf8 harness/analyze.py raw-results/windows/full --csv raw-results/windows/full/summary.csv --md raw-results/windows/full/analysis.md
py -X utf8 harness/analyze.py raw-results/windows --csv raw-results/windows/summary.csv --md raw-results/windows/analysis.md
py -X utf8 harness/analyze.py raw-results/windows/stream --md raw-results/windows/stream/analysis.md
```

`run_windows.py` runs the full study (`rawfull`, `rawlt` and `rawltanim` in debug-opt and release) into `full/`, and with the flags the profile sweep of the three builds into this folder, the release follow-up into `compare/` and the streaming test into `stream/`. Each run replaces the log of the same name; `--label` (default `win11-4800h`) names the machine. Keep the benchmark window visible and in front during the runs. The follow-up log has no `analysis.md`, as in the JSON study.
