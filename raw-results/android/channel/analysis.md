## Environments

| Log | Model | API | WebView | End | Latency rounds | Thermal before → after |
|---|---|---:|---|---|---:|---|
| realme | RMX3890 | 34 | 158.0.8127.92 | DONE | 3 | Thermal Status: 0 → Thermal Status: 0 |
| realme-stream | RMX3890 | 34 | 158.0.8127.92 | DONE | 0 | Thermal Status: 0 → Thermal Status: 0 |
| realme-streamanim | RMX3890 | 34 | 158.0.8127.92 | DONE | 0 | Thermal Status: 0 → Thermal Status: 0 |
| galaxy | SM-A042M | 34 | 158.0.8127.92 | DONE | 3 | Thermal Status: 0 → Thermal Status: 0 |
| galaxy-stream | SM-A042M | 34 | 158.0.8127.92 | DONE | 0 | Thermal Status: 0 → Thermal Status: 0 |
| galaxy-streamanim | SM-A042M | 34 | 158.0.8127.92 | DONE | 0 | Thermal Status: 0 → Thermal Status: 0 |

## realme · WebView 158.0.8127.92


### `rand` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 1.90 | 6.00 | 4.00 | 3/3 |
| 1,536 B | 1.90 | 5.80 | 4.00 | 3/3 |
| 2 KiB | 2.20 | 6.20 | 4.00 | 3/3 |
| 3 KiB | 2.20 | 5.80 | 3.60 | 3/3 |
| 4 KiB | 2.60 | 6.00 | 3.50 | 3/3 |
| 6 KiB | 3.10 | 6.10 | 3.05 | 3/3 |
| 8 KiB | 3.55 | 5.95 | 2.40 | 3/3 |
| 12 KiB | 4.50 | 5.80 | 1.50 | 3/3 |
| 16 KiB | 5.20 | 5.70 | 0.45 | 3/3 |
| 24 KiB | 7.15 | 6.00 | -1.10 | 0/3 |
| 32 KiB | 9.00 | 6.00 | -3.15 | 0/3 |
| 48 KiB | 12.80 | 6.05 | -6.75 | 0/3 |
| 64 KiB | 16.40 | 6.00 | -10.80 | 0/3 |
| 128 KiB | 32.10 | 6.35 | -25.70 | 0/3 |

### `rows` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 1.80 | 5.90 | 4.10 | 3/3 |
| 1,536 B | 2.00 | 6.10 | 4.10 | 3/3 |
| 2 KiB | 2.00 | 5.90 | 3.90 | 3/3 |
| 3 KiB | 2.20 | 6.00 | 3.70 | 3/3 |
| 4 KiB | 2.70 | 6.10 | 3.50 | 3/3 |
| 6 KiB | 3.00 | 5.90 | 2.90 | 3/3 |
| 8 KiB | 3.40 | 5.85 | 2.40 | 3/3 |
| 12 KiB | 4.60 | 5.90 | 1.50 | 3/3 |
| 16 KiB | 5.30 | 6.10 | 0.75 | 3/3 |
| 24 KiB | 6.80 | 6.00 | -0.95 | 0/3 |
| 32 KiB | 9.40 | 6.20 | -3.20 | 0/3 |
| 48 KiB | 12.90 | 6.05 | -6.70 | 0/3 |
| 64 KiB | 16.65 | 6.25 | -10.45 | 0/3 |
| 128 KiB | 32.30 | 6.55 | -25.70 | 0/3 |

### Android UI thread and frames (latency median / max, rAF median / max) · idle frame 16.7 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| rand | 2 KiB | direct | 4.90 | 1.11 / 1.73 | 16.70 / 16.80 |
| rand | 2 KiB | fetch | 12.80 | 1.17 / 5.76 | 16.70 / 16.80 |
| rand | 8 KiB | direct | 9.30 | 1.24 / 2.24 | 16.70 / 16.80 |
| rand | 8 KiB | fetch | 14.20 | 1.57 / 3.37 | 16.70 / 16.80 |
| rand | 32 KiB | direct | 22.30 | 1.94 / 2.70 | 16.70 / 16.80 |
| rand | 32 KiB | fetch | 12.80 | 1.18 / 2.58 | 16.70 / 16.80 |
| rand | 128 KiB | direct | 41.70 | 4.51 / 7.74 | 16.70 / 17.00 |
| rand | 128 KiB | fetch | 13.40 | 1.20 / 3.88 | 16.70 / 16.80 |
| rows | 2 KiB | direct | 5.60 | 1.16 / 1.30 | 16.70 / 16.80 |
| rows | 2 KiB | fetch | 12.90 | 1.25 / 2.10 | 16.70 / 16.80 |
| rows | 8 KiB | direct | 8.90 | 1.36 / 3.33 | 16.70 / 16.80 |
| rows | 8 KiB | fetch | 14.30 | 1.45 / 3.75 | 16.70 / 16.80 |
| rows | 32 KiB | direct | 21.20 | 1.96 / 2.97 | 16.70 / 16.80 |
| rows | 32 KiB | fetch | 12.80 | 1.22 / 2.92 | 16.70 / 16.80 |
| rows | 128 KiB | direct | 43.20 | 4.49 / 7.28 | 16.70 / 16.80 |
| rows | 128 KiB | fetch | 11.50 | 0.89 / 2.93 | 16.70 / 16.80 |

## galaxy · WebView 158.0.8127.92


### `rand` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 22.70 | 53.45 | 30.35 | 3/3 |
| 1,536 B | 24.10 | 53.00 | 29.45 | 3/3 |
| 2 KiB | 25.45 | 53.95 | 28.55 | 3/3 |
| 3 KiB | 28.60 | 54.30 | 25.95 | 3/3 |
| 4 KiB | 31.10 | 54.55 | 23.65 | 3/3 |
| 6 KiB | 35.45 | 55.05 | 19.75 | 3/3 |
| 8 KiB | 38.55 | 53.15 | 14.95 | 3/3 |
| 12 KiB | 43.70 | 50.90 | 6.80 | 3/3 |
| 16 KiB | 47.55 | 49.00 | -0.40 | 3/3 |
| 24 KiB | 51.95 | 45.65 | -8.45 | 0/3 |
| 32 KiB | 59.20 | 43.60 | -17.30 | 0/3 |
| 48 KiB | 64.90 | 40.90 | -26.80 | 0/3 |
| 64 KiB | 77.85 | 41.60 | -38.05 | 0/3 |
| 128 KiB | 115.80 | 44.40 | -73.45 | 0/3 |

### `rows` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 23.05 | 53.95 | 30.95 | 3/3 |
| 1,536 B | 24.15 | 53.90 | 29.70 | 3/3 |
| 2 KiB | 25.50 | 54.10 | 28.45 | 3/3 |
| 3 KiB | 27.85 | 54.65 | 26.85 | 3/3 |
| 4 KiB | 30.85 | 54.25 | 23.60 | 3/3 |
| 6 KiB | 35.25 | 54.05 | 19.30 | 3/3 |
| 8 KiB | 38.55 | 53.55 | 14.50 | 3/3 |
| 12 KiB | 41.90 | 50.35 | 6.20 | 3/3 |
| 16 KiB | 45.20 | 48.25 | 1.30 | 3/3 |
| 24 KiB | 49.55 | 44.20 | -5.65 | 0/3 |
| 32 KiB | 54.95 | 42.10 | -12.50 | 0/3 |
| 48 KiB | 63.85 | 40.55 | -27.35 | 0/3 |
| 64 KiB | 75.25 | 41.00 | -37.65 | 0/3 |
| 128 KiB | 122.00 | 45.10 | -77.95 | 0/3 |

### Android UI thread and frames (latency median / max, rAF median / max) · idle frame 16.7 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| rand | 2 KiB | direct | 16.30 | 4.57 / 6.66 | 16.70 / 16.80 |
| rand | 2 KiB | fetch | 39.30 | 5.13 / 8.06 | 16.70 / 16.80 |
| rand | 8 KiB | direct | 24.30 | 4.61 / 6.36 | 16.70 / 16.80 |
| rand | 8 KiB | fetch | 40.90 | 5.30 / 7.98 | 16.70 / 16.80 |
| rand | 32 KiB | direct | 49.00 | 4.75 / 6.24 | 16.70 / 16.80 |
| rand | 32 KiB | fetch | 39.40 | 5.04 / 8.60 | 16.70 / 16.80 |
| rand | 128 KiB | direct | 124.50 | 8.83 / 11.88 | 33.40 / 33.50 |
| rand | 128 KiB | fetch | 45.30 | 5.80 / 9.77 | 16.80 / 33.40 |
| rows | 2 KiB | direct | 14.50 | 4.39 / 6.43 | 16.70 / 16.80 |
| rows | 2 KiB | fetch | 37.50 | 4.70 / 7.09 | 16.70 / 16.80 |
| rows | 8 KiB | direct | 20.00 | 4.40 / 4.98 | 16.70 / 16.80 |
| rows | 8 KiB | fetch | 36.00 | 4.52 / 5.19 | 16.70 / 16.80 |
| rows | 32 KiB | direct | 49.90 | 5.11 / 5.92 | 16.70 / 16.80 |
| rows | 32 KiB | fetch | 37.60 | 5.42 / 7.25 | 16.70 / 16.80 |
| rows | 128 KiB | direct | 125.80 | 8.48 / 9.74 | 33.40 / 33.50 |
| rows | 128 KiB | fetch | 40.20 | 5.46 / 6.79 | 16.70 / 16.80 |

## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)


### `rand`

| Size | realme (158.0.8127.92) | galaxy (158.0.8127.92) |
|---|---:|---:|
| 1 KiB | 3/3 (4.0) | 3/3 (30.4) |
| 1,536 B | 3/3 (4.0) | 3/3 (29.4) |
| 2 KiB | 3/3 (4.0) | 3/3 (28.6) |
| 3 KiB | 3/3 (3.6) | 3/3 (26.0) |
| 4 KiB | 3/3 (3.5) | 3/3 (23.6) |
| 6 KiB | 3/3 (3.0) | 3/3 (19.8) |
| 8 KiB | 3/3 (2.4) | 3/3 (14.9) |
| 12 KiB | 3/3 (1.5) | 3/3 (6.8) |
| 16 KiB | 3/3 (0.5) | 3/3 (-0.4) |
| 24 KiB | 0/3 (-1.1) | 0/3 (-8.4) |
| 32 KiB | 0/3 (-3.1) | 0/3 (-17.3) |
| 48 KiB | 0/3 (-6.8) | 0/3 (-26.8) |
| 64 KiB | 0/3 (-10.8) | 0/3 (-38.0) |
| 128 KiB | 0/3 (-25.7) | 0/3 (-73.4) |

### `rows`

| Size | realme (158.0.8127.92) | galaxy (158.0.8127.92) |
|---|---:|---:|
| 1 KiB | 3/3 (4.1) | 3/3 (30.9) |
| 1,536 B | 3/3 (4.1) | 3/3 (29.7) |
| 2 KiB | 3/3 (3.9) | 3/3 (28.4) |
| 3 KiB | 3/3 (3.7) | 3/3 (26.9) |
| 4 KiB | 3/3 (3.5) | 3/3 (23.6) |
| 6 KiB | 3/3 (2.9) | 3/3 (19.3) |
| 8 KiB | 3/3 (2.4) | 3/3 (14.5) |
| 12 KiB | 3/3 (1.5) | 3/3 (6.2) |
| 16 KiB | 3/3 (0.8) | 3/3 (1.3) |
| 24 KiB | 0/3 (-0.9) | 0/3 (-5.6) |
| 32 KiB | 0/3 (-3.2) | 0/3 (-12.5) |
| 48 KiB | 0/3 (-6.7) | 0/3 (-27.3) |
| 64 KiB | 0/3 (-10.5) | 0/3 (-37.7) |
| 128 KiB | 0/3 (-25.7) | 0/3 (-78.0) |

## Streaming: 1 MiB sent as consecutive Channel messages

Rust sends the payload in chunks without waiting; the time runs from `invoke` to the last chunk. Direct delivery evaluates every chunk; fetch requests every chunk of 1,024 bytes or more. Time: median of the per-round medians, paired fetch − direct and rounds won by direct. Per stream, the median of: dropped frames, the longest frame interval and the largest JS tick gap. Long tasks (>= 50 ms): affected streams.

| Log | CSS animation | Chunk | Chunks | direct ms | fetch ms | fetch − direct | direct faster | Dropped frames, direct / fetch | Longest frame ms, direct / fetch | Largest JS tick gap ms, direct / fetch | Long tasks, direct / fetch |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| realme-stream | no | 4 KiB | 256 | 235.8 | 453.9 | 224.3 | 3/3 | 7 / 19 | 66.9 / 100.3 | 45.9 / 313.3 | 0/15 / 0/15 |
| realme-stream | no | 8 KiB | 128 | 216.7 | 219.4 | -1.2 | 3/3 | 7 / 7 | 100.2 / 83.5 | 19.0 / 140.3 | 1/15 / 0/15 |
| realme-stream | no | 16 KiB | 64 | 193.0 | 113.9 | -81.0 | 0/3 | 6 / 2 | 66.8 / 50.1 | 19.1 / 72.6 | 0/15 / 0/15 |
| realme-stream | no | 32 KiB | 32 | 196.9 | 62.3 | -134.6 | 0/3 | 6 / 0 | 66.8 / 16.8 | 102.7 / 32.0 | 0/15 / 0/15 |
| realme-streamanim | yes | 4 KiB | 256 | 249.9 | 442.9 | 208.0 | 3/3 | 9 / 18 | 100.2 / 100.3 | 64.0 / 307.0 | 0/15 / 0/15 |
| realme-streamanim | yes | 8 KiB | 128 | 214.0 | 216.2 | 9.0 | 2/3 | 8 / 8 | 100.2 / 83.5 | 39.7 / 147.8 | 0/15 / 0/15 |
| realme-streamanim | yes | 16 KiB | 64 | 197.5 | 120.7 | -76.5 | 0/3 | 7 / 2 | 83.5 / 50.2 | 63.6 / 74.6 | 0/15 / 0/15 |
| realme-streamanim | yes | 32 KiB | 32 | 202.9 | 68.7 | -128.7 | 0/3 | 7 / 0 | 83.6 / 16.8 | 23.3 / 38.3 | 1/15 / 0/15 |
| galaxy-stream | no | 4 KiB | 256 | 893.6 | 1441.0 | 542.5 | 3/3 | 44 / 70 | 300.5 / 183.6 | 201.8 / 900.3 | 1/15 / 0/15 |
| galaxy-stream | no | 8 KiB | 128 | 718.0 | 768.3 | 8.1 | 3/3 | 31 / 35 | 183.6 / 116.9 | 214.6 / 402.9 | 1/15 / 0/15 |
| galaxy-stream | no | 16 KiB | 64 | 631.3 | 407.4 | -218.2 | 0/3 | 28 / 16 | 150.0 / 100.2 | 100.2 / 168.0 | 0/15 / 0/15 |
| galaxy-stream | no | 32 KiB | 32 | 595.9 | 222.3 | -366.7 | 0/3 | 27 / 4 | 116.9 / 50.1 | 276.1 / 65.1 | 0/15 / 0/15 |
| galaxy-streamanim | yes | 4 KiB | 256 | 893.2 | 1451.6 | 561.0 | 3/3 | 43 / 71 | 300.5 / 216.9 | 250.3 / 873.7 | 0/15 / 1/15 |
| galaxy-streamanim | yes | 8 KiB | 128 | 734.7 | 757.4 | 31.3 | 2/3 | 33 / 35 | 167.0 / 116.9 | 277.1 / 399.8 | 0/15 / 0/15 |
| galaxy-streamanim | yes | 16 KiB | 64 | 636.9 | 414.2 | -232.3 | 0/3 | 29 / 17 | 150.2 / 100.2 | 102.7 / 185.3 | 0/15 / 0/15 |
| galaxy-streamanim | yes | 32 KiB | 32 | 590.2 | 245.7 | -344.0 | 0/3 | 27 / 7 | 116.9 / 50.2 | 269.0 / 84.6 | 1/15 / 0/15 |

## Calls spaced 6.5 s apart (`rand`, median of 6 calls)

The CORS preflight of the channel fetch is cached for 5 s, so spaced calls pay it again.

| Log | WebView | Size | direct | spaced fetch | back-to-back fetch | extra cost of spaced fetch |
|---|---|---|---:|---:|---:|---:|
| realme | 158.0.8127.92 | 2 KiB | 10.65 | 36.75 | 6.20 | 30.55 |
| realme | 158.0.8127.92 | 8 KiB | 23.55 | 38.95 | 5.95 | 33.00 |
| galaxy | 158.0.8127.92 | 2 KiB | 25.45 | 72.35 | 53.95 | 18.40 |
| galaxy | 158.0.8127.92 | 8 KiB | 39.90 | 72.45 | 53.15 | 19.30 |

## Candidate cuts over every environment

A case is one environment × shape × measured size where `1,024 ≤ n < cut` in bytes. Gain is the median of the per-round medians of the paired differences (fetch − route).

### `direct` vs `fetch` · environments: realme, galaxy

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 2 KiB | 8 | 16.77 | 4.00 (realme/rand/1 KiB) | — |
| 4 KiB | 16 | 15.03 | 3.60 (realme/rand/3 KiB) | — |
| 8 KiB | 24 | 11.70 | 2.90 (realme/rows/6 KiB) | — |
| 16 KiB | 32 | 5.15 | 1.50 (realme/rand/12 KiB) | — |
| 32 KiB | 40 | 4.00 | -8.45 (galaxy/rand/24 KiB) | realme/rand/24 KiB, realme/rows/24 KiB, galaxy/rand/24 KiB, galaxy/rows/24 KiB |
| 64 KiB | 48 | 3.55 | -27.35 (galaxy/rows/48 KiB) | realme/rand/24 KiB, realme/rand/32 KiB, realme/rand/48 KiB, realme/rows/24 KiB, realme/rows/32 KiB, realme/rows/48 KiB, galaxy/rand/24 KiB, galaxy/rand/32 KiB, galaxy/rand/48 KiB, galaxy/rows/24 KiB, galaxy/rows/32 KiB, galaxy/rows/48 KiB |
