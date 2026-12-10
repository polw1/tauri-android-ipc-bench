# Tauri IPC threshold benchmark

This project measures when Tauri should deliver a Rust-to-JavaScript JSON payload directly through eval and when the WebView should fetch it. Tauri 2.13.0 uses an 8 KiB threshold. A 64 KiB threshold changes delivery for payloads from 8,192 through 65,535 bytes. At 65,536 bytes, delivery still uses fetch.

## Results by platform

| Platform | What was measured | Finding |
|---|---|---|
| [Android](raw/android/README.md) | `invoke` responses on two phones and six emulators, WebView 61–158. The study recorded 132,432 measured calls. | **64 KiB**. Across the 96 cases below the proposed cut, direct delivery saved a median 2.70 ms. At a 128 KiB cut, some record arrays were already faster through fetch. |
| [Windows](raw/windows/README.md) | `Channel::send` on one Windows 11 machine with a Ryzen 7 4800H and WebView2 158. The full `debug-opt` and `release` study recorded 29,808 measured calls. | **The standard Cargo release build favored a 64 KiB cutoff on this machine.** With Cargo’s default release settings, direct delivery won all 12 cases below the cut, with a median gain of 2.12 ms. The default debug build favored a more conservative 32 KiB cut. |
| [macOS](raw/macos/README.md) | `Channel::send` on Apple M1, macOS 15.7.4 and WKWebView. The 13 Windows-matched runs recorded 71,592 timed calls. | **10 KiB on this Mac.** At 10,239 bytes direct delivery won 4/5 rounds on records and 5/5 on strings in both optimized builds. A 64 KiB cut slowed 48 KiB records by about 1 ms in release. |
| [iOS](raw/ios/README.md) | `Channel::send` on a physical iPhone 15 Pro Max running iOS 26.6.1. The 13 Windows-matched runs recorded 71,592 timed calls. | **10 KiB on this iPhone.** At 10,239 bytes, direct delivery won all five rounds for records and strings in both optimized profiles. At 48 KiB, direct delivery cost 0.80 ms per record-array call in batched release measurements. |

## What the tests showed

| Test | Android | Windows |
|---|---|---|
| Latency by size and shape, 8 KiB–1 MiB | At 48 KiB, direct delivery saved 1.2 ms on record arrays on the realme and 9.5 ms on the Galaxy. Long strings benefited at larger sizes than records. | In release, 48 KiB records gained 1.10 ms. At 96 KiB, records favored fetch in all three rounds while strings still favored direct delivery. |
| Delivery route | The suite compared literal eval, direct delivery with `JSON.parse`, JSON fetch and binary. At 16–64 KiB, `JSON.parse` saved up to 20.85 ms on records and added up to 2.45 ms on strings versus literal eval. | In release over the same size range, `JSON.parse` saved 0.10–0.35 ms on records and added 0.10–0.20 ms on strings. |
| UI blocking at 32 and 64 KiB, with and without CSS animation | With 12 elements animating on the main thread, the WebViews recorded zero JS long tasks (≥50 ms) in 3,840 calls. Dropped frames varied by device. Without animation, API 35 recorded one 62 ms eval task. | Across both optimized builds, the full study recorded zero JS long tasks and zero calls with dropped frames in 1,920 calls across the two conditions. |
| Frames during large messages | At 1 MiB on the phones, the median longest Android Looper message under eval was 8–17 ms. | For 1 MiB records in release, direct delivery took 58.2 ms end to end. The median largest renderer frame interval during a direct call was 7.0 ms. |
| Calls after 6.5 seconds idle | Median fetch latency for a 16 KiB string on the realme rose from 6.0 to 35.5 ms. | In release on the Windows host, the same measurement rose from 4.40 to 7.20 ms. |
| Windows build profiles and cutoff boundary | The Android measurements used optimized Rust in a debug APK. | The profile sweep found a crossover near 32 KiB for records in unoptimized debug. A release follow-up at 65,535 bytes found that direct delivery still saved 0.70 ms on records and 2.30 ms on strings. |

The detailed tables, per-call logs and CSV files are available with the [Android analysis](raw/android/analysis.md) and [Windows analysis](raw/windows/full/analysis.md).

## Reproduce

On Windows, run this command in PowerShell from the repository root. Keep the benchmark window visible during measurement.

```powershell
py run_windows.py
```

Each run writes six validated logs, `analysis.md` and `summary.csv` to a new folder under `raw-profiles/windows/`. The scripts run locally without an LLM or API key. [Prerequisites](harness/README.md#requirements)

For Android, follow the [device setup and reproduction commands](raw/android/README.md#reproducing). The [harness guide](harness/README.md) documents build profiles, individual phases and log checks.
