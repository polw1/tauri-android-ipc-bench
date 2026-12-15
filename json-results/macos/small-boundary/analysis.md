# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## mac-m1 · macos · WebView 20621.3.11.11.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `mac-m1-debug-opt.log`, `mac-m1-release.log`

| Shape | Size | debug-opt | release | Faster route |
|---|---|---|---|---|
| rows | 8 KiB | 0.473 / 0.539 · +0.065 (+0.060 … +0.071) · 5/5 | 0.476 / 0.535 · +0.059 (+0.056 … +0.061) · 5/5 | eval |
| rows | 9 KiB | 0.500 / 0.540 · +0.039 (+0.033 … +0.046) · 5/5 | 0.503 / 0.544 · +0.041 (+0.037 … +0.046) · 5/5 | eval |
| rows | 10,239 B | 0.530 / 0.554 · +0.024 (+0.016 … +0.031) · 5/5 | 0.525 / 0.545 · +0.020 (+0.014 … +0.025) · 5/5 | eval |
| rows | 10 KiB | 0.522 / 0.542 · +0.020 (+0.013 … +0.027) · 5/5 | 0.525 / 0.543 · +0.018 (+0.011 … +0.026) · 5/5 | eval |
| rows | 11 KiB | 0.546 / 0.551 · +0.005 (-0.003 … +0.012) · 4/5 | 0.549 / 0.549 · +0.000 (-0.009 … +0.010) · 3/5 | inconclusive |
| rows | 12,287 B | 0.579 / 0.549 · -0.030 (-0.036 … -0.024) · 0/5 | 0.584 / 0.553 · -0.032 (-0.042 … -0.021) · 0/5 | fetch |
| rows | 12 KiB | 0.577 / 0.548 · -0.030 (-0.040 … -0.019) · 0/5 | 0.583 / 0.555 · -0.027 (-0.035 … -0.020) · 0/5 | fetch |
| rows | 14 KiB | 0.636 / 0.571 · -0.065 (-0.082 … -0.048) · 0/5 | 0.631 / 0.561 · -0.069 (-0.077 … -0.062) · 0/5 | fetch |
| rows | 16,383 B | 0.691 / 0.567 · -0.124 (-0.128 … -0.119) · 0/5 | 0.697 / 0.574 · -0.123 (-0.131 … -0.116) · 0/5 | fetch |
| rows | 16 KiB | 0.700 / 0.573 · -0.128 (-0.144 … -0.112) · 0/5 | 0.699 / 0.569 · -0.130 (-0.146 … -0.114) · 0/5 | fetch |
| str | 8 KiB | 0.288 / 0.502 · +0.215 (+0.213 … +0.216) · 5/5 | 0.285 / 0.496 · +0.211 (+0.205 … +0.217) · 5/5 | eval |
| str | 9 KiB | 0.285 / 0.499 · +0.214 (+0.208 … +0.220) · 5/5 | 0.285 / 0.490 · +0.205 (+0.196 … +0.215) · 5/5 | eval |
| str | 10,239 B | 0.289 / 0.499 · +0.210 (+0.202 … +0.219) · 5/5 | 0.286 / 0.495 · +0.209 (+0.205 … +0.212) · 5/5 | eval |
| str | 10 KiB | 0.287 / 0.497 · +0.209 (+0.205 … +0.214) · 5/5 | 0.290 / 0.499 · +0.209 (+0.193 … +0.224) · 5/5 | eval |
| str | 11 KiB | 0.289 / 0.500 · +0.211 (+0.205 … +0.216) · 5/5 | 0.293 / 0.500 · +0.207 (+0.197 … +0.217) · 5/5 | eval |
| str | 12,287 B | 0.293 / 0.500 · +0.207 (+0.203 … +0.211) · 5/5 | 0.293 / 0.506 · +0.212 (+0.203 … +0.221) · 5/5 | eval |
| str | 12 KiB | 0.294 / 0.499 · +0.205 (+0.200 … +0.210) · 5/5 | 0.294 / 0.498 · +0.204 (+0.195 … +0.212) · 5/5 | eval |
| str | 14 KiB | 0.301 / 0.507 · +0.206 (+0.198 … +0.214) · 5/5 | 0.299 / 0.502 · +0.204 (+0.200 … +0.207) · 5/5 | eval |
| str | 16,383 B | 0.310 / 0.510 · +0.200 (+0.193 … +0.208) · 5/5 | 0.306 / 0.502 · +0.196 (+0.192 … +0.201) · 5/5 | eval |
| str | 16 KiB | 0.307 / 0.503 · +0.195 (+0.191 … +0.200) · 5/5 | 0.309 / 0.503 · +0.194 (+0.187 … +0.201) · 5/5 | eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| mac-m1 | macos | channel | debug-opt | 20 | -0.128 (rows/16 KiB) | rows/11 KiB, rows/12,287 B, rows/12 KiB, rows/14 KiB, rows/16,383 B, rows/16 KiB | — |
| mac-m1 | macos | channel | release | 20 | -0.130 (rows/16 KiB) | rows/11 KiB, rows/12,287 B, rows/12 KiB, rows/14 KiB, rows/16,383 B, rows/16 KiB | — |

## Where the variant changes the faster route

- None.
