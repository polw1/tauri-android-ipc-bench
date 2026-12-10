# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## mac-m1 · macos · WebView 20621.3.11.11.3 · mode `channel`

Logs: `mac-m1-debug.log`, `mac-m1-debug-opt.log`, `mac-m1-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 8 KiB | 0.70 / 0.80 · +0.10 · 3/3 | 0.50 / 0.50 · +0.10 · 0/3 | 0.50 / 0.50 · +0.10 · 0/3 | **changes**: eval, no majority, no majority |
| rows | 12 KiB | 0.80 / 0.90 · +0.00 · 1/3 | 0.60 / 0.55 · +0.00 · 0/3 | 0.60 / 0.55 · +0.00 · 0/3 | **changes**: no majority, fetch, fetch |
| rows | 16 KiB | 1.00 / 0.90 · -0.10 · 0/3 | 0.70 / 0.60 · -0.10 · 0/3 | 0.70 / 0.60 · -0.10 · 0/3 | fetch |
| rows | 24 KiB | 1.40 / 1.10 · -0.30 · 0/3 | 0.90 / 0.60 · -0.30 · 0/3 | 0.90 / 0.60 · -0.30 · 0/3 | fetch |
| rows | 32 KiB | 1.70 / 1.30 · -0.40 · 0/3 | 1.10 / 0.60 · -0.50 · 0/3 | 1.10 / 0.70 · -0.50 · 0/3 | fetch |
| rows | 48 KiB | 2.40 / 1.60 · -0.80 · 0/3 | 1.60 / 0.70 · -0.90 · 0/3 | 1.60 / 0.70 · -0.90 · 0/3 | fetch |
| rows | 64 KiB | 3.10 / 1.90 · -1.20 · 0/3 | 2.10 / 0.80 · -1.30 · 0/3 | 2.10 / 0.80 · -1.30 · 0/3 | fetch |
| rows | 96 KiB | 4.60 / 2.50 · -2.10 · 0/3 | 3.10 / 1.00 · -2.10 · 0/3 | 3.10 / 1.00 · -2.10 · 0/3 | fetch |
| rows | 128 KiB | 6.30 / 3.20 · -3.10 · 0/3 | 4.20 / 1.10 · -3.10 · 0/3 | 4.20 / 1.10 · -3.10 · 0/3 | fetch |
| str | 8 KiB | 0.40 / 0.70 · +0.30 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | eval |
| str | 12 KiB | 0.40 / 0.70 · +0.30 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | eval |
| str | 16 KiB | 0.40 / 0.70 · +0.20 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | eval |
| str | 24 KiB | 0.50 / 0.70 · +0.20 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | 0.30 / 0.50 · +0.20 · 3/3 | eval |
| str | 32 KiB | 0.55 / 0.80 · +0.20 · 3/3 | 0.40 / 0.50 · +0.10 · 3/3 | 0.35 / 0.50 · +0.20 · 3/3 | eval |
| str | 48 KiB | 0.60 / 0.80 · +0.20 · 3/3 | 0.40 / 0.50 · +0.10 · 3/3 | 0.40 / 0.50 · +0.15 · 3/3 | eval |
| str | 64 KiB | 0.70 / 0.90 · +0.20 · 3/3 | 0.40 / 0.50 · +0.10 · 3/3 | 0.40 / 0.50 · +0.10 · 3/3 | eval |
| str | 96 KiB | 0.90 / 1.10 · +0.20 · 3/3 | 0.50 / 0.50 · +0.10 · 1/3 | 0.50 / 0.50 · +0.10 · 1/3 | **changes**: eval, no majority, no majority |
| str | 128 KiB | 1.10 / 1.20 · +0.10 · 3/3 | 0.50 / 0.50 · +0.00 · 1/3 | 0.50 / 0.60 · +0.10 · 3/3 | **changes**: eval, no majority, eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases without a majority of eval wins | Sizes ≥ 64 KiB where eval still wins |
|---|---|---|---|---:|---|---|---|
| mac-m1 | macos | channel | debug | 12 | -0.80 (rows/48 KiB) | rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | str/64 KiB, str/96 KiB, str/128 KiB |
| mac-m1 | macos | channel | debug-opt | 12 | -0.90 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | str/64 KiB |
| mac-m1 | macos | channel | release | 12 | -0.90 (rows/48 KiB) | rows/8 KiB, rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | str/64 KiB, str/128 KiB |

## Where the variant changes the faster route

- mac-m1/channel/rows/8 KiB: debug eval, debug-opt no majority, release no majority
- mac-m1/channel/rows/12 KiB: debug no majority, debug-opt fetch, release fetch
- mac-m1/channel/str/96 KiB: debug eval, debug-opt no majority, release no majority
- mac-m1/channel/str/128 KiB: debug eval, debug-opt no majority, release eval
