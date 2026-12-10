# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## iphone15promax · ios · WebView 8624.5.1.10.3 · mode `channel`

Logs: `iphone15promax-debug-opt.log`, `iphone15promax-release.log`

| Shape | Size | debug-opt | release | Faster route |
|---|---|---|---|---|
| rows | 8 KiB | 0.44 / 0.50 · +0.06 · 5/5 | 0.47 / 0.53 · +0.06 · 5/5 | eval |
| rows | 9 KiB | 0.44 / 0.50 · +0.03 · 5/5 | 0.53 / 0.56 · +0.06 · 5/5 | eval |
| rows | 10,239 B | 0.47 / 0.50 · +0.03 · 5/5 | 0.53 / 0.56 · +0.03 · 5/5 | eval |
| rows | 10 KiB | 0.47 / 0.50 · +0.03 · 5/5 | 0.53 / 0.56 · +0.03 · 5/5 | eval |
| rows | 11 KiB | 0.50 / 0.50 · +0.00 · 2/5 | 0.56 / 0.59 · +0.00 · 4/5 | **changes**: no majority, eval |
| rows | 12,287 B | 0.53 / 0.50 · +0.00 · 0/5 | 0.62 / 0.62 · +0.00 · 0/5 | **changes**: fetch, no majority |
| rows | 12 KiB | 0.53 / 0.50 · +0.00 · 0/5 | 0.62 / 0.59 · -0.02 · 1/5 | no majority |
| rows | 14 KiB | 0.56 / 0.53 · -0.05 · 0/5 | 0.66 / 0.59 · -0.06 · 0/5 | fetch |
| rows | 16,383 B | 0.62 / 0.53 · -0.09 · 0/5 | 0.72 / 0.62 · -0.09 · 0/5 | fetch |
| rows | 16 KiB | 0.69 / 0.56 · -0.09 · 0/5 | 0.72 / 0.62 · -0.12 · 0/5 | fetch |
| str | 8 KiB | 0.25 / 0.47 · +0.19 · 5/5 | 0.28 / 0.50 · +0.22 · 5/5 | eval |
| str | 9 KiB | 0.28 / 0.47 · +0.19 · 5/5 | 0.28 / 0.50 · +0.22 · 5/5 | eval |
| str | 10,239 B | 0.28 / 0.47 · +0.19 · 5/5 | 0.31 / 0.53 · +0.22 · 5/5 | eval |
| str | 10 KiB | 0.28 / 0.47 · +0.19 · 5/5 | 0.31 / 0.50 · +0.22 · 5/5 | eval |
| str | 11 KiB | 0.28 / 0.47 · +0.19 · 5/5 | 0.31 / 0.53 · +0.22 · 5/5 | eval |
| str | 12,287 B | 0.28 / 0.47 · +0.19 · 5/5 | 0.31 / 0.50 · +0.22 · 5/5 | eval |
| str | 12 KiB | 0.28 / 0.47 · +0.19 · 5/5 | 0.31 / 0.53 · +0.22 · 5/5 | eval |
| str | 14 KiB | 0.28 / 0.47 · +0.19 · 5/5 | 0.31 / 0.50 · +0.22 · 5/5 | eval |
| str | 16,383 B | 0.28 / 0.47 · +0.19 · 5/5 | 0.31 / 0.50 · +0.19 · 5/5 | eval |
| str | 16 KiB | 0.28 / 0.47 · +0.19 · 5/5 | 0.31 / 0.50 · +0.19 · 5/5 | eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases without a majority of eval wins | Sizes ≥ 64 KiB where eval still wins |
|---|---|---|---|---:|---|---|---|
| iphone15promax | ios | channel | debug-opt | 20 | -0.09 (rows/16,383 B) | rows/11 KiB, rows/12,287 B, rows/12 KiB, rows/14 KiB, rows/16,383 B, rows/16 KiB | — |
| iphone15promax | ios | channel | release | 20 | -0.12 (rows/16 KiB) | rows/12,287 B, rows/12 KiB, rows/14 KiB, rows/16,383 B, rows/16 KiB | — |

## Where the variant changes the faster route

- iphone15promax/channel/rows/11 KiB: debug-opt no majority, release eval
- iphone15promax/channel/rows/12,287 B: debug-opt fetch, release no majority
