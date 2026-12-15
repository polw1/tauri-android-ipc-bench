# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## iphone15promax · ios · WebView 8624.5.1.10.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `iphone15promax-debug-opt.log`, `iphone15promax-release.log`

| Shape | Size | debug-opt | release | Faster route |
|---|---|---|---|---|
| rows | 8 KiB | 0.419 / 0.478 · +0.059 (+0.039 … +0.079) · 5/5 | 0.472 / 0.546 · +0.074 (+0.066 … +0.082) · 5/5 | eval |
| rows | 9 KiB | 0.449 / 0.494 · +0.045 (+0.041 … +0.049) · 5/5 | 0.520 / 0.573 · +0.053 (+0.044 … +0.062) · 5/5 | eval |
| rows | 10,239 B | 0.503 / 0.518 · +0.015 (-0.037 … +0.067) · 4/5 | 0.561 / 0.590 · +0.029 (+0.013 … +0.044) · 5/5 | **changes**: inconclusive, eval |
| rows | 10 KiB | 0.472 / 0.505 · +0.033 (+0.025 … +0.040) · 5/5 | 0.543 / 0.580 · +0.037 (+0.025 … +0.049) · 5/5 | eval |
| rows | 11 KiB | 0.522 / 0.552 · +0.031 (-0.023 … +0.085) · 5/5 | 0.607 / 0.645 · +0.039 (-0.039 … +0.117) · 4/5 | inconclusive |
| rows | 12,287 B | 0.556 / 0.545 · -0.010 (-0.015 … -0.006) · 0/5 | 0.662 / 0.629 · -0.033 (-0.103 … +0.036) · 1/5 | **changes**: fetch, inconclusive |
| rows | 12 KiB | 0.567 / 0.549 · -0.018 (-0.030 … -0.005) · 0/5 | 0.645 / 0.661 · +0.016 (-0.037 … +0.069) · 3/5 | **changes**: fetch, inconclusive |
| rows | 14 KiB | 0.611 / 0.563 · -0.047 (-0.054 … -0.040) · 0/5 | 0.669 / 0.668 · -0.001 (-0.114 … +0.112) · 1/5 | **changes**: fetch, inconclusive |
| rows | 16,383 B | 0.702 / 0.585 · -0.117 (-0.149 … -0.085) · 0/5 | 0.753 / 0.693 · -0.060 (-0.110 … -0.010) · 0/5 | fetch |
| rows | 16 KiB | 0.730 / 0.608 · -0.122 (-0.201 … -0.044) · 0/5 | 0.797 / 0.682 · -0.115 (-0.178 … -0.053) · 0/5 | fetch |
| str | 8 KiB | 0.265 / 0.456 · +0.191 (+0.159 … +0.223) · 5/5 | 0.288 / 0.509 · +0.221 (+0.210 … +0.232) · 5/5 | eval |
| str | 9 KiB | 0.264 / 0.468 · +0.204 (+0.179 … +0.229) · 5/5 | 0.295 / 0.519 · +0.224 (+0.213 … +0.235) · 5/5 | eval |
| str | 10,239 B | 0.276 / 0.479 · +0.203 (+0.171 … +0.236) · 5/5 | 0.345 / 0.537 · +0.192 (+0.112 … +0.272) · 5/5 | eval |
| str | 10 KiB | 0.307 / 0.477 · +0.170 (+0.118 … +0.223) · 5/5 | 0.303 / 0.524 · +0.221 (+0.204 … +0.238) · 5/5 | eval |
| str | 11 KiB | 0.268 / 0.456 · +0.188 (+0.171 … +0.206) · 5/5 | 0.310 / 0.538 · +0.227 (+0.196 … +0.258) · 5/5 | eval |
| str | 12,287 B | 0.268 / 0.455 · +0.187 (+0.165 … +0.208) · 5/5 | 0.305 / 0.517 · +0.212 (+0.204 … +0.221) · 5/5 | eval |
| str | 12 KiB | 0.274 / 0.455 · +0.181 (+0.163 … +0.199) · 5/5 | 0.309 / 0.528 · +0.220 (+0.197 … +0.242) · 5/5 | eval |
| str | 14 KiB | 0.273 / 0.454 · +0.181 (+0.164 … +0.198) · 5/5 | 0.313 / 0.519 · +0.206 (+0.195 … +0.218) · 5/5 | eval |
| str | 16,383 B | 0.286 / 0.458 · +0.172 (+0.152 … +0.191) · 5/5 | 0.329 / 0.528 · +0.199 (+0.174 … +0.224) · 5/5 | eval |
| str | 16 KiB | 0.292 / 0.501 · +0.209 (+0.102 … +0.315) · 5/5 | 0.329 / 0.514 · +0.185 (+0.164 … +0.206) · 5/5 | eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| iphone15promax | ios | channel | debug-opt | 20 | -0.122 (rows/16 KiB) | rows/10,239 B, rows/11 KiB, rows/12,287 B, rows/12 KiB, rows/14 KiB, rows/16,383 B, rows/16 KiB | — |
| iphone15promax | ios | channel | release | 20 | -0.115 (rows/16 KiB) | rows/11 KiB, rows/12,287 B, rows/12 KiB, rows/14 KiB, rows/16,383 B, rows/16 KiB | — |

## Where the variant changes the faster route

- iphone15promax/channel/rows/10,239 B: debug-opt inconclusive, release eval
- iphone15promax/channel/rows/12,287 B: debug-opt fetch, release inconclusive
- iphone15promax/channel/rows/12 KiB: debug-opt fetch, release inconclusive
- iphone15promax/channel/rows/14 KiB: debug-opt fetch, release inconclusive
