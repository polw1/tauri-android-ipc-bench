# Tauri IPC threshold benchmark

This project measures when Tauri should deliver a Rust-to-JavaScript JSON payload directly through eval and when the WebView should fetch it. One threshold decides, `MAX_JSON_DIRECT_EXECUTE_THRESHOLD`. Payloads smaller than the threshold are delivered directly, and payloads at or above it are fetched. Tauri 2.13.0 uses 8 KiB. The proposal below raises it to 64 KiB on some platforms. That moves every payload from 8,192 through 65,535 bytes to direct delivery. At 65,536 bytes and above, delivery still uses fetch.

**How to read the sizes.** The results quote payload sizes such as 32 KiB, 48 KiB and 65,535 bytes. These are not alternative thresholds. They are payloads that a 64 KiB threshold would move from fetch to direct delivery, and their numbers show what that move saves or costs. 48 KiB is the reference size because it is the largest size below 64 KiB that every platform's sweep measured. 65,535 bytes is the largest payload the new threshold would affect. "48 KiB records were 1.10 ms faster through direct delivery" therefore means that a 64 KiB threshold makes each 48 KiB record payload 1.10 ms faster.

## Proposal

> **Scope.** These recommendations apply to the devices used in the tests: two Android phones and six Android emulators, one Windows 11 machine, one Apple M1 Mac, one iPhone 15 Pro Max and one Linux machine. Each platform's study lists the models and versions. Other hardware, OS versions and WebView versions were not measured and may favor a different cut.

**Raise `MAX_JSON_DIRECT_EXECUTE_THRESHOLD` to 64 KiB on Android and Windows, and keep 8 KiB on macOS, iOS and Linux.** The platforms disagree because the fetch path costs different amounts:

- **Android and Windows:** at 8 KiB, fetch added 1.7–4.1 ms per call in seven of the eight Android environments, 37–40 ms on the Galaxy and 2.2–2.6 ms on the Windows host. Direct delivery wins up to about 64 KiB.
- **macOS, iOS and Linux (WebKit):** fetch adds about 0.2 ms in WKWebView and WebKitGTK. Evaluating a record-array literal grows by about 0.03 ms per KiB on the Apple devices and 0.06 ms per KiB on the Linux machine. Record arrays therefore favor fetch from about 11–16 KiB on the Apple devices and from 8 KiB in batched Linux runs.

A single global 64 KiB cut would make 48 KiB record arrays about 0.8–0.9 ms slower per call on the two Apple devices and 1.6 ms slower on the Linux machine. On Android and Windows, keeping 8 KiB gives up a median 2.70 ms and 2.12 ms per call between 8 and 64 KiB. A platform-specific constant, such as `cfg(any(target_os = "android", windows))`, avoids both costs.

The Linux study used the same CPU model as the Windows host, a Ryzen 7 4800H. At 8 KiB, fetch cost about 0.2 ms more than direct delivery in WebKitGTK and 2.2–2.6 ms more in WebView2. On the same CPU model, the WebView therefore sets the fixed cost of fetch.

## Results by platform

| Platform | What was measured | Finding |
|---|---|---|
| [Android](raw/android/README.md) | `invoke` responses on two phones and six emulators, WebView 61–158. The study recorded 132,432 measured calls. | **64 KiB**. Across the 96 cases below the proposed cut, direct delivery saved a median 2.70 ms. A 128 KiB cut would also move record arrays that were already faster through fetch. |
| [Windows](raw/windows/README.md) | `Channel::send` on one Windows 11 machine with a Ryzen 7 4800H and WebView2 158. The full `debug-opt` and `release` study recorded 29,808 measured calls. | **The standard Cargo release build favored a 64 KiB cutoff.** With Cargo’s default release settings, direct delivery won all 12 cases below the cut, with a median gain of 2.12 ms. The default debug build favored a more conservative 32 KiB cut. |
| [macOS](raw/macos/README.md) | `Channel::send` on one Apple M1, macOS 15.7.4 and WKWebView. The Windows-matched runs recorded 71,592 timed samples, and batched runs another 35,440. | **Keep 8 KiB.** Records favor fetch from about 11 KiB. With a 64 KiB cut, 48 KiB records took 0.91 ms longer per call in release, and strings gained 0.16 ms. |
| [iOS](raw/ios/README.md) | `Channel::send` on a physical iPhone 15 Pro Max running iOS 26.6.1. The Windows-matched runs recorded 71,592 timed samples, batched runs 35,440 and memory runs 87,440. | **Keep 8 KiB.** Records favor fetch from 11–16 KiB. With a 64 KiB cut, 48 KiB records took 0.83 ms longer per call in release, and strings gained 0.11 ms. |
| [Linux](raw/linux/README.md) | `Channel::send` on one Arch Linux machine with a Ryzen 7 4800H and WebKitGTK 2.52.3. The Windows-matched runs recorded 71,592 timed samples, batched runs 35,440 and memory runs 58,320. | **Keep 8 KiB.** Records favor fetch from 8 KiB in batches and from 16–28 KiB in single calls. With a 64 KiB cut, 48 KiB records took 1.58 ms longer per call in release, and strings gained 0.26 ms. |

On macOS and iOS, the cut applies only to `Channel::send`. Tauri 2.13.0 always evaluates JSON invoke responses on those platforms, whatever their size. On Windows and Linux, invoke responses travel in the body of the `ipc://` request, so there too the cut affects only channels. On Android it also applies to invoke responses.

WebKit rounds `performance.now()` to 1 ms. The macOS, iOS and Linux reports therefore use means with 95% intervals instead of medians, and add runs that time 10 or 32 calls per sample. [Estimators](harness/README.md#two-delivery-modes)

## What the tests showed

| Test | Android | Windows | macOS (M1) | iOS (iPhone 15 Pro Max) | Linux (Ryzen 7 4800H) |
|---|---|---|---|---|---|
| Latency, 8 KiB–1 MiB (48 KiB is the largest measured size that the 64 KiB cut moves to direct delivery) | 48 KiB record arrays were 1.2 ms faster through direct delivery on the realme and 9.5 ms faster on the Galaxy. Long strings benefited at larger sizes than records. | In release, 48 KiB records were 1.10 ms faster through direct delivery. At 96 KiB, above the proposed cut, records favored fetch in all three rounds while strings still favored direct delivery. | In release, 48 KiB records were 0.91 ms slower through direct delivery. Strings gained 0.06–0.21 ms at every size up to 128 KiB. | In release, 48 KiB records were 0.83 ms slower through direct delivery. Strings gained 0.11–0.25 ms through 48 KiB, although the intervals at 24 and 32 KiB included zero. At 128 KiB they lost 0.07 ms. | In release, 48 KiB records were 1.58 ms slower through direct delivery. Strings gained 0.17–0.42 ms at every size up to 128 KiB. |
| Delivery route | The suite compared literal eval, direct delivery with `JSON.parse`, JSON fetch and binary. At 16–64 KiB, `JSON.parse` saved up to 20.85 ms on records and added up to 2.45 ms on strings versus literal eval. | In release over the same size range, `JSON.parse` saved 0.10–0.35 ms on records and added 0.10–0.20 ms on strings. | In release at 16–64 KiB, `JSON.parse` saved up to 1.00 ms on records versus literal eval and changed strings by at most 0.11 ms. JSON fetch was still faster for records from 32 KiB. | In release at 16–64 KiB, `JSON.parse` saved up to 0.70 ms on records versus literal eval. String intervals all included zero. | In release at 16–64 KiB, `JSON.parse` saved up to 1.52 ms on records compared with literal eval and changed strings by at most 0.09 ms. JSON fetch matched parse for records at 48 KiB and beat it at 64 KiB. |
| UI blocking at 32 and 64 KiB, each payload sent through both routes, with and without CSS animation | With 12 elements animating on the main thread, the WebViews recorded zero JS long tasks (≥50 ms) in 3,840 calls. Dropped frames varied by device. Without animation, API 35 recorded one 62 ms eval task. | Across both optimized builds, the full study recorded zero JS long tasks and zero calls with dropped frames in 1,920 calls across the two conditions. | Zero calls with dropped frames in 1,920 calls. WKWebView does not support the Long Tasks API. | Zero calls with dropped frames in 1,920 calls. WKWebView does not support the Long Tasks API. | Zero calls with dropped frames in 1,920 calls. WebKitGTK does not support the Long Tasks API. |
| Frames during large messages | At 1 MiB on the phones, the median longest Android Looper message under eval was 8–17 ms. | For 1 MiB records in release, direct delivery took 58.2 ms end to end. The median largest renderer frame interval during a direct call was 7.0 ms. | For 1 MiB records in release, direct delivery took 76.2 ms and fetch 5.7 ms. The median longest frame interval was 82 ms during a direct call and 17 ms during fetch. | For 1 MiB records in release, direct delivery took 53.6 ms and fetch 4.7 ms. The median longest frame interval was 65 ms during a direct call and 16 ms during fetch. | For 1 MiB records in release, direct delivery took 93.4 ms and fetch 15.0 ms. The median longest frame interval was 95 ms during a direct call and 16 ms during fetch. |
| Calls after 6.5 seconds idle | Median fetch latency for a 16 KiB string on the realme rose from 6.0 to 35.5 ms. | In release on the Windows host, the same measurement rose from 4.40 to 7.20 ms. | Mean fetch latency for a 16 KiB string rose from 0.63 to 4.33 ms. | Mean fetch latency for a 16 KiB string rose from 0.33 to 6.17 ms. | Mean fetch latency for a 16 KiB string rose from 0.68 to 3.33 ms. |
| Build profiles and the largest payload the cut moves (65,535 bytes) | The Android measurements used optimized Rust in a debug APK. | In unoptimized debug, records began to favor fetch near 32 KiB. In release at 65,535 bytes, direct delivery still saved 0.70 ms on records and 2.30 ms on strings. | Optimized debug and release agreed at every boundary size. At 65,535 bytes, direct delivery cost 1.18 ms on records and saved 0.20 ms on strings. | At 65,535 bytes, direct delivery cost 0.93 ms on records. For strings the interval included zero. | Optimized debug and release agreed at every boundary size. At 65,535 bytes, direct delivery cost 1.73 ms on records and saved 0.44 ms on strings. |
| Memory over long runs | — | — | Delivering 2 GiB through either route did not grow WebContent memory. | iOS terminated WebContent at its 2 GiB limit after about 1.6 GiB of 64 KiB records, equally through direct delivery and fetch. The cause is not identified. | Through fetch, WebKitWebProcess RSS stayed at about 400 MiB over 2 GiB of 64 KiB records. Through direct delivery it rose and fell between 545 and 760 MiB. The peak did not grow, the quarter means rose from 643 to 710 MiB, and latency stayed flat. |

The detailed tables, per-call logs and CSV files are available with the [Android analysis](raw/android/analysis.md), [Windows analysis](raw/windows/full/analysis.md), [macOS analysis](raw/macos/full/analysis.md), [iOS analysis](raw/ios/full/analysis.md) and [Linux analysis](raw/linux/full/analysis.md).

## Limits

- **Windows, macOS, iOS and Linux were each measured on one device.** Linux was measured with one WebKitGTK version (2.52.3) under one Wayland compositor.
- **The iOS memory growth is not explained.** It does not depend on the delivery route, but it inflates absolute latencies late in long runs by up to about 0.3 ms.

## Reproduce

On Windows, run this command in PowerShell from the repository root. Keep the benchmark window visible during measurement.

```powershell
py run_windows.py
```

Each run writes six validated logs, `analysis.md` and `summary.csv` to a new folder under `raw-profiles/windows/`. The scripts run locally without an LLM or API key. [Prerequisites](harness/README.md#requirements)

For Android, follow the [device setup and reproduction commands](raw/android/README.md#reproducing). The macOS, iOS and Linux commands are in the [macOS study](raw/macos/README.md#reproduce), the [iPhone study](raw/ios/README.md#reproduce) and the [Linux study](raw/linux/README.md#reproduce). The [harness guide](harness/README.md) documents build profiles, individual phases, estimators and log checks.
