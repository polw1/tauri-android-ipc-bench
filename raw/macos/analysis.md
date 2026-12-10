# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## mac-m1 · macos · WebView 20621.3.11.11.3 · mode `channel`

Logs: `mac-m1-debug.log`, `mac-m1-debug-opt.log`, `mac-m1-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 8 KiB | 1.00 / 1.00 · +0.00 · 1/3 | 0.00 / 1.00 · +0.00 · 2/3 | 0.00 / 1.00 · +0.00 · 3/3 | **changes**: no majority, eval, eval |
| rows | 12 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 1.00 / 1.00 · +0.00 · 1/3 | 1.00 / 1.00 · +0.00 · 0/3 | no majority |
| rows | 16 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 1.00 / 1.00 · +0.00 · 1/3 | 1.00 / 0.00 · +0.00 · 0/3 | no majority |
| rows | 24 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 1.00 / 1.00 · +0.00 · 0/3 | 1.00 / 1.00 · +0.00 · 0/3 | no majority |
| rows | 32 KiB | 2.00 / 1.00 · -0.50 · 0/3 | 1.00 / 1.00 · +0.00 · 0/3 | 1.00 / 1.00 · +0.00 · 0/3 | **changes**: fetch, no majority, no majority |
| rows | 48 KiB | 2.00 / 2.00 · -1.00 · 0/3 | 2.00 / 1.00 · -1.00 · 0/3 | 2.00 / 1.00 · -1.00 · 0/3 | **changes**: no majority, fetch, fetch |
| rows | 64 KiB | 3.00 / 2.00 · -1.00 · 0/3 | 2.00 / 1.00 · -1.00 · 0/3 | 2.00 / 1.00 · -1.00 · 0/3 | fetch |
| rows | 96 KiB | 4.50 / 2.50 · -2.00 · 0/3 | 3.00 / 1.00 · -2.00 · 0/3 | 3.00 / 1.00 · -2.00 · 0/3 | fetch |
| rows | 128 KiB | 6.00 / 3.00 · -3.00 · 0/3 | 4.00 / 1.00 · -3.00 · 0/3 | 4.00 / 1.00 · -3.00 · 0/3 | fetch |
| str | 8 KiB | 0.00 / 1.00 · +0.00 · 3/3 | 0.00 / 0.00 · +0.00 · 1/3 | 0.00 / 1.00 · +0.00 · 2/3 | **changes**: eval, no majority, eval |
| str | 12 KiB | 0.00 / 1.00 · +0.00 · 3/3 | 0.00 / 0.00 · +0.00 · 1/3 | 0.00 / 1.00 · +0.00 · 2/3 | **changes**: eval, no majority, eval |
| str | 16 KiB | 0.00 / 1.00 · +0.00 · 3/3 | 0.00 / 1.00 · +0.00 · 3/3 | 0.00 / 1.00 · +0.00 · 2/3 | eval |
| str | 24 KiB | 0.00 / 1.00 · +0.00 · 3/3 | 0.00 / 1.00 · +0.00 · 3/3 | 0.00 / 0.50 · +0.00 · 2/3 | eval |
| str | 32 KiB | 1.00 / 1.00 · +0.00 · 1/3 | 0.00 / 1.00 · +0.00 · 2/3 | 0.00 / 1.00 · +0.00 · 2/3 | **changes**: no majority, eval, eval |
| str | 48 KiB | 1.00 / 1.00 · +0.00 · 1/3 | 0.00 / 1.00 · +0.00 · 3/3 | 0.00 / 0.00 · +0.00 · 1/3 | **changes**: no majority, eval, no majority |
| str | 64 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 0.00 / 0.00 · +0.00 · 1/3 | 0.00 / 1.00 · +0.00 · 3/3 | **changes**: no majority, no majority, eval |
| str | 96 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 0.00 / 1.00 · +0.00 · 3/3 | 0.00 / 1.00 · +0.00 · 3/3 | **changes**: no majority, eval, eval |
| str | 128 KiB | 1.00 / 1.00 · +0.00 · 0/3 | 0.00 / 1.00 · +0.00 · 3/3 | 0.00 / 1.00 · +0.00 · 3/3 | **changes**: no majority, eval, eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases without a majority of eval wins | Sizes ≥ 64 KiB where eval still wins |
|---|---|---|---|---:|---|---|---|
| mac-m1 | macos | channel | debug | 12 | -1.00 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/32 KiB, str/48 KiB | — |
| mac-m1 | macos | channel | debug-opt | 12 | -1.00 (rows/48 KiB) | rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/8 KiB, str/12 KiB | str/96 KiB, str/128 KiB |
| mac-m1 | macos | channel | release | 12 | -1.00 (rows/48 KiB) | rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB, str/48 KiB | str/64 KiB, str/96 KiB, str/128 KiB |

## Where the variant changes the faster route

- mac-m1/channel/rows/8 KiB: debug no majority, debug-opt eval, release eval
- mac-m1/channel/rows/32 KiB: debug fetch, debug-opt no majority, release no majority
- mac-m1/channel/rows/48 KiB: debug no majority, debug-opt fetch, release fetch
- mac-m1/channel/str/8 KiB: debug eval, debug-opt no majority, release eval
- mac-m1/channel/str/12 KiB: debug eval, debug-opt no majority, release eval
- mac-m1/channel/str/32 KiB: debug no majority, debug-opt eval, release eval
- mac-m1/channel/str/48 KiB: debug no majority, debug-opt eval, release no majority
- mac-m1/channel/str/64 KiB: debug no majority, debug-opt no majority, release eval
- mac-m1/channel/str/96 KiB: debug no majority, debug-opt eval, release eval
- mac-m1/channel/str/128 KiB: debug no majority, debug-opt eval, release eval
