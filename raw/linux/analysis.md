# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## linux-4800h · linux · WebView 2.52.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `linux-4800h-debug.log`, `linux-4800h-debug-opt.log`, `linux-4800h-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 8 KiB | 1.083 / 1.325 · +0.242 (-0.038 … +0.522) · 3/3 | 0.650 / 0.650 · +0.000 (-0.108 … +0.108) · 1/3 | 0.667 / 0.642 · -0.025 (-0.296 … +0.246) · 2/3 | inconclusive |
| rows | 12 KiB | 1.383 / 1.567 · +0.183 (+0.147 … +0.219) · 3/3 | 0.858 / 0.850 · -0.008 (-0.388 … +0.371) · 2/3 | 0.833 / 0.833 · +0.000 (-0.124 … +0.124) · 1/3 | **changes**: eval, inconclusive, inconclusive |
| rows | 16 KiB | 1.575 / 1.675 · +0.100 (-0.288 … +0.488) · 2/3 | 1.083 / 0.917 · -0.167 (-0.356 … +0.023) · 0/3 | 1.108 / 0.992 · -0.117 (-0.246 … +0.013) · 0/3 | inconclusive |
| rows | 24 KiB | 2.175 / 2.058 · -0.117 (-0.459 … +0.225) · 0/3 | 1.483 / 1.067 · -0.417 (-0.770 … -0.064) · 0/3 | 1.550 / 1.192 · -0.358 (-0.609 … -0.107) · 0/3 | **changes**: inconclusive, fetch, fetch |
| rows | 32 KiB | 2.992 / 2.433 · -0.558 (-0.911 … -0.205) · 0/3 | 2.033 / 1.367 · -0.667 (-0.885 … -0.449) · 0/3 | 1.858 / 1.175 · -0.683 (-0.901 … -0.465) · 0/3 | fetch |
| rows | 48 KiB | 4.192 / 3.142 · -1.050 (-1.158 … -0.942) · 0/3 | 2.725 / 1.808 · -0.917 (-1.494 … -0.340) · 0/3 | 2.808 / 1.800 · -1.008 (-1.288 … -0.728) · 0/3 | fetch |
| rows | 64 KiB | 5.575 / 3.958 · -1.617 (-2.091 … -1.142) · 0/3 | 3.658 / 1.958 · -1.700 (-1.886 … -1.514) · 0/3 | 3.558 / 1.992 · -1.567 (-1.860 … -1.273) · 0/3 | fetch |
| rows | 96 KiB | 8.092 / 5.275 · -2.817 (-3.075 … -2.558) · 0/3 | 5.233 / 2.508 · -2.725 (-3.155 … -2.295) · 0/3 | 5.450 / 2.700 · -2.750 (-3.362 … -2.138) · 0/3 | fetch |
| rows | 128 KiB | 10.600 / 6.408 · -4.192 (-4.862 … -3.522) · 0/3 | 7.558 / 3.125 · -4.433 (-4.797 … -4.069) · 0/3 | 7.458 / 3.333 · -4.125 (-4.187 … -4.063) · 0/3 | fetch |
| str | 8 KiB | 0.625 / 1.092 · +0.467 (+0.395 … +0.538) · 3/3 | 0.317 / 0.550 · +0.233 (-0.047 … +0.513) · 3/3 | 0.392 / 0.658 · +0.267 (+0.123 … +0.410) · 3/3 | **changes**: eval, inconclusive, eval |
| str | 12 KiB | 0.642 / 1.167 · +0.525 (+0.240 … +0.810) · 3/3 | 0.317 / 0.692 · +0.375 (-0.110 … +0.860) · 3/3 | 0.392 / 0.692 · +0.300 (+0.192 … +0.408) · 3/3 | **changes**: eval, inconclusive, eval |
| str | 16 KiB | 0.725 / 1.225 · +0.500 (+0.376 … +0.624) · 3/3 | 0.300 / 0.642 · +0.342 (+0.107 … +0.577) · 3/3 | 0.325 / 0.625 · +0.300 (+0.176 … +0.424) · 3/3 | eval |
| str | 24 KiB | 0.708 / 1.325 · +0.617 (+0.366 … +0.868) · 3/3 | 0.358 / 0.708 · +0.350 (+0.288 … +0.412) · 3/3 | 0.350 / 0.708 · +0.358 (+0.140 … +0.576) · 3/3 | eval |
| str | 32 KiB | 0.900 / 1.533 · +0.633 (+0.477 … +0.790) · 3/3 | 0.358 / 0.683 · +0.325 (+0.217 … +0.433) · 3/3 | 0.300 / 0.667 · +0.367 (+0.108 … +0.625) · 3/3 | eval |
| str | 48 KiB | 1.033 / 1.725 · +0.692 (+0.535 … +0.848) · 3/3 | 0.450 / 0.808 · +0.358 (+0.263 … +0.453) · 3/3 | 0.433 / 0.750 · +0.317 (-0.063 … +0.696) · 3/3 | **changes**: eval, eval, inconclusive |
| str | 64 KiB | 1.150 / 1.833 · +0.683 (+0.185 … +1.181) · 3/3 | 0.467 / 0.883 · +0.417 (+0.098 … +0.735) · 3/3 | 0.492 / 0.900 · +0.408 (+0.190 … +0.626) · 3/3 | eval |
| str | 96 KiB | 1.558 / 2.383 · +0.825 (+0.610 … +1.040) · 3/3 | 0.550 / 1.025 · +0.475 (-0.117 … +1.067) · 3/3 | 0.442 / 0.983 · +0.542 (+0.385 … +0.698) · 3/3 | **changes**: eval, inconclusive, eval |
| str | 128 KiB | 1.950 / 2.717 · +0.767 (+0.392 … +1.141) · 3/3 | 0.658 / 1.250 · +0.592 (+0.435 … +0.748) · 3/3 | 0.733 / 1.283 · +0.550 (-0.150 … +1.250) · 3/3 | **changes**: eval, eval, inconclusive |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| linux-4800h | linux | channel | debug | 12 | -1.050 (rows/48 KiB) | rows/8 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | str/64 KiB, str/96 KiB, str/128 KiB |
| linux-4800h | linux | channel | debug-opt | 12 | -0.917 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/8 KiB, str/12 KiB | str/64 KiB, str/128 KiB |
| linux-4800h | linux | channel | release | 12 | -1.008 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/48 KiB | str/64 KiB, str/96 KiB |

## Where the variant changes the faster route

- linux-4800h/channel/rows/12 KiB: debug eval, debug-opt inconclusive, release inconclusive
- linux-4800h/channel/rows/24 KiB: debug inconclusive, debug-opt fetch, release fetch
- linux-4800h/channel/str/8 KiB: debug eval, debug-opt inconclusive, release eval
- linux-4800h/channel/str/12 KiB: debug eval, debug-opt inconclusive, release eval
- linux-4800h/channel/str/48 KiB: debug eval, debug-opt eval, release inconclusive
- linux-4800h/channel/str/96 KiB: debug eval, debug-opt inconclusive, release eval
- linux-4800h/channel/str/128 KiB: debug eval, debug-opt eval, release inconclusive
