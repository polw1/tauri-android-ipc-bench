# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## mac-m1 · macos · WebView 20621.3.11.11.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `mac-m1-debug.log`, `mac-m1-debug-opt.log`, `mac-m1-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 28 KiB | 1.405 / 1.180 · -0.225 (-0.298 … -0.152) · 0/5 | 0.945 / 0.635 · -0.310 (-0.410 … -0.210) · 0/5 | 0.960 / 0.645 · -0.315 (-0.357 … -0.273) · 0/5 | fetch |
| rows | 30 KiB | 1.475 / 1.205 · -0.270 (-0.296 … -0.244) · 0/5 | 1.015 / 0.680 · -0.335 (-0.416 … -0.254) · 0/5 | 0.995 / 0.610 · -0.385 (-0.567 … -0.203) · 0/5 | fetch |
| rows | 32 KiB | 1.560 / 1.230 · -0.330 (-0.404 … -0.256) · 0/5 | 1.090 / 0.665 · -0.425 (-0.469 … -0.381) · 0/5 | 1.050 / 0.665 · -0.385 (-0.420 … -0.350) · 0/5 | fetch |
| rows | 64 KiB | 3.000 / 1.860 · -1.140 (-1.211 … -1.069) · 0/5 | 2.050 / 0.845 · -1.205 (-1.288 … -1.122) · 0/5 | 2.010 / 0.810 · -1.200 (-1.326 … -1.074) · 0/5 | fetch |
| rows | 72 KiB | 3.380 / 2.040 · -1.340 (-1.408 … -1.272) · 0/5 | 2.230 / 0.870 · -1.360 (-1.481 … -1.239) · 0/5 | 2.205 / 0.825 · -1.380 (-1.499 … -1.261) · 0/5 | fetch |
| rows | 80 KiB | 3.625 / 2.180 · -1.445 (-1.491 … -1.399) · 0/5 | 2.485 / 0.870 · -1.615 (-1.693 … -1.537) · 0/5 | 2.425 / 0.870 · -1.555 (-1.712 … -1.398) · 0/5 | fetch |
| rows | 88 KiB | 4.005 / 2.405 · -1.600 (-1.658 … -1.542) · 0/5 | 2.710 / 0.965 · -1.745 (-1.914 … -1.576) · 0/5 | 2.515 / 0.915 · -1.600 (-1.785 … -1.415) · 0/5 | fetch |
| rows | 96 KiB | 4.450 / 2.480 · -1.970 (-2.104 … -1.836) · 0/5 | 2.965 / 0.940 · -2.025 (-2.069 … -1.981) · 0/5 | 2.990 / 0.985 · -2.005 (-2.061 … -1.949) · 0/5 | fetch |
| str | 28 KiB | 0.470 / 0.755 · +0.285 (+0.162 … +0.408) · 5/5 | 0.315 / 0.525 · +0.210 (+0.139 … +0.281) · 5/5 | 0.270 / 0.510 · +0.240 (+0.193 … +0.287) · 5/5 | eval |
| str | 30 KiB | 0.485 / 0.795 · +0.310 (+0.249 … +0.371) · 5/5 | 0.340 / 0.545 · +0.205 (+0.111 … +0.299) · 5/5 | 0.280 / 0.560 · +0.280 (+0.178 … +0.382) · 5/5 | eval |
| str | 32 KiB | 0.500 / 0.775 · +0.275 (+0.226 … +0.324) · 5/5 | 0.305 / 0.520 · +0.215 (+0.118 … +0.312) · 5/5 | 0.275 / 0.540 · +0.265 (+0.173 … +0.357) · 5/5 | eval |
| str | 64 KiB | 0.650 / 0.920 · +0.270 (+0.214 … +0.326) · 5/5 | 0.375 / 0.585 · +0.210 (+0.126 … +0.294) · 5/5 | 0.385 / 0.585 · +0.200 (+0.134 … +0.266) · 5/5 | eval |
| str | 72 KiB | 0.740 / 0.970 · +0.230 (+0.150 … +0.310) · 5/5 | 0.395 / 0.555 · +0.160 (+0.104 … +0.216) · 5/5 | 0.390 / 0.565 · +0.175 (+0.131 … +0.219) · 5/5 | eval |
| str | 80 KiB | 0.800 / 1.010 · +0.210 (+0.158 … +0.262) · 5/5 | 0.385 / 0.595 · +0.210 (+0.089 … +0.331) · 5/5 | 0.395 / 0.560 · +0.165 (+0.109 … +0.221) · 5/5 | eval |
| str | 88 KiB | 0.800 / 1.050 · +0.250 (+0.154 … +0.346) · 5/5 | 0.445 / 0.590 · +0.145 (+0.041 … +0.249) · 5/5 | 0.440 / 0.600 · +0.160 (+0.104 … +0.216) · 5/5 | eval |
| str | 96 KiB | 0.900 / 1.075 · +0.175 (+0.113 … +0.237) · 5/5 | 0.420 / 0.570 · +0.150 (+0.119 … +0.181) · 5/5 | 0.410 / 0.560 · +0.150 (+0.088 … +0.212) · 5/5 | eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| mac-m1 | macos | channel | debug | 6 | -0.330 (rows/32 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | str/64 KiB, str/72 KiB, str/80 KiB, str/88 KiB, str/96 KiB |
| mac-m1 | macos | channel | debug-opt | 6 | -0.425 (rows/32 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | str/64 KiB, str/72 KiB, str/80 KiB, str/88 KiB, str/96 KiB |
| mac-m1 | macos | channel | release | 6 | -0.385 (rows/30 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | str/64 KiB, str/72 KiB, str/80 KiB, str/88 KiB, str/96 KiB |

## Where the variant changes the faster route

- None.
