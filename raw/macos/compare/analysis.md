# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## mac-m1-compare · macos · WebView 20621.3.11.11.3 · mode `channel`

Logs: `mac-m1-release-compare.log`

| Shape | Size | release | Faster route |
|---|---|---|---|
| rows | 32 KiB | 1.00 / 1.00 · +0.00 · 0/3 | no majority |
| rows | 48 KiB | 2.00 / 1.00 · -1.00 · 0/3 | fetch |
| rows | 56 KiB | 2.00 / 1.00 · -1.00 · 0/3 | fetch |
| rows | 65,535 B | 2.00 / 1.00 · -1.00 · 0/3 | fetch |
| rows | 64 KiB | 2.00 / 1.00 · -1.00 · 0/3 | fetch |
| str | 32 KiB | 0.00 / 0.00 · +0.00 · 1/3 | no majority |
| str | 48 KiB | 0.00 / 1.00 · +0.00 · 3/3 | eval |
| str | 56 KiB | 0.00 / 1.00 · +0.00 · 3/3 | eval |
| str | 65,535 B | 0.00 / 1.00 · +0.00 · 3/3 | eval |
| str | 64 KiB | 0.00 / 1.00 · +0.00 · 3/3 | eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases without a majority of eval wins | Sizes ≥ 64 KiB where eval still wins |
|---|---|---|---|---:|---|---|---|
| mac-m1-compare | macos | channel | release | 8 | -1.00 (rows/48 KiB) | rows/32 KiB, rows/48 KiB, rows/56 KiB, rows/65,535 B, str/32 KiB | str/64 KiB |

## Where the variant changes the faster route

- None.
