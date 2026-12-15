## Environments

| Log | Model | API | WebView | End | Latency rounds | Thermal before → after |
|---|---|---:|---|---|---:|---|
| linux-4800h-debug-opt-full | None | None | 2.52.3 | DONE | 3 | None → None |
| linux-4800h-debug-opt-lt | None | None | 2.52.3 | DONE | 0 | None → None |
| linux-4800h-debug-opt-ltanim | None | None | 2.52.3 | DONE | 0 | None → None |
| linux-4800h-release-full | None | None | 2.52.3 | DONE | 3 | None → None |
| linux-4800h-release-lt | None | None | 2.52.3 | DONE | 0 | None → None |
| linux-4800h-release-ltanim | None | None | 2.52.3 | DONE | 0 | None → None |

WebKit rounds `performance.now()` to 1 ms. Latencies are means of the per-round means, and the paired difference carries a 95% t-interval over rounds. A route counts as faster only when that interval excludes zero. Frame, JS-gap and spaced-call columns use the mean where they say so.


## linux-4800h-debug-opt-full · WebView 2.52.3


### `rows` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.692 | 0.650 | 0.692 | 0.717 | -0.000 | -0.224 … +0.224 | 2/3 | 2/3 |
| 12 KiB | 0.833 | 0.450 | 0.700 | 0.817 | -0.133 | -0.169 … -0.097 | 0/3 | 3/3 |
| 16 KiB | 1.017 | 0.525 | 0.842 | 0.875 | -0.175 | -0.605 … +0.255 | 0/3 | 3/3 |
| 24 KiB | 1.433 | 0.883 | 1.083 | 1.108 | -0.350 | -0.458 … -0.242 | 0/3 | 3/3 |
| 32 KiB | 1.800 | 1.050 | 1.192 | 1.308 | -0.608 | -0.765 … -0.452 | 0/3 | 3/3 |
| 48 KiB | 2.558 | 1.308 | 1.492 | 1.483 | -1.067 | -1.103 … -1.031 | 0/3 | 3/3 |
| 64 KiB | 3.308 | 1.650 | 1.742 | 1.683 | -1.567 | -1.879 … -1.254 | 0/3 | 3/3 |
| 96 KiB | 4.983 | 2.250 | 2.258 | 2.133 | -2.725 | -3.071 … -2.379 | 0/3 | 2/3 |
| 128 KiB | 6.583 | 3.150 | 2.692 | 2.342 | -3.892 | -4.048 … -3.735 | 0/3 | 1/3 |
| 192 KiB | 10.433 | 4.725 | 3.883 | 3.292 | -6.550 | -7.997 … -5.103 | 0/3 | 1/3 |
| 256 KiB | 15.158 | 6.467 | 4.708 | 3.958 | -10.450 | -12.097 … -8.803 | 0/3 | 0/3 |
| 384 KiB | 24.000 | 9.533 | 7.067 | 5.383 | -16.933 | -18.953 … -14.914 | 0/3 | 0/3 |
| 512 KiB | 35.525 | 12.083 | 8.558 | 6.367 | -26.967 | -27.254 … -26.680 | 0/3 | 0/3 |
| 1 MiB | 93.083 | 21.800 | 15.650 | 11.233 | -77.433 | -80.451 … -74.416 | 0/3 | 0/3 |

### `str` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.317 | 0.392 | 0.542 | 0.650 | 0.225 | +0.163 … +0.287 | 3/3 | 2/3 |
| 12 KiB | 0.358 | 0.317 | 0.575 | 0.508 | 0.217 | -0.220 … +0.653 | 3/3 | 3/3 |
| 16 KiB | 0.342 | 0.375 | 0.558 | 0.575 | 0.217 | -0.018 … +0.452 | 3/3 | 3/3 |
| 24 KiB | 0.442 | 0.392 | 0.708 | 0.617 | 0.267 | -0.359 … +0.892 | 2/3 | 3/3 |
| 32 KiB | 0.383 | 0.392 | 0.650 | 0.542 | 0.267 | +0.137 … +0.396 | 3/3 | 3/3 |
| 48 KiB | 0.450 | 0.475 | 0.750 | 0.700 | 0.300 | +0.136 … +0.464 | 3/3 | 3/3 |
| 64 KiB | 0.500 | 0.475 | 0.808 | 0.808 | 0.308 | -0.096 … +0.712 | 3/3 | 3/3 |
| 96 KiB | 0.533 | 0.658 | 1.000 | 1.058 | 0.467 | +0.277 … +0.656 | 3/3 | 3/3 |
| 128 KiB | 0.700 | 0.908 | 1.267 | 1.192 | 0.567 | +0.387 … +0.746 | 3/3 | 3/3 |
| 192 KiB | 0.833 | 1.058 | 1.550 | 1.442 | 0.717 | +0.140 … +1.294 | 3/3 | 3/3 |
| 256 KiB | 1.117 | 1.575 | 2.192 | 2.033 | 1.075 | +0.476 … +1.674 | 3/3 | 3/3 |
| 384 KiB | 1.600 | 2.283 | 2.808 | 2.517 | 1.208 | +0.460 … +1.957 | 3/3 | 3/3 |
| 512 KiB | 2.217 | 3.000 | 3.508 | 3.233 | 1.292 | +0.878 … +1.705 | 3/3 | 3/3 |
| 1 MiB | 5.225 | 7.308 | 7.208 | 6.433 | 1.983 | -0.155 … +4.122 | 3/3 | 1/3 |

### Android UI thread and frames (latency mean / max, rAF median / max) · idle frame 16.0 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 1.47 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 16 KiB | parse | 1.53 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 16 KiB | fetch | 2.13 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 16 KiB | binary | 2.13 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 64 KiB | direct | 1.53 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 64 KiB | parse | 2.13 | -0.00 / -0.00 | 17.00 / 17.00 |
| str | 64 KiB | fetch | 2.87 | -0.00 / -0.00 | 16.00 / 22.00 |
| str | 64 KiB | binary | 2.60 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 256 KiB | direct | 2.80 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 256 KiB | parse | 4.07 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 256 KiB | fetch | 4.00 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 256 KiB | binary | 4.13 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 1 MiB | direct | 10.27 | -0.00 / -0.00 | 16.00 / 44.00 |
| str | 1 MiB | parse | 11.60 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 1 MiB | fetch | 8.73 | -0.00 / -0.00 | 16.00 / 17.00 |
| str | 1 MiB | binary | 8.00 | -0.00 / -0.00 | 16.00 / 17.00 |
| rows | 16 KiB | direct | 3.13 | -0.00 / -0.00 | 16.00 / 17.00 |
| rows | 16 KiB | parse | 2.00 | -0.00 / -0.00 | 16.00 / 17.00 |
| rows | 16 KiB | fetch | 2.33 | -0.00 / -0.00 | 16.00 / 17.00 |
| rows | 16 KiB | binary | 2.40 | -0.00 / -0.00 | 16.00 / 17.00 |
| rows | 64 KiB | direct | 8.80 | -0.00 / -0.00 | 16.00 / 17.00 |
| rows | 64 KiB | parse | 2.93 | -0.00 / -0.00 | 16.00 / 17.00 |
| rows | 64 KiB | fetch | 3.67 | -0.00 / -0.00 | 16.00 / 17.00 |
| rows | 64 KiB | binary | 3.20 | -0.00 / -0.00 | 16.00 / 17.00 |
| rows | 256 KiB | direct | 32.93 | -0.00 / -0.00 | 38.00 / 39.00 |
| rows | 256 KiB | parse | 8.20 | -0.00 / -0.00 | 16.00 / 19.00 |
| rows | 256 KiB | fetch | 6.87 | -0.00 / -0.00 | 16.00 / 16.00 |
| rows | 256 KiB | binary | 5.67 | -0.00 / -0.00 | 16.00 / 17.00 |
| rows | 1 MiB | direct | 89.40 | -0.00 / -0.00 | 89.00 / 97.00 |
| rows | 1 MiB | parse | 15.67 | -0.00 / -0.00 | 16.00 / 22.00 |
| rows | 1 MiB | fetch | 16.20 | -0.00 / -0.00 | 16.00 / 24.00 |
| rows | 1 MiB | binary | 12.53 | -0.00 / -0.00 | 16.00 / 19.00 |

## linux-4800h-release-full · WebView 2.52.3


### `rows` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.617 | 0.683 | 0.733 | 0.617 | 0.117 | -0.073 … +0.306 | 3/3 | 2/3 |
| 12 KiB | 0.817 | 0.500 | 0.758 | 0.717 | -0.058 | -0.338 … +0.222 | 1/3 | 3/3 |
| 16 KiB | 1.100 | 0.617 | 0.958 | 0.883 | -0.142 | -0.178 … -0.106 | 0/3 | 3/3 |
| 24 KiB | 1.317 | 0.658 | 0.908 | 0.908 | -0.408 | -0.891 … +0.074 | 0/3 | 2/3 |
| 32 KiB | 1.700 | 0.942 | 1.167 | 1.167 | -0.533 | -0.605 … -0.462 | 0/3 | 3/3 |
| 48 KiB | 2.458 | 1.483 | 1.458 | 1.225 | -1.000 | -1.271 … -0.729 | 0/3 | 1/3 |
| 64 KiB | 3.333 | 1.817 | 1.642 | 1.475 | -1.692 | -2.004 … -1.379 | 0/3 | 0/3 |
| 96 KiB | 5.117 | 3.067 | 2.225 | 1.817 | -2.892 | -3.562 … -2.222 | 0/3 | 0/3 |
| 128 KiB | 6.908 | 3.475 | 2.617 | 2.208 | -4.292 | -5.038 … -3.546 | 0/3 | 0/3 |
| 192 KiB | 10.742 | 4.950 | 3.792 | 3.250 | -6.950 | -8.395 … -5.505 | 0/3 | 0/3 |
| 256 KiB | 15.025 | 6.000 | 4.583 | 3.983 | -10.442 | -13.185 … -7.699 | 0/3 | 0/3 |
| 384 KiB | 23.842 | 8.633 | 6.375 | 5.217 | -17.467 | -18.310 … -16.623 | 0/3 | 0/3 |
| 512 KiB | 35.483 | 11.450 | 8.050 | 6.483 | -27.433 | -28.688 … -26.178 | 0/3 | 0/3 |
| 1 MiB | 93.383 | 22.367 | 15.000 | 11.275 | -78.383 | -79.516 … -77.251 | 0/3 | 0/3 |

### `str` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.367 | 0.325 | 0.642 | 0.633 | 0.275 | +0.051 … +0.499 | 3/3 | 3/3 |
| 12 KiB | 0.375 | 0.417 | 0.608 | 0.600 | 0.233 | +0.138 … +0.328 | 3/3 | 3/3 |
| 16 KiB | 0.350 | 0.300 | 0.683 | 0.492 | 0.333 | +0.027 … +0.640 | 3/3 | 3/3 |
| 24 KiB | 0.350 | 0.342 | 0.733 | 0.683 | 0.383 | +0.254 … +0.513 | 3/3 | 3/3 |
| 32 KiB | 0.308 | 0.400 | 0.817 | 0.575 | 0.508 | -0.034 … +1.051 | 3/3 | 3/3 |
| 48 KiB | 0.425 | 0.483 | 0.792 | 0.817 | 0.367 | -0.047 … +0.780 | 3/3 | 3/3 |
| 64 KiB | 0.583 | 0.558 | 0.883 | 0.867 | 0.300 | +0.192 … +0.408 | 3/3 | 3/3 |
| 96 KiB | 0.592 | 0.767 | 0.958 | 1.050 | 0.367 | +0.167 … +0.566 | 3/3 | 2/3 |
| 128 KiB | 0.650 | 0.900 | 1.267 | 1.208 | 0.617 | +0.358 … +0.875 | 3/3 | 3/3 |
| 192 KiB | 0.983 | 1.350 | 1.767 | 1.558 | 0.783 | +0.281 … +1.285 | 3/3 | 3/3 |
| 256 KiB | 1.217 | 1.767 | 2.158 | 2.083 | 0.942 | +0.063 … +1.821 | 3/3 | 3/3 |
| 384 KiB | 1.792 | 2.842 | 3.000 | 2.825 | 1.208 | -0.394 … +2.810 | 3/3 | 1/3 |
| 512 KiB | 2.417 | 3.733 | 3.892 | 3.667 | 1.475 | +0.863 … +2.087 | 3/3 | 2/3 |
| 1 MiB | 5.067 | 7.283 | 7.350 | 6.692 | 2.283 | +0.886 … +3.681 | 3/3 | 2/3 |

### Android UI thread and frames (latency mean / max, rAF median / max) · idle frame 14.0 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 1.33 | -0.00 / -0.00 | 14.00 / 15.00 |
| str | 16 KiB | parse | 1.20 | -0.00 / -0.00 | 14.00 / 15.00 |
| str | 16 KiB | fetch | 1.93 | -0.00 / -0.00 | 14.00 / 14.00 |
| str | 16 KiB | binary | 2.00 | -0.00 / -0.00 | 14.00 / 15.00 |
| str | 64 KiB | direct | 1.33 | -0.00 / -0.00 | 14.00 / 15.00 |
| str | 64 KiB | parse | 1.80 | -0.00 / -0.00 | 14.00 / 14.00 |
| str | 64 KiB | fetch | 2.73 | -0.00 / -0.00 | 14.00 / 15.00 |
| str | 64 KiB | binary | 2.20 | -0.00 / -0.00 | 14.00 / 15.00 |
| str | 256 KiB | direct | 2.00 | -0.00 / -0.00 | 14.00 / 15.00 |
| str | 256 KiB | parse | 3.47 | -0.00 / -0.00 | 14.00 / 14.00 |
| str | 256 KiB | fetch | 3.33 | -0.00 / -0.00 | 14.00 / 15.00 |
| str | 256 KiB | binary | 3.27 | -0.00 / -0.00 | 14.00 / 14.00 |
| str | 1 MiB | direct | 11.07 | -0.00 / -0.00 | 14.00 / 52.00 |
| str | 1 MiB | parse | 11.87 | -0.00 / -0.00 | 14.00 / 22.00 |
| str | 1 MiB | fetch | 8.87 | -0.00 / -0.00 | 14.00 / 14.00 |
| str | 1 MiB | binary | 7.73 | -0.00 / -0.00 | 14.00 / 14.00 |
| rows | 16 KiB | direct | 2.60 | -0.00 / -0.00 | 14.00 / 15.00 |
| rows | 16 KiB | parse | 1.47 | -0.00 / -0.00 | 14.00 / 15.00 |
| rows | 16 KiB | fetch | 1.87 | -0.00 / -0.00 | 14.00 / 15.00 |
| rows | 16 KiB | binary | 1.67 | -0.00 / -0.00 | 14.00 / 15.00 |
| rows | 64 KiB | direct | 8.27 | -0.00 / -0.00 | 14.00 / 15.00 |
| rows | 64 KiB | parse | 2.87 | -0.00 / -0.00 | 14.00 / 15.00 |
| rows | 64 KiB | fetch | 3.00 | -0.00 / -0.00 | 14.00 / 15.00 |
| rows | 64 KiB | binary | 2.80 | -0.00 / -0.00 | 14.00 / 14.00 |
| rows | 256 KiB | direct | 16.87 | -0.00 / -0.00 | 17.00 / 22.00 |
| rows | 256 KiB | parse | 7.13 | -0.00 / -0.00 | 14.00 / 15.00 |
| rows | 256 KiB | fetch | 5.53 | -0.00 / -0.00 | 14.00 / 14.00 |
| rows | 256 KiB | binary | 4.40 | -0.00 / -0.00 | 14.00 / 15.00 |
| rows | 1 MiB | direct | 93.00 | -0.00 / -0.00 | 95.00 / 98.00 |
| rows | 1 MiB | parse | 23.00 | -0.00 / -0.00 | 14.00 / 15.00 |
| rows | 1 MiB | fetch | 17.47 | -0.00 / -0.00 | 16.00 / 26.00 |
| rows | 1 MiB | binary | 12.33 | -0.00 / -0.00 | 14.00 / 17.00 |

## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)


### `str`

| Size | linux-4800h-debug-opt-full (2.52.3) | linux-4800h-release-full (2.52.3) |
|---|---:|---:|
| 8 KiB | 3/3 (0.225) | 3/3 (0.275) |
| 12 KiB | 3/3 (0.217) | 3/3 (0.233) |
| 16 KiB | 3/3 (0.217) | 3/3 (0.333) |
| 24 KiB | 2/3 (0.267) | 3/3 (0.383) |
| 32 KiB | 3/3 (0.267) | 3/3 (0.508) |
| 48 KiB | 3/3 (0.300) | 3/3 (0.367) |
| 64 KiB | 3/3 (0.308) | 3/3 (0.300) |
| 96 KiB | 3/3 (0.467) | 3/3 (0.367) |
| 128 KiB | 3/3 (0.567) | 3/3 (0.617) |
| 192 KiB | 3/3 (0.717) | 3/3 (0.783) |
| 256 KiB | 3/3 (1.075) | 3/3 (0.942) |
| 384 KiB | 3/3 (1.208) | 3/3 (1.208) |
| 512 KiB | 3/3 (1.292) | 3/3 (1.475) |
| 1 MiB | 3/3 (1.983) | 3/3 (2.283) |

### `rows`

| Size | linux-4800h-debug-opt-full (2.52.3) | linux-4800h-release-full (2.52.3) |
|---|---:|---:|
| 8 KiB | 2/3 (-0.000) | 3/3 (0.117) |
| 12 KiB | 0/3 (-0.133) | 1/3 (-0.058) |
| 16 KiB | 0/3 (-0.175) | 0/3 (-0.142) |
| 24 KiB | 0/3 (-0.350) | 0/3 (-0.408) |
| 32 KiB | 0/3 (-0.608) | 0/3 (-0.533) |
| 48 KiB | 0/3 (-1.067) | 0/3 (-1.000) |
| 64 KiB | 0/3 (-1.567) | 0/3 (-1.692) |
| 96 KiB | 0/3 (-2.725) | 0/3 (-2.892) |
| 128 KiB | 0/3 (-3.892) | 0/3 (-4.292) |
| 192 KiB | 0/3 (-6.550) | 0/3 (-6.950) |
| 256 KiB | 0/3 (-10.450) | 0/3 (-10.442) |
| 384 KiB | 0/3 (-16.933) | 0/3 (-17.467) |
| 512 KiB | 0/3 (-26.967) | 0/3 (-27.433) |
| 1 MiB | 0/3 (-77.433) | 0/3 (-78.383) |

## Per-call blocking at 32 and 64 KiB: long tasks, JS thread, frames and Android UI thread

Per call: largest gap between MessageChannel ticks on the JS thread, JS long tasks (PerformanceObserver, >= 50 ms), dropped frames (rAF) and longest Android main Looper message. With the CSS animation, 12 elements animate `left` and `background-color` on the main thread during the calls.

### Summary

Long tasks and dropped frames: affected calls / total, over 32 and 64 KiB and both shapes. The JS tick gap is the mean of the per-call maxima for `rows` at 64 KiB.

| Log | WebView | CSS animation | Long tasks direct | Long tasks fetch | Dropped frames direct | Dropped frames fetch | Mean largest JS tick gap for `rows` at 64 KiB, direct / fetch |
|---|---|---|---:|---:|---:|---:|---:|
| linux-4800h-debug-opt-lt | 2.52.3 | no | N/A | N/A | 0/240 | 0/240 | 4.32 / 1.08 |
| linux-4800h-debug-opt-ltanim | 2.52.3 | yes | N/A | N/A | 0/240 | 0/240 | 4.20 / 1.48 |
| linux-4800h-release-lt | 2.52.3 | no | N/A | N/A | 0/240 | 0/240 | 3.60 / 1.05 |
| linux-4800h-release-ltanim | 2.52.3 | yes | N/A | N/A | 0/240 | 0/240 | 3.37 / 1.33 |

### Detail

Mean / p95 / max in ms; long tasks and dropped frames as affected calls / total.

| Log | WebView | CSS animation | Idle JS tick gap mean / max | Shape | Size | Route | Largest JS tick gap | Long tasks | Dropped frames | Android Looper |
|---|---|---|---|---|---|---|---|---:|---:|---|
| linux-4800h-debug-opt-lt | 2.52.3 | no | 1.10 / 3.00 | str | 32 KiB | direct | 1.03 / 1.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-lt | 2.52.3 | no | 1.10 / 3.00 | str | 32 KiB | fetch | 1.03 / 1.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-lt | 2.52.3 | no | 1.10 / 3.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-lt | 2.52.3 | no | 1.10 / 3.00 | str | 64 KiB | fetch | 1.08 / 1.00 / 3.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-lt | 2.52.3 | no | 1.10 / 3.00 | rows | 32 KiB | direct | 2.72 / 4.00 / 5.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-lt | 2.52.3 | no | 1.10 / 3.00 | rows | 32 KiB | fetch | 1.08 / 2.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-lt | 2.52.3 | no | 1.10 / 3.00 | rows | 64 KiB | direct | 4.32 / 8.00 / 9.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-lt | 2.52.3 | no | 1.10 / 3.00 | rows | 64 KiB | fetch | 1.08 / 2.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-ltanim | 2.52.3 | yes | 1.05 / 2.00 | str | 32 KiB | direct | 1.17 / 2.00 / 3.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-ltanim | 2.52.3 | yes | 1.05 / 2.00 | str | 32 KiB | fetch | 1.38 / 2.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-ltanim | 2.52.3 | yes | 1.05 / 2.00 | str | 64 KiB | direct | 1.37 / 2.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-ltanim | 2.52.3 | yes | 1.05 / 2.00 | str | 64 KiB | fetch | 1.48 / 2.00 / 3.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-ltanim | 2.52.3 | yes | 1.05 / 2.00 | rows | 32 KiB | direct | 2.50 / 5.00 / 5.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-ltanim | 2.52.3 | yes | 1.05 / 2.00 | rows | 32 KiB | fetch | 1.30 / 2.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-ltanim | 2.52.3 | yes | 1.05 / 2.00 | rows | 64 KiB | direct | 4.20 / 9.00 / 9.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-debug-opt-ltanim | 2.52.3 | yes | 1.05 / 2.00 | rows | 64 KiB | fetch | 1.48 / 2.00 / 7.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-lt | 2.52.3 | no | 1.05 / 2.00 | str | 32 KiB | direct | 1.07 / 1.00 / 3.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-lt | 2.52.3 | no | 1.05 / 2.00 | str | 32 KiB | fetch | 1.02 / 1.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-lt | 2.52.3 | no | 1.05 / 2.00 | str | 64 KiB | direct | 1.03 / 1.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-lt | 2.52.3 | no | 1.05 / 2.00 | str | 64 KiB | fetch | 1.05 / 1.00 / 3.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-lt | 2.52.3 | no | 1.05 / 2.00 | rows | 32 KiB | direct | 2.40 / 4.00 / 7.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-lt | 2.52.3 | no | 1.05 / 2.00 | rows | 32 KiB | fetch | 1.03 / 1.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-lt | 2.52.3 | no | 1.05 / 2.00 | rows | 64 KiB | direct | 3.60 / 7.00 / 8.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-lt | 2.52.3 | no | 1.05 / 2.00 | rows | 64 KiB | fetch | 1.05 / 1.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-ltanim | 2.52.3 | yes | 1.10 / 2.00 | str | 32 KiB | direct | 1.12 / 2.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-ltanim | 2.52.3 | yes | 1.10 / 2.00 | str | 32 KiB | fetch | 1.32 / 2.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-ltanim | 2.52.3 | yes | 1.10 / 2.00 | str | 64 KiB | direct | 1.30 / 2.00 / 3.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-ltanim | 2.52.3 | yes | 1.10 / 2.00 | str | 64 KiB | fetch | 1.42 / 2.00 / 2.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-ltanim | 2.52.3 | yes | 1.10 / 2.00 | rows | 32 KiB | direct | 2.13 / 4.00 / 6.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-ltanim | 2.52.3 | yes | 1.10 / 2.00 | rows | 32 KiB | fetch | 1.30 / 2.00 / 3.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-ltanim | 2.52.3 | yes | 1.10 / 2.00 | rows | 64 KiB | direct | 3.37 / 6.00 / 8.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |
| linux-4800h-release-ltanim | 2.52.3 | yes | 1.10 / 2.00 | rows | 64 KiB | fetch | 1.33 / 2.00 / 3.00 | N/A | 0/60 | -0.00 / -0.00 / -0.00 |

## Calls spaced 6.5 s apart (`str`, mean of 6 calls)

The CORS preflight of the channel fetch is cached for 5 s, so spaced calls pay it again.

| Log | WebView | Size | direct | spaced fetch | back-to-back fetch | extra cost of spaced fetch |
|---|---|---|---:|---:|---:|---:|
| linux-4800h-debug-opt-full | 2.52.3 | 16 KiB | 2.33 | 5.50 | 0.56 | 4.94 |
| linux-4800h-debug-opt-full | 2.52.3 | 64 KiB | 2.67 | 3.50 | 0.81 | 2.69 |
| linux-4800h-release-full | 2.52.3 | 16 KiB | 3.00 | 3.33 | 0.68 | 2.65 |
| linux-4800h-release-full | 2.52.3 | 64 KiB | 2.17 | 3.33 | 0.88 | 2.45 |

## Candidate cuts over every environment

A case is one environment × shape × measured size where `8,192 ≤ n < cut` in bytes. Gain is the mean of the per-round means of the paired differences (fetch − route), and a route is faster only when its 95% interval excludes zero.

### `direct` vs `fetch` · environments: linux-4800h-debug-opt-full, linux-4800h-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 8 | 0.167 | -0.133 (linux-4800h-debug-opt-full/rows/12 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/rows/12 KiB, linux-4800h-debug-opt-full/str/12 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB |
| 32 KiB | 16 | 0.167 | -0.408 (linux-4800h-release-full/rows/24 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/rows/12 KiB, linux-4800h-debug-opt-full/rows/16 KiB, linux-4800h-debug-opt-full/rows/24 KiB, linux-4800h-debug-opt-full/str/12 KiB, linux-4800h-debug-opt-full/str/16 KiB, linux-4800h-debug-opt-full/str/24 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB, linux-4800h-release-full/rows/16 KiB, linux-4800h-release-full/rows/24 KiB |
| 64 KiB | 24 | 0.167 | -1.067 (linux-4800h-debug-opt-full/rows/48 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/rows/12 KiB, linux-4800h-debug-opt-full/rows/16 KiB, linux-4800h-debug-opt-full/rows/24 KiB, linux-4800h-debug-opt-full/rows/32 KiB, linux-4800h-debug-opt-full/rows/48 KiB, linux-4800h-debug-opt-full/str/12 KiB, linux-4800h-debug-opt-full/str/16 KiB, linux-4800h-debug-opt-full/str/24 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB, linux-4800h-release-full/rows/16 KiB, linux-4800h-release-full/rows/24 KiB, linux-4800h-release-full/rows/32 KiB, linux-4800h-release-full/rows/48 KiB, linux-4800h-release-full/str/32 KiB, linux-4800h-release-full/str/48 KiB |
| 128 KiB | 32 | 0.167 | -2.892 (linux-4800h-release-full/rows/96 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/rows/12 KiB, linux-4800h-debug-opt-full/rows/16 KiB, linux-4800h-debug-opt-full/rows/24 KiB, linux-4800h-debug-opt-full/rows/32 KiB, linux-4800h-debug-opt-full/rows/48 KiB, linux-4800h-debug-opt-full/rows/64 KiB, linux-4800h-debug-opt-full/rows/96 KiB, linux-4800h-debug-opt-full/str/12 KiB, linux-4800h-debug-opt-full/str/16 KiB, linux-4800h-debug-opt-full/str/24 KiB, linux-4800h-debug-opt-full/str/64 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB, linux-4800h-release-full/rows/16 KiB, linux-4800h-release-full/rows/24 KiB, linux-4800h-release-full/rows/32 KiB, linux-4800h-release-full/rows/48 KiB, linux-4800h-release-full/rows/64 KiB, linux-4800h-release-full/rows/96 KiB, linux-4800h-release-full/str/32 KiB, linux-4800h-release-full/str/48 KiB |
| 256 KiB | 40 | 0.167 | -6.950 (linux-4800h-release-full/rows/192 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/rows/12 KiB, linux-4800h-debug-opt-full/rows/16 KiB, linux-4800h-debug-opt-full/rows/24 KiB, linux-4800h-debug-opt-full/rows/32 KiB, linux-4800h-debug-opt-full/rows/48 KiB, linux-4800h-debug-opt-full/rows/64 KiB, linux-4800h-debug-opt-full/rows/96 KiB, linux-4800h-debug-opt-full/rows/128 KiB, linux-4800h-debug-opt-full/rows/192 KiB, linux-4800h-debug-opt-full/str/12 KiB, linux-4800h-debug-opt-full/str/16 KiB, linux-4800h-debug-opt-full/str/24 KiB, linux-4800h-debug-opt-full/str/64 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB, linux-4800h-release-full/rows/16 KiB, linux-4800h-release-full/rows/24 KiB, linux-4800h-release-full/rows/32 KiB, linux-4800h-release-full/rows/48 KiB, linux-4800h-release-full/rows/64 KiB, linux-4800h-release-full/rows/96 KiB, linux-4800h-release-full/rows/128 KiB, linux-4800h-release-full/rows/192 KiB, linux-4800h-release-full/str/32 KiB, linux-4800h-release-full/str/48 KiB |
| 512 KiB | 48 | 0.167 | -17.467 (linux-4800h-release-full/rows/384 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/rows/12 KiB, linux-4800h-debug-opt-full/rows/16 KiB, linux-4800h-debug-opt-full/rows/24 KiB, linux-4800h-debug-opt-full/rows/32 KiB, linux-4800h-debug-opt-full/rows/48 KiB, linux-4800h-debug-opt-full/rows/64 KiB, linux-4800h-debug-opt-full/rows/96 KiB, linux-4800h-debug-opt-full/rows/128 KiB, linux-4800h-debug-opt-full/rows/192 KiB, linux-4800h-debug-opt-full/rows/256 KiB, linux-4800h-debug-opt-full/rows/384 KiB, linux-4800h-debug-opt-full/str/12 KiB, linux-4800h-debug-opt-full/str/16 KiB, linux-4800h-debug-opt-full/str/24 KiB, linux-4800h-debug-opt-full/str/64 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB, linux-4800h-release-full/rows/16 KiB, linux-4800h-release-full/rows/24 KiB, linux-4800h-release-full/rows/32 KiB, linux-4800h-release-full/rows/48 KiB, linux-4800h-release-full/rows/64 KiB, linux-4800h-release-full/rows/96 KiB, linux-4800h-release-full/rows/128 KiB, linux-4800h-release-full/rows/192 KiB, linux-4800h-release-full/rows/256 KiB, linux-4800h-release-full/rows/384 KiB, linux-4800h-release-full/str/32 KiB, linux-4800h-release-full/str/48 KiB, linux-4800h-release-full/str/384 KiB |

### `parse` vs `fetch` · environments: linux-4800h-debug-opt-full, linux-4800h-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `parse` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 8 | 0.221 | 0.042 (linux-4800h-debug-opt-full/rows/8 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/str/8 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB |
| 32 KiB | 16 | 0.254 | 0.042 (linux-4800h-debug-opt-full/rows/8 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/rows/16 KiB, linux-4800h-debug-opt-full/rows/24 KiB, linux-4800h-debug-opt-full/str/8 KiB, linux-4800h-debug-opt-full/str/16 KiB, linux-4800h-debug-opt-full/str/24 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB, linux-4800h-release-full/rows/16 KiB, linux-4800h-release-full/rows/24 KiB |
| 64 KiB | 24 | 0.254 | -0.025 (linux-4800h-release-full/rows/48 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/rows/16 KiB, linux-4800h-debug-opt-full/rows/24 KiB, linux-4800h-debug-opt-full/rows/32 KiB, linux-4800h-debug-opt-full/rows/48 KiB, linux-4800h-debug-opt-full/str/8 KiB, linux-4800h-debug-opt-full/str/16 KiB, linux-4800h-debug-opt-full/str/24 KiB, linux-4800h-debug-opt-full/str/32 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB, linux-4800h-release-full/rows/16 KiB, linux-4800h-release-full/rows/24 KiB, linux-4800h-release-full/rows/32 KiB, linux-4800h-release-full/rows/48 KiB |
| 128 KiB | 32 | 0.250 | -0.842 (linux-4800h-release-full/rows/96 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/rows/16 KiB, linux-4800h-debug-opt-full/rows/24 KiB, linux-4800h-debug-opt-full/rows/32 KiB, linux-4800h-debug-opt-full/rows/48 KiB, linux-4800h-debug-opt-full/rows/64 KiB, linux-4800h-debug-opt-full/rows/96 KiB, linux-4800h-debug-opt-full/str/8 KiB, linux-4800h-debug-opt-full/str/16 KiB, linux-4800h-debug-opt-full/str/24 KiB, linux-4800h-debug-opt-full/str/32 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB, linux-4800h-release-full/rows/16 KiB, linux-4800h-release-full/rows/24 KiB, linux-4800h-release-full/rows/32 KiB, linux-4800h-release-full/rows/48 KiB, linux-4800h-release-full/rows/64 KiB, linux-4800h-release-full/rows/96 KiB, linux-4800h-release-full/str/64 KiB, linux-4800h-release-full/str/96 KiB |
| 256 KiB | 40 | 0.250 | -1.158 (linux-4800h-release-full/rows/192 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/rows/16 KiB, linux-4800h-debug-opt-full/rows/24 KiB, linux-4800h-debug-opt-full/rows/32 KiB, linux-4800h-debug-opt-full/rows/48 KiB, linux-4800h-debug-opt-full/rows/64 KiB, linux-4800h-debug-opt-full/rows/96 KiB, linux-4800h-debug-opt-full/rows/128 KiB, linux-4800h-debug-opt-full/rows/192 KiB, linux-4800h-debug-opt-full/str/8 KiB, linux-4800h-debug-opt-full/str/16 KiB, linux-4800h-debug-opt-full/str/24 KiB, linux-4800h-debug-opt-full/str/32 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB, linux-4800h-release-full/rows/16 KiB, linux-4800h-release-full/rows/24 KiB, linux-4800h-release-full/rows/32 KiB, linux-4800h-release-full/rows/48 KiB, linux-4800h-release-full/rows/64 KiB, linux-4800h-release-full/rows/96 KiB, linux-4800h-release-full/rows/128 KiB, linux-4800h-release-full/rows/192 KiB, linux-4800h-release-full/str/64 KiB, linux-4800h-release-full/str/96 KiB |
| 512 KiB | 48 | 0.237 | -2.467 (linux-4800h-debug-opt-full/rows/384 KiB) | linux-4800h-debug-opt-full/rows/8 KiB, linux-4800h-debug-opt-full/rows/16 KiB, linux-4800h-debug-opt-full/rows/24 KiB, linux-4800h-debug-opt-full/rows/32 KiB, linux-4800h-debug-opt-full/rows/48 KiB, linux-4800h-debug-opt-full/rows/64 KiB, linux-4800h-debug-opt-full/rows/96 KiB, linux-4800h-debug-opt-full/rows/128 KiB, linux-4800h-debug-opt-full/rows/192 KiB, linux-4800h-debug-opt-full/rows/256 KiB, linux-4800h-debug-opt-full/rows/384 KiB, linux-4800h-debug-opt-full/str/8 KiB, linux-4800h-debug-opt-full/str/16 KiB, linux-4800h-debug-opt-full/str/24 KiB, linux-4800h-debug-opt-full/str/32 KiB, linux-4800h-debug-opt-full/str/384 KiB, linux-4800h-release-full/rows/8 KiB, linux-4800h-release-full/rows/12 KiB, linux-4800h-release-full/rows/16 KiB, linux-4800h-release-full/rows/24 KiB, linux-4800h-release-full/rows/32 KiB, linux-4800h-release-full/rows/48 KiB, linux-4800h-release-full/rows/64 KiB, linux-4800h-release-full/rows/96 KiB, linux-4800h-release-full/rows/128 KiB, linux-4800h-release-full/rows/192 KiB, linux-4800h-release-full/rows/256 KiB, linux-4800h-release-full/rows/384 KiB, linux-4800h-release-full/str/64 KiB, linux-4800h-release-full/str/96 KiB, linux-4800h-release-full/str/256 KiB, linux-4800h-release-full/str/384 KiB |
