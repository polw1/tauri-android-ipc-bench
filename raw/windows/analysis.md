# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## win11-4800h · windows · WebView 158.0.4370.61 · mode `channel`

Logs: `win11-4800h-debug.log`, `win11-4800h-debug-opt.log`, `win11-4800h-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 8 KiB | 2.70 / 4.60 · +1.95 · 3/3 | 2.00 / 4.40 · +2.30 · 3/3 | 2.10 / 4.50 · +2.40 · 3/3 | eval |
| rows | 12 KiB | 2.80 / 4.40 · +1.60 · 3/3 | 2.50 / 5.10 · +2.40 · 3/3 | 2.50 / 5.05 · +2.20 · 3/3 | eval |
| rows | 16 KiB | 3.25 / 4.60 · +1.35 · 3/3 | 2.45 / 4.60 · +2.00 · 3/3 | 2.55 / 4.60 · +2.10 · 3/3 | eval |
| rows | 24 KiB | 4.30 / 5.10 · +0.85 · 3/3 | 2.80 / 4.80 · +1.90 · 3/3 | 3.00 / 4.80 · +1.85 · 3/3 | eval |
| rows | 32 KiB | 6.00 / 5.90 · -0.10 · 0/3 | 3.10 / 4.85 · +1.60 · 3/3 | 3.50 / 5.35 · +1.85 · 3/3 | **changes**: no majority, eval, eval |
| rows | 48 KiB | 8.30 / 6.50 · -1.20 · 0/3 | 4.00 / 5.20 · +1.10 · 3/3 | 4.30 / 5.60 · +1.20 · 3/3 | **changes**: fetch, eval, eval |
| rows | 64 KiB | 10.05 / 7.60 · -2.30 · 0/3 | 4.85 / 5.50 · +0.65 · 3/3 | 5.20 / 6.15 · +0.85 · 3/3 | **changes**: fetch, eval, eval |
| rows | 96 KiB | 14.80 / 9.85 · -4.80 · 0/3 | 6.70 / 6.15 · -0.50 · 0/3 | 6.85 / 6.80 · -0.40 · 0/3 | fetch |
| rows | 128 KiB | 17.05 / 10.40 · -6.85 · 0/3 | 8.25 / 6.30 · -1.90 · 0/3 | 9.85 / 8.20 · -1.90 · 0/3 | fetch |
| str | 8 KiB | 2.00 / 4.00 · +2.00 · 3/3 | 1.90 / 4.70 · +2.75 · 3/3 | 2.25 / 5.30 · +2.90 · 3/3 | eval |
| str | 12 KiB | 2.30 / 4.10 · +1.80 · 3/3 | 1.80 / 4.35 · +2.40 · 3/3 | 1.85 / 4.25 · +2.55 · 3/3 | eval |
| str | 16 KiB | 2.60 / 4.20 · +1.70 · 3/3 | 2.00 / 4.45 · +2.45 · 3/3 | 2.30 / 5.35 · +3.00 · 3/3 | eval |
| str | 24 KiB | 3.00 / 4.50 · +1.40 · 3/3 | 2.20 / 4.65 · +2.40 · 3/3 | 2.45 / 5.25 · +2.80 · 3/3 | eval |
| str | 32 KiB | 3.65 / 4.80 · +0.85 · 3/3 | 2.20 / 4.60 · +2.40 · 3/3 | 2.30 / 4.80 · +2.40 · 3/3 | eval |
| str | 48 KiB | 5.25 / 5.00 · -0.30 · 0/3 | 2.65 / 4.90 · +2.15 · 3/3 | 2.85 / 5.20 · +2.25 · 3/3 | **changes**: fetch, eval, eval |
| str | 64 KiB | 6.45 / 5.30 · -1.20 · 0/3 | 2.90 / 5.20 · +2.30 · 3/3 | 3.35 / 5.95 · +2.60 · 3/3 | **changes**: fetch, eval, eval |
| str | 96 KiB | 9.05 / 6.00 · -2.80 · 0/3 | 3.85 / 5.80 · +1.95 · 3/3 | 4.15 / 6.60 · +2.35 · 3/3 | **changes**: fetch, eval, eval |
| str | 128 KiB | 13.25 / 8.00 · -4.30 · 0/3 | 4.65 / 6.50 · +1.75 · 3/3 | 5.00 / 6.75 · +1.95 · 3/3 | **changes**: fetch, eval, eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| win11-4800h | windows | channel | debug | 12 | -1.20 (rows/48 KiB) | rows/32 KiB, rows/48 KiB, str/48 KiB | — |
| win11-4800h | windows | channel | debug-opt | 12 | +1.10 (rows/48 KiB) | — | rows/64 KiB, str/64 KiB, str/96 KiB, str/128 KiB |
| win11-4800h | windows | channel | release | 12 | +1.20 (rows/48 KiB) | — | rows/64 KiB, str/64 KiB, str/96 KiB, str/128 KiB |

## Where the variant changes the faster route

- win11-4800h/channel/rows/32 KiB: debug no majority, debug-opt eval, release eval
- win11-4800h/channel/rows/48 KiB: debug fetch, debug-opt eval, release eval
- win11-4800h/channel/rows/64 KiB: debug fetch, debug-opt eval, release eval
- win11-4800h/channel/str/48 KiB: debug fetch, debug-opt eval, release eval
- win11-4800h/channel/str/64 KiB: debug fetch, debug-opt eval, release eval
- win11-4800h/channel/str/96 KiB: debug fetch, debug-opt eval, release eval
- win11-4800h/channel/str/128 KiB: debug fetch, debug-opt eval, release eval
