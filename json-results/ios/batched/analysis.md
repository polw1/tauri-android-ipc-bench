# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## iphone15promax · ios · WebView 8624.5.1.10.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `iphone15promax-debug.log`, `iphone15promax-debug-opt.log`, `iphone15promax-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 8 KiB | 0.552 / 0.660 · +0.107 (+0.089 … +0.126) · 3/3 | 0.395 / 0.448 · +0.053 (+0.040 … +0.066) · 3/3 | 0.410 / 0.469 · +0.059 (+0.037 … +0.081) · 3/3 | eval |
| rows | 12 KiB | 0.717 / 0.754 · +0.037 (+0.012 … +0.062) · 3/3 | 0.502 / 0.483 · -0.018 (-0.050 … +0.013) · 0/3 | 0.508 / 0.496 · -0.012 (-0.093 … +0.068) · 1/3 | **changes**: eval, inconclusive, inconclusive |
| rows | 16 KiB | 0.890 / 0.853 · -0.037 (-0.107 … +0.032) · 0/3 | 0.632 / 0.551 · -0.081 (-0.145 … -0.017) · 0/3 | 0.606 / 0.490 · -0.116 (-0.139 … -0.092) · 0/3 | **changes**: inconclusive, fetch, fetch |
| rows | 24 KiB | 1.250 / 1.160 · -0.090 (-0.533 … +0.353) · 1/3 | 0.813 / 0.545 · -0.268 (-0.300 … -0.237) · 0/3 | 0.824 / 0.549 · -0.275 (-0.286 … -0.264) · 0/3 | **changes**: inconclusive, fetch, fetch |
| rows | 32 KiB | 1.542 / 1.178 · -0.364 (-0.444 … -0.284) · 0/3 | 0.985 / 0.575 · -0.410 (-0.453 … -0.367) · 0/3 | 1.056 / 0.623 · -0.433 (-0.486 … -0.379) · 0/3 | fetch |
| rows | 48 KiB | 2.217 / 1.546 · -0.671 (-0.752 … -0.590) · 0/3 | 1.406 / 0.668 · -0.737 (-0.814 … -0.661) · 0/3 | 1.529 / 0.703 · -0.826 (-0.948 … -0.703) · 0/3 | fetch |
| rows | 64 KiB | 2.858 / 1.837 · -1.021 (-1.098 … -0.943) · 0/3 | 1.809 / 0.732 · -1.078 (-1.149 … -1.006) · 0/3 | 1.927 / 0.764 · -1.163 (-1.368 … -0.957) · 0/3 | fetch |
| rows | 96 KiB | 4.261 / 2.488 · -1.772 (-2.041 … -1.504) · 0/3 | 2.667 / 0.852 · -1.816 (-1.919 … -1.712) · 0/3 | 2.787 / 0.899 · -1.887 (-1.974 … -1.801) · 0/3 | fetch |
| rows | 128 KiB | 5.686 / 3.167 · -2.518 (-2.665 … -2.371) · 0/3 | 3.649 / 1.035 · -2.614 (-2.756 … -2.472) · 0/3 | 3.883 / 1.062 · -2.822 (-3.142 … -2.501) · 0/3 | fetch |
| str | 8 KiB | 0.314 / 0.568 · +0.253 (+0.197 … +0.310) · 3/3 | 0.259 / 0.431 · +0.172 (+0.126 … +0.217) · 3/3 | 0.267 / 0.513 · +0.247 (+0.019 … +0.474) · 3/3 | eval |
| str | 12 KiB | 0.383 / 0.587 · +0.203 (+0.115 … +0.291) · 3/3 | 0.250 / 0.427 · +0.178 (+0.161 … +0.194) · 3/3 | 0.264 / 0.447 · +0.183 (+0.154 … +0.211) · 3/3 | eval |
| str | 16 KiB | 0.363 / 0.568 · +0.205 (+0.142 … +0.268) · 3/3 | 0.271 / 0.427 · +0.157 (+0.110 … +0.204) · 3/3 | 0.286 / 0.454 · +0.168 (+0.084 … +0.253) · 3/3 | eval |
| str | 24 KiB | 0.455 / 0.663 · +0.208 (+0.127 … +0.289) · 3/3 | 0.289 / 0.439 · +0.150 (+0.097 … +0.203) · 3/3 | 0.328 / 0.530 · +0.202 (-0.019 … +0.422) · 3/3 | **changes**: eval, eval, inconclusive |
| str | 32 KiB | 0.490 / 0.676 · +0.186 (+0.098 … +0.274) · 3/3 | 0.328 / 0.453 · +0.126 (+0.082 … +0.169) · 3/3 | 0.357 / 0.530 · +0.173 (-0.021 … +0.368) · 3/3 | **changes**: eval, eval, inconclusive |
| str | 48 KiB | 0.599 / 0.773 · +0.174 (-0.005 … +0.354) · 3/3 | 0.371 / 0.498 · +0.128 (-0.052 … +0.307) · 3/3 | 0.393 / 0.501 · +0.108 (+0.052 … +0.165) · 3/3 | **changes**: inconclusive, inconclusive, eval |
| str | 64 KiB | 0.691 / 0.818 · +0.128 (-0.002 … +0.257) · 3/3 | 0.425 / 0.517 · +0.092 (-0.063 … +0.247) · 3/3 | 0.496 / 0.539 · +0.043 (-0.094 … +0.181) · 2/3 | inconclusive |
| str | 96 KiB | 0.921 / 0.968 · +0.047 (-0.034 … +0.127) · 3/3 | 0.527 / 0.505 · -0.022 (-0.064 … +0.021) · 0/3 | 0.563 / 0.613 · +0.049 (-0.164 … +0.262) · 2/3 | inconclusive |
| str | 128 KiB | 1.099 / 1.112 · +0.013 (-0.095 … +0.120) · 1/3 | 0.603 / 0.559 · -0.043 (-0.144 … +0.058) · 1/3 | 0.598 / 0.526 · -0.072 (-0.100 … -0.043) · 0/3 | **changes**: inconclusive, inconclusive, fetch |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| iphone15promax | ios | channel | debug | 12 | -0.671 (rows/48 KiB) | rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/48 KiB | — |
| iphone15promax | ios | channel | debug-opt | 12 | -0.737 (rows/48 KiB) | rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/48 KiB | — |
| iphone15promax | ios | channel | release | 12 | -0.826 (rows/48 KiB) | rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/24 KiB, str/32 KiB | — |

## Where the variant changes the faster route

- iphone15promax/channel/rows/12 KiB: debug eval, debug-opt inconclusive, release inconclusive
- iphone15promax/channel/rows/16 KiB: debug inconclusive, debug-opt fetch, release fetch
- iphone15promax/channel/rows/24 KiB: debug inconclusive, debug-opt fetch, release fetch
- iphone15promax/channel/str/24 KiB: debug eval, debug-opt eval, release inconclusive
- iphone15promax/channel/str/32 KiB: debug eval, debug-opt eval, release inconclusive
- iphone15promax/channel/str/48 KiB: debug inconclusive, debug-opt inconclusive, release eval
- iphone15promax/channel/str/128 KiB: debug inconclusive, debug-opt inconclusive, release fetch
