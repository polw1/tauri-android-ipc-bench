# Android: raise the JSON direct-delivery cut from 8 KiB to 64 KiB

> These recommendations apply to the devices used in the test: a realme RMX3890 and a Samsung Galaxy A04e phone, and six x86_64 emulators running API 27 to 36. Other devices and WebView versions were not measured and may favor a different cut.

**Recommendation:** raise `MAX_JSON_DIRECT_EXECUTE_THRESHOLD` to 65,536 bytes on Android. Only JSON responses in the range `8,192 ≤ n < 65,536` bytes switch from channel `fetch` to `eval`.

```rust
// crates/tauri/src/ipc/channel.rs
#[cfg(target_os = "android")]
const MAX_JSON_DIRECT_EXECUTE_THRESHOLD: usize = 65536;
#[cfg(not(target_os = "android"))]
const MAX_JSON_DIRECT_EXECUTE_THRESHOLD: usize = 8192;
```

Upstream maintenance amounts to a platform-specific constant. Both branches use the existing delivery code and public API.

The Tauri 2.13.0 harness recorded 132,432 measured calls across two low-end phones and six emulators running WebView versions 61 to 158. It checked the response content for every call. The sample count excludes warm-ups and route checks.

## Environments

| Environment | Android / API | WebView |
|---|---|---|
| realme RMX3890 (phone) | 14 / 34 | 158.0.8127.92 |
| Samsung Galaxy A04e, SM-A042M (phone) | 14 / 34 | 118.0.5993.80 for the latency sweep; 158.0.8127.92 for the UI-blocking runs (auto-updated in between) |
| Emulator x86_64 | 8.1 / 27 | 61.0.3163.98 |
| Emulator x86_64 | 10 / 29 | 74.0.3729.185 |
| Emulator x86_64 | 12 / 31 | 91.0.4472.114 |
| Emulator x86_64 | 13 / 33 | 109.0.5414.123 |
| Emulator x86_64 | 15 / 35 | 124.0.6367.219 |
| Emulator x86_64 | 16 / 36 | 133.0.6943.137 |

On API 24, Tauri 2.13.0 crashed before the first IPC call with Jackson's `NoClassDefFoundError: java.lang.BootstrapMethodError`. [Tauri issue #8788](https://github.com/tauri-apps/tauri/issues/8788)

## Why 64 KiB

### Candidate cuts

A case is one environment × payload shape × measured size where `8,192 ≤ n < cut` in bytes. For each round we take the median paired difference (`fetch − eval`), then report the median across rounds. A round win means eval had the lower median latency in that round.

| Cut | Cases below the cut | Median gain | Worst case | Cases without a majority of round wins |
|---|---:|---:|---:|---:|
| 16 KiB | 32 | 3.05 ms | +1.65 ms | 0 |
| 32 KiB | 64 | 2.86 ms | +1.20 ms | 0 |
| **64 KiB** | **96** | **2.70 ms** | **+0.10 ms** | **1 (API 36, 48 KiB records, +0.10 ms paired gain, 1/3 rounds won)** |
| 128 KiB | 128 | 2.40 ms | −3.25 ms | 10 |
| 256 KiB | 160 | 2.20 ms | −23.70 ms | 25 |
| 512 KiB | 192 | 2.04 ms | −61.50 ms | 47 |

### The payload shape decides where eval stops winning

Two JSON shapes, both with an exact serialized size:
- `str`: `{"s":"…","p":"xxxx…"}`, one long string.
- `rows`: `{"s":"…","rows":[{"id":0,"nome":"ação-00000","valor":0.00,"ativo":true},…],"pad":"…"}`, many small objects.

Eval runs the JSON as a JavaScript object literal, while `fetch` uses `response.json()`. For a long string both are cheap. For many small objects the JS parser is much slower, so eval loses earlier.

`rows`, paired `fetch − eval` in ms and rounds won by eval:

| Size | realme | Galaxy A04e | API 27 | API 29 | API 31 | API 33 | API 35 | API 36 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 KiB | +2.6 · 3/3 | +17.9 · 3/3 | +2.5 · 3/3 | +4.3 · 3/3 | +1.5 · 3/3 | +1.6 · 3/3 | +1.5 · 3/3 | +0.8 · 3/3 |
| 48 KiB | +1.2 · 3/3 | +9.5 · 3/3 | +1.8 · 3/3 | +4.4 · 3/3 | +0.8 · 3/3 | +1.2 · 3/3 | +0.7 · 2/3 | +0.1 · 1/3 |
| 64 KiB | +0.2 · 2/3 | +3.4 · 3/3 | +1.6 · 3/3 | +3.7 · 3/3 | −0.0 · 0/3 | +0.8 · 2/3 | −0.2 · 1/3 | −0.4 · 0/3 |
| 96 KiB | −1.8 · 0/3 | −2.1 · 0/3 | +0.9 · 3/3 | +4.2 · 3/3 | −1.8 · 0/3 | −0.4 · 0/3 | −1.3 · 0/3 | −3.3 · 0/3 |
| 128 KiB | −4.2 · 0/3 | −9.0 · 0/3 | +0.1 · 3/3 | +4.9 · 3/3 | −3.5 · 0/3 | −2.4 · 0/3 | −3.8 · 0/3 | −3.4 · 0/3 |
| 192 KiB | −11.2 · 0/3 | −23.7 · 0/3 | −1.7 · 0/3 | +5.1 · 3/3 | −8.4 · 0/3 | −4.4 · 0/3 | −5.2 · 0/3 | −5.5 · 0/3 |
| 256 KiB | −13.8 · 0/3 | −31.9 · 0/3 | −3.1 · 0/3 | +4.8 · 3/3 | −10.8 · 0/3 | −9.6 · 0/3 | −11.8 · 0/3 | −13.8 · 0/3 |

For single long strings, eval won most rounds through 96 KiB on API 36, 256 KiB on the realme, and 1 MiB on API 29, the largest size tested.

In the earlier Pixel 8a measurements, default / forced direct delivery took 31.5 / 28.5 ms at 256 KB and 57.8 / 73.3 ms at 1 MB. The payload shape was undocumented. On the realme and Galaxy, a 256 KiB cut would slow 192 KiB record responses by 11.2 and 23.7 ms respectively.

### Phone latency at and below the boundary

The table shows paired gains from forcing eval. At exactly 64 KiB (65,536 bytes), it compares the two routes experimentally. The proposed cut still uses `fetch` at that size.

| Device | `str`: 32 / 48 / 64 KiB | `rows`: 32 / 48 / 64 KiB |
|---|---|---|
| realme RMX3890 | 3.7 / 3.1 / 3.0 ms faster | 2.6 / 1.2 / 0.2 ms faster |
| Galaxy A04e | 34.3 / 31.7 / 28.9 ms faster | 17.9 / 9.5 / 3.4 ms faster |

For strings eval is 1.8–2.3× faster across the range. For records the gain shrinks toward 64 KiB but stays positive on both phones.

### UI measurements at 32 and 64 KiB

A separate pass compared eval and `fetch` at 32 and 64 KiB, 60 calls per cell, with a main-thread CSS animation running during every call. The animation moves 12 elements by animating `left` and `background-color`, which cannot be composited, so each frame needs style, layout and paint on the renderer main thread. Per call it recorded:
- JS long tasks (`PerformanceObserver`, ≥ 50 ms);
- the largest gap between `MessageChannel` ticks on the JS thread;
- dropped frames (`requestAnimationFrame`);
- the longest Android main `Looper` message.

| Environment | WebView | Long tasks, eval / fetch | Calls with a dropped frame, eval / fetch | Median of largest JS tick gap per call, `rows` 64 KiB, eval / fetch |
|---|---|---:|---:|---:|
| realme RMX3890 | 158.0.8127.92 | 0 / 0 | 0 / 0 (of 240) | 4.5 / 2.1 ms |
| Galaxy A04e | 158.0.8127.92 | 0 / 0 | 2 / 1 (of 240) | 15.1 / 6.7 ms |
| Emulator API 27 | 61.0.3163.98 | 0 / 0 | 180 / 218 | 16.5 / 17.4 ms |
| Emulator API 29 | 74.0.3729.185 | 0 / 0 | 3 / 5 | 12.8 / 24.6 ms |
| Emulator API 31 | 91.0.4472.114 | 0 / 0 | 0 / 0 | 7.0 / 4.4 ms |
| Emulator API 33 | 109.0.5414.123 | 0 / 0 | 11 / 17 | 10.4 / 15.3 ms |
| Emulator API 35 | 124.0.6367.219 | 0 / 0 | 28 / 41 | 14.4 / 15.5 ms |
| Emulator API 36 | 133.0.6943.137 | 0 / 0 | 45 / 66 | 8.7 / 9.8 ms |

- **No long tasks** with the animation running, across 3,840 calls.
- Five of the six emulators had fewer calls with dropped frames under eval. On API 31, both routes had zero.
- On the Galaxy with 64 KiB records, the largest JS tick gap per eval call had a median of 15.1 ms, a p95 of 16.9 ms and a maximum of 34.8 ms. A 60 Hz frame lasts 16.7 ms.
- **Android UI thread:** no meaningful difference between eval and `fetch` on either phone.

Without animation, the phones recorded zero long tasks and zero calls with dropped frames under eval at 32 and 64 KiB. On API 35, one eval call with 64 KiB records had a 62 ms long task and a 62.4 ms JS tick gap.

In the separate 1 MiB phone runs, the median longest Android Looper message under eval was 8–17 ms. The median largest interval between animation frames corresponded to 1–3 missed frames within that interval. The harness recorded only the largest interval per call.

**Spaced calls.** On the realme, median `fetch` latency for a 16 KiB string rose from 6.0 ms back-to-back to 35.5 ms with 6.5 s between calls, beyond the 5 s CORS preflight cache lifetime.

**Optional follow-up.** At 16–64 KiB, `JSON.parse` saved 0.15–20.85 ms on records and added up to 2.45 ms on strings versus plain eval, but at the candidate 128 KiB cut it tied `fetch` on 96 KiB records on API 36 (0.00 ms paired gain, 0/3 round wins). [Full results](analysis.md)

## Method

- **Harness:** a Tauri 2.13.0 app (Wry 0.58.2, debug APK with Rust `opt-level=3`). The tauri crate is patched only to make the cut adjustable at runtime (an `AtomicUsize` instead of the `const`), to switch `format_raw_js`/`format_raw` for the `parse` route, and to answer the CORS preflight with the requested header names. Without that last fix, `fetch` fails on WebView 61. See [`harness/tauri-bench.patch`](../../harness/tauri-bench.patch).
- **Routes, in the same process:**
  - `direct` (eval; cut above the size)
  - `parse` (eval through `format_raw`)
  - `fetch` (default 8,192 cut)
  - `binary` (`tauri::ipc::Response` + `TextDecoder` + `JSON.parse`)

  All of them return the same bytes; commands return a `RawValue` so the size is exact.
- **Latency sweep:** 14 sizes from 8 KiB to 1 MiB, two shapes, 3 rounds of 5 warm-up + 40 timed iterations per size. Every iteration runs each route once, in rotating order, and even rounds reverse the size order. The timer runs from `invoke` to the parsed object in JS. Setting the cut happens outside the timed interval.
- **Checks:** before timing, the harness counts channel fetches per route and size, including the 8,191/8,192 boundary, and aborts on a mismatch. Every response's seed, length and each record are verified outside the timed interval.
- **Statistics:** median of the three per-round medians, paired per-iteration differences, and rounds won.
- **Environments:**
  - Emulators: x86_64, 4 cores, 2 GiB, run one at a time from a fresh `-wipe-data` boot.
  - Phones: thermal status 0 before and after every run.
  - The realme and API 27 latency sweeps ran before the `parse` route existed; `realme-parse` and `api27-parse` add it, with `direct` and `fetch` as controls.

**Limits:**
- The same constant controls JSON delivery through Tauri's `Channel`. This benchmark measured `invoke` responses only.
- Debuggable builds; the release-mode Kotlin cost is not measured.
- Sequential calls without concurrent load.
- Two synthetic JSON shapes.
- Emulator absolute times reflect the host CPU.
- The JS → Rust direction was not evaluated. The Raw (1,024-byte) cut has its own study: [raw-results/android](../../raw-results/android/README.md).

## Files

- [`json-results/android/`](./): one log per run. `<env>.log` is the latency sweep, `-parse` the `parse` supplement, `-lt` UI blocking without animation, and `-ltanim` UI blocking with the CSS animation. Each log starts with a `DEVICE` line (model, API, WebView, build fingerprint, thermal status, APK SHA-256) and then one JSON record per line: `ROUTE` checks, `LAT` per-call timings in ms, `UI`, `SPARSE`, `LT`. Device serials were replaced with `phone-realme` / `phone-galaxy`.
- [`json-results/android/analysis.md`](analysis.md): every table generated from the logs. [`json-results/android/summary.csv`](summary.csv): per environment, shape and size statistics.
- [`harness/`](../../harness/): the app (`lib.rs`, `bench.ts`, `MainActivity.kt`, `capabilities.json`, `build.rs`), the tauri patch, `cutsweep.py` (setup, build, run), `analyze.py` and `profiles.py`.

### Reproducing

Needs Python 3.9+, Node.js, Rust with the `aarch64-linux-android`/`x86_64-linux-android` targets, the Android SDK and NDK and JDK 17+. The logs in `json-results/android/` were collected with the scripts of commit `d9c0069`; `harness/cutsweep.py` replaces them and also builds release and optimized-debug variants and runs on Windows, macOS, iOS and Linux ([`harness/README.md`](../../harness/README.md)).

```bash
# From the repository root
cd harness
export ANDROID_HOME=... JAVA_HOME=...
python3 cutsweep.py setup --platform android      # Tauri 2.13.0 project + patched tauri crate in ./build
python3 cutsweep.py build --platform android --variant debug-opt   # the setting of the logs in json-results/android/
python3 cutsweep.py run --platform android --variant debug-opt --serial <device-serial> --label mydevice --out ../raw-profiles/android
python3 analyze.py ../raw-profiles/android --csv ../raw-profiles/android/summary.csv > ../raw-profiles/android/analysis.md
```
