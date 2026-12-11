# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## linux-4800h · linux · WebView 2.52.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `linux-4800h-debug.log`, `linux-4800h-debug-opt.log`, `linux-4800h-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 8 KiB | 1.081 / 1.128 · +0.048 (-0.059 … +0.154) · 3/3 | 0.802 / 0.705 · -0.097 (-0.179 … -0.014) · 0/3 | 0.858 / 0.790 · -0.068 (-0.104 … -0.033) · 0/3 | **changes**: inconclusive, fetch, fetch |
| rows | 12 KiB | 1.512 / 1.440 · -0.072 (-0.178 … +0.035) · 0/3 | 1.012 / 0.850 · -0.162 (-0.284 … -0.040) · 0/3 | 1.048 / 0.867 · -0.182 (-0.258 … -0.105) · 0/3 | **changes**: inconclusive, fetch, fetch |
| rows | 16 KiB | 1.907 / 1.606 · -0.301 (-0.529 … -0.072) · 0/3 | 1.210 / 0.932 · -0.278 (-0.406 … -0.151) · 0/3 | 1.253 / 0.943 · -0.311 (-0.436 … -0.186) · 0/3 | fetch |
| rows | 24 KiB | 2.793 / 2.115 · -0.678 (-0.971 … -0.386) · 0/3 | 1.692 / 1.121 · -0.572 (-0.637 … -0.506) · 0/3 | 1.772 / 1.154 · -0.618 (-0.750 … -0.487) · 0/3 | fetch |
| rows | 32 KiB | 3.652 / 2.357 · -1.294 (-1.562 … -1.027) · 0/3 | 2.124 / 1.236 · -0.888 (-1.059 … -0.717) · 0/3 | 2.128 / 1.269 · -0.859 (-0.875 … -0.844) · 0/3 | fetch |
| rows | 48 KiB | 5.217 / 2.932 · -2.285 (-3.045 … -1.525) · 0/3 | 3.021 / 1.518 · -1.502 (-1.599 … -1.406) · 0/3 | 3.086 / 1.508 · -1.577 (-1.747 … -1.408) · 0/3 | fetch |
| rows | 64 KiB | 6.607 / 3.939 · -2.667 (-3.128 … -2.207) · 0/3 | 4.100 / 1.771 · -2.329 (-2.795 … -1.863) · 0/3 | 4.173 / 1.798 · -2.375 (-3.071 … -1.679) · 0/3 | fetch |
| rows | 96 KiB | 8.883 / 5.403 · -3.480 (-4.072 … -2.888) · 0/3 | 5.972 / 2.174 · -3.797 (-4.570 … -3.025) · 0/3 | 6.098 / 2.343 · -3.755 (-4.137 … -3.373) · 0/3 | fetch |
| rows | 128 KiB | 11.867 / 6.891 · -4.977 (-5.899 … -4.055) · 0/3 | 7.895 / 2.605 · -5.290 (-6.645 … -3.935) · 0/3 | 7.996 / 2.850 · -5.146 (-5.513 … -4.778) · 0/3 | fetch |
| str | 8 KiB | 0.631 / 0.965 · +0.334 (+0.108 … +0.561) · 3/3 | 0.403 / 0.585 · +0.182 (+0.178 … +0.185) · 3/3 | 0.404 / 0.578 · +0.173 (+0.091 … +0.256) · 3/3 | eval |
| str | 12 KiB | 0.650 / 1.001 · +0.351 (+0.083 … +0.618) · 3/3 | 0.438 / 0.623 · +0.185 (+0.107 … +0.263) · 3/3 | 0.416 / 0.667 · +0.252 (+0.194 … +0.309) · 3/3 | eval |
| str | 16 KiB | 0.726 / 1.091 · +0.365 (+0.241 … +0.489) · 3/3 | 0.420 / 0.605 · +0.185 (+0.066 … +0.304) · 3/3 | 0.422 / 0.637 · +0.215 (+0.182 … +0.248) · 3/3 | eval |
| str | 24 KiB | 0.818 / 1.214 · +0.397 (+0.258 … +0.535) · 3/3 | 0.454 / 0.674 · +0.220 (+0.112 … +0.328) · 3/3 | 0.475 / 0.686 · +0.211 (+0.122 … +0.300) · 3/3 | eval |
| str | 32 KiB | 0.958 / 1.376 · +0.417 (+0.241 … +0.594) · 3/3 | 0.484 / 0.729 · +0.245 (+0.180 … +0.310) · 3/3 | 0.548 / 0.785 · +0.237 (+0.186 … +0.287) · 3/3 | eval |
| str | 48 KiB | 1.176 / 1.609 · +0.433 (+0.323 … +0.544) · 3/3 | 0.500 / 0.759 · +0.259 (+0.107 … +0.411) · 3/3 | 0.553 / 0.809 · +0.256 (+0.199 … +0.312) · 3/3 | eval |
| str | 64 KiB | 1.327 / 1.820 · +0.493 (+0.282 … +0.704) · 3/3 | 0.627 / 0.929 · +0.302 (+0.072 … +0.531) · 3/3 | 0.578 / 0.844 · +0.267 (+0.239 … +0.295) · 3/3 | eval |
| str | 96 KiB | 1.694 / 2.108 · +0.414 (+0.235 … +0.594) · 3/3 | 0.710 / 1.083 · +0.373 (+0.172 … +0.575) · 3/3 | 0.717 / 1.138 · +0.422 (+0.354 … +0.490) · 3/3 | eval |
| str | 128 KiB | 2.139 / 2.599 · +0.460 (+0.324 … +0.596) · 3/3 | 0.815 / 1.282 · +0.467 (+0.429 … +0.506) · 3/3 | 0.895 / 1.315 · +0.420 (+0.348 … +0.492) · 3/3 | eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| linux-4800h | linux | channel | debug | 12 | -2.285 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | str/64 KiB, str/96 KiB, str/128 KiB |
| linux-4800h | linux | channel | debug-opt | 12 | -1.502 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | str/64 KiB, str/96 KiB, str/128 KiB |
| linux-4800h | linux | channel | release | 12 | -1.577 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | str/64 KiB, str/96 KiB, str/128 KiB |

## Where the variant changes the faster route

- linux-4800h/channel/rows/8 KiB: debug inconclusive, debug-opt fetch, release fetch
- linux-4800h/channel/rows/12 KiB: debug inconclusive, debug-opt fetch, release fetch
