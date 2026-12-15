# Android: raise the raw direct-delivery cut from 1 KiB to 16 KiB

> These recommendations apply to the devices used in the test: a realme RMX3890 and a Samsung Galaxy A04e phone, both with Android 14 and WebView 158. Other devices and WebView versions were not measured and may favor a different cut.

**Recommendation:** raise `MAX_RAW_DIRECT_EXECUTE_THRESHOLD` to 16,384 bytes on Android. Only raw responses in the range `1,024 ≤ n < 16,384` bytes switch from channel `fetch` to `eval`.

```rust
// crates/tauri/src/ipc/channel.rs
#[cfg(target_os = "android")]
const MAX_RAW_DIRECT_EXECUTE_THRESHOLD: usize = 16384;
#[cfg(not(target_os = "android"))]
const MAX_RAW_DIRECT_EXECUTE_THRESHOLD: usize = 1024;
```

This is the raw-bytes counterpart of the [JSON study](../../json-results/android/README.md), with the same tests and every size scaled by 1,024 / 8,192. The Tauri 2.13.0 harness recorded 15,888 measured invoke responses on the two phones, plus 13,968 `Channel` messages and 480 streams, and checked every byte. The sample count excludes warm-ups and route checks.

## Environments

| Environment | Android / API | WebView |
|---|---|---|
| realme RMX3890 (phone) | 14 / 34 | 158.0.8127.92 |
| Samsung Galaxy A04e, SM-A042M (phone) | 14 / 34 | 158.0.8127.92 |

Emulators were not run in this study.

## What raw delivery carries

Bytes reach JavaScript as an `ArrayBuffer` only through `tauri::ipc::Response` or a `Channel` sending `InvokeResponseBody::Raw`. A command that returns `Vec<u8>` serializes it as a JSON array. In the official plugins ([fs](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/fs/src/commands.rs), [http](https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/http/src/commands.rs), branch v2), every raw response is an invoke response:

| Use | Command | Bytes per response |
|---|---|---|
| Read a whole file | fs `readFile`, `readTextFile` | the whole file (image, archive, PDF, `.json`, `.txt`, …) |
| Read a file in parts | fs `FileHandle.read` | the requested length, plus an 8-byte count |
| Read a text file line by line | fs `readTextFileLines` | one line, plus 1 byte |
| HTTP response body | http `fetch` (`fetch_read_body`) | one body chunk per call, as reqwest returns it, plus 1 byte |

The test therefore measures invoke responses with two kinds of content:
- `rand`: pseudo-random bytes. Compressed data (images, audio, video, archives) is statistically close to uniform.
- `rows`: the UTF-8 bytes of a JSON document with many small records, like a JSON API body or a `.json` file.

Lines of text files are usually below 1,024 bytes and already go through eval, so the cut does not change them.

## Why 16 KiB

### Candidate cuts

A case is one phone × content × measured size where `1,024 ≤ n < cut` in bytes. For each round we take the median paired difference (`fetch − eval`), then report the median across rounds. A round win means eval had the lower median latency in that round.

| Cut | Cases below the cut | Median gain | Worst case | Cases without a majority of round wins |
|---|---:|---:|---:|---:|
| 2 KiB | 8 | 17.83 ms | +4.25 ms | 0 |
| 4 KiB | 16 | 15.97 ms | +3.70 ms | 0 |
| 8 KiB | 24 | 12.05 ms | +2.85 ms | 0 |
| **16 KiB** | **32** | **5.30 ms** | **+1.35 ms** | **0** |
| 32 KiB | 40 | 4.30 ms | −8.45 ms | 4 |
| 64 KiB | 48 | 3.65 ms | −28.00 ms | 12 |

### Content barely changes the result

Eval writes every byte as a decimal number in `new Uint8Array([…]).buffer`, about 3.6 characters per byte for `rand`, so the script grows with the size and hardly with the content. Up to 16 KiB, the paired gains for `rand` and `rows` differed by at most 1.5 ms on the realme and 2.1 ms on the Galaxy, and both contents changed sign at the same size. This differs from the JSON study, where long strings and record arrays crossed over at very different sizes.

### Phone latency at and below the boundary

Paired gain from forcing eval (`fetch − eval`), rounds won by eval. At exactly 16 KiB (16,384 bytes) the proposed cut still uses `fetch`.

| Device | Content | 8 KiB | 12 KiB | 16 KiB | 32 KiB |
|---|---|---:|---:|---:|---:|
| realme RMX3890 | `rand` | +2.55 · 3/3 | +1.35 · 3/3 | +0.35 · 3/3 | −3.55 · 0/3 |
| realme RMX3890 | `rows` | +2.55 · 3/3 | +1.45 · 3/3 | +0.40 · 3/3 | −3.45 · 0/3 |
| Galaxy A04e | `rand` | +15.30 · 3/3 | +6.20 · 3/3 | −0.05 · 3/3 | −15.10 · 0/3 |
| Galaxy A04e | `rows` | +14.50 · 3/3 | +4.35 · 3/3 | +2.00 · 3/3 | −10.55 · 0/3 |

On the realme a fetch cost about 6 ms at every size, against 2.0 ms for eval at 1 KiB. On the Galaxy a fetch cost 40–55 ms, against 22.5 ms for eval at 1 KiB. Up to 16 KiB eval cost grew by about 0.3 ms per KiB on the realme and 1.5–1.7 ms per KiB on the Galaxy, so on both phones eval was at least even at 16 KiB and slower at 32 KiB.

### UI measurements at 8 and 16 KiB

A separate pass compared eval and `fetch` at 8 and 16 KiB, the proposed cut and half of it, 60 calls per cell. It ran once without and once with a main-thread CSS animation that moves 12 elements by animating `left` and `background-color`, which cannot be composited, so each frame needs style, layout and paint on the renderer main thread. Per call it recorded:
- JS long tasks (`PerformanceObserver`, ≥ 50 ms);
- the largest gap between `MessageChannel` ticks on the JS thread;
- dropped frames (`requestAnimationFrame`);
- the longest Android main `Looper` message.

| Environment | CSS animation | Long tasks, eval / fetch | Calls with a dropped frame, eval / fetch | Median of largest JS tick gap per call, `rows` 16 KiB, eval / fetch |
|---|---|---:|---:|---:|
| realme RMX3890 | off | 0 / 0 | 0 / 0 (of 240) | 3.20 / 1.15 ms |
| realme RMX3890 | on | 0 / 0 | 0 / 0 | 3.10 / 2.20 ms |
| Galaxy A04e | off | 0 / 0 | 0 / 2 | 9.85 / 4.50 ms |
| Galaxy A04e | on | 0 / 0 | 0 / 2 | 9.20 / 6.80 ms |

- **No long tasks** across 1,920 calls.
- **No dropped frame under eval.** The four calls with a dropped frame used `fetch`.
- On the Galaxy at 16 KiB, the largest JS tick gap per eval call had a median of 9.2–9.9 ms and a maximum of 33.2 ms; `fetch` calls reached 37.8 ms. A 60 Hz frame lasts 16.7 ms.
- **Android UI thread:** the longest `Looper` message per call was similar under both routes, with per-cell medians of 5.4–8.4 ms on the Galaxy and 0.65–1.53 ms on the realme.

### Large messages

A frame sweep sent 2, 8, 32 and 128 KiB, 15 calls per content and route, and recorded the longest interval between animation frames. Up to 32 KiB no call missed a frame. At 128 KiB the median eval call took 47–48 ms on the realme and 123–128 ms on the Galaxy, against 11 and 42–44 ms with `fetch`. On the Galaxy the median longest frame interval under eval was 33.4 ms, one missed frame per call, with a maximum of 50.2 ms; on the realme the maximum was 33.4 ms. Under `fetch` no call missed a frame. Large responses must keep using `fetch`.

### Spaced calls

With 6.5 s between calls, beyond the 5 s CORS preflight cache lifetime, the median `fetch` latency for 2 KiB `rand` rose from 6.1 ms back-to-back to 41.0 ms on the realme and from 53.0 to 73.2 ms on the Galaxy. Eval after the same wait took 8.8 and 24.5 ms. Occasional small file reads gain the most from the larger cut.

[Full results](analysis.md)

### Channel messages

The same constant controls raw `Channel` sends on Android. A second latency sweep repeated the test with one `Channel` message per call (`mode=channel`), with the same sizes, contents, frame sweep and spaced calls, 13,968 measured calls. The result matched invoke responses: on both phones and with both contents, eval won every round up to 16 KiB and lost every round at 32 KiB. A 16 KiB cut gave a median gain of 5.15 ms, with the worst case still 1.50 ms faster; a 32 KiB cut made 4 cases slower. [Channel results](channel/analysis.md)

### Streaming

A stream sends one payload as consecutive `Channel` messages without waiting for the WebView, like the file read in blocks of Tauri's `Channel` example. Here Rust sent a 1 MiB `rand` file in 4, 8, 16 or 32 KiB messages, 3 rounds of 5 streams per route and message size, without and with the CSS animation (480 streams). The time runs from `invoke` to the last message; every byte was checked. Time for the whole 1 MiB, paired `fetch − eval` and rounds won by eval, without the animation:

| Message size | realme: eval / fetch | realme: gain | Galaxy A04e: eval / fetch | Galaxy A04e: gain |
|---|---:|---:|---:|---:|
| 4 KiB (256 messages) | 236 / 454 ms | +224 ms · 3/3 | 894 / 1,441 ms | +543 ms · 3/3 |
| 8 KiB (128 messages) | 217 / 219 ms | −1 ms · 3/3 | 718 / 768 ms | +8 ms · 3/3 |
| 16 KiB (64 messages) | 193 / 114 ms | −81 ms · 0/3 | 631 / 407 ms | −218 ms · 0/3 |
| 32 KiB (32 messages) | 197 / 62 ms | −135 ms · 0/3 | 596 / 222 ms | −367 ms · 0/3 |

- **Eval cost follows the bytes, fetch cost the number of messages.** Eval of 1 MiB took 193–250 ms on the realme and 590–894 ms on the Galaxy at every message size, while fetch time fell as the messages grew. In a stream the fetches overlap, so each message cost 1.7–2.0 ms on the realme and 5.6–6.9 ms on the Galaxy, against about 6 and 40–55 ms for a single message. Streams therefore cross over between 8 and 16 KiB messages, lower than single messages.
- **The 16 KiB cut fits streams too.** Below it, 4 KiB messages are much faster with eval and 8 KiB messages tie. From 16 KiB the cut keeps `fetch`, which won there. Today every message of 1 KiB or more is fetched, so a stream in 4 KiB messages takes 1.9× (realme) and 1.6× (Galaxy) the eval time.
- **With the CSS animation** the gains were +208 / +9 / −77 / −129 ms on the realme and +561 / +31 / −232 / −344 ms on the Galaxy, with the same winners.
- **Frames:** a 1 MiB stream drops frames on these phones whatever the route. Per stream, the median of dropped frames under eval / fetch was 7 / 19 (realme) and 44 / 70 (Galaxy) with 4 KiB messages, 7 / 7 and 31 / 35 with 8 KiB, and 6 / 2 and 28 / 16 with 16 KiB. JS long tasks appeared in 6 of the 480 streams, 5 under eval and 1 under fetch.

[Streaming results](channel/analysis.md#streaming-1-mib-sent-as-consecutive-channel-messages)

## Method

- **Harness:** a Tauri 2.13.0 app (Wry 0.58.2, debug APK with Rust `opt-level=3`). The tauri crate is patched to make both cuts adjustable at runtime (an `AtomicUsize` instead of each `const`) and to answer the CORS preflight with the requested header names. See [`harness/tauri-bench.patch`](../../harness/tauri-bench.patch).
- **Routes, in the same process:**
  - `rawdirect` (eval of `new Uint8Array([…]).buffer`; raw cut above the size)
  - `rawfetch` (default 1,024 cut, so the WebView fetches the bytes)

  Both return the same bytes as a `tauri::ipc::Response`, so the size is exact.
- **Content:** `rand` is 8 seed digits followed by xorshift32 bytes; `rows` is the UTF-8 `rows` JSON of the JSON study at the same size.
- **Latency sweep:** 14 sizes from 1 KiB to 128 KiB (the JSON sizes from 8 KiB to 1 MiB divided by 8), two contents, 3 rounds of 5 warm-up + 40 timed iterations per size. Every iteration runs each route once, in rotating order, and even rounds reverse the size order. The timer runs from `invoke` to the `ArrayBuffer` in JS. Setting the cut happens outside the timed interval.
- **Checks:** before timing, the harness counts channel fetches per route and size, including the 1,023/1,024 boundary of the default cut, and aborts on a mismatch. Every byte of every response is verified outside the timed interval.
- **Frame sweep, spaced calls and UI passes:** as in the JSON study, at 2/8/32/128 KiB (JSON: 16/64/256/1,024 KiB), at 2 and 8 KiB with `rand` (JSON: 16 and 64 KiB strings), and at 8 and 16 KiB (JSON: 32 and 64 KiB, its proposed cut and half of it).
- **Statistics:** median of the three per-round medians, paired per-iteration differences, and rounds won.
- **Phones:** USB power, screen kept on, thermal status 0 before and after every run.

**Limits:**
- Two phones with the same Android and WebView versions. Older WebViews were not measured.
- Streams were measured with 4, 8, 16 and 32 KiB messages. On the phones streams cross over between 8 and 16 KiB, so messages of about 12 KiB may be slightly slower through eval.
- Debuggable builds; the release-mode Kotlin cost is not measured.
- Sequential calls without concurrent load.
- Two contents. Bytes with many small values, such as zeros, give a shorter script and were not measured.
- The JS → Rust direction was not evaluated.

## Files

- [`raw-results/android/`](./): one log per run. `<env>.log` is the latency sweep with the frame sweep and spaced calls, `-lt` UI blocking without animation, and `-ltanim` UI blocking with the CSS animation. Each log starts with a `DEVICE` line (model, API, WebView, build fingerprint, thermal status, APK SHA-256, harness commit and source hash) and then one JSON record per line: `ROUTE` checks, `LAT` per-call timings in ms, `UI`, `SPARSE`, `LT`. Device serials were replaced with `phone-realme` / `phone-galaxy`.
- [`raw-results/android/analysis.md`](analysis.md): every table generated from the logs. [`raw-results/android/summary.csv`](summary.csv): per environment, content and size statistics.
- [`raw-results/android/channel/`](channel/): the same latency sweep with `Channel` messages (`<env>.log`), and the streaming test without and with the CSS animation (`<env>-stream.log`, `<env>-streamanim.log`, `STREAM` records), with its [`analysis.md`](channel/analysis.md) and [`summary.csv`](channel/summary.csv).
- [`raw-results/android/scripts/run_phones.py`](scripts/run_phones.py): runs the three phases on each phone and masks the serial.
- [`harness/`](../../harness/): the app, the tauri patch, `cutsweep.py` (setup, build, run, phases `rawfull`, `rawlt`, `rawltanim`, `rawstream` and `rawstreamanim`) and `analyze.py`.

### Reproducing

Needs Python 3.9+, Node.js, Rust with the `aarch64-linux-android` target, the Android SDK and NDK and JDK 17+.

```bash
# From the repository root
cd harness
export ANDROID_HOME=... JAVA_HOME=...
python3 cutsweep.py setup --platform android
python3 cutsweep.py build --platform android --variant debug-opt --out-dir build/out-rawstudy
cd ..
python3 raw-results/android/scripts/run_phones.py realme=<realme-serial> galaxy=<galaxy-serial>
python3 harness/analyze.py raw-results/android --csv raw-results/android/summary.csv --md raw-results/android/analysis.md
# Channel messages and streaming
python3 raw-results/android/scripts/run_phones.py --phases rawfull --out raw-results/android/channel realme=<realme-serial> galaxy=<galaxy-serial> mode=channel
python3 raw-results/android/scripts/run_phones.py --phases rawstream,rawstreamanim --out raw-results/android/channel realme=<realme-serial> galaxy=<galaxy-serial>
python3 harness/analyze.py raw-results/android/channel --csv raw-results/android/channel/summary.csv --md raw-results/android/channel/analysis.md
```

`run_phones.py` runs `rawfull`, `rawlt` and `rawltanim` on each phone and writes `<label>.log`, `<label>-lt.log` and `<label>-ltanim.log` here, replacing the logs of the same label. Use the labels `realme` and `galaxy` to replace the published logs, or other labels to add phones; `analyze.py` reads every log in the folder. The phones run one after another; start one command per phone to run them in parallel. `adb devices` lists the serials.
