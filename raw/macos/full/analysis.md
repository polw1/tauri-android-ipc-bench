## Environments

| Log | macOS host | Architecture | Profile | WKWebView | End | Latency rounds |
|---|---|---|---|---|---|---:|
| mac-m1-debug-opt-full | macOS-15.7.4-arm64-arm-64bit | aarch64 | debug-opt | 20621.3.11.11.3 | DONE | 3 |
| mac-m1-debug-opt-lt | macOS-15.7.4-arm64-arm-64bit | aarch64 | debug-opt | 20621.3.11.11.3 | DONE | 0 |
| mac-m1-debug-opt-ltanim | macOS-15.7.4-arm64-arm-64bit | aarch64 | debug-opt | 20621.3.11.11.3 | DONE | 0 |
| mac-m1-release-full | macOS-15.7.4-arm64-arm-64bit | aarch64 | release | 20621.3.11.11.3 | DONE | 3 |
| mac-m1-release-lt | macOS-15.7.4-arm64-arm-64bit | aarch64 | release | 20621.3.11.11.3 | DONE | 0 |
| mac-m1-release-ltanim | macOS-15.7.4-arm64-arm-64bit | aarch64 | release | 20621.3.11.11.3 | DONE | 0 |

## mac-m1-debug-opt-full · WebView 20621.3.11.11.3


### `rows` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.00 | 0.00 | 0.00 | 0.50 | 0.00 | 0/3 | 0/3 |
| 12 KiB | 0.50 | 0.00 | 1.00 | 0.50 | 0.00 | 1/3 | 3/3 |
| 16 KiB | 1.00 | 0.00 | 1.00 | 1.00 | 0.00 | 0/3 | 3/3 |
| 24 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 1/3 |
| 32 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 48 KiB | 2.00 | 1.00 | 1.00 | 1.00 | -1.00 | 0/3 | 0/3 |
| 64 KiB | 2.00 | 1.00 | 1.00 | 1.00 | -1.00 | 0/3 | 0/3 |
| 96 KiB | 3.00 | 1.00 | 1.00 | 1.00 | -2.00 | 0/3 | 0/3 |
| 128 KiB | 4.00 | 2.00 | 1.00 | 1.00 | -3.00 | 0/3 | 0/3 |
| 192 KiB | 6.00 | 3.00 | 1.50 | 1.00 | -5.00 | 0/3 | 0/3 |
| 256 KiB | 10.00 | 4.00 | 2.00 | 1.00 | -8.00 | 0/3 | 0/3 |
| 384 KiB | 16.00 | 5.00 | 2.00 | 2.00 | -14.00 | 0/3 | 0/3 |
| 512 KiB | 25.00 | 7.00 | 3.00 | 2.00 | -22.00 | 0/3 | 0/3 |
| 1 MiB | 76.00 | 13.00 | 6.00 | 4.00 | -70.00 | 0/3 | 0/3 |

### `str` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 1/3 | 1/3 |
| 12 KiB | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 1/3 | 1/3 |
| 16 KiB | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 24 KiB | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 3/3 | 3/3 |
| 32 KiB | 0.00 | 0.00 | 0.50 | 1.00 | 0.00 | 2/3 | 2/3 |
| 48 KiB | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 3/3 | 3/3 |
| 64 KiB | 0.00 | 0.00 | 1.00 | 0.50 | 0.00 | 3/3 | 2/3 |
| 96 KiB | 0.00 | 1.00 | 1.00 | 0.50 | 0.00 | 2/3 | 1/3 |
| 128 KiB | 0.00 | 1.00 | 1.00 | 0.00 | 0.00 | 2/3 | 0/3 |
| 192 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 256 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 384 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 512 KiB | 1.00 | 2.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 1 MiB | 2.00 | 3.00 | 1.00 | 1.00 | -1.00 | 0/3 | 0/3 |

### WKWebView frames (median / max) · idle frame 17.0 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 2.00 | N/A | 17.00 / 19.00 |
| str | 16 KiB | parse | 2.00 | N/A | 17.00 / 19.00 |
| str | 16 KiB | fetch | 3.00 | N/A | 17.00 / 17.00 |
| str | 16 KiB | binary | 3.00 | N/A | 17.00 / 18.00 |
| str | 64 KiB | direct | 3.00 | N/A | 16.00 / 17.00 |
| str | 64 KiB | parse | 3.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | fetch | 4.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | binary | 4.00 | N/A | 17.00 / 19.00 |
| str | 256 KiB | direct | 4.00 | N/A | 17.00 / 19.00 |
| str | 256 KiB | parse | 5.00 | N/A | 17.00 / 17.00 |
| str | 256 KiB | fetch | 4.00 | N/A | 17.00 / 19.00 |
| str | 256 KiB | binary | 4.00 | N/A | 17.00 / 18.00 |
| str | 1 MiB | direct | 8.00 | N/A | 17.00 / 18.00 |
| str | 1 MiB | parse | 11.00 | N/A | 16.00 / 19.00 |
| str | 1 MiB | fetch | 4.00 | N/A | 17.00 / 18.00 |
| str | 1 MiB | binary | 4.00 | N/A | 17.00 / 19.00 |
| rows | 16 KiB | direct | 4.00 | N/A | 17.00 / 18.00 |
| rows | 16 KiB | parse | 3.00 | N/A | 17.00 / 19.00 |
| rows | 16 KiB | fetch | 4.00 | N/A | 17.00 / 18.00 |
| rows | 16 KiB | binary | 4.00 | N/A | 17.00 / 18.00 |
| rows | 64 KiB | direct | 9.00 | N/A | 17.00 / 18.00 |
| rows | 64 KiB | parse | 4.00 | N/A | 17.00 / 19.00 |
| rows | 64 KiB | fetch | 4.00 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | binary | 4.00 | N/A | 17.00 / 18.00 |
| rows | 256 KiB | direct | 24.00 | N/A | 24.00 / 27.00 |
| rows | 256 KiB | parse | 7.00 | N/A | 16.00 / 18.00 |
| rows | 256 KiB | fetch | 4.00 | N/A | 17.00 / 18.00 |
| rows | 256 KiB | binary | 3.00 | N/A | 17.00 / 17.00 |
| rows | 1 MiB | direct | 81.00 | N/A | 82.00 / 85.00 |
| rows | 1 MiB | parse | 13.00 | N/A | 14.00 / 19.00 |
| rows | 1 MiB | fetch | 6.00 | N/A | 17.00 / 18.00 |
| rows | 1 MiB | binary | 5.00 | N/A | 16.00 / 17.00 |

## mac-m1-release-full · WebView 20621.3.11.11.3


### `rows` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.00 | 0.50 | 0.50 | 1.00 | 0.00 | 2/3 | 1/3 |
| 12 KiB | 1.00 | 0.00 | 0.50 | 1.00 | 0.00 | 0/3 | 2/3 |
| 16 KiB | 1.00 | 0.00 | 1.00 | 1.00 | 0.00 | 0/3 | 2/3 |
| 24 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 32 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 48 KiB | 2.00 | 1.00 | 1.00 | 1.00 | -1.00 | 0/3 | 0/3 |
| 64 KiB | 2.00 | 1.00 | 1.00 | 1.00 | -1.00 | 0/3 | 0/3 |
| 96 KiB | 3.00 | 1.00 | 1.00 | 1.00 | -2.00 | 0/3 | 0/3 |
| 128 KiB | 4.00 | 2.00 | 1.00 | 1.00 | -3.00 | 0/3 | 0/3 |
| 192 KiB | 6.50 | 3.00 | 1.00 | 1.00 | -5.00 | 0/3 | 0/3 |
| 256 KiB | 9.00 | 3.00 | 2.00 | 1.00 | -8.00 | 0/3 | 0/3 |
| 384 KiB | 16.00 | 5.00 | 2.00 | 2.00 | -14.00 | 0/3 | 0/3 |
| 512 KiB | 25.00 | 7.00 | 3.00 | 2.00 | -22.00 | 0/3 | 0/3 |
| 1 MiB | 76.00 | 13.00 | 5.00 | 4.00 | -70.00 | 0/3 | 0/3 |

### `str` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 1/3 | 1/3 |
| 12 KiB | 0.00 | 0.00 | 0.50 | 0.00 | 0.00 | 2/3 | 2/3 |
| 16 KiB | 0.00 | 0.00 | 1.00 | 0.00 | 0.50 | 3/3 | 3/3 |
| 24 KiB | 0.00 | 0.00 | 0.50 | 1.00 | 0.00 | 2/3 | 2/3 |
| 32 KiB | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 3/3 | 3/3 |
| 48 KiB | 0.00 | 0.00 | 0.50 | 1.00 | 0.00 | 2/3 | 2/3 |
| 64 KiB | 0.00 | 0.00 | 1.00 | 1.00 | 0.00 | 2/3 | 2/3 |
| 96 KiB | 0.50 | 0.00 | 0.50 | 1.00 | 0.00 | 1/3 | 2/3 |
| 128 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 192 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 256 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 384 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 512 KiB | 1.00 | 2.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 1 MiB | 2.00 | 3.00 | 1.00 | 1.00 | -1.00 | 0/3 | 0/3 |

### WKWebView frames (median / max) · idle frame 17.0 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 2.00 | N/A | 17.00 / 19.00 |
| str | 16 KiB | parse | 2.00 | N/A | 17.00 / 17.00 |
| str | 16 KiB | fetch | 3.00 | N/A | 17.00 / 18.00 |
| str | 16 KiB | binary | 3.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | direct | 2.00 | N/A | 17.00 / 18.00 |
| str | 64 KiB | parse | 3.00 | N/A | 17.00 / 18.00 |
| str | 64 KiB | fetch | 3.00 | N/A | 17.00 / 18.00 |
| str | 64 KiB | binary | 3.00 | N/A | 17.00 / 18.00 |
| str | 256 KiB | direct | 4.00 | N/A | 17.00 / 19.00 |
| str | 256 KiB | parse | 5.00 | N/A | 17.00 / 19.00 |
| str | 256 KiB | fetch | 4.00 | N/A | 17.00 / 18.00 |
| str | 256 KiB | binary | 4.00 | N/A | 17.00 / 18.00 |
| str | 1 MiB | direct | 8.00 | N/A | 17.00 / 19.00 |
| str | 1 MiB | parse | 11.00 | N/A | 16.00 / 17.00 |
| str | 1 MiB | fetch | 4.00 | N/A | 16.00 / 17.00 |
| str | 1 MiB | binary | 4.00 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | direct | 4.00 | N/A | 17.00 / 19.00 |
| rows | 16 KiB | parse | 3.00 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | fetch | 3.00 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | binary | 4.00 | N/A | 17.00 / 18.00 |
| rows | 64 KiB | direct | 9.00 | N/A | 17.00 / 18.00 |
| rows | 64 KiB | parse | 4.00 | N/A | 16.00 / 17.00 |
| rows | 64 KiB | fetch | 3.00 | N/A | 17.00 / 18.00 |
| rows | 64 KiB | binary | 4.00 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | direct | 23.00 | N/A | 23.00 / 27.00 |
| rows | 256 KiB | parse | 8.00 | N/A | 17.00 / 19.00 |
| rows | 256 KiB | fetch | 4.00 | N/A | 17.00 / 19.00 |
| rows | 256 KiB | binary | 4.00 | N/A | 17.00 / 18.00 |
| rows | 1 MiB | direct | 82.00 | N/A | 82.00 / 85.00 |
| rows | 1 MiB | parse | 13.00 | N/A | 14.00 / 19.00 |
| rows | 1 MiB | fetch | 6.00 | N/A | 17.00 / 18.00 |
| rows | 1 MiB | binary | 5.00 | N/A | 17.00 / 17.00 |

## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)


### `str`

| Size | mac-m1-debug-opt-full (20621.3.11.11.3) | mac-m1-release-full (20621.3.11.11.3) |
|---|---:|---:|
| 8 KiB | 1/3 (0.0) | 1/3 (0.0) |
| 12 KiB | 1/3 (0.0) | 2/3 (0.0) |
| 16 KiB | 0/3 (0.0) | 3/3 (0.5) |
| 24 KiB | 3/3 (0.0) | 2/3 (0.0) |
| 32 KiB | 2/3 (0.0) | 3/3 (0.0) |
| 48 KiB | 3/3 (0.0) | 2/3 (0.0) |
| 64 KiB | 3/3 (0.0) | 2/3 (0.0) |
| 96 KiB | 2/3 (0.0) | 1/3 (0.0) |
| 128 KiB | 2/3 (0.0) | 0/3 (0.0) |
| 192 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 256 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 384 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 512 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 1 MiB | 0/3 (-1.0) | 0/3 (-1.0) |

### `rows`

| Size | mac-m1-debug-opt-full (20621.3.11.11.3) | mac-m1-release-full (20621.3.11.11.3) |
|---|---:|---:|
| 8 KiB | 0/3 (0.0) | 2/3 (0.0) |
| 12 KiB | 1/3 (0.0) | 0/3 (0.0) |
| 16 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 24 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 32 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 48 KiB | 0/3 (-1.0) | 0/3 (-1.0) |
| 64 KiB | 0/3 (-1.0) | 0/3 (-1.0) |
| 96 KiB | 0/3 (-2.0) | 0/3 (-2.0) |
| 128 KiB | 0/3 (-3.0) | 0/3 (-3.0) |
| 192 KiB | 0/3 (-5.0) | 0/3 (-5.0) |
| 256 KiB | 0/3 (-8.0) | 0/3 (-8.0) |
| 384 KiB | 0/3 (-14.0) | 0/3 (-14.0) |
| 512 KiB | 0/3 (-22.0) | 0/3 (-22.0) |
| 1 MiB | 0/3 (-70.0) | 0/3 (-70.0) |

## WKWebView per-call blocking at 32 and 64 KiB

Android Looper timing is unavailable on macOS. The frame and JS measurements cover the WebView renderer.

Per call: largest gap between MessageChannel ticks on the JS thread, JS long tasks (PerformanceObserver, >= 50 ms), and dropped frames (rAF). With the CSS animation, 12 elements animate `left` and `background-color` on the main thread during the calls.

### Summary

Long tasks and dropped frames: affected calls / total, over 32 and 64 KiB and both shapes. The JS tick gap is the median of the per-call maxima for `rows` at 64 KiB.

| Log | WebView | CSS animation | Long tasks direct | Long tasks fetch | Dropped frames direct | Dropped frames fetch | Median largest JS tick gap for `rows` at 64 KiB, direct / fetch |
|---|---|---|---:|---:|---:|---:|---:|
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | N/A | N/A | 0/240 | 0/240 | 2.00 / 1.00 |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | N/A | N/A | 0/240 | 0/240 | 2.00 / 1.00 |
| mac-m1-release-lt | 20621.3.11.11.3 | no | N/A | N/A | 0/240 | 0/240 | 2.00 / 1.00 |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | N/A | N/A | 0/240 | 0/240 | 2.00 / 1.00 |

### Detail

Median / p95 / max in ms; long tasks and dropped frames as affected calls / total.

| Log | WebView | CSS animation | Idle JS tick gap median / max | Shape | Size | Route | Largest JS tick gap | Long tasks | Dropped frames | Android Looper |
|---|---|---|---|---|---|---|---|---:|---:|---|
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | str | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | rows | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | rows | 64 KiB | direct | 2.00 / 2.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | str | 32 KiB | direct | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | rows | 32 KiB | direct | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | rows | 64 KiB | direct | 2.00 / 2.00 / 3.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | str | 32 KiB | direct | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | rows | 32 KiB | direct | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | rows | 64 KiB | direct | 2.00 / 2.00 / 3.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.00 / 2.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | str | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | rows | 32 KiB | direct | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | rows | 64 KiB | direct | 2.00 / 2.00 / 3.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.00 / 2.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |

## Calls spaced 6.5 s apart (`str`, median of 6 calls)

| Log | WebView | Size | direct | spaced fetch | back-to-back fetch | extra cost of spaced fetch |
|---|---|---|---:|---:|---:|---:|
| mac-m1-debug-opt-full | 20621.3.11.11.3 | 16 KiB | 3.00 | 4.00 | 0.00 | 4.00 |
| mac-m1-debug-opt-full | 20621.3.11.11.3 | 64 KiB | 4.00 | 4.50 | 1.00 | 3.50 |
| mac-m1-release-full | 20621.3.11.11.3 | 16 KiB | 3.00 | 4.00 | 1.00 | 3.00 |
| mac-m1-release-full | 20621.3.11.11.3 | 64 KiB | 4.00 | 5.00 | 1.00 | 4.00 |

## Candidate cuts by build

A case is one environment × shape × measured size where `8,192 ≤ n < cut` in bytes. Gain is the median of the per-round medians of the paired differences (fetch − route).

## Candidate cuts · mac-m1-debug-opt-full

### `direct` vs `fetch` · environments: mac-m1-debug-opt-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases without a majority of round wins |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.00 | 0.00 (mac-m1-debug-opt-full/rows/8 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB |
| 32 KiB | 8 | 0.00 | 0.00 (mac-m1-debug-opt-full/rows/8 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/rows/16 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB |
| 64 KiB | 12 | 0.00 | -1.00 (mac-m1-debug-opt-full/rows/48 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/rows/16 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB |
| 128 KiB | 16 | 0.00 | -2.00 (mac-m1-debug-opt-full/rows/96 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/rows/16 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB |
| 256 KiB | 20 | 0.00 | -5.00 (mac-m1-debug-opt-full/rows/192 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/rows/16 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/rows/128 KiB, mac-m1-debug-opt-full/rows/192 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/192 KiB |
| 512 KiB | 24 | 0.00 | -14.00 (mac-m1-debug-opt-full/rows/384 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/rows/16 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/rows/128 KiB, mac-m1-debug-opt-full/rows/192 KiB, mac-m1-debug-opt-full/rows/256 KiB, mac-m1-debug-opt-full/rows/384 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/192 KiB, mac-m1-debug-opt-full/str/256 KiB, mac-m1-debug-opt-full/str/384 KiB |

### `parse` vs `fetch` · environments: mac-m1-debug-opt-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases without a majority of round wins |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.00 | 0.00 (mac-m1-debug-opt-full/rows/8 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB |
| 32 KiB | 8 | 0.00 | 0.00 (mac-m1-debug-opt-full/rows/8 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB |
| 64 KiB | 12 | 0.00 | 0.00 (mac-m1-debug-opt-full/rows/8 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB |
| 128 KiB | 16 | 0.00 | 0.00 (mac-m1-debug-opt-full/rows/8 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/96 KiB |
| 256 KiB | 20 | 0.00 | -1.00 (mac-m1-debug-opt-full/rows/128 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/rows/128 KiB, mac-m1-debug-opt-full/rows/192 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/96 KiB, mac-m1-debug-opt-full/str/128 KiB, mac-m1-debug-opt-full/str/192 KiB |
| 512 KiB | 24 | 0.00 | -3.00 (mac-m1-debug-opt-full/rows/384 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/rows/128 KiB, mac-m1-debug-opt-full/rows/192 KiB, mac-m1-debug-opt-full/rows/256 KiB, mac-m1-debug-opt-full/rows/384 KiB, mac-m1-debug-opt-full/str/8 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/96 KiB, mac-m1-debug-opt-full/str/128 KiB, mac-m1-debug-opt-full/str/192 KiB, mac-m1-debug-opt-full/str/256 KiB, mac-m1-debug-opt-full/str/384 KiB |

## Candidate cuts · mac-m1-release-full

### `direct` vs `fetch` · environments: mac-m1-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases without a majority of round wins |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.00 | 0.00 (mac-m1-release-full/rows/8 KiB) | mac-m1-release-full/rows/12 KiB, mac-m1-release-full/str/8 KiB |
| 32 KiB | 8 | 0.00 | 0.00 (mac-m1-release-full/rows/8 KiB) | mac-m1-release-full/rows/12 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/str/8 KiB |
| 64 KiB | 12 | 0.00 | -1.00 (mac-m1-release-full/rows/48 KiB) | mac-m1-release-full/rows/12 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/str/8 KiB |
| 128 KiB | 16 | 0.00 | -2.00 (mac-m1-release-full/rows/96 KiB) | mac-m1-release-full/rows/12 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/str/8 KiB, mac-m1-release-full/str/96 KiB |
| 256 KiB | 20 | 0.00 | -5.00 (mac-m1-release-full/rows/192 KiB) | mac-m1-release-full/rows/12 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/rows/128 KiB, mac-m1-release-full/rows/192 KiB, mac-m1-release-full/str/8 KiB, mac-m1-release-full/str/96 KiB, mac-m1-release-full/str/128 KiB, mac-m1-release-full/str/192 KiB |
| 512 KiB | 24 | 0.00 | -14.00 (mac-m1-release-full/rows/384 KiB) | mac-m1-release-full/rows/12 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/rows/128 KiB, mac-m1-release-full/rows/192 KiB, mac-m1-release-full/rows/256 KiB, mac-m1-release-full/rows/384 KiB, mac-m1-release-full/str/8 KiB, mac-m1-release-full/str/96 KiB, mac-m1-release-full/str/128 KiB, mac-m1-release-full/str/192 KiB, mac-m1-release-full/str/256 KiB, mac-m1-release-full/str/384 KiB |

### `parse` vs `fetch` · environments: mac-m1-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases without a majority of round wins |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.00 | 0.00 (mac-m1-release-full/rows/8 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/str/8 KiB |
| 32 KiB | 8 | 0.00 | 0.00 (mac-m1-release-full/rows/8 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/str/8 KiB |
| 64 KiB | 12 | 0.00 | 0.00 (mac-m1-release-full/rows/8 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/str/8 KiB |
| 128 KiB | 16 | 0.00 | 0.00 (mac-m1-release-full/rows/8 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/str/8 KiB |
| 256 KiB | 20 | 0.00 | -2.00 (mac-m1-release-full/rows/192 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/rows/128 KiB, mac-m1-release-full/rows/192 KiB, mac-m1-release-full/str/8 KiB, mac-m1-release-full/str/128 KiB, mac-m1-release-full/str/192 KiB |
| 512 KiB | 24 | 0.00 | -3.00 (mac-m1-release-full/rows/384 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/rows/128 KiB, mac-m1-release-full/rows/192 KiB, mac-m1-release-full/rows/256 KiB, mac-m1-release-full/rows/384 KiB, mac-m1-release-full/str/8 KiB, mac-m1-release-full/str/128 KiB, mac-m1-release-full/str/192 KiB, mac-m1-release-full/str/256 KiB, mac-m1-release-full/str/384 KiB |
