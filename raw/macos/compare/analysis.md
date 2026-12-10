# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## mac-m1-compare · macos · WebView 20621.3.11.11.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `mac-m1-release-compare.log`

| Shape | Size | release | Faster route |
|---|---|---|---|
| rows | 32 KiB | 1.017 / 0.642 · -0.375 (-0.539 … -0.211) · 0/3 | fetch |
| rows | 48 KiB | 1.542 / 0.733 · -0.808 (-0.938 … -0.679) · 0/3 | fetch |
| rows | 56 KiB | 1.767 / 0.800 · -0.967 (-1.003 … -0.931) · 0/3 | fetch |
| rows | 65,535 B | 1.983 / 0.800 · -1.183 (-1.278 … -1.088) · 0/3 | fetch |
| rows | 64 KiB | 2.008 / 0.792 · -1.217 (-1.416 … -1.017) · 0/3 | fetch |
| str | 32 KiB | 0.283 / 0.492 · +0.208 (+0.079 … +0.338) · 3/3 | eval |
| str | 48 KiB | 0.350 / 0.567 · +0.217 (+0.060 … +0.373) · 3/3 | eval |
| str | 56 KiB | 0.350 / 0.533 · +0.183 (+0.088 … +0.278) · 3/3 | eval |
| str | 65,535 B | 0.383 / 0.583 · +0.200 (+0.036 … +0.364) · 3/3 | eval |
| str | 64 KiB | 0.333 / 0.558 · +0.225 (+0.117 … +0.333) · 3/3 | eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| mac-m1-compare | macos | channel | release | 8 | -1.183 (rows/65,535 B) | rows/32 KiB, rows/48 KiB, rows/56 KiB, rows/65,535 B | str/64 KiB |

## Where the variant changes the faster route

- None.
