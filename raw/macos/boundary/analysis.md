# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## mac-m1 · macos · WebView 20621.3.11.11.3 · mode `channel`

Logs: `mac-m1-debug.log`, `mac-m1-debug-opt.log`, `mac-m1-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 28 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 1.00 / 1.00 · +0.00 · 0/5 | 1.00 / 1.00 · +0.00 · 0/5 | no majority |
| rows | 30 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 1.00 / 1.00 · +0.00 · 0/5 | 1.00 / 1.00 · +0.00 · 0/5 | no majority |
| rows | 32 KiB | 2.00 / 1.00 · +0.00 · 0/5 | 1.00 / 1.00 · +0.00 · 0/5 | 1.00 / 1.00 · +0.00 · 0/5 | **changes**: fetch, no majority, no majority |
| rows | 64 KiB | 3.00 / 2.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | fetch |
| rows | 72 KiB | 3.00 / 2.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | 2.00 / 1.00 · -1.00 · 0/5 | fetch |
| rows | 80 KiB | 4.00 / 2.00 · -1.00 · 0/5 | 2.00 / 1.00 · -2.00 · 0/5 | 2.00 / 1.00 · -2.00 · 0/5 | fetch |
| rows | 88 KiB | 4.00 / 2.00 · -2.00 · 0/5 | 3.00 / 1.00 · -2.00 · 0/5 | 3.00 / 1.00 · -2.00 · 0/5 | fetch |
| rows | 96 KiB | 4.00 / 2.00 · -2.00 · 0/5 | 3.00 / 1.00 · -2.00 · 0/5 | 3.00 / 1.00 · -2.00 · 0/5 | fetch |
| str | 28 KiB | 0.00 / 1.00 · +0.00 · 5/5 | 0.00 / 1.00 · +0.00 · 5/5 | 0.00 / 0.50 · +0.00 · 3/5 | eval |
| str | 30 KiB | 0.00 / 1.00 · +0.00 · 5/5 | 0.00 / 1.00 · +0.00 · 5/5 | 0.00 / 1.00 · +0.00 · 5/5 | eval |
| str | 32 KiB | 0.50 / 1.00 · +0.00 · 3/5 | 0.00 / 0.50 · +0.00 · 4/5 | 0.00 / 1.00 · +0.00 · 4/5 | eval |
| str | 64 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 0.00 / 1.00 · +0.00 · 5/5 | 0.00 / 1.00 · +0.00 · 5/5 | **changes**: no majority, eval, eval |
| str | 72 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 0.00 / 1.00 · +0.00 · 5/5 | 0.00 / 1.00 · +0.00 · 5/5 | **changes**: no majority, eval, eval |
| str | 80 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 0.00 / 1.00 · +0.00 · 5/5 | 0.00 / 1.00 · +0.00 · 5/5 | **changes**: no majority, eval, eval |
| str | 88 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 0.00 / 1.00 · +0.00 · 4/5 | 0.00 / 1.00 · +0.00 · 5/5 | **changes**: no majority, eval, eval |
| str | 96 KiB | 1.00 / 1.00 · +0.00 · 0/5 | 0.00 / 1.00 · +0.00 · 5/5 | 0.00 / 1.00 · +0.00 · 5/5 | **changes**: no majority, eval, eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases without a majority of eval wins | Sizes ≥ 64 KiB where eval still wins |
|---|---|---|---|---:|---|---|---|
| mac-m1 | macos | channel | debug | 6 | +0.00 (rows/28 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | — |
| mac-m1 | macos | channel | debug-opt | 6 | +0.00 (rows/28 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | str/64 KiB, str/72 KiB, str/80 KiB, str/88 KiB, str/96 KiB |
| mac-m1 | macos | channel | release | 6 | +0.00 (rows/28 KiB) | rows/28 KiB, rows/30 KiB, rows/32 KiB | str/64 KiB, str/72 KiB, str/80 KiB, str/88 KiB, str/96 KiB |

## Where the variant changes the faster route

- mac-m1/channel/rows/32 KiB: debug fetch, debug-opt no majority, release no majority
- mac-m1/channel/str/64 KiB: debug no majority, debug-opt eval, release eval
- mac-m1/channel/str/72 KiB: debug no majority, debug-opt eval, release eval
- mac-m1/channel/str/80 KiB: debug no majority, debug-opt eval, release eval
- mac-m1/channel/str/88 KiB: debug no majority, debug-opt eval, release eval
- mac-m1/channel/str/96 KiB: debug no majority, debug-opt eval, release eval
