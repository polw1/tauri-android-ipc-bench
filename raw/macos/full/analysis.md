## Environments

| Log | macOS host | Architecture | Profile | WKWebView | End | Latency rounds |
|---|---|---|---|---|---|---:|
| mac-m1-debug-opt-full | macOS-15.7.4-arm64-arm-64bit | aarch64 | debug-opt | 20621.3.11.11.3 | DONE | 3 |
| mac-m1-debug-opt-lt | macOS-15.7.4-arm64-arm-64bit | aarch64 | debug-opt | 20621.3.11.11.3 | DONE | 0 |
| mac-m1-debug-opt-ltanim | macOS-15.7.4-arm64-arm-64bit | aarch64 | debug-opt | 20621.3.11.11.3 | DONE | 0 |
| mac-m1-release-full | macOS-15.7.4-arm64-arm-64bit | aarch64 | release | 20621.3.11.11.3 | DONE | 3 |
| mac-m1-release-lt | macOS-15.7.4-arm64-arm-64bit | aarch64 | release | 20621.3.11.11.3 | DONE | 0 |
| mac-m1-release-ltanim | macOS-15.7.4-arm64-arm-64bit | aarch64 | release | 20621.3.11.11.3 | DONE | 0 |

WebKit rounds `performance.now()` to 1 ms. Latencies are means of the per-round means, and the paired difference carries a 95% t-interval over rounds. A route counts as faster only when that interval excludes zero. Frame, JS-gap and spaced-call columns use the mean where they say so.


## mac-m1-debug-opt-full · WebView 20621.3.11.11.3


### `rows` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.417 | 0.483 | 0.492 | 0.517 | 0.075 | +0.013 … +0.137 | 3/3 | 2/3 |
| 12 KiB | 0.500 | 0.367 | 0.575 | 0.508 | 0.075 | -0.089 … +0.239 | 2/3 | 3/3 |
| 16 KiB | 0.667 | 0.433 | 0.583 | 0.533 | -0.083 | -0.240 … +0.073 | 0/3 | 3/3 |
| 24 KiB | 0.875 | 0.492 | 0.550 | 0.542 | -0.325 | -0.325 … -0.325 | 0/3 | 2/3 |
| 32 KiB | 1.067 | 0.675 | 0.583 | 0.633 | -0.483 | -0.627 … -0.340 | 0/3 | 0/3 |
| 48 KiB | 1.567 | 0.808 | 0.683 | 0.633 | -0.883 | -1.101 … -0.665 | 0/3 | 0/3 |
| 64 KiB | 2.092 | 1.050 | 0.800 | 0.675 | -1.292 | -1.421 … -1.162 | 0/3 | 0/3 |
| 96 KiB | 3.033 | 1.408 | 0.942 | 0.758 | -2.092 | -2.221 … -1.962 | 0/3 | 0/3 |
| 128 KiB | 4.150 | 1.867 | 1.142 | 0.875 | -3.008 | -3.198 … -2.819 | 0/3 | 0/3 |
| 192 KiB | 6.500 | 2.658 | 1.475 | 1.142 | -5.025 | -5.413 … -4.637 | 0/3 | 0/3 |
| 256 KiB | 9.542 | 3.583 | 1.750 | 1.375 | -7.792 | -8.171 … -7.412 | 0/3 | 0/3 |
| 384 KiB | 16.075 | 5.200 | 2.408 | 1.717 | -13.667 | -13.885 … -13.449 | 0/3 | 0/3 |
| 512 KiB | 25.408 | 6.867 | 3.092 | 2.342 | -22.317 | -23.788 … -20.845 | 0/3 | 0/3 |
| 1 MiB | 75.642 | 13.350 | 5.567 | 3.883 | -70.075 | -70.199 … -69.951 | 0/3 | 0/3 |

### `str` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.242 | 0.200 | 0.450 | 0.567 | 0.208 | +0.052 … +0.365 | 3/3 | 3/3 |
| 12 KiB | 0.225 | 0.275 | 0.475 | 0.542 | 0.250 | -0.021 … +0.521 | 3/3 | 3/3 |
| 16 KiB | 0.325 | 0.267 | 0.458 | 0.517 | 0.133 | -0.056 … +0.323 | 3/3 | 3/3 |
| 24 KiB | 0.300 | 0.250 | 0.558 | 0.450 | 0.258 | +0.115 … +0.402 | 3/3 | 3/3 |
| 32 KiB | 0.267 | 0.350 | 0.517 | 0.508 | 0.250 | -0.398 … +0.898 | 3/3 | 3/3 |
| 48 KiB | 0.358 | 0.350 | 0.550 | 0.433 | 0.192 | -0.059 … +0.443 | 3/3 | 3/3 |
| 64 KiB | 0.342 | 0.442 | 0.575 | 0.508 | 0.233 | +0.090 … +0.377 | 3/3 | 3/3 |
| 96 KiB | 0.475 | 0.508 | 0.575 | 0.517 | 0.100 | -0.185 … +0.385 | 2/3 | 3/3 |
| 128 KiB | 0.475 | 0.583 | 0.650 | 0.475 | 0.175 | -0.497 … +0.847 | 2/3 | 2/3 |
| 192 KiB | 0.617 | 0.725 | 0.592 | 0.633 | -0.025 | -0.189 … +0.139 | 1/3 | 0/3 |
| 256 KiB | 0.783 | 0.975 | 0.708 | 0.658 | -0.075 | -0.323 … +0.173 | 1/3 | 0/3 |
| 384 KiB | 1.033 | 1.325 | 0.800 | 0.658 | -0.233 | -0.328 … -0.138 | 0/3 | 0/3 |
| 512 KiB | 1.308 | 1.792 | 0.900 | 0.783 | -0.408 | -0.503 … -0.313 | 0/3 | 0/3 |
| 1 MiB | 2.567 | 3.333 | 1.342 | 1.092 | -1.225 | -1.613 … -0.837 | 0/3 | 0/3 |

### WKWebView frames (latency mean / max, rAF median / max) · idle frame 17.0 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 2.20 | N/A | 17.00 / 19.00 |
| str | 16 KiB | parse | 2.80 | N/A | 17.00 / 19.00 |
| str | 16 KiB | fetch | 3.33 | N/A | 17.00 / 17.00 |
| str | 16 KiB | binary | 3.20 | N/A | 17.00 / 18.00 |
| str | 64 KiB | direct | 2.60 | N/A | 16.00 / 17.00 |
| str | 64 KiB | parse | 3.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | fetch | 3.73 | N/A | 17.00 / 17.00 |
| str | 64 KiB | binary | 3.73 | N/A | 17.00 / 19.00 |
| str | 256 KiB | direct | 4.07 | N/A | 17.00 / 19.00 |
| str | 256 KiB | parse | 5.27 | N/A | 17.00 / 17.00 |
| str | 256 KiB | fetch | 3.87 | N/A | 17.00 / 19.00 |
| str | 256 KiB | binary | 3.80 | N/A | 17.00 / 18.00 |
| str | 1 MiB | direct | 8.33 | N/A | 17.00 / 18.00 |
| str | 1 MiB | parse | 10.73 | N/A | 16.00 / 19.00 |
| str | 1 MiB | fetch | 4.40 | N/A | 17.00 / 18.00 |
| str | 1 MiB | binary | 4.40 | N/A | 17.00 / 19.00 |
| rows | 16 KiB | direct | 3.87 | N/A | 17.00 / 18.00 |
| rows | 16 KiB | parse | 2.80 | N/A | 17.00 / 19.00 |
| rows | 16 KiB | fetch | 3.60 | N/A | 17.00 / 18.00 |
| rows | 16 KiB | binary | 3.93 | N/A | 17.00 / 18.00 |
| rows | 64 KiB | direct | 9.07 | N/A | 17.00 / 18.00 |
| rows | 64 KiB | parse | 4.27 | N/A | 17.00 / 19.00 |
| rows | 64 KiB | fetch | 4.00 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | binary | 4.07 | N/A | 17.00 / 18.00 |
| rows | 256 KiB | direct | 23.53 | N/A | 24.00 / 27.00 |
| rows | 256 KiB | parse | 7.67 | N/A | 16.00 / 18.00 |
| rows | 256 KiB | fetch | 4.40 | N/A | 17.00 / 18.00 |
| rows | 256 KiB | binary | 3.53 | N/A | 17.00 / 17.00 |
| rows | 1 MiB | direct | 81.80 | N/A | 82.00 / 85.00 |
| rows | 1 MiB | parse | 14.07 | N/A | 14.00 / 19.00 |
| rows | 1 MiB | fetch | 6.20 | N/A | 17.00 / 18.00 |
| rows | 1 MiB | binary | 4.93 | N/A | 16.00 / 17.00 |

## mac-m1-release-full · WebView 20621.3.11.11.3


### `rows` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.450 | 0.492 | 0.508 | 0.517 | 0.058 | -0.141 … +0.258 | 2/3 | 1/3 |
| 12 KiB | 0.533 | 0.375 | 0.500 | 0.558 | -0.033 | -0.105 … +0.038 | 0/3 | 3/3 |
| 16 KiB | 0.642 | 0.450 | 0.525 | 0.567 | -0.117 | -0.296 … +0.063 | 0/3 | 3/3 |
| 24 KiB | 0.900 | 0.592 | 0.650 | 0.617 | -0.250 | -0.358 … -0.142 | 0/3 | 3/3 |
| 32 KiB | 1.050 | 0.717 | 0.692 | 0.617 | -0.358 | -0.677 … -0.040 | 0/3 | 0/3 |
| 48 KiB | 1.558 | 0.858 | 0.717 | 0.617 | -0.842 | -0.971 … -0.712 | 0/3 | 0/3 |
| 64 KiB | 2.025 | 1.025 | 0.817 | 0.650 | -1.208 | -1.488 … -0.928 | 0/3 | 0/3 |
| 96 KiB | 3.075 | 1.458 | 1.042 | 0.767 | -2.033 | -2.233 … -1.834 | 0/3 | 0/3 |
| 128 KiB | 4.200 | 1.875 | 1.167 | 0.958 | -3.033 | -3.386 … -2.680 | 0/3 | 0/3 |
| 192 KiB | 6.533 | 2.717 | 1.417 | 1.200 | -5.117 | -5.246 … -4.987 | 0/3 | 0/3 |
| 256 KiB | 9.500 | 3.508 | 1.742 | 1.375 | -7.758 | -7.915 … -7.602 | 0/3 | 0/3 |
| 384 KiB | 16.025 | 5.175 | 2.408 | 1.742 | -13.617 | -14.053 … -13.180 | 0/3 | 0/3 |
| 512 KiB | 25.000 | 6.850 | 3.083 | 2.217 | -21.917 | -22.168 … -21.666 | 0/3 | 0/3 |
| 1 MiB | 76.158 | 13.375 | 5.683 | 3.900 | -70.475 | -71.713 … -69.237 | 0/3 | 0/3 |

### `str` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.308 | 0.267 | 0.500 | 0.492 | 0.192 | -0.088 … +0.472 | 3/3 | 3/3 |
| 12 KiB | 0.167 | 0.233 | 0.508 | 0.517 | 0.342 | +0.185 … +0.498 | 3/3 | 3/3 |
| 16 KiB | 0.225 | 0.317 | 0.633 | 0.375 | 0.408 | +0.190 … +0.626 | 3/3 | 3/3 |
| 24 KiB | 0.167 | 0.275 | 0.475 | 0.700 | 0.308 | +0.213 … +0.403 | 3/3 | 3/3 |
| 32 KiB | 0.317 | 0.350 | 0.558 | 0.450 | 0.242 | +0.024 … +0.460 | 3/3 | 3/3 |
| 48 KiB | 0.392 | 0.358 | 0.517 | 0.558 | 0.125 | -0.039 … +0.289 | 3/3 | 3/3 |
| 64 KiB | 0.367 | 0.375 | 0.525 | 0.542 | 0.158 | +0.002 … +0.315 | 3/3 | 3/3 |
| 96 KiB | 0.500 | 0.483 | 0.533 | 0.542 | 0.033 | -0.110 … +0.177 | 1/3 | 3/3 |
| 128 KiB | 0.558 | 0.550 | 0.608 | 0.550 | 0.050 | -0.198 … +0.298 | 2/3 | 2/3 |
| 192 KiB | 0.633 | 0.808 | 0.675 | 0.583 | 0.042 | -0.441 … +0.524 | 2/3 | 1/3 |
| 256 KiB | 0.742 | 0.942 | 0.708 | 0.575 | -0.033 | -0.128 … +0.062 | 0/3 | 0/3 |
| 384 KiB | 1.025 | 1.367 | 0.817 | 0.700 | -0.208 | -0.244 … -0.172 | 0/3 | 0/3 |
| 512 KiB | 1.292 | 1.717 | 0.867 | 0.800 | -0.425 | -0.589 … -0.261 | 0/3 | 0/3 |
| 1 MiB | 2.367 | 3.367 | 1.325 | 1.000 | -1.042 | -1.416 … -0.667 | 0/3 | 0/3 |

### WKWebView frames (latency mean / max, rAF median / max) · idle frame 17.0 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 1.93 | N/A | 17.00 / 19.00 |
| str | 16 KiB | parse | 1.93 | N/A | 17.00 / 17.00 |
| str | 16 KiB | fetch | 3.07 | N/A | 17.00 / 18.00 |
| str | 16 KiB | binary | 3.00 | N/A | 17.00 / 17.00 |
| str | 64 KiB | direct | 2.33 | N/A | 17.00 / 18.00 |
| str | 64 KiB | parse | 2.73 | N/A | 17.00 / 18.00 |
| str | 64 KiB | fetch | 3.20 | N/A | 17.00 / 18.00 |
| str | 64 KiB | binary | 3.13 | N/A | 17.00 / 18.00 |
| str | 256 KiB | direct | 4.07 | N/A | 17.00 / 19.00 |
| str | 256 KiB | parse | 4.53 | N/A | 17.00 / 19.00 |
| str | 256 KiB | fetch | 3.53 | N/A | 17.00 / 18.00 |
| str | 256 KiB | binary | 3.47 | N/A | 17.00 / 18.00 |
| str | 1 MiB | direct | 8.53 | N/A | 17.00 / 19.00 |
| str | 1 MiB | parse | 10.67 | N/A | 16.00 / 17.00 |
| str | 1 MiB | fetch | 4.33 | N/A | 16.00 / 17.00 |
| str | 1 MiB | binary | 4.07 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | direct | 3.93 | N/A | 17.00 / 19.00 |
| rows | 16 KiB | parse | 2.73 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | fetch | 3.20 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | binary | 3.40 | N/A | 17.00 / 18.00 |
| rows | 64 KiB | direct | 9.27 | N/A | 17.00 / 18.00 |
| rows | 64 KiB | parse | 4.00 | N/A | 16.00 / 17.00 |
| rows | 64 KiB | fetch | 3.67 | N/A | 17.00 / 18.00 |
| rows | 64 KiB | binary | 3.60 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | direct | 23.47 | N/A | 23.00 / 27.00 |
| rows | 256 KiB | parse | 8.00 | N/A | 17.00 / 19.00 |
| rows | 256 KiB | fetch | 4.13 | N/A | 17.00 / 19.00 |
| rows | 256 KiB | binary | 4.00 | N/A | 17.00 / 18.00 |
| rows | 1 MiB | direct | 81.73 | N/A | 82.00 / 85.00 |
| rows | 1 MiB | parse | 14.07 | N/A | 14.00 / 19.00 |
| rows | 1 MiB | fetch | 6.07 | N/A | 17.00 / 18.00 |
| rows | 1 MiB | binary | 5.40 | N/A | 17.00 / 17.00 |

## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)


### `str`

| Size | mac-m1-debug-opt-full (20621.3.11.11.3) | mac-m1-release-full (20621.3.11.11.3) |
|---|---:|---:|
| 8 KiB | 3/3 (0.208) | 3/3 (0.192) |
| 12 KiB | 3/3 (0.250) | 3/3 (0.342) |
| 16 KiB | 3/3 (0.133) | 3/3 (0.408) |
| 24 KiB | 3/3 (0.258) | 3/3 (0.308) |
| 32 KiB | 3/3 (0.250) | 3/3 (0.242) |
| 48 KiB | 3/3 (0.192) | 3/3 (0.125) |
| 64 KiB | 3/3 (0.233) | 3/3 (0.158) |
| 96 KiB | 2/3 (0.100) | 1/3 (0.033) |
| 128 KiB | 2/3 (0.175) | 2/3 (0.050) |
| 192 KiB | 1/3 (-0.025) | 2/3 (0.042) |
| 256 KiB | 1/3 (-0.075) | 0/3 (-0.033) |
| 384 KiB | 0/3 (-0.233) | 0/3 (-0.208) |
| 512 KiB | 0/3 (-0.408) | 0/3 (-0.425) |
| 1 MiB | 0/3 (-1.225) | 0/3 (-1.042) |

### `rows`

| Size | mac-m1-debug-opt-full (20621.3.11.11.3) | mac-m1-release-full (20621.3.11.11.3) |
|---|---:|---:|
| 8 KiB | 3/3 (0.075) | 2/3 (0.058) |
| 12 KiB | 2/3 (0.075) | 0/3 (-0.033) |
| 16 KiB | 0/3 (-0.083) | 0/3 (-0.117) |
| 24 KiB | 0/3 (-0.325) | 0/3 (-0.250) |
| 32 KiB | 0/3 (-0.483) | 0/3 (-0.358) |
| 48 KiB | 0/3 (-0.883) | 0/3 (-0.842) |
| 64 KiB | 0/3 (-1.292) | 0/3 (-1.208) |
| 96 KiB | 0/3 (-2.092) | 0/3 (-2.033) |
| 128 KiB | 0/3 (-3.008) | 0/3 (-3.033) |
| 192 KiB | 0/3 (-5.025) | 0/3 (-5.117) |
| 256 KiB | 0/3 (-7.792) | 0/3 (-7.758) |
| 384 KiB | 0/3 (-13.667) | 0/3 (-13.617) |
| 512 KiB | 0/3 (-22.317) | 0/3 (-21.917) |
| 1 MiB | 0/3 (-70.075) | 0/3 (-70.475) |

## WKWebView per-call blocking at 32 and 64 KiB

Android Looper timing is unavailable on macOS. The frame and JS measurements cover the WebView renderer.

Per call: largest gap between MessageChannel ticks on the JS thread, JS long tasks (PerformanceObserver, >= 50 ms), and dropped frames (rAF). With the CSS animation, 12 elements animate `left` and `background-color` on the main thread during the calls.

### Summary

Long tasks and dropped frames: affected calls / total, over 32 and 64 KiB and both shapes. The JS tick gap is the mean of the per-call maxima for `rows` at 64 KiB.

| Log | WebView | CSS animation | Long tasks direct | Long tasks fetch | Dropped frames direct | Dropped frames fetch | Mean largest JS tick gap for `rows` at 64 KiB, direct / fetch |
|---|---|---|---:|---:|---:|---:|---:|
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | N/A | N/A | 0/240 | 0/240 | 1.52 / 1.00 |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | N/A | N/A | 0/240 | 0/240 | 1.57 / 1.02 |
| mac-m1-release-lt | 20621.3.11.11.3 | no | N/A | N/A | 0/240 | 0/240 | 1.55 / 1.00 |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | N/A | N/A | 0/240 | 0/240 | 1.65 / 1.00 |

### Detail

Mean / p95 / max in ms; long tasks and dropped frames as affected calls / total.

| Log | WebView | CSS animation | Idle JS tick gap mean / max | Shape | Size | Route | Largest JS tick gap | Long tasks | Dropped frames | Android Looper |
|---|---|---|---|---|---|---|---|---:|---:|---|
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | str | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | rows | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | rows | 64 KiB | direct | 1.52 / 2.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | str | 32 KiB | direct | 1.02 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | rows | 32 KiB | direct | 1.03 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | rows | 64 KiB | direct | 1.57 / 2.00 / 3.00 | N/A | 0/60 | N/A |
| mac-m1-debug-opt-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | rows | 64 KiB | fetch | 1.02 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | str | 32 KiB | direct | 1.02 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | rows | 32 KiB | direct | 1.02 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | rows | 64 KiB | direct | 1.55 / 2.00 / 3.00 | N/A | 0/60 | N/A |
| mac-m1-release-lt | 20621.3.11.11.3 | no | 1.05 / 2.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | str | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | str | 32 KiB | fetch | 1.02 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | rows | 32 KiB | direct | 1.02 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | rows | 64 KiB | direct | 1.65 / 2.00 / 3.00 | N/A | 0/60 | N/A |
| mac-m1-release-ltanim | 20621.3.11.11.3 | yes | 1.05 / 2.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |

## Calls spaced 6.5 s apart (`str`, mean of 6 calls)

| Log | WebView | Size | direct | spaced fetch | back-to-back fetch | extra cost of spaced fetch |
|---|---|---|---:|---:|---:|---:|
| mac-m1-debug-opt-full | 20621.3.11.11.3 | 16 KiB | 3.00 | 4.33 | 0.46 | 3.87 |
| mac-m1-debug-opt-full | 20621.3.11.11.3 | 64 KiB | 3.67 | 4.50 | 0.57 | 3.92 |
| mac-m1-release-full | 20621.3.11.11.3 | 16 KiB | 3.33 | 4.33 | 0.63 | 3.70 |
| mac-m1-release-full | 20621.3.11.11.3 | 64 KiB | 4.17 | 4.67 | 0.53 | 4.14 |

## Candidate cuts by build

A case is one environment × shape × measured size where `8,192 ≤ n < cut` in bytes. Gain is the mean of the per-round means of the paired differences (fetch − route), and a route is faster only when its 95% interval excludes zero.

## Candidate cuts · mac-m1-debug-opt-full

### `direct` vs `fetch` · environments: mac-m1-debug-opt-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.142 | 0.075 (mac-m1-debug-opt-full/rows/8 KiB) | mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/str/12 KiB |
| 32 KiB | 8 | 0.104 | -0.325 (mac-m1-debug-opt-full/rows/24 KiB) | mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/rows/16 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB |
| 64 KiB | 12 | 0.104 | -0.883 (mac-m1-debug-opt-full/rows/48 KiB) | mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/rows/16 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/32 KiB, mac-m1-debug-opt-full/str/48 KiB |
| 128 KiB | 16 | 0.087 | -2.092 (mac-m1-debug-opt-full/rows/96 KiB) | mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/rows/16 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/32 KiB, mac-m1-debug-opt-full/str/48 KiB, mac-m1-debug-opt-full/str/96 KiB |
| 256 KiB | 20 | 0.075 | -5.025 (mac-m1-debug-opt-full/rows/192 KiB) | mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/rows/16 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/rows/128 KiB, mac-m1-debug-opt-full/rows/192 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/32 KiB, mac-m1-debug-opt-full/str/48 KiB, mac-m1-debug-opt-full/str/96 KiB, mac-m1-debug-opt-full/str/128 KiB, mac-m1-debug-opt-full/str/192 KiB |
| 512 KiB | 24 | -0.050 | -13.667 (mac-m1-debug-opt-full/rows/384 KiB) | mac-m1-debug-opt-full/rows/12 KiB, mac-m1-debug-opt-full/rows/16 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/rows/128 KiB, mac-m1-debug-opt-full/rows/192 KiB, mac-m1-debug-opt-full/rows/256 KiB, mac-m1-debug-opt-full/rows/384 KiB, mac-m1-debug-opt-full/str/12 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/32 KiB, mac-m1-debug-opt-full/str/48 KiB, mac-m1-debug-opt-full/str/96 KiB, mac-m1-debug-opt-full/str/128 KiB, mac-m1-debug-opt-full/str/192 KiB, mac-m1-debug-opt-full/str/256 KiB, mac-m1-debug-opt-full/str/384 KiB |

### `parse` vs `fetch` · environments: mac-m1-debug-opt-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `parse` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.204 | 0.008 (mac-m1-debug-opt-full/rows/8 KiB) | mac-m1-debug-opt-full/rows/8 KiB |
| 32 KiB | 8 | 0.196 | 0.008 (mac-m1-debug-opt-full/rows/8 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/str/16 KiB |
| 64 KiB | 12 | 0.179 | -0.125 (mac-m1-debug-opt-full/rows/48 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/32 KiB |
| 128 KiB | 16 | 0.142 | -0.467 (mac-m1-debug-opt-full/rows/96 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/32 KiB, mac-m1-debug-opt-full/str/64 KiB |
| 256 KiB | 20 | 0.067 | -1.183 (mac-m1-debug-opt-full/rows/192 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/rows/128 KiB, mac-m1-debug-opt-full/rows/192 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/32 KiB, mac-m1-debug-opt-full/str/64 KiB, mac-m1-debug-opt-full/str/128 KiB, mac-m1-debug-opt-full/str/192 KiB |
| 512 KiB | 24 | 0.033 | -2.792 (mac-m1-debug-opt-full/rows/384 KiB) | mac-m1-debug-opt-full/rows/8 KiB, mac-m1-debug-opt-full/rows/24 KiB, mac-m1-debug-opt-full/rows/32 KiB, mac-m1-debug-opt-full/rows/48 KiB, mac-m1-debug-opt-full/rows/64 KiB, mac-m1-debug-opt-full/rows/96 KiB, mac-m1-debug-opt-full/rows/128 KiB, mac-m1-debug-opt-full/rows/192 KiB, mac-m1-debug-opt-full/rows/256 KiB, mac-m1-debug-opt-full/rows/384 KiB, mac-m1-debug-opt-full/str/16 KiB, mac-m1-debug-opt-full/str/32 KiB, mac-m1-debug-opt-full/str/64 KiB, mac-m1-debug-opt-full/str/128 KiB, mac-m1-debug-opt-full/str/192 KiB, mac-m1-debug-opt-full/str/256 KiB, mac-m1-debug-opt-full/str/384 KiB |

## Candidate cuts · mac-m1-release-full

### `direct` vs `fetch` · environments: mac-m1-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.125 | -0.033 (mac-m1-release-full/rows/12 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/12 KiB, mac-m1-release-full/str/8 KiB |
| 32 KiB | 8 | 0.125 | -0.250 (mac-m1-release-full/rows/24 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/12 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/str/8 KiB |
| 64 KiB | 12 | 0.092 | -0.842 (mac-m1-release-full/rows/48 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/12 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/str/8 KiB, mac-m1-release-full/str/48 KiB |
| 128 KiB | 16 | 0.046 | -2.033 (mac-m1-release-full/rows/96 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/12 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/str/8 KiB, mac-m1-release-full/str/48 KiB, mac-m1-release-full/str/96 KiB |
| 256 KiB | 20 | 0.038 | -5.117 (mac-m1-release-full/rows/192 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/12 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/rows/128 KiB, mac-m1-release-full/rows/192 KiB, mac-m1-release-full/str/8 KiB, mac-m1-release-full/str/48 KiB, mac-m1-release-full/str/96 KiB, mac-m1-release-full/str/128 KiB, mac-m1-release-full/str/192 KiB |
| 512 KiB | 24 | -0.033 | -13.617 (mac-m1-release-full/rows/384 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/12 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/24 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/rows/128 KiB, mac-m1-release-full/rows/192 KiB, mac-m1-release-full/rows/256 KiB, mac-m1-release-full/rows/384 KiB, mac-m1-release-full/str/8 KiB, mac-m1-release-full/str/48 KiB, mac-m1-release-full/str/96 KiB, mac-m1-release-full/str/128 KiB, mac-m1-release-full/str/192 KiB, mac-m1-release-full/str/256 KiB, mac-m1-release-full/str/384 KiB |

### `parse` vs `fetch` · environments: mac-m1-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `parse` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.179 | 0.017 (mac-m1-release-full/rows/8 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/str/12 KiB |
| 32 KiB | 8 | 0.162 | 0.017 (mac-m1-release-full/rows/8 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/str/12 KiB, mac-m1-release-full/str/24 KiB |
| 64 KiB | 12 | 0.142 | -0.142 (mac-m1-release-full/rows/48 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/str/12 KiB, mac-m1-release-full/str/24 KiB |
| 128 KiB | 16 | 0.100 | -0.417 (mac-m1-release-full/rows/96 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/str/12 KiB, mac-m1-release-full/str/24 KiB, mac-m1-release-full/str/96 KiB |
| 256 KiB | 20 | 0.058 | -1.300 (mac-m1-release-full/rows/192 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/rows/128 KiB, mac-m1-release-full/rows/192 KiB, mac-m1-release-full/str/12 KiB, mac-m1-release-full/str/24 KiB, mac-m1-release-full/str/96 KiB, mac-m1-release-full/str/128 KiB, mac-m1-release-full/str/192 KiB |
| 512 KiB | 24 | 0.033 | -2.767 (mac-m1-release-full/rows/384 KiB) | mac-m1-release-full/rows/8 KiB, mac-m1-release-full/rows/16 KiB, mac-m1-release-full/rows/32 KiB, mac-m1-release-full/rows/48 KiB, mac-m1-release-full/rows/64 KiB, mac-m1-release-full/rows/96 KiB, mac-m1-release-full/rows/128 KiB, mac-m1-release-full/rows/192 KiB, mac-m1-release-full/rows/256 KiB, mac-m1-release-full/rows/384 KiB, mac-m1-release-full/str/12 KiB, mac-m1-release-full/str/24 KiB, mac-m1-release-full/str/96 KiB, mac-m1-release-full/str/128 KiB, mac-m1-release-full/str/192 KiB, mac-m1-release-full/str/256 KiB, mac-m1-release-full/str/384 KiB |
