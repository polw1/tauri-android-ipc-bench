# Tauri IPC threshold benchmark

> **Scope.** These recommendations apply to the devices used in the tests: two Android phones and six Android emulators, one Windows 11 machine, one Apple M1 Mac, one iPhone 15 Pro Max and one Linux machine. Each platform's study lists the models and versions. Other hardware, OS versions and WebView versions were not measured and may favor a different threshold.

## What we did

Tauri sends a JSON payload from Rust to the WebView in one of two ways:

- **Direct delivery:** Rust embeds the JSON in a script, and the WebView evaluates it.
- **Fetch:** the WebView requests the payload over Tauri's custom protocol.

The constant `MAX_JSON_DIRECT_EXECUTE_THRESHOLD` chooses the route. Payloads smaller than the threshold are delivered directly, and larger ones are fetched. Tauri 2.13.0 uses 8 KiB on every platform. On Android the threshold applies to invoke responses and to `Channel::send`. On the other platforms it applies only to `Channel::send`.

On each platform we sent payloads from 8 KiB to 1 MiB through both routes and timed every call. Each size was measured with two JSON shapes, one long string and an array of small records. The goal was to find **the largest threshold with no losses**: the largest value at which every payload below it was at least as fast through direct delivery as through fetch. A higher threshold would make some payloads slower.

## Results (release builds)

| Platform | WebView | Largest threshold with no losses | Effect of a 64 KiB threshold | Recommendation |
|---|---|---:|---|---|
| Android | Android System WebView 61–158 | 64 KiB | 2.70 ms faster per call (median); worst case still 0.10 ms faster | **64 KiB** |
| Windows | WebView2 158 | about 80 KiB | 2.12 ms faster per call (median); worst case still 1.10 ms faster | **64 KiB** |
| macOS | WKWebView | about 12 KiB | 48 KiB records 0.91 ms slower per call | **8 KiB (no change)** |
| iOS | WKWebView | about 16 KiB | 48 KiB records 0.83 ms slower per call | **8 KiB (no change)** |
| Linux | WebKitGTK 2.52.3 | 8 KiB | 48 KiB records 1.58 ms slower per call | **8 KiB (no change)** |

- The effect column covers the payloads that a 64 KiB threshold moves to direct delivery, from 8,192 to 65,535 bytes. 48 KiB is a payload size, not a threshold. It is the largest measured size in that range.
- Android ran optimized Rust (`opt-level=3`) in a debug APK, as in the original study. The other platforms used the standard Cargo release profile.
- WebKit rounds timers to 1 ms. The macOS, iOS and Linux limits therefore come from runs that time 10 or 32 calls per sample. Batching makes direct delivery look slightly slower, so these limits are lower bounds. With one call per sample, the first measured loss for records came at 16–32 KiB.

## Recommendation

```rust
// crates/tauri/src/ipc/channel.rs
#[cfg(any(target_os = "android", windows))]
const MAX_JSON_DIRECT_EXECUTE_THRESHOLD: usize = 65536;
#[cfg(not(any(target_os = "android", windows)))]
const MAX_JSON_DIRECT_EXECUTE_THRESHOLD: usize = 8192;
```

- **64 KiB on Android and Windows.** The two platforms share one value. 64 KiB is the largest threshold with no losses on Android. At exactly 64 KiB, fetch was already as fast or faster for record arrays in three of the eight Android environments. Windows could go to about 80 KiB, but at 72 KiB direct delivery saved only 0.25 ms, so 64 KiB also leaves a margin there.
- **8 KiB on macOS, iOS and Linux.** A higher threshold up to the no-loss limit would affect only payloads between 8 KiB and 12–16 KiB. It would save about 0.2 ms per call for strings and at most 0.07 ms for records, too little for a platform-specific change. On Linux, records were already faster through fetch at 8 KiB. A 64 KiB threshold would make 48 KiB record arrays 0.8–1.6 ms slower per call on these platforms.

**Why the platforms differ.** Fetch has a fixed cost per call. It cost 1.7–4.1 ms in seven of the eight Android environments, 37–40 ms on the Galaxy and 2.2–2.6 ms in WebView2. In WKWebView and WebKitGTK it cost about 0.2 ms. The cost of direct delivery grows with the payload, fastest for record arrays. When fetch is expensive, direct delivery wins up to about 64 KiB. When fetch is cheap, it loses early. The Windows and Linux machines have the same CPU model, a Ryzen 7 4800H, so the difference comes from the WebView, not the hardware.

**What Android and Windows have in common.** The 64 KiB suggestion covers only Android and Windows, and both run Chromium-based WebViews: Android System WebView, and WebView2, which is built on Microsoft Edge. The user agents in the logs confirm it. The three platforms that keep 8 KiB run WebKit. The threshold may therefore follow the WebView engine rather than the OS. In Tauri each OS comes with one engine, so these tests cannot separate the two. This needs deeper study, but it is an interesting lead.

The studies also measured UI blocking, messages up to 1 MiB, calls after an idle period and memory in long runs. None of these results changes the recommendation.

## Studies

| Platform | Study | Measured calls |
|---|---|---|
| Android | [Android study](raw/android/README.md) | 132,432 invoke responses |
| Windows | [Windows study](raw/windows/README.md) | 29,808 channel messages in the full study |
| macOS | [macOS study](raw/macos/README.md) | 71,592 single-call and 35,440 batched samples |
| iOS | [iPhone study](raw/ios/README.md) | 71,592 single-call, 35,440 batched and 87,440 memory-run samples |
| Linux | [Linux study](raw/linux/README.md) | 71,592 single-call, 35,440 batched and 58,320 memory-run samples |

Each study has the per-call logs, `analysis.md` reports and CSV files.

## Limits

- **One device per desktop OS and one iPhone.** Linux was measured with one WebKitGTK version (2.52.3) under one Wayland compositor.
- **The recommendation is for release builds.** Unoptimized debug builds favor lower thresholds. On Windows, the debug build favored 32 KiB.
- **The iOS memory growth is not explained.** In long runs, iOS terminated the WebContent process at its 2 GiB limit, equally through both routes.

## Reproduce

On Windows, run this command in PowerShell from the repository root. Keep the benchmark window visible during measurement.

```powershell
py run_windows.py
```

Each run writes six validated logs, `analysis.md` and `summary.csv` to a new folder under `raw-profiles/windows/`. The scripts run locally without an LLM or API key. [Prerequisites](harness/README.md#requirements)

For Android, follow the [device setup and reproduction commands](raw/android/README.md#reproducing). The macOS, iOS and Linux commands are in the [macOS study](raw/macos/README.md#reproduce), the [iPhone study](raw/ios/README.md#reproduce) and the [Linux study](raw/linux/README.md#reproduce). The [harness guide](harness/README.md) documents build profiles, individual phases, estimators and log checks.
