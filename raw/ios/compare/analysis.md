# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## iphone15promax-compare · ios · WebView 8624.5.1.10.3 · mode `channel`

Logs: `iphone15promax-release-compare.log`

| Shape | Size | release | Faster route |
|---|---|---|---|
| rows | 32 KiB | 1.00 / 0.50 · +0.00 · 0/3 | fetch |
| rows | 48 KiB | 1.00 / 1.00 · +0.00 · 0/3 | no majority |
| rows | 56 KiB | 1.00 / 1.00 · -1.00 · 0/3 | no majority |
| rows | 65,535 B | 2.00 / 1.00 · -1.00 · 0/3 | fetch |
| rows | 64 KiB | 1.00 / 1.00 · -1.00 · 0/3 | no majority |
| str | 32 KiB | 0.00 / 0.00 · +0.00 · 0/3 | no majority |
| str | 48 KiB | 0.00 / 0.00 · +0.00 · 0/3 | no majority |
| str | 56 KiB | 0.00 / 0.00 · +0.00 · 0/3 | no majority |
| str | 65,535 B | 0.00 / 0.00 · +0.00 · 0/3 | no majority |
| str | 64 KiB | 0.00 / 0.00 · +0.00 · 0/3 | no majority |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases without a majority of eval wins | Sizes ≥ 64 KiB where eval still wins |
|---|---|---|---|---:|---|---|---|
| iphone15promax-compare | ios | channel | release | 8 | -1.00 (rows/56 KiB) | rows/32 KiB, rows/48 KiB, rows/56 KiB, rows/65,535 B, str/32 KiB, str/48 KiB, str/56 KiB, str/65,535 B | — |

## Where the variant changes the faster route

- None.
