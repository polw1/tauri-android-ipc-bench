# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## linux-4800h · linux · WebView 2.52.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `linux-4800h-debug-opt.log`, `linux-4800h-release.log`

| Shape | Size | debug-opt | release | Faster route |
|---|---|---|---|---|
| rows | 8 KiB | 0.807 / 0.726 · -0.081 (-0.102 … -0.061) · 0/5 | 0.833 / 0.750 · -0.084 (-0.127 … -0.041) · 0/5 | fetch |
| rows | 9 KiB | 0.876 / 0.718 · -0.158 (-0.187 … -0.129) · 0/5 | 0.882 / 0.771 · -0.111 (-0.180 … -0.042) · 0/5 | fetch |
| rows | 10,239 B | 0.929 / 0.787 · -0.142 (-0.193 … -0.092) · 0/5 | 0.939 / 0.810 · -0.130 (-0.194 … -0.065) · 0/5 | fetch |
| rows | 10 KiB | 0.943 / 0.803 · -0.140 (-0.184 … -0.096) · 0/5 | 0.903 / 0.762 · -0.142 (-0.169 … -0.114) · 0/5 | fetch |
| rows | 11 KiB | 0.981 / 0.815 · -0.166 (-0.259 … -0.073) · 0/5 | 0.918 / 0.760 · -0.158 (-0.210 … -0.105) · 0/5 | fetch |
| rows | 12,287 B | 1.008 / 0.804 · -0.204 (-0.298 … -0.111) · 0/5 | 1.056 / 0.852 · -0.204 (-0.282 … -0.126) · 0/5 | fetch |
| rows | 12 KiB | 0.990 / 0.780 · -0.210 (-0.268 … -0.152) · 0/5 | 1.018 / 0.794 · -0.224 (-0.262 … -0.186) · 0/5 | fetch |
| rows | 14 KiB | 1.158 / 0.899 · -0.260 (-0.367 … -0.152) · 0/5 | 1.130 / 0.857 · -0.273 (-0.341 … -0.205) · 0/5 | fetch |
| rows | 16,383 B | 1.254 / 0.896 · -0.358 (-0.425 … -0.292) · 0/5 | 1.328 / 0.931 · -0.397 (-0.456 … -0.338) · 0/5 | fetch |
| rows | 16 KiB | 1.215 / 0.876 · -0.339 (-0.430 … -0.248) · 0/5 | 1.315 / 0.988 · -0.327 (-0.443 … -0.211) · 0/5 | fetch |
| str | 8 KiB | 0.400 / 0.548 · +0.148 (+0.132 … +0.165) · 5/5 | 0.399 / 0.540 · +0.141 (+0.127 … +0.155) · 5/5 | eval |
| str | 9 KiB | 0.398 / 0.559 · +0.162 (+0.137 … +0.186) · 5/5 | 0.399 / 0.541 · +0.143 (+0.121 … +0.164) · 5/5 | eval |
| str | 10,239 B | 0.426 / 0.565 · +0.139 (+0.101 … +0.177) · 5/5 | 0.386 / 0.534 · +0.148 (+0.140 … +0.156) · 5/5 | eval |
| str | 10 KiB | 0.415 / 0.542 · +0.126 (+0.107 … +0.146) · 5/5 | 0.394 / 0.543 · +0.149 (+0.117 … +0.182) · 5/5 | eval |
| str | 11 KiB | 0.404 / 0.537 · +0.133 (+0.116 … +0.150) · 5/5 | 0.410 / 0.578 · +0.168 (+0.140 … +0.196) · 5/5 | eval |
| str | 12,287 B | 0.432 / 0.608 · +0.177 (+0.143 … +0.210) · 5/5 | 0.452 / 0.638 · +0.186 (+0.128 … +0.243) · 5/5 | eval |
| str | 12 KiB | 0.429 / 0.596 · +0.167 (+0.152 … +0.182) · 5/5 | 0.407 / 0.585 · +0.178 (+0.157 … +0.199) · 5/5 | eval |
| str | 14 KiB | 0.436 / 0.601 · +0.165 (+0.146 … +0.183) · 5/5 | 0.413 / 0.576 · +0.163 (+0.128 … +0.197) · 5/5 | eval |
| str | 16,383 B | 0.462 / 0.619 · +0.158 (+0.137 … +0.178) · 5/5 | 0.401 / 0.577 · +0.177 (+0.135 … +0.218) · 5/5 | eval |
| str | 16 KiB | 0.467 / 0.628 · +0.161 (+0.134 … +0.187) · 5/5 | 0.410 / 0.585 · +0.174 (+0.101 … +0.248) · 5/5 | eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| linux-4800h | linux | channel | debug-opt | 20 | -0.358 (rows/16,383 B) | rows/8 KiB, rows/9 KiB, rows/10,239 B, rows/10 KiB, rows/11 KiB, rows/12,287 B, rows/12 KiB, rows/14 KiB, rows/16,383 B, rows/16 KiB | — |
| linux-4800h | linux | channel | release | 20 | -0.397 (rows/16,383 B) | rows/8 KiB, rows/9 KiB, rows/10,239 B, rows/10 KiB, rows/11 KiB, rows/12,287 B, rows/12 KiB, rows/14 KiB, rows/16,383 B, rows/16 KiB | — |

## Where the variant changes the faster route

- None.
