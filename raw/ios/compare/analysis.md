# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## iphone15promax-compare · ios · WebView 8624.5.1.10.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `iphone15promax-release-compare.log`

| Shape | Size | release | Faster route |
|---|---|---|---|
| rows | 32 KiB | 0.817 / 0.525 · -0.292 (-0.813 … +0.229) · 0/3 | inconclusive |
| rows | 48 KiB | 1.117 / 0.583 · -0.533 (-0.605 … -0.462) · 0/3 | fetch |
| rows | 56 KiB | 1.292 / 0.550 · -0.742 (-1.000 … -0.483) · 0/3 | fetch |
| rows | 65,535 B | 1.542 / 0.617 · -0.925 (-1.196 … -0.654) · 0/3 | fetch |
| rows | 64 KiB | 1.375 / 0.592 · -0.783 (-1.042 … -0.525) · 0/3 | fetch |
| str | 32 KiB | 0.242 / 0.383 · +0.142 (-0.076 … +0.360) · 3/3 | inconclusive |
| str | 48 KiB | 0.267 / 0.375 · +0.108 (+0.072 … +0.144) · 3/3 | eval |
| str | 56 KiB | 0.317 / 0.392 · +0.075 (+0.013 … +0.137) · 3/3 | eval |
| str | 65,535 B | 0.308 / 0.408 · +0.100 (-0.024 … +0.224) · 3/3 | inconclusive |
| str | 64 KiB | 0.350 / 0.400 · +0.050 (-0.012 … +0.112) · 3/3 | inconclusive |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| iphone15promax-compare | ios | channel | release | 8 | -0.925 (rows/65,535 B) | rows/32 KiB, rows/48 KiB, rows/56 KiB, rows/65,535 B, str/32 KiB, str/65,535 B | — |

## Where the variant changes the faster route

- None.
