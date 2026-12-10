# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## iphone15promax · ios · WebView 8624.5.1.10.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `iphone15promax-debug.log`, `iphone15promax-debug-opt.log`, `iphone15promax-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 28 KiB | 1.165 / 0.970 · -0.195 (-0.246 … -0.144) · 0/5 | 0.720 / 0.455 · -0.265 (-0.343 … -0.187) · 0/5 | 0.810 / 0.535 · -0.275 (-0.365 … -0.185) · 0/5 | fetch |
| rows | 30 KiB | 1.185 / 0.960 · -0.225 (-0.310 … -0.140) · 0/5 | 0.790 / 0.505 · -0.285 (-0.353 … -0.217) · 0/5 | 0.920 / 0.560 · -0.360 (-0.503 … -0.217) · 0/5 | fetch |
| rows | 32 KiB | 1.290 / 1.020 · -0.270 (-0.376 … -0.164) · 0/5 | 0.865 / 0.540 · -0.325 (-0.702 … +0.052) · 1/5 | 0.925 / 0.585 · -0.340 (-0.447 … -0.233) · 0/5 | **changes**: fetch, inconclusive, fetch |
| rows | 64 KiB | 2.330 / 1.550 · -0.780 (-0.874 … -0.686) · 0/5 | 1.505 / 0.645 · -0.860 (-1.050 … -0.670) · 0/5 | 1.720 / 0.660 · -1.060 (-1.191 … -0.929) · 0/5 | fetch |
| rows | 72 KiB | 2.675 / 1.675 · -1.000 (-1.088 … -0.912) · 0/5 | 1.585 / 0.660 · -0.925 (-1.001 … -0.849) · 0/5 | 1.915 / 0.705 · -1.210 (-1.411 … -1.009) · 0/5 | fetch |
| rows | 80 KiB | 2.905 / 1.830 · -1.075 (-1.097 … -1.053) · 0/5 | 1.765 / 0.660 · -1.105 (-1.209 … -1.001) · 0/5 | 2.110 / 0.805 · -1.305 (-1.413 … -1.197) · 0/5 | fetch |
| rows | 88 KiB | 3.230 / 1.960 · -1.270 (-1.385 … -1.155) · 0/5 | 1.990 / 0.730 · -1.260 (-1.369 … -1.151) · 0/5 | 2.310 / 0.840 · -1.470 (-1.627 … -1.313) · 0/5 | fetch |
| rows | 96 KiB | 3.560 / 2.140 · -1.420 (-1.620 … -1.220) · 0/5 | 2.210 / 0.740 · -1.470 (-1.593 … -1.347) · 0/5 | 2.515 / 0.850 · -1.665 (-1.960 … -1.370) · 0/5 | fetch |
| str | 28 KiB | 0.370 / 0.545 · +0.175 (+0.121 … +0.229) · 5/5 | 0.270 / 0.365 · +0.095 (+0.081 … +0.109) · 5/5 | 0.250 / 0.380 · +0.130 (+0.104 … +0.156) · 5/5 | eval |
| str | 30 KiB | 0.410 / 0.625 · +0.215 (+0.084 … +0.346) · 5/5 | 0.235 / 0.375 · +0.140 (+0.036 … +0.244) · 5/5 | 0.250 / 0.395 · +0.145 (+0.131 … +0.159) · 5/5 | eval |
| str | 32 KiB | 0.395 / 0.595 · +0.200 (+0.169 … +0.231) · 5/5 | 0.220 / 0.375 · +0.155 (+0.081 … +0.229) · 5/5 | 0.280 / 0.415 · +0.135 (+0.088 … +0.182) · 5/5 | eval |
| str | 64 KiB | 0.560 / 0.795 · +0.235 (+0.011 … +0.459) · 4/5 | 0.340 / 0.405 · +0.065 (+0.037 … +0.093) · 5/5 | 0.370 / 0.450 · +0.080 (+0.046 … +0.114) · 5/5 | eval |
| str | 72 KiB | 0.630 / 0.745 · +0.115 (+0.059 … +0.171) · 5/5 | 0.345 / 0.445 · +0.100 (-0.008 … +0.208) · 5/5 | 0.440 / 0.560 · +0.120 (-0.043 … +0.283) · 5/5 | **changes**: eval, inconclusive, inconclusive |
| str | 80 KiB | 0.685 / 0.755 · +0.070 (-0.110 … +0.250) · 4/5 | 0.440 / 0.415 · -0.025 (-0.182 … +0.132) · 4/5 | 0.385 / 0.450 · +0.065 (+0.018 … +0.112) · 5/5 | **changes**: inconclusive, inconclusive, eval |
| str | 88 KiB | 0.700 / 0.790 · +0.090 (+0.055 … +0.125) · 5/5 | 0.335 / 0.415 · +0.080 (+0.020 … +0.140) · 5/5 | 0.445 / 0.495 · +0.050 (-0.026 … +0.126) · 4/5 | **changes**: eval, eval, inconclusive |
| str | 96 KiB | 0.735 / 0.805 · +0.070 (+0.024 … +0.116) · 5/5 | 0.395 / 0.420 · +0.025 (-0.006 … +0.056) · 3/5 | 0.440 / 0.460 · +0.020 (-0.006 … +0.046) · 3/5 | **changes**: eval, inconclusive, inconclusive |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| iphone15promax | ios | channel | debug | 6 | -0.270 (rows/32 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | str/64 KiB, str/72 KiB, str/88 KiB, str/96 KiB |
| iphone15promax | ios | channel | debug-opt | 6 | -0.325 (rows/32 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | str/64 KiB, str/88 KiB |
| iphone15promax | ios | channel | release | 6 | -0.360 (rows/30 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | str/64 KiB, str/80 KiB |

## Where the variant changes the faster route

- iphone15promax/channel/rows/32 KiB: debug fetch, debug-opt inconclusive, release fetch
- iphone15promax/channel/str/72 KiB: debug eval, debug-opt inconclusive, release inconclusive
- iphone15promax/channel/str/80 KiB: debug inconclusive, debug-opt inconclusive, release eval
- iphone15promax/channel/str/88 KiB: debug eval, debug-opt eval, release inconclusive
- iphone15promax/channel/str/96 KiB: debug eval, debug-opt inconclusive, release inconclusive
