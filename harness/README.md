# Harness: build variants and other WebViews

`cutsweep.py` builds and runs the benchmark app on Android, Windows (WebView2), macOS and iOS (WKWebView) and Linux (WebKitGTK), in three build variants from the same sources:

| Variant | Cargo profile | Notes |
|---|---|---|
| `debug` | `dev` as is: opt-level 0, debug assertions on | what `tauri android build --debug` / `tauri build --debug` produce by default |
| `debug-opt` | `dev` with `CARGO_PROFILE_DEV_OPT_LEVEL=3`, `CARGO_PROFILE_DEV_DEBUG_ASSERTIONS=false`, `CARGO_PROFILE_DEV_OVERFLOW_CHECKS=false` | the setting of the delivered Android data (it was `[profile.dev]` in `Cargo.toml`, now removed) |
| `release` | `release` | Android: release APK signed with a throwaway key, not debuggable. iOS: Release configuration, development-signed |

Only `debug-opt` gets the `CARGO_PROFILE_DEV_*` variables. Any `CARGO_PROFILE_*` already set in the shell is dropped.

## What is checked

- **Build** (`build/out/<platform>-<variant>/build.json`): command, profile variables, harness git commit and dirty flag, hash of the sources, `rustc`/`cargo`/`node` versions, artifact SHA-256 and a build id. Android builds also record whether the APK is `debuggable`, and the build fails if that doesn't match the variant.
- **Binary**: the app reports Cargo's `PROFILE`, `OPT_LEVEL` and `DEBUG`, `cfg!(debug_assertions)`, the variant and build id it was compiled with, the WebView version, and the devtools state: `compiled_out` without debug assertions, `open: true/false` on desktop debug builds, `not_verified` on Android and iOS debug builds, where wry cannot report it. On Android the runner also records whether the installed package is `DEBUGGABLE` (checked before the first sample) and whether the WebView devtools socket exists. Keep the inspector closed.
- **Run**: each run gets a run id. The runner deletes the previous log before launching. The app writes the log through the `bench_log` command, in one batch after each round and never inside a timed interval. At the end the runner checks the run id, the variant, the profile values, the `DONE` line and the sample count. A run that fails a check is saved as `<label>.rejected.log`, and the command exits with status 1.

Logs go to `../raw-profiles/` by default. Each starts with a `DEVICE` line holding the build record, the device and the check result.

## Two delivery modes

The JSON cut (`MAX_JSON_DIRECT_EXECUTE_THRESHOLD`) is applied in two places in Tauri 2.13.0:
- **Invoke responses** go through `Channel::from_callback_fn` only when the response travels over `postMessage`. That is the case on Android, where the custom protocol cannot read request bodies. Windows and Linux return invoke responses in the body of the `ipc://` request. macOS and iOS always eval JSON responses (`ipc/protocol.rs:369–389`). On those platforms the cut does not touch `invoke`.
- **`tauri::ipc::Channel::send`** (`JavaScriptChannelId::channel_on`, `ipc/channel.rs:293–325`) applies the cut on every platform.

So `bench.ts` has `mode=invoke` (default on Android, the mode of the delivered data) and `mode=channel` (default elsewhere). In channel mode the commands `payload_channel` / `payload_channel_raw` send the same bytes through a `Channel`. The default routes are `direct` (cut above n, eval), `fetch` (default 8,192 cut, channel fetch) and `binary` (`Response` through the channel). The optional `parse` experiment applies Tauri's JSON formatter to the payload inside the normal channel message. The controls count channel fetches and, when comparing the direct and parse channel routes, actual parses of the seeded JSON. Both checks run before timing.

**Timer resolution.** WebKit (WKWebView, WebKitGTK) rounds `performance.now()` to 1 ms. When the measured resolution is above 0.5 ms, each timed value is the mean of `batch=10` complete sequential calls. Chromium (Android, WebView2) keeps `batch=1`. The resolution and batch size are recorded in `ENV.cfg` (`timerMs`, `batch`). Pass `batch=N` to override it.

With `batch=K`, each call inside the batch also waits for its command response (`settle()`), so the batched interval covers the whole call. With `batch=1` the timer stops when the channel message arrives. On direct delivery the message arrives before the response, so batching adds that wait to `direct` only. Across the 54 macOS and 54 iOS cells measured both ways, no cell changed sides. The batched `fetch − direct` difference was lower by a median of 0.07 ms on macOS and 0.03 ms on iOS. A crossover measured in batches is therefore a lower bound for the size up to which direct delivery wins.

**Estimators.** With a 1 ms timer a median of single calls collapses to whole ticks (0 or 1 ms). The mean of the quantized intervals stays unbiased, because calls start at random phases of the tick. For logs with `timerMs ≥ 0.5`, `analyze.py` and `profiles.py` therefore report means of the per-round means and a 95% t-interval of the paired difference over rounds. A route counts as faster only when that interval excludes zero. Chromium logs keep the median of the per-round medians and the majority of rounds.

## Requirements

All platforms need Python 3.9+, Node.js 18+ with npm, Rust 1.92+ (rustup) and network access for the first `setup`. `setup` installs `@tauri-apps/cli` 2.13.0 and `esbuild` into `build/node_modules`, downloads `tauri-2.13.0.crate` from crates.io (SHA-256 checked) and applies `tauri-bench.patch`.

| Platform | Extra requirements |
|---|---|
| Android | Android SDK (`ANDROID_HOME`, with build-tools and platform-tools), NDK (`NDK_HOME`, or the newest under `$ANDROID_HOME/ndk`), JDK 17+ (`JAVA_HOME`), `rustup target add aarch64-linux-android x86_64-linux-android` |
| Windows | Visual Studio Build Tools (C++ workload), WebView2 Runtime (preinstalled on Windows 10/11) |
| macOS | Xcode command line tools |
| iOS | macOS with Xcode, `rustup target add aarch64-apple-ios` (simulator: `aarch64-apple-ios-sim` or `x86_64-apple-ios`). For a device: an Apple development team in `APPLE_DEVELOPMENT_TEAM`, the device paired and in Developer Mode |
| Linux | `webkit2gtk-4.1` and the other [Tauri prerequisites](https://v2.tauri.app/start/prerequisites/#linux), a graphical session |

## Running

Run the commands from this folder (`harness/`). On Windows use `py` instead of `python3`.

```bash
python3 cutsweep.py setup --platform <android|windows|macos|ios|linux>
python3 cutsweep.py matrix --platform <platform> --build --label <device-name> [target]
python3 profiles.py ../raw-profiles --csv ../raw-profiles/summary.csv > ../raw-profiles/analysis.md
```

`matrix --build` first builds `debug`, `debug-opt` and `release`, so no compilation overlaps a measurement. It then runs the latency sweep once per variant: 8–128 KiB, `str` and `rows`, 3 paired rounds of 5 warm-up and 40 timed iterations. Logs are named `<label>-<variant>.log`.

### Android (realme pilot)

```bash
export ANDROID_HOME=~/Android/Sdk JAVA_HOME=/path/to/jdk17+
python3 cutsweep.py setup --platform android
python3 cutsweep.py matrix --platform android --build --serial <serial> --label realme
# optional: the same sizes through Channel::send
python3 cutsweep.py matrix --platform android --serial <serial> --label realme-channel mode=channel
```

The log lives in `getExternalFilesDir(DIRECTORY_DOCUMENTS)/cutsweep/cutsweep.log` (`/sdcard/Android/data/com.pdc.cutsweep/files/Documents/...`). It is read with `adb shell cat` / `adb pull`, which also works for the non-debuggable release build. Each run uninstalls the app first, because debug and release builds are signed with different keys. Before and after each run, check the thermal status recorded in the header.

### Windows (WebView2)

```powershell
py cutsweep.py setup --platform windows
py cutsweep.py matrix --platform windows --build --label win-local
```

The three variants need several GB of free disk for `build\src-tauri\target`; the debug ones are the largest because of their PDBs. Keep the build directory outside `%TEMP%`. When disk space runs low, Windows Storage Sense deletes files with old timestamps there, which includes npm and crate files. `setup` refreshes those timestamps and repairs the build directory when files are missing.

Use an MSVC toolchain. If your default Rust is older, select an installed version for this PowerShell session, for example `$env:RUSTUP_TOOLCHAIN = '1.95.0-x86_64-pc-windows-msvc'`. Keep the inspector closed manually. With the pinned wry 0.58.2, the WebView2 backend always reports `false` for `is_devtools_open()` in debug builds.

### macOS (WKWebView)

```bash
python3 cutsweep.py setup --platform macos
python3 cutsweep.py matrix --platform macos --build --label mac-<machine>
```

The [macOS study](../json-results/macos/README.md) includes the Windows-matched single-call schedule and a batched latency sweep for the 1 ms WKWebView timer.

On desktop, the binary runs with `log=<file> exit=1` plus the benchmark settings, and it quits by itself at the end. **Keep the window visible and in front** during the run: occluded or minimized windows can throttle timers.

### iOS (WKWebView, separate from macOS)

```bash
export APPLE_DEVELOPMENT_TEAM=<team id>
python3 cutsweep.py setup --platform ios
xcrun devicectl list devices                     # device UDID
python3 cutsweep.py matrix --platform ios --build --device <UDID> --label iphone-<model>
# simulator (absolute times reflect the Mac; `tauri ios build` still needs the signing team here):
python3 cutsweep.py matrix --platform ios --ios-target aarch64-sim --build --simulator "iPhone 16" --label ios-sim
```

Launch settings go to the app as `key=value` process arguments (`devicectl device process launch … key=value`). The log is copied from the app's data container (`Documents/cutsweep/cutsweep.log`) with `xcrun devicectl device copy from`. Keep the device unlocked with the app in front. The [iPhone study](../json-results/ios/README.md) includes the full schedule and single-call and batched results. On iOS, the native app saves completed cells between timed intervals. A WebKit renderer restart is recorded as `WEBVIEW_RESUME`; the next renderer repeats the interrupted cell from warm-up.

### Linux (WebKitGTK)

```bash
python3 cutsweep.py setup --platform linux
python3 cutsweep.py matrix --platform linux --build --label linux-<machine>
```

The [Linux study](../json-results/linux/README.md) includes the full schedule, single-call and batched results, and memory runs. Those runs sample the RSS of the WebKit processes with `json-results/linux/scripts/linux_memroute.sh`.

### Single runs, settings and re-checks

```bash
python3 cutsweep.py build --platform android --variant release
python3 cutsweep.py run --platform android --variant release --serial <serial> --label realme-release rounds=1 iters=5
python3 cutsweep.py check ../raw-profiles/*.log
```

`key=value` settings (see `readConfig` in `bench.ts`): `mode`, `sizes`, `shapes`, `routes`, `rounds`, `iters`, `warm`, `batch`, `ui`, `sparse`, `lt`, `ltAnim`, `ltSizes`, `ltRounds`, `ltIters`. `matrix --phases latency,lt,ltanim` adds the UI-blocking passes. The Android Looper column is `-1` on other platforms. `--repeat N` repeats the matrix and rotates the variant order.

Use `--phases full,lt,ltanim` to reproduce the complete Android test schedule. The `full` phase uses 14 payload sizes from 8 KiB to 1 MiB, four routes, the large-payload frame sweep and spaced calls. The two remaining phases measure per-call blocking at 32 and 64 KiB with CSS off and on. The Windows commands and results are in the [Windows study](../json-results/windows/README.md).

Use `--phases rawfull,rawlt,rawltanim` for the raw-cut study of `MAX_RAW_DIRECT_EXECUTE_THRESHOLD` (1,024 bytes in Tauri 2.13.0), which routes `tauri::ipc::Response` bytes. The patch makes that cut adjustable too (`set_raw_cut`). The route `rawdirect` raises the raw cut above every size, so Tauri evaluates `new Uint8Array([…]).buffer`; `rawfetch` keeps Tauri's raw cut, so the WebView fetches the bytes from 1,024 bytes. The shapes are `rand`, pseudo-random bytes like compressed or media data, and `rows`, the bytes of the `rows` JSON. Every size of the JSON schedule is scaled by 1,024 / 8,192: 14 latency sizes from 1 KiB to 128 KiB, the frame sweep at 2, 8, 32 and 128 KiB, spaced calls at 2 and 8 KiB and route controls at 1,023 / 1,024 bytes. `rawlt` and `rawltanim` measure per-call blocking at 8 and 16 KiB (`sizes=… ltSizes=…` to change). `analyze.py` gives raw logs the same tables, with the routes named `direct` and `fetch`. `--phases rawstream,rawstreamanim` sends a 1 MiB file as consecutive 4, 8, 16 and 32 KiB `Channel` messages (`stream_raw`), without and with the CSS animation, and records the time to the last message, frames, JS tick gaps and long tasks per stream (`STREAM` records). See the [Android raw study](../raw-results/android/README.md) and the [Windows raw study](../raw-results/windows/README.md).

### Memory over long runs (macOS)

```bash
python3 memprobe.py --variant release --route direct --shape rows --size 65536 --gib 2 --out ../raw-profiles/memory --label mac-direct-rows-64k
```

`memprobe.py` runs the macOS binary with one route, shape and size until the given volume of JSON has been delivered. Every 0.5 s it samples `phys_footprint` of the app and of the WebKit GPU, WebContent and Networking processes started for it. After `DONE` it keeps sampling the idle page for `--hold` seconds, 15 by default. It writes `<label>.mem.json` with the samples and a summary, including the growth in MiB per GiB delivered, and `<label>.bench.txt` with the app log. iOS does not expose WebContent memory to the host. There, run long single-route `cutsweep.py run` passes and count `WEBVIEW_RESUME` lines, as in the [iPhone study](../json-results/ios/README.md#memory).

## Analysis

`profiles.py` checks every log again, lists the excluded ones and prints, per environment, mode, shape and size:
- the eval and `fetch` medians (means with a 95% interval for WebKit logs), the paired `fetch − direct` difference and the rounds won by eval, for each variant;
- the rows where the variant changes the faster route;
- a 64 KiB cut summary per environment and variant: the worst paired gain below 64 KiB, the cases where eval is not faster, and the sizes ≥ 64 KiB where eval is still faster.

`analyze.py` generates the detailed Android, Windows, macOS and iOS study tables, including the UI and spaced-call results. Give it the directory of study logs, such as `../json-results/android` or `../json-results/windows/full`, and `--md` / `--csv` to write the report and the statistics as UTF-8 files.

## Files

- `lib.rs`, `main.rs`, `build.rs`, `bench.ts`, `MainActivity.kt`, `capabilities.json`, `tauri.conf.json`, `Cargo.toml`, `Cargo.lock`, `cutsweep-rules.pro` (R8 keep rule for the Android JavaScript interface)
- `tauri-bench.patch`: runtime-adjustable JSON and raw cuts, optional `format_raw` delivery, CORS preflight fix
- `cutsweep.py`: setup, build, run, matrix, check. `profiles.py`, `analyze.py`: analysis. `memprobe.py`: WebKit memory on macOS

The Android logs in `../json-results/android/` were collected with the scripts of commit `d9c0069` (`setup.sh`, `build.sh`, `run.py`, `run-matrix.sh`), which `cutsweep.py` replaces. Logs written by `cutsweep.py` record the harness commit and `sources_sha256`, a hash of the app sources as checked out. A Windows checkout with CRLF line endings therefore hashes differently from the same commit on macOS. Each study README names the commit that matches its hash.
