# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## iphone15promax · ios · WebView 8624.5.1.10.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `iphone15promax-debug.log`, `iphone15promax-debug-opt.log`, `iphone15promax-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 8 KiB | 0.475 / 0.525 · +0.050 (-0.012 … +0.112) · 3/3 | 0.325 / 0.375 · +0.050 (-0.012 … +0.112) · 3/3 | 0.383 / 0.483 · +0.100 (+0.038 … +0.162) · 3/3 | **changes**: inconclusive, inconclusive, eval |
| rows | 12 KiB | 0.633 / 0.658 · +0.025 (-0.037 … +0.087) · 2/3 | 0.417 / 0.400 · -0.017 (-0.146 … +0.113) · 1/3 | 0.425 / 0.442 · +0.017 (-0.163 … +0.196) · 1/3 | inconclusive |
| rows | 16 KiB | 0.733 / 0.717 · -0.017 (-0.146 … +0.113) · 1/3 | 0.500 / 0.375 · -0.125 (-0.498 … +0.248) · 1/3 | 0.475 / 0.517 · +0.042 (-0.102 … +0.185) · 2/3 | inconclusive |
| rows | 24 KiB | 1.125 / 0.917 · -0.208 (-0.488 … +0.072) · 0/3 | 0.717 / 0.533 · -0.183 (-0.434 … +0.068) · 0/3 | 0.725 / 0.475 · -0.250 (-0.498 … -0.002) · 0/3 | **changes**: inconclusive, inconclusive, fetch |
| rows | 32 KiB | 1.308 / 0.983 · -0.325 (-0.489 … -0.161) · 0/3 | 0.817 / 0.558 · -0.258 (-0.476 … -0.040) · 0/3 | 0.892 / 0.375 · -0.517 (-0.716 … -0.317) · 0/3 | fetch |
| rows | 48 KiB | 1.925 / 1.283 · -0.642 (-0.841 … -0.442) · 0/3 | 1.208 / 0.500 · -0.708 (-0.744 … -0.672) · 0/3 | 1.300 / 0.583 · -0.717 (-0.846 … -0.587) · 0/3 | fetch |
| rows | 64 KiB | 2.450 / 1.617 · -0.833 (-1.213 … -0.454) · 0/3 | 1.558 / 0.667 · -0.892 (-1.021 … -0.762) · 0/3 | 1.725 / 0.667 · -1.058 (-1.705 … -0.412) · 0/3 | fetch |
| rows | 96 KiB | 3.600 / 2.208 · -1.392 (-1.463 … -1.320) · 0/3 | 2.300 / 0.767 · -1.533 (-1.663 … -1.404) · 0/3 | 2.467 / 0.783 · -1.683 (-2.312 … -1.055) · 0/3 | fetch |
| rows | 128 KiB | 4.867 / 2.750 · -2.117 (-2.212 … -2.022) · 0/3 | 3.083 / 0.875 · -2.208 (-2.467 … -1.950) · 0/3 | 3.383 / 0.942 · -2.442 (-2.959 … -1.925) · 0/3 | fetch |
| str | 8 KiB | 0.275 / 0.458 · +0.183 (-0.170 … +0.536) · 3/3 | 0.200 / 0.383 · +0.183 (-0.291 … +0.658) · 2/3 | 0.258 / 0.375 · +0.117 (-0.040 … +0.273) · 3/3 | inconclusive |
| str | 12 KiB | 0.308 / 0.558 · +0.250 (-0.035 … +0.535) · 3/3 | 0.142 / 0.450 · +0.308 (-0.071 … +0.688) · 3/3 | 0.258 / 0.425 · +0.167 (-0.175 … +0.509) · 3/3 | inconclusive |
| str | 16 KiB | 0.333 / 0.558 · +0.225 (-0.268 … +0.718) · 2/3 | 0.258 / 0.375 · +0.117 (-0.349 … +0.583) · 2/3 | 0.225 / 0.292 · +0.067 (-0.133 … +0.266) · 2/3 | inconclusive |
| str | 24 KiB | 0.375 / 0.550 · +0.175 (+0.011 … +0.339) · 3/3 | 0.192 / 0.408 · +0.217 (-0.347 … +0.780) · 2/3 | 0.242 / 0.500 · +0.258 (-0.208 … +0.724) · 3/3 | **changes**: eval, inconclusive, inconclusive |
| str | 32 KiB | 0.425 / 0.575 · +0.150 (+0.042 … +0.258) · 3/3 | 0.233 / 0.375 · +0.142 (-0.038 … +0.321) · 3/3 | 0.233 / 0.525 · +0.292 (-0.050 … +0.634) · 3/3 | **changes**: eval, inconclusive, inconclusive |
| str | 48 KiB | 0.450 / 0.650 · +0.200 (-0.071 … +0.471) · 3/3 | 0.275 / 0.467 · +0.192 (+0.035 … +0.348) · 3/3 | 0.342 / 0.417 · +0.075 (-0.210 … +0.360) · 2/3 | **changes**: inconclusive, eval, inconclusive |
| str | 64 KiB | 0.567 / 0.675 · +0.108 (-0.021 … +0.238) · 3/3 | 0.308 / 0.392 · +0.083 (-0.383 … +0.549) · 1/3 | 0.350 / 0.483 · +0.133 (-0.241 … +0.508) · 2/3 | inconclusive |
| str | 96 KiB | 0.708 / 0.808 · +0.100 (-0.064 … +0.264) · 3/3 | 0.433 / 0.458 · +0.025 (-0.363 … +0.413) · 2/3 | 0.442 / 0.492 · +0.050 (-0.058 … +0.158) · 2/3 | inconclusive |
| str | 128 KiB | 0.942 / 0.967 · +0.025 (-0.037 … +0.087) · 2/3 | 0.383 / 0.633 · +0.250 (+0.035 … +0.465) · 3/3 | 0.525 / 0.533 · +0.008 (-0.121 … +0.138) · 2/3 | **changes**: inconclusive, eval, inconclusive |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| iphone15promax | ios | channel | debug | 12 | -0.642 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/8 KiB, str/12 KiB, str/16 KiB, str/48 KiB | — |
| iphone15promax | ios | channel | debug-opt | 12 | -0.708 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/8 KiB, str/12 KiB, str/16 KiB, str/24 KiB, str/32 KiB | str/128 KiB |
| iphone15promax | ios | channel | release | 12 | -0.717 (rows/48 KiB) | rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/8 KiB, str/12 KiB, str/16 KiB, str/24 KiB, str/32 KiB, str/48 KiB | — |

## Where the variant changes the faster route

- iphone15promax/channel/rows/8 KiB: debug inconclusive, debug-opt inconclusive, release eval
- iphone15promax/channel/rows/24 KiB: debug inconclusive, debug-opt inconclusive, release fetch
- iphone15promax/channel/str/24 KiB: debug eval, debug-opt inconclusive, release inconclusive
- iphone15promax/channel/str/32 KiB: debug eval, debug-opt inconclusive, release inconclusive
- iphone15promax/channel/str/48 KiB: debug inconclusive, debug-opt eval, release inconclusive
- iphone15promax/channel/str/128 KiB: debug inconclusive, debug-opt eval, release inconclusive
