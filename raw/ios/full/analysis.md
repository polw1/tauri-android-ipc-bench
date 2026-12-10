## Environments

| Log | iOS host | Architecture | Profile | WKWebView | End | Latency rounds |
|---|---|---|---|---|---|---:|
| iphone15promax-debug-opt-full | iPhone 15 Pro Max 26.6.1 | aarch64 | debug-opt | 8624.5.1.10.3 | DONE | 3 |
| iphone15promax-debug-opt-lt | iPhone 15 Pro Max 26.6.1 | aarch64 | debug-opt | 8624.5.1.10.3 | DONE | 0 |
| iphone15promax-debug-opt-ltanim | iPhone 15 Pro Max 26.6.1 | aarch64 | debug-opt | 8624.5.1.10.3 | DONE | 0 |
| iphone15promax-release-full | iPhone 15 Pro Max 26.6.1 | aarch64 | release | 8624.5.1.10.3 | DONE | 3 |
| iphone15promax-release-lt | iPhone 15 Pro Max 26.6.1 | aarch64 | release | 8624.5.1.10.3 | DONE | 0 |
| iphone15promax-release-ltanim | iPhone 15 Pro Max 26.6.1 | aarch64 | release | 8624.5.1.10.3 | DONE | 0 |

## iphone15promax-debug-opt-full · WebView 8624.5.1.10.3


### `rows` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1/3 | 1/3 |
| 12 KiB | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 1/3 | 2/3 |
| 16 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/3 | 1/3 |
| 24 KiB | 1.00 | 1.00 | 0.50 | 1.00 | 0.00 | 0/3 | 0/3 |
| 32 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 48 KiB | 1.00 | 1.00 | 1.00 | 1.00 | -1.00 | 0/3 | 0/3 |
| 64 KiB | 2.00 | 1.00 | 1.00 | 1.00 | -1.00 | 0/3 | 0/3 |
| 96 KiB | 3.00 | 1.00 | 1.00 | 1.00 | -2.00 | 0/3 | 0/3 |
| 128 KiB | 3.00 | 2.00 | 1.00 | 1.00 | -2.00 | 0/3 | 0/3 |
| 192 KiB | 5.00 | 3.00 | 1.00 | 1.00 | -4.00 | 0/3 | 0/3 |
| 256 KiB | 8.00 | 3.00 | 2.00 | 1.00 | -6.00 | 0/3 | 0/3 |
| 384 KiB | 13.00 | 5.00 | 2.00 | 2.00 | -11.00 | 0/3 | 0/3 |
| 512 KiB | 20.00 | 7.00 | 3.00 | 2.00 | -17.00 | 0/3 | 0/3 |
| 1 MiB | 56.00 | 13.00 | 5.00 | 3.00 | -51.00 | 0/3 | 0/3 |

### `str` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.00 | 0.00 | 0.50 | 0.00 | 0.00 | 2/3 | 2/3 |
| 12 KiB | 0.00 | 0.00 | 1.00 | 0.50 | 0.00 | 2/3 | 2/3 |
| 16 KiB | 0.00 | 0.00 | 0.50 | 0.50 | 0.00 | 2/3 | 2/3 |
| 24 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/3 | 0/3 |
| 32 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1/3 | 1/3 |
| 48 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1/3 | 1/3 |
| 64 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1/3 | 0/3 |
| 96 KiB | 0.00 | 1.00 | 1.00 | 0.50 | 0.00 | 1/3 | 0/3 |
| 128 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 192 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 256 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 384 KiB | 1.00 | 2.00 | 1.00 | 1.00 | -1.00 | 0/3 | 0/3 |
| 512 KiB | 2.00 | 2.00 | 1.00 | 1.00 | -1.00 | 0/3 | 0/3 |
| 1 MiB | 3.00 | 4.00 | 1.00 | 1.00 | -2.00 | 0/3 | 0/3 |

### WKWebView frames (median / max) · idle frame 17.0 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 2.00 | N/A | 17.00 / 19.00 |
| str | 16 KiB | parse | 2.00 | N/A | 17.00 / 17.00 |
| str | 16 KiB | fetch | 3.00 | N/A | 17.00 / 17.00 |
| str | 16 KiB | binary | 3.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | direct | 2.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | parse | 2.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | fetch | 3.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | binary | 3.00 | N/A | 17.00 / 17.00 |
| str | 256 KiB | direct | 5.00 | N/A | 17.00 / 17.00 |
| str | 256 KiB | parse | 6.00 | N/A | 17.00 / 17.00 |
| str | 256 KiB | fetch | 4.00 | N/A | 17.00 / 17.00 |
| str | 256 KiB | binary | 4.00 | N/A | 17.00 / 17.00 |
| str | 1 MiB | direct | 12.00 | N/A | 17.00 / 17.00 |
| str | 1 MiB | parse | 14.00 | N/A | 17.00 / 17.00 |
| str | 1 MiB | fetch | 5.00 | N/A | 17.00 / 17.00 |
| str | 1 MiB | binary | 6.00 | N/A | 16.00 / 17.00 |
| rows | 16 KiB | direct | 4.00 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | parse | 3.00 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | fetch | 4.00 | N/A | 17.00 / 20.00 |
| rows | 16 KiB | binary | 4.00 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | direct | 10.00 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | parse | 6.00 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | fetch | 5.00 | N/A | 16.00 / 17.00 |
| rows | 64 KiB | binary | 4.00 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | direct | 22.00 | N/A | 22.00 / 28.00 |
| rows | 256 KiB | parse | 7.00 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | fetch | 4.00 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | binary | 4.00 | N/A | 17.00 / 17.00 |
| rows | 1 MiB | direct | 48.00 | N/A | 48.00 / 56.00 |
| rows | 1 MiB | parse | 11.00 | N/A | 11.00 / 17.00 |
| rows | 1 MiB | fetch | 4.00 | N/A | 16.00 / 17.00 |
| rows | 1 MiB | binary | 3.00 | N/A | 17.00 / 17.00 |

## iphone15promax-release-full · WebView 8624.5.1.10.3


### `rows` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/3 | 0/3 |
| 12 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/3 | 0/3 |
| 16 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1/3 | 1/3 |
| 24 KiB | 1.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0/3 | 1/3 |
| 32 KiB | 1.00 | 0.50 | 0.00 | 0.50 | -1.00 | 0/3 | 0/3 |
| 48 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 64 KiB | 1.00 | 1.00 | 1.00 | 0.50 | -1.00 | 0/3 | 0/3 |
| 96 KiB | 2.00 | 1.00 | 1.00 | 1.00 | -1.00 | 0/3 | 0/3 |
| 128 KiB | 3.00 | 1.00 | 1.00 | 1.00 | -2.00 | 0/3 | 0/3 |
| 192 KiB | 5.00 | 2.00 | 1.00 | 1.00 | -4.00 | 0/3 | 0/3 |
| 256 KiB | 7.00 | 3.00 | 1.00 | 1.00 | -5.00 | 0/3 | 0/3 |
| 384 KiB | 11.00 | 4.00 | 2.00 | 1.00 | -9.00 | 0/3 | 0/3 |
| 512 KiB | 18.00 | 6.00 | 3.00 | 2.00 | -15.00 | 0/3 | 0/3 |
| 1 MiB | 51.50 | 11.00 | 4.00 | 3.00 | -47.00 | 0/3 | 0/3 |

### `str` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1/3 | 1/3 |
| 12 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/3 | 0/3 |
| 16 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/3 | 0/3 |
| 24 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/3 | 0/3 |
| 32 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/3 | 0/3 |
| 48 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/3 | 0/3 |
| 64 KiB | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/3 | 0/3 |
| 96 KiB | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0/3 | 0/3 |
| 128 KiB | 1.00 | 1.00 | 0.00 | 0.50 | 0.00 | 0/3 | 0/3 |
| 192 KiB | 1.00 | 1.00 | 1.00 | 0.00 | 0.00 | 0/3 | 0/3 |
| 256 KiB | 1.00 | 1.00 | 0.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 384 KiB | 1.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0/3 | 0/3 |
| 512 KiB | 1.00 | 2.00 | 1.00 | 0.50 | -0.50 | 0/3 | 0/3 |
| 1 MiB | 2.00 | 3.00 | 1.00 | 1.00 | -1.50 | 0/3 | 0/3 |

### WKWebView frames (median / max) · idle frame 17.0 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 2.00 | N/A | 16.00 / 17.00 |
| str | 16 KiB | parse | 2.00 | N/A | 16.00 / 17.00 |
| str | 16 KiB | fetch | 3.00 | N/A | 17.00 / 17.00 |
| str | 16 KiB | binary | 3.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | direct | 2.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | parse | 2.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | fetch | 3.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | binary | 3.00 | N/A | 17.00 / 17.00 |
| str | 256 KiB | direct | 5.00 | N/A | 17.00 / 17.00 |
| str | 256 KiB | parse | 6.00 | N/A | 17.00 / 19.00 |
| str | 256 KiB | fetch | 5.00 | N/A | 17.00 / 17.00 |
| str | 256 KiB | binary | 4.00 | N/A | 17.00 / 17.00 |
| str | 1 MiB | direct | 11.00 | N/A | 17.00 / 17.00 |
| str | 1 MiB | parse | 13.00 | N/A | 17.00 / 18.00 |
| str | 1 MiB | fetch | 6.00 | N/A | 17.00 / 17.00 |
| str | 1 MiB | binary | 6.00 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | direct | 2.00 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | parse | 2.00 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | fetch | 3.00 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | binary | 3.00 | N/A | 16.00 / 17.00 |
| rows | 64 KiB | direct | 10.00 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | parse | 5.00 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | fetch | 4.00 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | binary | 4.00 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | direct | 21.00 | N/A | 21.00 / 27.00 |
| rows | 256 KiB | parse | 5.00 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | fetch | 5.00 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | binary | 5.00 | N/A | 17.00 / 17.00 |
| rows | 1 MiB | direct | 65.00 | N/A | 65.00 / 73.00 |
| rows | 1 MiB | parse | 15.00 | N/A | 16.00 / 17.00 |
| rows | 1 MiB | fetch | 7.00 | N/A | 16.00 / 17.00 |
| rows | 1 MiB | binary | 5.00 | N/A | 17.00 / 17.00 |

## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)


### `str`

| Size | iphone15promax-debug-opt-full (8624.5.1.10.3) | iphone15promax-release-full (8624.5.1.10.3) |
|---|---:|---:|
| 8 KiB | 2/3 (0.0) | 1/3 (0.0) |
| 12 KiB | 2/3 (0.0) | 0/3 (0.0) |
| 16 KiB | 2/3 (0.0) | 0/3 (0.0) |
| 24 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 32 KiB | 1/3 (0.0) | 0/3 (0.0) |
| 48 KiB | 1/3 (0.0) | 0/3 (0.0) |
| 64 KiB | 1/3 (0.0) | 0/3 (0.0) |
| 96 KiB | 1/3 (0.0) | 0/3 (0.0) |
| 128 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 192 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 256 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 384 KiB | 0/3 (-1.0) | 0/3 (0.0) |
| 512 KiB | 0/3 (-1.0) | 0/3 (-0.5) |
| 1 MiB | 0/3 (-2.0) | 0/3 (-1.5) |

### `rows`

| Size | iphone15promax-debug-opt-full (8624.5.1.10.3) | iphone15promax-release-full (8624.5.1.10.3) |
|---|---:|---:|
| 8 KiB | 1/3 (0.0) | 0/3 (0.0) |
| 12 KiB | 1/3 (0.0) | 0/3 (0.0) |
| 16 KiB | 0/3 (0.0) | 1/3 (0.0) |
| 24 KiB | 0/3 (0.0) | 0/3 (0.0) |
| 32 KiB | 0/3 (0.0) | 0/3 (-1.0) |
| 48 KiB | 0/3 (-1.0) | 0/3 (0.0) |
| 64 KiB | 0/3 (-1.0) | 0/3 (-1.0) |
| 96 KiB | 0/3 (-2.0) | 0/3 (-1.0) |
| 128 KiB | 0/3 (-2.0) | 0/3 (-2.0) |
| 192 KiB | 0/3 (-4.0) | 0/3 (-4.0) |
| 256 KiB | 0/3 (-6.0) | 0/3 (-5.0) |
| 384 KiB | 0/3 (-11.0) | 0/3 (-9.0) |
| 512 KiB | 0/3 (-17.0) | 0/3 (-15.0) |
| 1 MiB | 0/3 (-51.0) | 0/3 (-47.0) |

## WKWebView per-call blocking at 32 and 64 KiB

Android Looper timing is unavailable on iOS. The frame and JS measurements cover the WebView renderer.

Per call: largest gap between MessageChannel ticks on the JS thread, JS long tasks (PerformanceObserver, >= 50 ms), and dropped frames (rAF). With the CSS animation, 12 elements animate `left` and `background-color` on the main thread during the calls.

### Summary

Long tasks and dropped frames: affected calls / total, over 32 and 64 KiB and both shapes. The JS tick gap is the median of the per-call maxima for `rows` at 64 KiB.

| Log | WebView | CSS animation | Long tasks direct | Long tasks fetch | Dropped frames direct | Dropped frames fetch | Median largest JS tick gap for `rows` at 64 KiB, direct / fetch |
|---|---|---|---:|---:|---:|---:|---:|
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | N/A | N/A | 0/240 | 0/240 | 1.00 / 1.00 |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | N/A | N/A | 0/240 | 0/240 | 1.00 / 1.00 |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | N/A | N/A | 0/240 | 0/240 | 1.00 / 1.00 |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | N/A | N/A | 0/240 | 0/240 | 1.00 / 1.00 |

### Detail

Median / p95 / max in ms; long tasks and dropped frames as affected calls / total.

| Log | WebView | CSS animation | Idle JS tick gap median / max | Shape | Size | Route | Largest JS tick gap | Long tasks | Dropped frames | Android Looper |
|---|---|---|---|---|---|---|---|---:|---:|---|
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.00 / 7.00 | str | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.00 / 7.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.00 / 7.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.00 / 7.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.00 / 7.00 | rows | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.00 / 7.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.00 / 7.00 | rows | 64 KiB | direct | 1.00 / 2.00 / 3.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.00 / 7.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | str | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | str | 64 KiB | direct | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | rows | 32 KiB | direct | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | rows | 64 KiB | direct | 1.00 / 2.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.00 / 3.00 | str | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.00 / 3.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.00 / 3.00 | str | 64 KiB | direct | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.00 / 3.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.00 / 3.00 | rows | 32 KiB | direct | 1.00 / 1.00 / 3.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.00 / 3.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.00 / 3.00 | rows | 64 KiB | direct | 1.00 / 2.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.00 / 3.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | str | 32 KiB | direct | 1.00 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | rows | 32 KiB | direct | 1.00 / 1.00 / 3.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | rows | 64 KiB | direct | 1.00 / 2.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.00 / 3.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |

## Calls spaced 6.5 s apart (`str`, median of 6 calls)

| Log | WebView | Size | direct | spaced fetch | back-to-back fetch | extra cost of spaced fetch |
|---|---|---|---:|---:|---:|---:|
| iphone15promax-debug-opt-full | 8624.5.1.10.3 | 16 KiB | 4.00 | 5.00 | 0.50 | 4.50 |
| iphone15promax-debug-opt-full | 8624.5.1.10.3 | 64 KiB | 4.00 | 5.00 | 0.00 | 5.00 |
| iphone15promax-release-full | 8624.5.1.10.3 | 16 KiB | 4.00 | 5.50 | 0.00 | 5.50 |
| iphone15promax-release-full | 8624.5.1.10.3 | 64 KiB | 4.00 | 6.00 | 0.00 | 6.00 |

## Candidate cuts by build

A case is one environment × shape × measured size where `8,192 ≤ n < cut` in bytes. Gain is the median of the per-round medians of the paired differences (fetch − route).

## Candidate cuts · iphone15promax-debug-opt-full

### `direct` vs `fetch` · environments: iphone15promax-debug-opt-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases without a majority of round wins |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.00 | 0.00 (iphone15promax-debug-opt-full/rows/8 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB |
| 32 KiB | 8 | 0.00 | 0.00 (iphone15promax-debug-opt-full/rows/8 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/str/24 KiB |
| 64 KiB | 12 | 0.00 | -1.00 (iphone15promax-debug-opt-full/rows/48 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB |
| 128 KiB | 16 | 0.00 | -2.00 (iphone15promax-debug-opt-full/rows/96 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB |
| 256 KiB | 20 | 0.00 | -4.00 (iphone15promax-debug-opt-full/rows/192 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/rows/128 KiB, iphone15promax-debug-opt-full/rows/192 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB, iphone15promax-debug-opt-full/str/128 KiB, iphone15promax-debug-opt-full/str/192 KiB |
| 512 KiB | 24 | 0.00 | -11.00 (iphone15promax-debug-opt-full/rows/384 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/rows/128 KiB, iphone15promax-debug-opt-full/rows/192 KiB, iphone15promax-debug-opt-full/rows/256 KiB, iphone15promax-debug-opt-full/rows/384 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB, iphone15promax-debug-opt-full/str/128 KiB, iphone15promax-debug-opt-full/str/192 KiB, iphone15promax-debug-opt-full/str/256 KiB, iphone15promax-debug-opt-full/str/384 KiB |

### `parse` vs `fetch` · environments: iphone15promax-debug-opt-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases without a majority of round wins |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.00 | 0.00 (iphone15promax-debug-opt-full/rows/8 KiB) | iphone15promax-debug-opt-full/rows/8 KiB |
| 32 KiB | 8 | 0.00 | 0.00 (iphone15promax-debug-opt-full/rows/8 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/str/24 KiB |
| 64 KiB | 12 | 0.00 | 0.00 (iphone15promax-debug-opt-full/rows/8 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB |
| 128 KiB | 16 | 0.00 | -1.00 (iphone15promax-debug-opt-full/rows/96 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB |
| 256 KiB | 20 | 0.00 | -1.00 (iphone15promax-debug-opt-full/rows/96 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/rows/128 KiB, iphone15promax-debug-opt-full/rows/192 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB, iphone15promax-debug-opt-full/str/128 KiB, iphone15promax-debug-opt-full/str/192 KiB |
| 512 KiB | 24 | 0.00 | -3.00 (iphone15promax-debug-opt-full/rows/384 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/rows/128 KiB, iphone15promax-debug-opt-full/rows/192 KiB, iphone15promax-debug-opt-full/rows/256 KiB, iphone15promax-debug-opt-full/rows/384 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB, iphone15promax-debug-opt-full/str/128 KiB, iphone15promax-debug-opt-full/str/192 KiB, iphone15promax-debug-opt-full/str/256 KiB, iphone15promax-debug-opt-full/str/384 KiB |

## Candidate cuts · iphone15promax-release-full

### `direct` vs `fetch` · environments: iphone15promax-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases without a majority of round wins |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.00 | 0.00 (iphone15promax-release-full/rows/8 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB |
| 32 KiB | 8 | 0.00 | 0.00 (iphone15promax-release-full/rows/8 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB |
| 64 KiB | 12 | 0.00 | -1.00 (iphone15promax-release-full/rows/32 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB |
| 128 KiB | 16 | 0.00 | -1.00 (iphone15promax-release-full/rows/32 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB |
| 256 KiB | 20 | 0.00 | -4.00 (iphone15promax-release-full/rows/192 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/rows/128 KiB, iphone15promax-release-full/rows/192 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB, iphone15promax-release-full/str/128 KiB, iphone15promax-release-full/str/192 KiB |
| 512 KiB | 24 | 0.00 | -9.00 (iphone15promax-release-full/rows/384 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/rows/128 KiB, iphone15promax-release-full/rows/192 KiB, iphone15promax-release-full/rows/256 KiB, iphone15promax-release-full/rows/384 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB, iphone15promax-release-full/str/128 KiB, iphone15promax-release-full/str/192 KiB, iphone15promax-release-full/str/256 KiB, iphone15promax-release-full/str/384 KiB |

### `parse` vs `fetch` · environments: iphone15promax-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases without a majority of round wins |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.00 | 0.00 (iphone15promax-release-full/rows/8 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB |
| 32 KiB | 8 | 0.00 | 0.00 (iphone15promax-release-full/rows/8 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB |
| 64 KiB | 12 | 0.00 | 0.00 (iphone15promax-release-full/rows/8 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB |
| 128 KiB | 16 | 0.00 | 0.00 (iphone15promax-release-full/rows/8 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB |
| 256 KiB | 20 | 0.00 | -1.00 (iphone15promax-release-full/rows/128 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/rows/128 KiB, iphone15promax-release-full/rows/192 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB, iphone15promax-release-full/str/128 KiB, iphone15promax-release-full/str/192 KiB |
| 512 KiB | 24 | 0.00 | -2.00 (iphone15promax-release-full/rows/256 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/rows/128 KiB, iphone15promax-release-full/rows/192 KiB, iphone15promax-release-full/rows/256 KiB, iphone15promax-release-full/rows/384 KiB, iphone15promax-release-full/str/8 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB, iphone15promax-release-full/str/128 KiB, iphone15promax-release-full/str/192 KiB, iphone15promax-release-full/str/256 KiB, iphone15promax-release-full/str/384 KiB |
