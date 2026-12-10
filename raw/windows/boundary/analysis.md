# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

## win11-4800h · windows · WebView 158.0.4370.61 · mode `channel`

Logs: `win11-4800h-debug.log`, `win11-4800h-debug-opt.log`, `win11-4800h-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 28 KiB | 6.00 / 6.60 · +0.55 · 5/5 | 3.30 / 4.85 · +1.80 · 5/5 | 3.20 / 5.20 · +1.80 · 5/5 | eval |
| rows | 30 KiB | 6.60 / 6.65 · +0.35 · 5/5 | 3.45 / 5.25 · +1.80 · 5/5 | 3.35 / 5.35 · +1.85 · 5/5 | eval |
| rows | 32 KiB | 6.60 / 6.80 · +0.15 · 3/5 | 3.40 / 5.20 · +1.70 · 5/5 | 3.30 / 5.00 · +1.60 · 5/5 | eval |
| rows | 64 KiB | 11.40 / 9.15 · -2.30 · 0/5 | 4.95 / 5.45 · +0.60 · 5/5 | 5.20 / 6.20 · +0.75 · 5/5 | **changes**: fetch, eval, eval |
| rows | 72 KiB | 12.10 / 9.20 · -3.15 · 0/5 | 5.35 / 6.00 · +0.50 · 5/5 | 5.75 / 6.10 · +0.25 · 4/5 | **changes**: fetch, eval, eval |
| rows | 80 KiB | 12.85 / 9.20 · -3.55 · 0/5 | 6.00 / 5.80 · -0.10 · 1/5 | 6.35 / 6.00 · -0.05 · 3/5 | **changes**: fetch, fetch, eval |
| rows | 88 KiB | 13.95 / 9.65 · -4.35 · 0/5 | 6.60 / 6.70 · -0.30 · 1/5 | 6.70 / 6.35 · -0.65 · 0/5 | fetch |
| rows | 96 KiB | 15.20 / 10.55 · -5.20 · 0/5 | 7.10 / 6.40 · -0.60 · 1/5 | 7.00 / 6.75 · -0.40 · 1/5 | fetch |
| str | 28 KiB | 4.50 / 5.70 · +1.40 · 5/5 | 2.20 / 4.35 · +2.40 · 5/5 | 2.30 / 4.80 · +2.50 · 5/5 | eval |
| str | 30 KiB | 4.80 / 6.00 · +1.45 · 5/5 | 2.15 / 4.45 · +2.30 · 5/5 | 2.30 / 4.85 · +2.50 · 5/5 | eval |
| str | 32 KiB | 4.70 / 6.00 · +1.30 · 5/5 | 2.30 / 4.50 · +2.20 · 5/5 | 2.15 / 4.70 · +2.25 · 5/5 | eval |
| str | 64 KiB | 7.80 / 7.00 · -0.80 · 0/5 | 2.70 / 4.95 · +2.10 · 5/5 | 3.05 / 5.35 · +2.45 · 5/5 | **changes**: fetch, eval, eval |
| str | 72 KiB | 8.25 / 6.75 · -1.35 · 0/5 | 3.10 / 5.25 · +2.05 · 5/5 | 3.40 / 5.55 · +2.25 · 5/5 | **changes**: fetch, eval, eval |
| str | 80 KiB | 9.15 / 7.50 · -1.70 · 0/5 | 3.30 / 5.40 · +1.95 · 5/5 | 3.30 / 5.15 · +1.90 · 5/5 | **changes**: fetch, eval, eval |
| str | 88 KiB | 10.00 / 7.70 · -2.20 · 0/5 | 3.55 / 6.00 · +2.25 · 5/5 | 3.85 / 6.10 · +2.25 · 5/5 | **changes**: fetch, eval, eval |
| str | 96 KiB | 10.40 / 7.85 · -2.90 · 0/5 | 3.65 / 5.80 · +2.15 · 5/5 | 4.20 / 6.55 · +2.35 · 5/5 | **changes**: fetch, eval, eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases without a majority of eval wins | Sizes ≥ 64 KiB where eval still wins |
|---|---|---|---|---:|---|---|---|
| win11-4800h | windows | channel | debug | 6 | +0.15 (rows/32 KiB) | — | — |
| win11-4800h | windows | channel | debug-opt | 6 | +1.70 (rows/32 KiB) | — | rows/64 KiB, rows/72 KiB, str/64 KiB, str/72 KiB, str/80 KiB, str/88 KiB, str/96 KiB |
| win11-4800h | windows | channel | release | 6 | +1.60 (rows/32 KiB) | — | rows/64 KiB, rows/72 KiB, rows/80 KiB, str/64 KiB, str/72 KiB, str/80 KiB, str/88 KiB, str/96 KiB |

## Where the variant changes the faster route

- win11-4800h/channel/rows/64 KiB: debug fetch, debug-opt eval, release eval
- win11-4800h/channel/rows/72 KiB: debug fetch, debug-opt eval, release eval
- win11-4800h/channel/rows/80 KiB: debug fetch, debug-opt fetch, release eval
- win11-4800h/channel/str/64 KiB: debug fetch, debug-opt eval, release eval
- win11-4800h/channel/str/72 KiB: debug fetch, debug-opt eval, release eval
- win11-4800h/channel/str/80 KiB: debug fetch, debug-opt eval, release eval
- win11-4800h/channel/str/88 KiB: debug fetch, debug-opt eval, release eval
- win11-4800h/channel/str/96 KiB: debug fetch, debug-opt eval, release eval
