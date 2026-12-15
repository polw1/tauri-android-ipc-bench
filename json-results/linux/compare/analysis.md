# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## linux-4800h-compare · linux · WebView 2.52.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `linux-4800h-release-compare.log`

| Shape | Size | release | Faster route |
|---|---|---|---|
| rows | 32 KiB | 1.933 / 1.242 · -0.692 (-0.848 … -0.535) · 0/3 | fetch |
| rows | 48 KiB | 2.717 / 1.492 · -1.225 (-2.003 … -0.447) · 0/3 | fetch |
| rows | 56 KiB | 3.017 / 1.683 · -1.333 (-1.523 … -1.144) · 0/3 | fetch |
| rows | 65,535 B | 3.542 / 1.808 · -1.733 (-1.951 … -1.515) · 0/3 | fetch |
| rows | 64 KiB | 3.492 / 1.908 · -1.583 (-1.936 … -1.230) · 0/3 | fetch |
| str | 32 KiB | 0.583 / 0.858 · +0.275 (-0.160 … +0.710) · 3/3 | inconclusive |
| str | 48 KiB | 0.500 / 0.833 · +0.333 (+0.238 … +0.428) · 3/3 | eval |
| str | 56 KiB | 0.500 / 0.900 · +0.400 (+0.129 … +0.671) · 3/3 | eval |
| str | 65,535 B | 0.525 / 0.967 · +0.442 (+0.224 … +0.660) · 3/3 | eval |
| str | 64 KiB | 0.675 / 1.108 · +0.433 (+0.362 … +0.505) · 3/3 | eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| linux-4800h-compare | linux | channel | release | 8 | -1.733 (rows/65,535 B) | rows/32 KiB, rows/48 KiB, rows/56 KiB, rows/65,535 B, str/32 KiB | str/64 KiB |

## Where the variant changes the faster route

- None.
