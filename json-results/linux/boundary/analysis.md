# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## linux-4800h · linux · WebView 2.52.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `linux-4800h-debug.log`, `linux-4800h-debug-opt.log`, `linux-4800h-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 28 KiB | 2.940 / 2.360 · -0.580 (-0.955 … -0.205) · 0/5 | 1.770 / 1.305 · -0.465 (-0.768 … -0.162) · 0/5 | 1.625 / 1.235 · -0.390 (-0.577 … -0.203) · 0/5 | fetch |
| rows | 30 KiB | 2.995 / 2.490 · -0.505 (-0.805 … -0.205) · 0/5 | 1.805 / 1.330 · -0.475 (-0.676 … -0.274) · 0/5 | 1.745 / 1.245 · -0.500 (-0.655 … -0.345) · 0/5 | fetch |
| rows | 32 KiB | 3.160 / 2.535 · -0.625 (-0.931 … -0.319) · 0/5 | 1.780 / 1.210 · -0.570 (-0.729 … -0.411) · 0/5 | 1.910 / 1.255 · -0.655 (-0.757 … -0.553) · 0/5 | fetch |
| rows | 64 KiB | 5.895 / 4.100 · -1.795 (-2.029 … -1.561) · 0/5 | 3.430 / 1.930 · -1.500 (-1.795 … -1.205) · 0/5 | 3.545 / 1.955 · -1.590 (-1.872 … -1.308) · 0/5 | fetch |
| rows | 72 KiB | 6.445 / 4.400 · -2.045 (-2.463 … -1.627) · 0/5 | 3.905 / 1.935 · -1.970 (-2.264 … -1.676) · 0/5 | 3.905 / 2.050 · -1.855 (-2.080 … -1.630) · 0/5 | fetch |
| rows | 80 KiB | 6.945 / 4.740 · -2.205 (-2.692 … -1.718) · 0/5 | 4.200 / 2.125 · -2.075 (-2.280 … -1.870) · 0/5 | 4.185 / 2.110 · -2.075 (-2.193 … -1.957) · 0/5 | fetch |
| rows | 88 KiB | 7.575 / 5.295 · -2.280 (-2.558 … -2.002) · 0/5 | 4.690 / 2.200 · -2.490 (-2.897 … -2.083) · 0/5 | 4.555 / 2.320 · -2.235 (-2.419 … -2.051) · 0/5 | fetch |
| rows | 96 KiB | 8.160 / 5.370 · -2.790 (-2.994 … -2.586) · 0/5 | 5.050 / 2.220 · -2.830 (-3.107 … -2.553) · 0/5 | 5.065 / 2.400 · -2.665 (-2.832 … -2.498) · 0/5 | fetch |
| str | 28 KiB | 0.900 / 1.575 · +0.675 (+0.448 … +0.902) · 5/5 | 0.460 / 0.780 · +0.320 (+0.223 … +0.417) · 5/5 | 0.470 / 0.845 · +0.375 (+0.279 … +0.471) · 5/5 | eval |
| str | 30 KiB | 0.915 / 1.575 · +0.660 (+0.568 … +0.752) · 5/5 | 0.470 / 0.805 · +0.335 (+0.151 … +0.519) · 5/5 | 0.440 / 0.885 · +0.445 (+0.220 … +0.670) · 5/5 | eval |
| str | 32 KiB | 0.955 / 1.560 · +0.605 (+0.531 … +0.679) · 5/5 | 0.415 / 0.845 · +0.430 (+0.350 … +0.510) · 5/5 | 0.445 / 0.840 · +0.395 (+0.263 … +0.527) · 5/5 | eval |
| str | 64 KiB | 1.265 / 1.915 · +0.650 (+0.524 … +0.776) · 5/5 | 0.525 / 1.085 · +0.560 (+0.361 … +0.759) · 5/5 | 0.570 / 0.960 · +0.390 (+0.295 … +0.485) · 5/5 | eval |
| str | 72 KiB | 1.350 / 1.945 · +0.595 (+0.406 … +0.784) · 5/5 | 0.580 / 1.040 · +0.460 (+0.262 … +0.658) · 5/5 | 0.595 / 0.950 · +0.355 (+0.244 … +0.466) · 5/5 | eval |
| str | 80 KiB | 1.355 / 2.025 · +0.670 (+0.444 … +0.896) · 5/5 | 0.655 / 1.160 · +0.505 (+0.328 … +0.682) · 5/5 | 0.625 / 1.035 · +0.410 (+0.212 … +0.608) · 5/5 | eval |
| str | 88 KiB | 1.445 / 1.980 · +0.535 (+0.338 … +0.732) · 5/5 | 0.580 / 1.055 · +0.475 (+0.315 … +0.635) · 5/5 | 0.750 / 1.130 · +0.380 (+0.208 … +0.552) · 5/5 | eval |
| str | 96 KiB | 1.605 / 2.210 · +0.605 (+0.363 … +0.847) · 5/5 | 0.755 / 1.175 · +0.420 (+0.224 … +0.616) · 5/5 | 0.635 / 1.160 · +0.525 (+0.393 … +0.657) · 5/5 | eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| linux-4800h | linux | channel | debug | 6 | -0.625 (rows/32 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | str/64 KiB, str/72 KiB, str/80 KiB, str/88 KiB, str/96 KiB |
| linux-4800h | linux | channel | debug-opt | 6 | -0.570 (rows/32 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | str/64 KiB, str/72 KiB, str/80 KiB, str/88 KiB, str/96 KiB |
| linux-4800h | linux | channel | release | 6 | -0.655 (rows/32 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | str/64 KiB, str/72 KiB, str/80 KiB, str/88 KiB, str/96 KiB |

## Where the variant changes the faster route

- None.
