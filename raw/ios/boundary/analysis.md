# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## iphone15promax · ios · WebView 8624.5.1.10.3 · mode `channel`

Logs: `iphone15promax-debug.log`, `iphone15promax-debug-opt.log`, `iphone15promax-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 28 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 1.00 / 0.00 · +0.00 · 0/5 | 1.00 / 1.00 · +0.00 · 0/5 | **changes**: no majority, fetch, no majority |
| rows | 30 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 1.00 / 0.00 · +0.00 · 0/5 | 1.00 / 1.00 · +0.00 · 0/5 | **changes**: no majority, fetch, no majority |
| rows | 32 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 1.00 / 1.00 · +0.00 · 1/5 | 1.00 / 1.00 · +0.00 · 0/5 | no majority |
| rows | 64 KiB | 2.00 / 2.00 · -1.00 · 0/5 | 1.00 / 1.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | **changes**: no majority, no majority, fetch |
| rows | 72 KiB | 3.00 / 2.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | fetch |
| rows | 80 KiB | 3.00 / 2.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | fetch |
| rows | 88 KiB | 3.00 / 2.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | fetch |
| rows | 96 KiB | 4.00 / 2.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | 3.00 / 1.00 · -2.00 · 0/5 | fetch |
| str | 28 KiB | 0.00 / 1.00 · +0.00 · 5/5 | 0.00 / 0.00 · +0.00 · 0/5 | 0.00 / 0.00 · +0.00 · 0/5 | **changes**: eval, no majority, no majority |
| str | 30 KiB | 0.00 / 1.00 · +0.00 · 4/5 | 0.00 / 0.00 · +0.00 · 1/5 | 0.00 / 0.00 · +0.00 · 0/5 | **changes**: eval, no majority, no majority |
| str | 32 KiB | 0.00 / 1.00 · +0.00 · 5/5 | 0.00 / 0.00 · +0.00 · 0/5 | 0.00 / 0.00 · +0.00 · 0/5 | **changes**: eval, no majority, no majority |
| str | 64 KiB | 1.00 / 1.00 · +0.00 · 2/5 | 0.00 / 0.00 · +0.00 · 0/5 | 0.00 / 0.00 · +0.00 · 1/5 | no majority |
| str | 72 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 0.00 / 0.00 · +0.00 · 1/5 | 0.00 / 0.50 · +0.00 · 3/5 | **changes**: no majority, no majority, eval |
| str | 80 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 0.00 / 0.00 · +0.00 · 0/5 | 0.00 / 0.00 · +0.00 · 1/5 | no majority |
| str | 88 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 0.00 / 0.00 · +0.00 · 0/5 | 0.00 / 0.00 · +0.00 · 0/5 | no majority |
| str | 96 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 0.00 / 0.00 · +0.00 · 0/5 | 0.00 / 0.00 · +0.00 · 1/5 | no majority |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases without a majority of eval wins | Sizes ≥ 64 KiB where eval still wins |
|---|---|---|---|---:|---|---|---|
| iphone15promax | ios | channel | debug | 6 | +0.00 (rows/28 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | — |
| iphone15promax | ios | channel | debug-opt | 6 | +0.00 (rows/28 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB, str/28 KiB, str/30 KiB, str/32 KiB | — |
| iphone15promax | ios | channel | release | 6 | +0.00 (rows/28 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB, str/28 KiB, str/30 KiB, str/32 KiB | str/72 KiB |

## Where the variant changes the faster route

- iphone15promax/channel/rows/28 KiB: debug no majority, debug-opt fetch, release no majority
- iphone15promax/channel/rows/30 KiB: debug no majority, debug-opt fetch, release no majority
- iphone15promax/channel/rows/64 KiB: debug no majority, debug-opt no majority, release fetch
- iphone15promax/channel/str/28 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/str/30 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/str/32 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/str/72 KiB: debug no majority, debug-opt no majority, release eval
