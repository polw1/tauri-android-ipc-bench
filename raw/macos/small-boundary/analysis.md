# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## mac-m1 · macos · WebView 20621.3.11.11.3 · mode `channel`

Logs: `mac-m1-debug-opt.log`, `mac-m1-release.log`

| Shape | Size | debug-opt | release | Faster route |
|---|---|---|---|---|
| rows | 8 KiB | 0.47 / 0.53 · +0.06 · 5/5 | 0.47 / 0.53 · +0.06 · 5/5 | eval |
| rows | 9 KiB | 0.50 / 0.53 · +0.03 · 5/5 | 0.50 / 0.53 · +0.03 · 5/5 | eval |
| rows | 10,239 B | 0.53 / 0.53 · +0.03 · 4/5 | 0.53 / 0.53 · +0.03 · 4/5 | eval |
| rows | 10 KiB | 0.52 / 0.53 · +0.03 · 5/5 | 0.53 / 0.53 · +0.03 · 3/5 | eval |
| rows | 11 KiB | 0.53 / 0.53 · +0.00 · 2/5 | 0.53 / 0.53 · +0.00 · 1/5 | no majority |
| rows | 12,287 B | 0.56 / 0.53 · -0.03 · 0/5 | 0.56 / 0.56 · -0.03 · 0/5 | **changes**: fetch, no majority |
| rows | 12 KiB | 0.56 / 0.53 · -0.03 · 0/5 | 0.56 / 0.56 · -0.03 · 0/5 | **changes**: fetch, no majority |
| rows | 14 KiB | 0.62 / 0.56 · -0.06 · 0/5 | 0.62 / 0.56 · -0.06 · 0/5 | fetch |
| rows | 16,383 B | 0.69 / 0.56 · -0.12 · 0/5 | 0.69 / 0.56 · -0.12 · 0/5 | fetch |
| rows | 16 KiB | 0.69 / 0.56 · -0.12 · 0/5 | 0.69 / 0.56 · -0.12 · 0/5 | fetch |
| str | 8 KiB | 0.28 / 0.50 · +0.22 · 5/5 | 0.28 / 0.50 · +0.22 · 5/5 | eval |
| str | 9 KiB | 0.28 / 0.50 · +0.22 · 5/5 | 0.28 / 0.50 · +0.22 · 5/5 | eval |
| str | 10,239 B | 0.28 / 0.50 · +0.22 · 5/5 | 0.28 / 0.50 · +0.22 · 5/5 | eval |
| str | 10 KiB | 0.28 / 0.50 · +0.22 · 5/5 | 0.28 / 0.50 · +0.22 · 5/5 | eval |
| str | 11 KiB | 0.28 / 0.50 · +0.22 · 5/5 | 0.28 / 0.50 · +0.22 · 5/5 | eval |
| str | 12,287 B | 0.28 / 0.50 · +0.22 · 5/5 | 0.28 / 0.50 · +0.22 · 5/5 | eval |
| str | 12 KiB | 0.28 / 0.50 · +0.22 · 5/5 | 0.28 / 0.50 · +0.22 · 5/5 | eval |
| str | 14 KiB | 0.30 / 0.50 · +0.20 · 5/5 | 0.28 / 0.50 · +0.19 · 5/5 | eval |
| str | 16,383 B | 0.31 / 0.50 · +0.19 · 5/5 | 0.31 / 0.50 · +0.19 · 5/5 | eval |
| str | 16 KiB | 0.31 / 0.50 · +0.19 · 5/5 | 0.31 / 0.50 · +0.19 · 5/5 | eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases without a majority of eval wins | Sizes ≥ 64 KiB where eval still wins |
|---|---|---|---|---:|---|---|---|
| mac-m1 | macos | channel | debug-opt | 20 | -0.12 (rows/16,383 B) | rows/11 KiB, rows/12,287 B, rows/12 KiB, rows/14 KiB, rows/16,383 B, rows/16 KiB | — |
| mac-m1 | macos | channel | release | 20 | -0.12 (rows/16,383 B) | rows/11 KiB, rows/12,287 B, rows/12 KiB, rows/14 KiB, rows/16,383 B, rows/16 KiB | — |

## Where the variant changes the faster route

- mac-m1/channel/rows/12,287 B: debug-opt fetch, release no majority
- mac-m1/channel/rows/12 KiB: debug-opt fetch, release no majority
