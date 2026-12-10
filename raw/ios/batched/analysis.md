# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## iphone15promax · ios · WebView 8624.5.1.10.3 · mode `channel`

Logs: `iphone15promax-debug.log`, `iphone15promax-debug-opt.log`, `iphone15promax-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 8 KiB | 0.60 / 0.70 · +0.10 · 3/3 | 0.40 / 0.50 · +0.10 · 2/3 | 0.40 / 0.50 · +0.10 · 2/3 | eval |
| rows | 12 KiB | 0.70 / 0.80 · +0.00 · 2/3 | 0.50 / 0.50 · +0.00 · 0/3 | 0.50 / 0.50 · +0.00 · 0/3 | **changes**: eval, no majority, no majority |
| rows | 16 KiB | 0.90 / 0.90 · +0.00 · 0/3 | 0.60 / 0.50 · -0.10 · 0/3 | 0.60 / 0.50 · -0.10 · 0/3 | **changes**: no majority, fetch, fetch |
| rows | 24 KiB | 1.20 / 1.00 · -0.20 · 0/3 | 0.80 / 0.50 · -0.30 · 0/3 | 0.80 / 0.60 · -0.30 · 0/3 | fetch |
| rows | 32 KiB | 1.50 / 1.20 · -0.40 · 0/3 | 1.00 / 0.60 · -0.40 · 0/3 | 1.00 / 0.60 · -0.40 · 0/3 | fetch |
| rows | 48 KiB | 2.20 / 1.50 · -0.70 · 0/3 | 1.40 / 0.60 · -0.70 · 0/3 | 1.50 / 0.70 · -0.80 · 0/3 | fetch |
| rows | 64 KiB | 2.80 / 1.80 · -1.00 · 0/3 | 1.80 / 0.70 · -1.10 · 0/3 | 1.90 / 0.70 · -1.15 · 0/3 | fetch |
| rows | 96 KiB | 4.10 / 2.40 · -1.70 · 0/3 | 2.60 / 0.80 · -1.80 · 0/3 | 2.75 / 0.90 · -1.90 · 0/3 | fetch |
| rows | 128 KiB | 5.60 / 3.20 · -2.50 · 0/3 | 3.50 / 1.00 · -2.60 · 0/3 | 3.70 / 1.00 · -2.70 · 0/3 | fetch |
| str | 8 KiB | 0.30 / 0.60 · +0.20 · 3/3 | 0.20 / 0.40 · +0.20 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | eval |
| str | 12 KiB | 0.40 / 0.60 · +0.20 · 3/3 | 0.30 / 0.40 · +0.20 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | eval |
| str | 16 KiB | 0.40 / 0.60 · +0.20 · 3/3 | 0.30 / 0.40 · +0.20 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | eval |
| str | 24 KiB | 0.50 / 0.70 · +0.20 · 3/3 | 0.30 / 0.40 · +0.20 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | eval |
| str | 32 KiB | 0.50 / 0.70 · +0.20 · 3/3 | 0.30 / 0.50 · +0.10 · 3/3 | 0.40 / 0.50 · +0.10 · 3/3 | eval |
| str | 48 KiB | 0.60 / 0.80 · +0.20 · 3/3 | 0.40 / 0.50 · +0.10 · 3/3 | 0.40 / 0.50 · +0.10 · 3/3 | eval |
| str | 64 KiB | 0.70 / 0.80 · +0.10 · 3/3 | 0.40 / 0.50 · +0.10 · 1/3 | 0.50 / 0.50 · +0.10 · 1/3 | **changes**: eval, no majority, no majority |
| str | 96 KiB | 0.90 / 1.00 · +0.10 · 2/3 | 0.50 / 0.50 · +0.00 · 1/3 | 0.60 / 0.60 · +0.00 · 0/3 | **changes**: eval, no majority, no majority |
| str | 128 KiB | 1.10 / 1.10 · +0.00 · 0/3 | 0.60 / 0.50 · -0.10 · 0/3 | 0.60 / 0.50 · -0.10 · 0/3 | **changes**: no majority, fetch, fetch |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases without a majority of eval wins | Sizes ≥ 64 KiB where eval still wins |
|---|---|---|---|---:|---|---|---|
| iphone15promax | ios | channel | debug | 12 | -0.70 (rows/48 KiB) | rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | str/64 KiB, str/96 KiB |
| iphone15promax | ios | channel | debug-opt | 12 | -0.70 (rows/48 KiB) | rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | — |
| iphone15promax | ios | channel | release | 12 | -0.80 (rows/48 KiB) | rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | — |

## Where the variant changes the faster route

- iphone15promax/channel/rows/12 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/rows/16 KiB: debug no majority, debug-opt fetch, release fetch
- iphone15promax/channel/str/64 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/str/96 KiB: debug eval, debug-opt no majority, release no majority
- iphone15promax/channel/str/128 KiB: debug no majority, debug-opt fetch, release fetch
