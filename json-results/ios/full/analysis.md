## Environments

| Log | iOS host | Architecture | Profile | WKWebView | End | Latency rounds |
|---|---|---|---|---|---|---:|
| iphone15promax-debug-opt-full | iPhone 15 Pro Max 26.6.1 | aarch64 | debug-opt | 8624.5.1.10.3 | DONE | 3 |
| iphone15promax-debug-opt-lt | iPhone 15 Pro Max 26.6.1 | aarch64 | debug-opt | 8624.5.1.10.3 | DONE | 0 |
| iphone15promax-debug-opt-ltanim | iPhone 15 Pro Max 26.6.1 | aarch64 | debug-opt | 8624.5.1.10.3 | DONE | 0 |
| iphone15promax-release-full | iPhone 15 Pro Max 26.6.1 | aarch64 | release | 8624.5.1.10.3 | DONE | 3 |
| iphone15promax-release-lt | iPhone 15 Pro Max 26.6.1 | aarch64 | release | 8624.5.1.10.3 | DONE | 0 |
| iphone15promax-release-ltanim | iPhone 15 Pro Max 26.6.1 | aarch64 | release | 8624.5.1.10.3 | DONE | 0 |

WebKit rounds `performance.now()` to 1 ms. Latencies are means of the per-round means, and the paired difference carries a 95% t-interval over rounds. A route counts as faster only when that interval excludes zero. Frame, JS-gap and spaced-call columns use the mean where they say so.


## iphone15promax-debug-opt-full · WebView 8624.5.1.10.3


### `rows` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.375 | 0.325 | 0.417 | 0.483 | 0.042 | -0.088 … +0.171 | 2/3 | 2/3 |
| 12 KiB | 0.483 | 0.392 | 0.450 | 0.408 | -0.033 | -0.474 … +0.407 | 1/3 | 1/3 |
| 16 KiB | 0.442 | 0.367 | 0.383 | 0.558 | -0.058 | -0.276 … +0.160 | 1/3 | 2/3 |
| 24 KiB | 0.750 | 0.483 | 0.508 | 0.558 | -0.242 | -0.398 … -0.085 | 0/3 | 2/3 |
| 32 KiB | 0.908 | 0.600 | 0.892 | 0.600 | -0.017 | -1.171 … +1.138 | 1/3 | 1/3 |
| 48 KiB | 1.333 | 0.817 | 0.617 | 0.550 | -0.717 | -0.975 … -0.458 | 0/3 | 0/3 |
| 64 KiB | 1.717 | 1.017 | 0.658 | 0.650 | -1.058 | -1.495 … -0.622 | 0/3 | 0/3 |
| 96 KiB | 2.575 | 1.375 | 0.825 | 0.708 | -1.750 | -2.404 … -1.096 | 0/3 | 0/3 |
| 128 KiB | 3.433 | 2.067 | 1.050 | 0.825 | -2.383 | -2.736 … -2.030 | 0/3 | 0/3 |
| 192 KiB | 5.175 | 2.500 | 1.350 | 0.925 | -3.825 | -4.825 … -2.825 | 0/3 | 0/3 |
| 256 KiB | 7.600 | 3.275 | 1.608 | 1.200 | -5.992 | -6.966 … -5.017 | 0/3 | 0/3 |
| 384 KiB | 12.908 | 5.025 | 2.383 | 1.700 | -10.525 | -13.046 … -8.004 | 0/3 | 0/3 |
| 512 KiB | 19.942 | 6.625 | 3.208 | 2.067 | -16.733 | -20.493 … -12.974 | 0/3 | 0/3 |
| 1 MiB | 57.467 | 12.900 | 5.317 | 3.917 | -52.150 | -53.668 … -50.632 | 0/3 | 0/3 |

### `str` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.292 | 0.358 | 0.575 | 0.517 | 0.283 | +0.065 … +0.501 | 3/3 | 3/3 |
| 12 KiB | 0.233 | 0.267 | 0.483 | 0.450 | 0.250 | +0.086 … +0.414 | 3/3 | 3/3 |
| 16 KiB | 0.267 | 0.408 | 0.475 | 0.483 | 0.208 | -0.010 … +0.426 | 3/3 | 2/3 |
| 24 KiB | 0.292 | 0.283 | 0.442 | 0.467 | 0.150 | -0.196 … +0.496 | 2/3 | 3/3 |
| 32 KiB | 0.275 | 0.392 | 0.467 | 0.433 | 0.192 | +0.062 … +0.321 | 3/3 | 3/3 |
| 48 KiB | 0.325 | 0.375 | 0.517 | 0.433 | 0.192 | -0.212 … +0.596 | 3/3 | 3/3 |
| 64 KiB | 0.392 | 0.442 | 0.425 | 0.458 | 0.033 | -0.062 … +0.128 | 2/3 | 0/3 |
| 96 KiB | 0.425 | 0.658 | 0.525 | 0.508 | 0.100 | -0.335 … +0.535 | 2/3 | 0/3 |
| 128 KiB | 0.717 | 0.850 | 0.675 | 0.975 | -0.042 | -0.516 … +0.433 | 1/3 | 0/3 |
| 192 KiB | 0.767 | 1.017 | 0.633 | 0.583 | -0.133 | -0.205 … -0.062 | 0/3 | 0/3 |
| 256 KiB | 1.133 | 1.592 | 0.925 | 0.808 | -0.208 | -0.398 … -0.019 | 0/3 | 0/3 |
| 384 KiB | 1.267 | 1.633 | 0.700 | 0.683 | -0.567 | -0.802 … -0.332 | 0/3 | 0/3 |
| 512 KiB | 1.667 | 2.300 | 0.892 | 0.833 | -0.775 | -1.104 … -0.446 | 0/3 | 0/3 |
| 1 MiB | 3.058 | 4.033 | 1.283 | 1.158 | -1.775 | -2.420 … -1.130 | 0/3 | 0/3 |

### WKWebView frames (latency mean / max, rAF median / max) · idle frame 17.0 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 1.60 | N/A | 17.00 / 19.00 |
| str | 16 KiB | parse | 1.87 | N/A | 17.00 / 17.00 |
| str | 16 KiB | fetch | 3.13 | N/A | 17.00 / 17.00 |
| str | 16 KiB | binary | 2.87 | N/A | 17.00 / 17.00 |
| str | 64 KiB | direct | 2.40 | N/A | 17.00 / 17.00 |
| str | 64 KiB | parse | 2.47 | N/A | 17.00 / 17.00 |
| str | 64 KiB | fetch | 3.40 | N/A | 17.00 / 17.00 |
| str | 64 KiB | binary | 3.47 | N/A | 17.00 / 17.00 |
| str | 256 KiB | direct | 5.47 | N/A | 17.00 / 17.00 |
| str | 256 KiB | parse | 5.87 | N/A | 17.00 / 17.00 |
| str | 256 KiB | fetch | 4.13 | N/A | 17.00 / 17.00 |
| str | 256 KiB | binary | 4.00 | N/A | 17.00 / 17.00 |
| str | 1 MiB | direct | 12.00 | N/A | 17.00 / 17.00 |
| str | 1 MiB | parse | 14.47 | N/A | 17.00 / 17.00 |
| str | 1 MiB | fetch | 5.40 | N/A | 17.00 / 17.00 |
| str | 1 MiB | binary | 5.47 | N/A | 16.00 / 17.00 |
| rows | 16 KiB | direct | 4.07 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | parse | 2.60 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | fetch | 3.67 | N/A | 17.00 / 20.00 |
| rows | 16 KiB | binary | 3.53 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | direct | 10.13 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | parse | 5.60 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | fetch | 4.80 | N/A | 16.00 / 17.00 |
| rows | 64 KiB | binary | 4.20 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | direct | 22.40 | N/A | 22.00 / 28.00 |
| rows | 256 KiB | parse | 7.47 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | fetch | 4.40 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | binary | 4.60 | N/A | 17.00 / 17.00 |
| rows | 1 MiB | direct | 48.67 | N/A | 48.00 / 56.00 |
| rows | 1 MiB | parse | 10.80 | N/A | 11.00 / 17.00 |
| rows | 1 MiB | fetch | 4.27 | N/A | 16.00 / 17.00 |
| rows | 1 MiB | binary | 2.93 | N/A | 17.00 / 17.00 |

## iphone15promax-release-full · WebView 8624.5.1.10.3


### `rows` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.350 | 0.358 | 0.358 | 0.425 | 0.008 | -0.298 … +0.315 | 1/3 | 2/3 |
| 12 KiB | 0.450 | 0.300 | 0.375 | 0.400 | -0.075 | -0.299 … +0.149 | 1/3 | 2/3 |
| 16 KiB | 0.450 | 0.308 | 0.408 | 0.375 | -0.042 | -0.300 … +0.217 | 1/3 | 3/3 |
| 24 KiB | 0.667 | 0.383 | 0.342 | 0.550 | -0.325 | -0.833 … +0.183 | 0/3 | 1/3 |
| 32 KiB | 0.833 | 0.508 | 0.450 | 0.500 | -0.383 | -0.725 … -0.041 | 0/3 | 0/3 |
| 48 KiB | 1.267 | 0.808 | 0.783 | 0.733 | -0.483 | -0.613 … -0.354 | 0/3 | 1/3 |
| 64 KiB | 1.508 | 0.808 | 0.600 | 0.467 | -0.908 | -1.379 … -0.438 | 0/3 | 0/3 |
| 96 KiB | 2.258 | 1.433 | 0.858 | 0.775 | -1.400 | -1.564 … -1.236 | 0/3 | 0/3 |
| 128 KiB | 2.958 | 1.425 | 0.925 | 0.608 | -2.033 | -2.128 … -1.938 | 0/3 | 0/3 |
| 192 KiB | 4.700 | 2.275 | 1.233 | 0.950 | -3.467 | -3.988 … -2.946 | 0/3 | 0/3 |
| 256 KiB | 6.692 | 2.933 | 1.358 | 0.992 | -5.333 | -5.850 … -4.816 | 0/3 | 0/3 |
| 384 KiB | 11.792 | 4.642 | 2.133 | 1.450 | -9.658 | -11.415 … -7.901 | 0/3 | 0/3 |
| 512 KiB | 18.558 | 6.150 | 2.733 | 2.067 | -15.825 | -18.312 … -13.338 | 0/3 | 0/3 |
| 1 MiB | 53.600 | 11.575 | 4.692 | 3.192 | -48.908 | -55.712 … -42.105 | 0/3 | 0/3 |

### `str` · mean of the per-round means (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | 95% interval | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 0.267 | 0.242 | 0.450 | 0.333 | 0.183 | +0.088 … +0.278 | 3/3 | 3/3 |
| 12 KiB | 0.200 | 0.217 | 0.400 | 0.442 | 0.200 | +0.036 … +0.364 | 3/3 | 2/3 |
| 16 KiB | 0.158 | 0.208 | 0.333 | 0.342 | 0.175 | +0.113 … +0.237 | 3/3 | 3/3 |
| 24 KiB | 0.192 | 0.192 | 0.392 | 0.392 | 0.200 | -0.015 … +0.415 | 3/3 | 3/3 |
| 32 KiB | 0.225 | 0.242 | 0.392 | 0.433 | 0.167 | +0.072 … +0.262 | 3/3 | 3/3 |
| 48 KiB | 0.300 | 0.292 | 0.383 | 0.400 | 0.083 | -0.073 … +0.240 | 3/3 | 3/3 |
| 64 KiB | 0.375 | 0.333 | 0.425 | 0.367 | 0.050 | -0.174 … +0.274 | 2/3 | 3/3 |
| 96 KiB | 0.458 | 0.442 | 0.358 | 0.450 | -0.100 | -0.385 … +0.185 | 1/3 | 1/3 |
| 128 KiB | 0.542 | 0.567 | 0.367 | 0.483 | -0.175 | -0.563 … +0.213 | 0/3 | 0/3 |
| 192 KiB | 0.650 | 0.808 | 0.592 | 0.550 | -0.058 | -0.524 … +0.408 | 1/3 | 0/3 |
| 256 KiB | 0.725 | 1.008 | 0.483 | 0.567 | -0.242 | -0.337 … -0.147 | 0/3 | 0/3 |
| 384 KiB | 1.067 | 1.408 | 0.625 | 0.550 | -0.442 | -0.571 … -0.312 | 0/3 | 0/3 |
| 512 KiB | 1.458 | 2.000 | 0.850 | 0.650 | -0.608 | -0.738 … -0.479 | 0/3 | 0/3 |
| 1 MiB | 2.642 | 3.742 | 1.417 | 1.042 | -1.225 | -2.858 … +0.408 | 0/3 | 0/3 |

### WKWebView frames (latency mean / max, rAF median / max) · idle frame 17.0 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 2.13 | N/A | 16.00 / 17.00 |
| str | 16 KiB | parse | 2.27 | N/A | 16.00 / 17.00 |
| str | 16 KiB | fetch | 3.67 | N/A | 17.00 / 17.00 |
| str | 16 KiB | binary | 3.87 | N/A | 17.00 / 17.00 |
| str | 64 KiB | direct | 2.13 | N/A | 17.00 / 17.00 |
| str | 64 KiB | parse | 2.07 | N/A | 17.00 / 17.00 |
| str | 64 KiB | fetch | 2.87 | N/A | 17.00 / 17.00 |
| str | 64 KiB | binary | 2.93 | N/A | 17.00 / 17.00 |
| str | 256 KiB | direct | 4.80 | N/A | 17.00 / 17.00 |
| str | 256 KiB | parse | 6.27 | N/A | 17.00 / 19.00 |
| str | 256 KiB | fetch | 5.07 | N/A | 17.00 / 17.00 |
| str | 256 KiB | binary | 4.20 | N/A | 17.00 / 17.00 |
| str | 1 MiB | direct | 10.80 | N/A | 17.00 / 17.00 |
| str | 1 MiB | parse | 12.27 | N/A | 17.00 / 18.00 |
| str | 1 MiB | fetch | 6.00 | N/A | 17.00 / 17.00 |
| str | 1 MiB | binary | 5.87 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | direct | 2.33 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | parse | 2.00 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | fetch | 2.73 | N/A | 17.00 / 17.00 |
| rows | 16 KiB | binary | 2.53 | N/A | 16.00 / 17.00 |
| rows | 64 KiB | direct | 9.13 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | parse | 4.53 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | fetch | 4.20 | N/A | 17.00 / 17.00 |
| rows | 64 KiB | binary | 3.67 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | direct | 21.27 | N/A | 21.00 / 27.00 |
| rows | 256 KiB | parse | 6.20 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | fetch | 4.67 | N/A | 17.00 / 17.00 |
| rows | 256 KiB | binary | 5.20 | N/A | 17.00 / 17.00 |
| rows | 1 MiB | direct | 63.80 | N/A | 65.00 / 73.00 |
| rows | 1 MiB | parse | 14.80 | N/A | 16.00 / 17.00 |
| rows | 1 MiB | fetch | 6.73 | N/A | 16.00 / 17.00 |
| rows | 1 MiB | binary | 4.80 | N/A | 17.00 / 17.00 |

## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)


### `str`

| Size | iphone15promax-debug-opt-full (8624.5.1.10.3) | iphone15promax-release-full (8624.5.1.10.3) |
|---|---:|---:|
| 8 KiB | 3/3 (0.283) | 3/3 (0.183) |
| 12 KiB | 3/3 (0.250) | 3/3 (0.200) |
| 16 KiB | 3/3 (0.208) | 3/3 (0.175) |
| 24 KiB | 2/3 (0.150) | 3/3 (0.200) |
| 32 KiB | 3/3 (0.192) | 3/3 (0.167) |
| 48 KiB | 3/3 (0.192) | 3/3 (0.083) |
| 64 KiB | 2/3 (0.033) | 2/3 (0.050) |
| 96 KiB | 2/3 (0.100) | 1/3 (-0.100) |
| 128 KiB | 1/3 (-0.042) | 0/3 (-0.175) |
| 192 KiB | 0/3 (-0.133) | 1/3 (-0.058) |
| 256 KiB | 0/3 (-0.208) | 0/3 (-0.242) |
| 384 KiB | 0/3 (-0.567) | 0/3 (-0.442) |
| 512 KiB | 0/3 (-0.775) | 0/3 (-0.608) |
| 1 MiB | 0/3 (-1.775) | 0/3 (-1.225) |

### `rows`

| Size | iphone15promax-debug-opt-full (8624.5.1.10.3) | iphone15promax-release-full (8624.5.1.10.3) |
|---|---:|---:|
| 8 KiB | 2/3 (0.042) | 1/3 (0.008) |
| 12 KiB | 1/3 (-0.033) | 1/3 (-0.075) |
| 16 KiB | 1/3 (-0.058) | 1/3 (-0.042) |
| 24 KiB | 0/3 (-0.242) | 0/3 (-0.325) |
| 32 KiB | 1/3 (-0.017) | 0/3 (-0.383) |
| 48 KiB | 0/3 (-0.717) | 0/3 (-0.483) |
| 64 KiB | 0/3 (-1.058) | 0/3 (-0.908) |
| 96 KiB | 0/3 (-1.750) | 0/3 (-1.400) |
| 128 KiB | 0/3 (-2.383) | 0/3 (-2.033) |
| 192 KiB | 0/3 (-3.825) | 0/3 (-3.467) |
| 256 KiB | 0/3 (-5.992) | 0/3 (-5.333) |
| 384 KiB | 0/3 (-10.525) | 0/3 (-9.658) |
| 512 KiB | 0/3 (-16.733) | 0/3 (-15.825) |
| 1 MiB | 0/3 (-52.150) | 0/3 (-48.908) |

## WKWebView per-call blocking at 32 and 64 KiB

Android Looper timing is unavailable on iOS. The frame and JS measurements cover the WebView renderer.

Per call: largest gap between MessageChannel ticks on the JS thread, JS long tasks (PerformanceObserver, >= 50 ms), and dropped frames (rAF). With the CSS animation, 12 elements animate `left` and `background-color` on the main thread during the calls.

### Summary

Long tasks and dropped frames: affected calls / total, over 32 and 64 KiB and both shapes. The JS tick gap is the mean of the per-call maxima for `rows` at 64 KiB.

| Log | WebView | CSS animation | Long tasks direct | Long tasks fetch | Dropped frames direct | Dropped frames fetch | Mean largest JS tick gap for `rows` at 64 KiB, direct / fetch |
|---|---|---|---:|---:|---:|---:|---:|
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | N/A | N/A | 0/240 | 0/240 | 1.32 / 1.00 |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | N/A | N/A | 0/240 | 0/240 | 1.43 / 1.00 |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | N/A | N/A | 0/240 | 0/240 | 1.33 / 1.00 |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | N/A | N/A | 0/240 | 0/240 | 1.43 / 1.00 |

### Detail

Mean / p95 / max in ms; long tasks and dropped frames as affected calls / total.

| Log | WebView | CSS animation | Idle JS tick gap mean / max | Shape | Size | Route | Largest JS tick gap | Long tasks | Dropped frames | Android Looper |
|---|---|---|---|---|---|---|---|---:|---:|---|
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.65 / 7.00 | str | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.65 / 7.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.65 / 7.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.65 / 7.00 | str | 64 KiB | fetch | 1.02 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.65 / 7.00 | rows | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.65 / 7.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.65 / 7.00 | rows | 64 KiB | direct | 1.32 / 2.00 / 3.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-lt | 8624.5.1.10.3 | no | 1.65 / 7.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.15 / 3.00 | str | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.15 / 3.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.15 / 3.00 | str | 64 KiB | direct | 1.02 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.15 / 3.00 | str | 64 KiB | fetch | 1.02 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.15 / 3.00 | rows | 32 KiB | direct | 1.05 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.15 / 3.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.15 / 3.00 | rows | 64 KiB | direct | 1.43 / 2.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-debug-opt-ltanim | 8624.5.1.10.3 | yes | 1.15 / 3.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.20 / 3.00 | str | 32 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.20 / 3.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.20 / 3.00 | str | 64 KiB | direct | 1.02 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.20 / 3.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.20 / 3.00 | rows | 32 KiB | direct | 1.05 / 1.00 / 3.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.20 / 3.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.20 / 3.00 | rows | 64 KiB | direct | 1.33 / 2.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-release-lt | 8624.5.1.10.3 | no | 1.20 / 3.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.20 / 3.00 | str | 32 KiB | direct | 1.02 / 1.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.20 / 3.00 | str | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.20 / 3.00 | str | 64 KiB | direct | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.20 / 3.00 | str | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.20 / 3.00 | rows | 32 KiB | direct | 1.03 / 1.00 / 3.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.20 / 3.00 | rows | 32 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.20 / 3.00 | rows | 64 KiB | direct | 1.43 / 2.00 / 2.00 | N/A | 0/60 | N/A |
| iphone15promax-release-ltanim | 8624.5.1.10.3 | yes | 1.20 / 3.00 | rows | 64 KiB | fetch | 1.00 / 1.00 / 1.00 | N/A | 0/60 | N/A |

## Calls spaced 6.5 s apart (`str`, mean of 6 calls)

| Log | WebView | Size | direct | spaced fetch | back-to-back fetch | extra cost of spaced fetch |
|---|---|---|---:|---:|---:|---:|
| iphone15promax-debug-opt-full | 8624.5.1.10.3 | 16 KiB | 3.67 | 5.33 | 0.47 | 4.86 |
| iphone15promax-debug-opt-full | 8624.5.1.10.3 | 64 KiB | 4.17 | 5.33 | 0.42 | 4.91 |
| iphone15promax-release-full | 8624.5.1.10.3 | 16 KiB | 4.17 | 6.17 | 0.33 | 5.83 |
| iphone15promax-release-full | 8624.5.1.10.3 | 64 KiB | 4.00 | 5.67 | 0.42 | 5.24 |

## Candidate cuts by build

A case is one environment × shape × measured size where `8,192 ≤ n < cut` in bytes. Gain is the mean of the per-round means of the paired differences (fetch − route), and a route is faster only when its 95% interval excludes zero.

## Candidate cuts · iphone15promax-debug-opt-full

### `direct` vs `fetch` · environments: iphone15promax-debug-opt-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.146 | -0.033 (iphone15promax-debug-opt-full/rows/12 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB |
| 32 KiB | 8 | 0.096 | -0.242 (iphone15promax-debug-opt-full/rows/24 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/str/16 KiB, iphone15promax-debug-opt-full/str/24 KiB |
| 64 KiB | 12 | 0.096 | -0.717 (iphone15promax-debug-opt-full/rows/48 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/str/16 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/48 KiB |
| 128 KiB | 16 | 0.038 | -1.750 (iphone15promax-debug-opt-full/rows/96 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/str/16 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB |
| 256 KiB | 20 | -0.025 | -3.825 (iphone15promax-debug-opt-full/rows/192 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/rows/128 KiB, iphone15promax-debug-opt-full/rows/192 KiB, iphone15promax-debug-opt-full/str/16 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB, iphone15promax-debug-opt-full/str/128 KiB, iphone15promax-debug-opt-full/str/192 KiB |
| 512 KiB | 24 | -0.050 | -10.525 (iphone15promax-debug-opt-full/rows/384 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/rows/128 KiB, iphone15promax-debug-opt-full/rows/192 KiB, iphone15promax-debug-opt-full/rows/256 KiB, iphone15promax-debug-opt-full/rows/384 KiB, iphone15promax-debug-opt-full/str/16 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB, iphone15promax-debug-opt-full/str/128 KiB, iphone15promax-debug-opt-full/str/192 KiB, iphone15promax-debug-opt-full/str/256 KiB, iphone15promax-debug-opt-full/str/384 KiB |

### `parse` vs `fetch` · environments: iphone15promax-debug-opt-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `parse` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.154 | 0.058 (iphone15promax-debug-opt-full/rows/12 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/str/8 KiB |
| 32 KiB | 8 | 0.079 | 0.017 (iphone15promax-debug-opt-full/rows/16 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/str/8 KiB, iphone15promax-debug-opt-full/str/16 KiB, iphone15promax-debug-opt-full/str/24 KiB |
| 64 KiB | 12 | 0.083 | -0.200 (iphone15promax-debug-opt-full/rows/48 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/str/8 KiB, iphone15promax-debug-opt-full/str/16 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB |
| 128 KiB | 16 | 0.062 | -0.550 (iphone15promax-debug-opt-full/rows/96 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/str/8 KiB, iphone15promax-debug-opt-full/str/16 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB |
| 256 KiB | 20 | 0.021 | -1.150 (iphone15promax-debug-opt-full/rows/192 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/rows/128 KiB, iphone15promax-debug-opt-full/rows/192 KiB, iphone15promax-debug-opt-full/str/8 KiB, iphone15promax-debug-opt-full/str/16 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB, iphone15promax-debug-opt-full/str/128 KiB, iphone15promax-debug-opt-full/str/192 KiB |
| 512 KiB | 24 | -0.075 | -2.642 (iphone15promax-debug-opt-full/rows/384 KiB) | iphone15promax-debug-opt-full/rows/8 KiB, iphone15promax-debug-opt-full/rows/12 KiB, iphone15promax-debug-opt-full/rows/16 KiB, iphone15promax-debug-opt-full/rows/24 KiB, iphone15promax-debug-opt-full/rows/32 KiB, iphone15promax-debug-opt-full/rows/48 KiB, iphone15promax-debug-opt-full/rows/64 KiB, iphone15promax-debug-opt-full/rows/96 KiB, iphone15promax-debug-opt-full/rows/128 KiB, iphone15promax-debug-opt-full/rows/192 KiB, iphone15promax-debug-opt-full/rows/256 KiB, iphone15promax-debug-opt-full/rows/384 KiB, iphone15promax-debug-opt-full/str/8 KiB, iphone15promax-debug-opt-full/str/16 KiB, iphone15promax-debug-opt-full/str/24 KiB, iphone15promax-debug-opt-full/str/32 KiB, iphone15promax-debug-opt-full/str/48 KiB, iphone15promax-debug-opt-full/str/64 KiB, iphone15promax-debug-opt-full/str/96 KiB, iphone15promax-debug-opt-full/str/128 KiB, iphone15promax-debug-opt-full/str/192 KiB, iphone15promax-debug-opt-full/str/256 KiB, iphone15promax-debug-opt-full/str/384 KiB |

## Candidate cuts · iphone15promax-release-full

### `direct` vs `fetch` · environments: iphone15promax-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.096 | -0.075 (iphone15promax-release-full/rows/12 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB |
| 32 KiB | 8 | 0.092 | -0.325 (iphone15promax-release-full/rows/24 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/str/24 KiB |
| 64 KiB | 12 | 0.046 | -0.483 (iphone15promax-release-full/rows/48 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/48 KiB |
| 128 KiB | 16 | -0.017 | -1.400 (iphone15promax-release-full/rows/96 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB |
| 256 KiB | 20 | -0.067 | -3.467 (iphone15promax-release-full/rows/192 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/rows/128 KiB, iphone15promax-release-full/rows/192 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB, iphone15promax-release-full/str/128 KiB, iphone15promax-release-full/str/192 KiB |
| 512 KiB | 24 | -0.138 | -9.658 (iphone15promax-release-full/rows/384 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/rows/128 KiB, iphone15promax-release-full/rows/192 KiB, iphone15promax-release-full/rows/256 KiB, iphone15promax-release-full/rows/384 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB, iphone15promax-release-full/str/128 KiB, iphone15promax-release-full/str/192 KiB, iphone15promax-release-full/str/256 KiB, iphone15promax-release-full/str/384 KiB |

### `parse` vs `fetch` · environments: iphone15promax-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `parse` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 0.129 | 0.000 (iphone15promax-release-full/rows/8 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/str/12 KiB |
| 32 KiB | 8 | 0.113 | -0.042 (iphone15promax-release-full/rows/24 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB |
| 64 KiB | 12 | 0.096 | -0.058 (iphone15promax-release-full/rows/32 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB |
| 128 KiB | 16 | 0.083 | -0.575 (iphone15promax-release-full/rows/96 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB |
| 256 KiB | 20 | -0.012 | -1.042 (iphone15promax-release-full/rows/192 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/rows/128 KiB, iphone15promax-release-full/rows/192 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB, iphone15promax-release-full/str/128 KiB, iphone15promax-release-full/str/192 KiB |
| 512 KiB | 24 | -0.050 | -2.508 (iphone15promax-release-full/rows/384 KiB) | iphone15promax-release-full/rows/8 KiB, iphone15promax-release-full/rows/12 KiB, iphone15promax-release-full/rows/16 KiB, iphone15promax-release-full/rows/24 KiB, iphone15promax-release-full/rows/32 KiB, iphone15promax-release-full/rows/48 KiB, iphone15promax-release-full/rows/64 KiB, iphone15promax-release-full/rows/96 KiB, iphone15promax-release-full/rows/128 KiB, iphone15promax-release-full/rows/192 KiB, iphone15promax-release-full/rows/256 KiB, iphone15promax-release-full/rows/384 KiB, iphone15promax-release-full/str/12 KiB, iphone15promax-release-full/str/16 KiB, iphone15promax-release-full/str/24 KiB, iphone15promax-release-full/str/32 KiB, iphone15promax-release-full/str/48 KiB, iphone15promax-release-full/str/64 KiB, iphone15promax-release-full/str/96 KiB, iphone15promax-release-full/str/128 KiB, iphone15promax-release-full/str/192 KiB, iphone15promax-release-full/str/256 KiB, iphone15promax-release-full/str/384 KiB |
