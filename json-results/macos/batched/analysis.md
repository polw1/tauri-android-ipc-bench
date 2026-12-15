# Build variants: eval (`direct`) vs `fetch`

Cells: `direct / fetch` medians in ms · paired `fetch − direct` in ms · rounds won by eval. A positive difference means eval was faster.

Environments whose timer step is 1 ms (WebKit) show means instead of medians, with the 95% t-interval over rounds after the paired difference. There a route is faster only when the interval excludes zero; otherwise the cell is inconclusive.

## mac-m1 · macos · WebView 20621.3.11.11.3 · mode `channel`

Estimator: mean (1 ms timer). Cells: `direct / fetch` means · paired `fetch − direct` (95% interval) · rounds won by eval.

Logs: `mac-m1-debug.log`, `mac-m1-debug-opt.log`, `mac-m1-release.log`

| Shape | Size | debug | debug-opt | release | Faster route |
|---|---|---|---|---|---|
| rows | 8 KiB | 0.677 / 0.777 · +0.100 (+0.075 … +0.125) · 3/3 | 0.487 / 0.536 · +0.049 (+0.030 … +0.068) · 3/3 | 0.484 / 0.542 · +0.057 (+0.030 … +0.085) · 3/3 | eval |
| rows | 12 KiB | 0.852 / 0.869 · +0.017 (+0.001 … +0.034) · 3/3 | 0.584 / 0.561 · -0.023 (-0.043 … -0.003) · 0/3 | 0.597 / 0.557 · -0.040 (-0.087 … +0.007) · 0/3 | **changes**: eval, fetch, inconclusive |
| rows | 16 KiB | 1.009 / 0.937 · -0.072 (-0.121 … -0.024) · 0/3 | 0.713 / 0.592 · -0.122 (-0.140 … -0.104) · 0/3 | 0.705 / 0.577 · -0.128 (-0.189 … -0.067) · 0/3 | fetch |
| rows | 24 KiB | 1.397 / 1.118 · -0.279 (-0.336 … -0.223) · 0/3 | 0.939 / 0.633 · -0.306 (-0.329 … -0.282) · 0/3 | 0.922 / 0.614 · -0.308 (-0.339 … -0.278) · 0/3 | fetch |
| rows | 32 KiB | 1.722 / 1.282 · -0.440 (-0.512 … -0.368) · 0/3 | 1.136 / 0.648 · -0.488 (-0.522 … -0.453) · 0/3 | 1.143 / 0.658 · -0.485 (-0.526 … -0.444) · 0/3 | fetch |
| rows | 48 KiB | 2.429 / 1.578 · -0.852 (-0.915 … -0.788) · 0/3 | 1.628 / 0.732 · -0.896 (-0.926 … -0.865) · 0/3 | 1.660 / 0.746 · -0.914 (-0.962 … -0.866) · 0/3 | fetch |
| rows | 64 KiB | 3.131 / 1.903 · -1.228 (-1.238 … -1.217) · 0/3 | 2.103 / 0.814 · -1.289 (-1.343 … -1.235) · 0/3 | 2.108 / 0.803 · -1.305 (-1.324 … -1.286) · 0/3 | fetch |
| rows | 96 KiB | 4.728 / 2.591 · -2.137 (-2.272 … -2.003) · 0/3 | 3.112 / 0.974 · -2.138 (-2.182 … -2.094) · 0/3 | 3.112 / 0.974 · -2.138 (-2.208 … -2.067) · 0/3 | fetch |
| rows | 128 KiB | 6.365 / 3.218 · -3.147 (-3.274 … -3.021) · 0/3 | 4.249 / 1.128 · -3.121 (-3.189 … -3.053) · 0/3 | 4.301 / 1.143 · -3.157 (-3.271 … -3.044) · 0/3 | fetch |
| str | 8 KiB | 0.396 / 0.654 · +0.258 (+0.249 … +0.268) · 3/3 | 0.297 / 0.510 · +0.212 (+0.185 … +0.240) · 3/3 | 0.297 / 0.505 · +0.208 (+0.177 … +0.240) · 3/3 | eval |
| str | 12 KiB | 0.423 / 0.667 · +0.244 (+0.222 … +0.266) · 3/3 | 0.303 / 0.507 · +0.204 (+0.190 … +0.219) · 3/3 | 0.301 / 0.510 · +0.209 (+0.183 … +0.235) · 3/3 | eval |
| str | 16 KiB | 0.451 / 0.698 · +0.247 (+0.228 … +0.266) · 3/3 | 0.314 / 0.513 · +0.199 (+0.168 … +0.230) · 3/3 | 0.314 / 0.512 · +0.198 (+0.189 … +0.208) · 3/3 | eval |
| str | 24 KiB | 0.497 / 0.737 · +0.239 (+0.199 … +0.280) · 3/3 | 0.336 / 0.508 · +0.172 (+0.144 … +0.201) · 3/3 | 0.335 / 0.518 · +0.183 (+0.149 … +0.218) · 3/3 | eval |
| str | 32 KiB | 0.551 / 0.778 · +0.228 (+0.217 … +0.238) · 3/3 | 0.360 / 0.515 · +0.155 (+0.149 … +0.161) · 3/3 | 0.353 / 0.527 · +0.174 (+0.145 … +0.204) · 3/3 | eval |
| str | 48 KiB | 0.640 / 0.851 · +0.211 (+0.192 … +0.230) · 3/3 | 0.381 / 0.533 · +0.152 (+0.146 … +0.159) · 3/3 | 0.369 / 0.526 · +0.157 (+0.153 … +0.160) · 3/3 | eval |
| str | 64 KiB | 0.744 / 0.927 · +0.183 (+0.160 … +0.207) · 3/3 | 0.418 / 0.546 · +0.128 (+0.115 … +0.141) · 3/3 | 0.403 / 0.534 · +0.131 (+0.113 … +0.149) · 3/3 | eval |
| str | 96 KiB | 0.955 / 1.119 · +0.164 (+0.155 … +0.174) · 3/3 | 0.458 / 0.537 · +0.080 (+0.029 … +0.131) · 3/3 | 0.461 / 0.547 · +0.087 (+0.043 … +0.131) · 3/3 | eval |
| str | 128 KiB | 1.150 / 1.249 · +0.099 (+0.076 … +0.123) · 3/3 | 0.522 / 0.554 · +0.032 (-0.011 … +0.076) · 3/3 | 0.513 / 0.572 · +0.058 (+0.049 … +0.068) · 3/3 | **changes**: eval, inconclusive, eval |

## 64 KiB cut per environment and variant

Cases are sizes with 8 KiB ≤ n < 64 KiB, which the proposed cut moves from `fetch` to eval.

| Environment | Platform | Mode | Variant | Cases | Worst paired gain (ms) | Cases where eval is not faster | Sizes ≥ 64 KiB where eval is still faster |
|---|---|---|---|---:|---|---|---|
| mac-m1 | macos | channel | debug | 12 | -0.852 (rows/48 KiB) | rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | str/64 KiB, str/96 KiB, str/128 KiB |
| mac-m1 | macos | channel | debug-opt | 12 | -0.896 (rows/48 KiB) | rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | str/64 KiB, str/96 KiB |
| mac-m1 | macos | channel | release | 12 | -0.914 (rows/48 KiB) | rows/12 KiB, rows/16 KiB, rows/24 KiB, rows/32 KiB, rows/48 KiB | str/64 KiB, str/96 KiB, str/128 KiB |

## Where the variant changes the faster route

- mac-m1/channel/rows/12 KiB: debug eval, debug-opt fetch, release inconclusive
- mac-m1/channel/str/128 KiB: debug eval, debug-opt inconclusive, release eval
