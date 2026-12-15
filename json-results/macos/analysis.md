# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## mac-m1 · macos · WebView 20621.3.11.11.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `mac-m1-debug.log`, `mac-m1-debug-opt.log`, `mac-m1-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 8 KiB | 0.500 / 0.758 · +0.258 (+0.023 … +0.493) · 3/3 | 0.467 / 0.525 · +0.058 (-0.235 … +0.352) · 2/3 | 0.417 / 0.558 · +0.142 (-0.038 … +0.321) · 3/3 | **changes**: eval, inconclusive, inconclusive |
| rows | 12 KiB | 0.725 / 0.892 · +0.167 (+0.072 … +0.262) · 3/3 | 0.558 / 0.567 · +0.008 (-0.272 … +0.288) · 1/3 | 0.567 / 0.542 · -0.025 (-0.249 … +0.199) · 1/3 | **changes**: eval, inconclusive, inconclusive |
| rows | 16 KiB | 0.933 / 0.933 · +0.000 (-0.062 … +0.062) · 1/3 | 0.575 / 0.642 · +0.067 (-0.252 … +0.385) · 2/3 | 0.592 / 0.517 · -0.075 (-0.775 … +0.625) · 1/3 | inconclusive |
| rows | 24 KiB | 1.292 / 1.075 · -0.217 (-0.373 … -0.060) · 0/3 | 0.733 / 0.558 · -0.175 (-0.390 … +0.040) · 0/3 | 0.975 / 0.525 · -0.450 (-0.838 … -0.062) · 0/3 | **changes**: fetch, inconclusive, fetch |
| rows | 32 KiB | 1.600 / 1.200 · -0.400 (-0.624 … -0.176) · 0/3 | 1.042 / 0.667 · -0.375 (-0.483 … -0.267) · 0/3 | 1.042 / 0.675 · -0.367 (-0.438 … -0.295) · 0/3 | fetch |
| rows | 48 KiB | 2.333 / 1.575 · -0.758 (-0.915 … -0.602) · 0/3 | 1.542 / 0.717 · -0.825 (-0.949 … -0.701) · 0/3 | 1.533 / 0.767 · -0.767 (-0.862 … -0.672) · 0/3 | fetch |
| rows | 64 KiB | 3.017 / 1.867 · -1.150 (-1.150 … -1.150) · 0/3 | 2.025 / 0.800 · -1.225 (-1.389 … -1.061) · 0/3 | 2.008 / 0.800 · -1.208 (-1.303 … -1.113) · 0/3 | fetch |
| rows | 96 KiB | 4.475 / 2.533 · -1.942 (-2.098 … -1.785) · 0/3 | 2.983 / 0.958 · -2.025 (-2.249 … -1.801) · 0/3 | 2.983 / 0.917 · -2.067 (-2.138 … -1.995) · 0/3 | fetch |
| rows | 128 KiB | 5.925 / 3.075 · -2.850 (-3.074 … -2.626) · 0/3 | 4.075 / 1.117 · -2.958 (-3.053 … -2.863) · 0/3 | 4.083 / 1.175 · -2.908 (-3.003 … -2.813) · 0/3 | fetch |
| str | 8 KiB | 0.325 / 0.650 · +0.325 (+0.217 … +0.433) · 3/3 | 0.283 / 0.467 · +0.183 (-0.352 … +0.719) · 2/3 | 0.267 / 0.575 · +0.308 (-0.128 … +0.745) · 3/3 | **changes**: eval, inconclusive, inconclusive |
| str | 12 KiB | 0.358 / 0.750 · +0.392 (+0.356 … +0.428) · 3/3 | 0.267 / 0.483 · +0.217 (-0.063 … +0.497) · 3/3 | 0.258 / 0.517 · +0.258 (+0.007 … +0.509) · 3/3 | **changes**: eval, inconclusive, eval |
| str | 16 KiB | 0.400 / 0.650 · +0.250 (-0.096 … +0.596) · 3/3 | 0.267 / 0.575 · +0.308 (+0.015 … +0.602) · 3/3 | 0.267 / 0.517 · +0.250 (+0.064 … +0.436) · 3/3 | **changes**: inconclusive, eval, eval |
| str | 24 KiB | 0.442 / 0.758 · +0.317 (+0.160 … +0.473) · 3/3 | 0.317 / 0.525 · +0.208 (+0.113 … +0.303) · 3/3 | 0.283 / 0.492 · +0.208 (+0.079 … +0.338) · 3/3 | eval |
| str | 32 KiB | 0.500 / 0.750 · +0.250 (-0.035 … +0.535) · 3/3 | 0.300 / 0.533 · +0.233 (-0.079 … +0.546) · 3/3 | 0.292 / 0.508 · +0.217 (-0.034 … +0.468) · 3/3 | inconclusive |
| str | 48 KiB | 0.567 / 0.833 · +0.267 (+0.110 … +0.423) · 3/3 | 0.333 / 0.550 · +0.217 (+0.181 … +0.253) · 3/3 | 0.350 / 0.475 · +0.125 (+0.001 … +0.249) · 3/3 | eval |
| str | 64 KiB | 0.692 / 0.950 · +0.258 (+0.187 … +0.330) · 3/3 | 0.408 / 0.508 · +0.100 (-0.086 … +0.286) · 3/3 | 0.400 / 0.575 · +0.175 (+0.051 … +0.299) · 3/3 | **changes**: eval, inconclusive, eval |
| str | 96 KiB | 0.917 / 1.058 · +0.142 (+0.047 … +0.237) · 3/3 | 0.392 / 0.567 · +0.175 (+0.113 … +0.237) · 3/3 | 0.433 / 0.608 · +0.175 (+0.067 … +0.283) · 3/3 | eval |
| str | 128 KiB | 1.075 / 1.200 · +0.125 (-0.282 … +0.532) · 2/3 | 0.433 / 0.617 · +0.183 (+0.147 … +0.219) · 3/3 | 0.483 / 0.592 · +0.108 (+0.072 … +0.144) · 3/3 | **changes**: inconclusive, eval, eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| mac-m1 | macos | channel | debug | 12 | -0.758 (rows/48 KiB) | rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/16 KiB, str/32 KiB | str/64 KiB, str/96 KiB |
| mac-m1 | macos | channel | debug-opt | 12 | -0.825 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/8 KiB, str/12 KiB, str/32 KiB | str/96 KiB, str/128 KiB |
| mac-m1 | macos | channel | release | 12 | -0.767 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/8 KiB, str/32 KiB | str/64 KiB, str/96 KiB, str/128 KiB |

## Where the variant changes the faster route

- mac-m1/channel/rows/8 KiB: debug eval, debug-opt inconclusive, release inconclusive
- mac-m1/channel/rows/12 KiB: debug eval, debug-opt inconclusive, release inconclusive
- mac-m1/channel/rows/24 KiB: debug fetch, debug-opt inconclusive, release fetch
- mac-m1/channel/str/8 KiB: debug eval, debug-opt inconclusive, release inconclusive
- mac-m1/channel/str/12 KiB: debug eval, debug-opt inconclusive, release eval
- mac-m1/channel/str/16 KiB: debug inconclusive, debug-opt eval, release eval
- mac-m1/channel/str/64 KiB: debug eval, debug-opt inconclusive, release eval
- mac-m1/channel/str/128 KiB: debug inconclusive, debug-opt eval, release eval
