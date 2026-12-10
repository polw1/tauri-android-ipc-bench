# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## iphone15promax · ios · WebView 8624.5.1.10.3 · mode `channel`

Logs: `iphone15promax-debug.log`, `iphone15promax-debug-opt.log`, `iphone15promax-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 8 KiB | 0.00 / 1.00 · +0.00 · 3/3 | 0.00 / 0.00 · +0.00 · 0/3 | 0.00 / 0.00 · +0.00 · 1/3 | **changes**: eval, no majority, no majority |
| rows | 12 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 0.00 / 0.00 · +0.00 · 0/3 | 0.00 / 0.00 · +0.00 · 1/3 | no majority |
| rows | 16 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 0.00 / 0.00 · +0.00 · 0/3 | 0.00 / 1.00 · +0.00 · 1/3 | no majority |
| rows | 24 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 1.00 / 1.00 · +0.00 · 0/3 | 1.00 / 0.00 · +0.00 · 0/3 | **changes**: no majority, no majority, fetch |
| rows | 32 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 1.00 / 0.50 · +0.00 · 0/3 | 1.00 / 0.00 · -1.00 · 0/3 | **changes**: no majority, fetch, fetch |
| rows | 48 KiB | 2.00 / 1.00 · -1.00 · 0/3 | 1.00 / 1.00 · -1.00 · 0/3 | 1.00 / 1.00 · -1.00 · 0/3 | **changes**: fetch, no majority, no majority |
| rows | 64 KiB | 2.00 / 2.00 · -1.00 · 0/3 | 2.00 / 1.00 · -1.00 · 0/3 | 2.00 / 1.00 · -1.00 · 0/3 | **changes**: no majority, fetch, fetch |
| rows | 96 KiB | 4.00 / 2.00 · -2.00 · 0/3 | 2.00 / 1.00 · -1.00 · 0/3 | 2.00 / 1.00 · -1.00 · 0/3 | fetch |
| rows | 128 KiB | 5.00 / 3.00 · -2.00 · 0/3 | 3.00 / 1.00 · -2.00 · 0/3 | 3.00 / 1.00 · -2.00 · 0/3 | fetch |
| str | 8 KiB | 0.00 / 0.50 · +0.00 · 2/3 | 0.00 / 0.00 · +0.00 · 0/3 | 0.00 / 0.00 · +0.00 · 1/3 | **changes**: eval, no majority, no majority |
| str | 12 KiB | 0.00 / 0.00 · +0.00 · 1/3 | 0.00 / 0.00 · +0.00 · 1/3 | 0.00 / 0.00 · +0.00 · 0/3 | no majority |
| str | 16 KiB | 0.00 / 1.00 · +0.00 · 2/3 | 0.00 / 0.00 · +0.00 · 0/3 | 0.00 / 0.00 · +0.00 · 0/3 | **changes**: eval, no majority, no majority |
| str | 24 KiB | 0.00 / 0.50 · +0.00 · 2/3 | 0.00 / 0.00 · +0.00 · 0/3 | 0.00 / 0.00 · +0.00 · 1/3 | **changes**: eval, no majority, no majority |
| str | 32 KiB | 0.00 / 1.00 · +0.00 · 3/3 | 0.00 / 0.00 · +0.00 · 0/3 | 0.00 / 0.00 · +0.00 · 1/3 | **changes**: eval, no majority, no majority |
| str | 48 KiB | 0.00 / 1.00 · +0.00 · 2/3 | 0.00 / 0.00 · +0.00 · 1/3 | 0.00 / 0.00 · +0.00 · 1/3 | **changes**: eval, no majority, no majority |
| str | 64 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 0.00 / 0.00 · +0.00 · 1/3 | 0.00 / 0.50 · +0.00 · 2/3 | **changes**: no majority, no majority, eval |
| str | 96 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 0.00 / 0.00 · +0.00 · 1/3 | 0.00 / 0.50 · +0.00 · 2/3 | **changes**: no majority, no majority, eval |
| str | 128 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 0.00 / 1.00 · +0.00 · 2/3 | 0.50 / 1.00 · +0.00 · 2/3 | **changes**: no majority, eval, eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases without a majority of eval wins | Sizes ≥ 64 KiB where eval still wins |
|---|---|---|---|---:|---|---|---|
| iphone15promax | ios | channel | debug | 12 | -1.00 (rows/48 KiB) | rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/12 KiB | — |
| iphone15promax | ios | channel | debug-opt | 12 | -1.00 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/8 KiB, str/12 KiB, str/16 KiB, str/24 KiB, str/32 KiB, str/48 KiB | str/128 KiB |
| iphone15promax | ios | channel | release | 12 | -1.00 (rows/32 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/8 KiB, str/12 KiB, str/16 KiB, str/24 KiB, str/32 KiB, str/48 KiB | str/64 KiB, str/96 KiB, str/128 KiB |

## Where the variant changes the faster route

- iphone15promax/channel/rows/8 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/rows/24 KiB: debug no majority, debug-opt no majority, release fetch
- iphone15promax/channel/rows/32 KiB: debug no majority, debug-opt fetch, release fetch
- iphone15promax/channel/rows/48 KiB: debug fetch, debug-opt no majority, release no majority
- iphone15promax/channel/rows/64 KiB: debug no majority, debug-opt fetch, release fetch
- iphone15promax/channel/str/8 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/str/16 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/str/24 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/str/32 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/str/48 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/str/64 KiB: debug no majority, debug-opt no majority, release eval
- iphone15promax/channel/str/96 KiB: debug no majority, debug-opt no majority, release eval
- iphone15promax/channel/str/128 KiB: debug no majority, debug-opt eval, release eval
