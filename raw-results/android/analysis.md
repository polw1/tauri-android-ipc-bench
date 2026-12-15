## Environments

| Log | Model | API | WebView | End | Latency rounds | Thermal before → after |
|---|---|---:|---|---|---:|---|
| realme | RMX3890 | 34 | 158.0.8127.92 | DONE | 3 | Thermal Status: 0 → Thermal Status: 0 |
| realme-lt | RMX3890 | 34 | 158.0.8127.92 | DONE | 0 | Thermal Status: 0 → Thermal Status: 0 |
| realme-ltanim | RMX3890 | 34 | 158.0.8127.92 | DONE | 0 | Thermal Status: 0 → Thermal Status: 0 |
| galaxy | SM-A042M | 34 | 158.0.8127.92 | DONE | 3 | Thermal Status: 0 → Thermal Status: 0 |
| galaxy-lt | SM-A042M | 34 | 158.0.8127.92 | DONE | 0 | Thermal Status: 0 → Thermal Status: 0 |
| galaxy-ltanim | SM-A042M | 34 | 158.0.8127.92 | DONE | 0 | Thermal Status: 0 → Thermal Status: 0 |

## realme · WebView 158.0.8127.92


### `rand` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 1.95 | 6.20 | 4.25 | 3/3 |
| 1,536 B | 3.05 | 9.45 | 6.00 | 3/3 |
| 2 KiB | 2.10 | 6.10 | 4.00 | 3/3 |
| 3 KiB | 2.50 | 6.20 | 3.70 | 3/3 |
| 4 KiB | 2.60 | 6.10 | 3.45 | 3/3 |
| 6 KiB | 3.35 | 6.10 | 2.90 | 3/3 |
| 8 KiB | 3.90 | 6.45 | 2.55 | 3/3 |
| 12 KiB | 5.10 | 6.30 | 1.35 | 3/3 |
| 16 KiB | 6.25 | 6.50 | 0.35 | 3/3 |
| 24 KiB | 7.70 | 6.40 | -1.25 | 0/3 |
| 32 KiB | 10.05 | 6.30 | -3.55 | 0/3 |
| 48 KiB | 13.20 | 6.25 | -7.30 | 0/3 |
| 64 KiB | 17.45 | 6.00 | -11.60 | 0/3 |
| 128 KiB | 32.40 | 6.25 | -26.35 | 0/3 |

### `rows` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 2.00 | 6.55 | 4.60 | 3/3 |
| 1,536 B | 2.10 | 6.65 | 4.50 | 3/3 |
| 2 KiB | 2.30 | 6.65 | 4.40 | 3/3 |
| 3 KiB | 2.40 | 6.50 | 3.95 | 3/3 |
| 4 KiB | 2.70 | 6.00 | 3.60 | 3/3 |
| 6 KiB | 3.20 | 6.00 | 2.85 | 3/3 |
| 8 KiB | 3.60 | 5.95 | 2.55 | 3/3 |
| 12 KiB | 5.15 | 6.15 | 1.45 | 3/3 |
| 16 KiB | 5.85 | 6.60 | 0.40 | 3/3 |
| 24 KiB | 7.30 | 6.15 | -1.20 | 0/3 |
| 32 KiB | 9.30 | 6.00 | -3.45 | 0/3 |
| 48 KiB | 13.05 | 5.90 | -7.05 | 0/3 |
| 64 KiB | 17.70 | 6.40 | -11.60 | 0/3 |
| 128 KiB | 30.75 | 6.40 | -24.50 | 0/3 |

### Android UI thread and frames (latency median / max, rAF median / max) · idle frame 16.7 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| rand | 2 KiB | direct | 5.30 | 1.11 / 1.73 | 16.70 / 16.80 |
| rand | 2 KiB | fetch | 12.60 | 1.17 / 2.70 | 16.70 / 16.80 |
| rand | 8 KiB | direct | 8.80 | 1.12 / 1.26 | 16.70 / 16.80 |
| rand | 8 KiB | fetch | 12.20 | 1.14 / 2.58 | 16.70 / 16.80 |
| rand | 32 KiB | direct | 21.50 | 1.68 / 1.99 | 16.70 / 16.80 |
| rand | 32 KiB | fetch | 12.40 | 1.17 / 1.46 | 16.70 / 16.80 |
| rand | 128 KiB | direct | 48.10 | 6.22 / 24.53 | 16.70 / 33.40 |
| rand | 128 KiB | fetch | 11.00 | 1.06 / 2.51 | 16.70 / 16.80 |
| rows | 2 KiB | direct | 5.50 | 1.08 / 1.92 | 16.70 / 16.80 |
| rows | 2 KiB | fetch | 13.50 | 1.16 / 2.90 | 16.70 / 16.80 |
| rows | 8 KiB | direct | 9.10 | 1.14 / 1.85 | 16.70 / 16.80 |
| rows | 8 KiB | fetch | 12.60 | 1.10 / 2.35 | 16.70 / 16.80 |
| rows | 32 KiB | direct | 20.90 | 1.72 / 3.20 | 16.70 / 16.80 |
| rows | 32 KiB | fetch | 13.10 | 1.28 / 3.15 | 16.70 / 16.80 |
| rows | 128 KiB | direct | 47.00 | 5.48 / 8.26 | 16.70 / 33.40 |
| rows | 128 KiB | fetch | 11.40 | 0.91 / 1.70 | 16.70 / 16.80 |

## galaxy · WebView 158.0.8127.92


### `rand` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 22.45 | 53.55 | 30.90 | 3/3 |
| 1,536 B | 23.55 | 53.25 | 29.65 | 3/3 |
| 2 KiB | 25.15 | 52.95 | 27.90 | 3/3 |
| 3 KiB | 28.50 | 54.25 | 25.95 | 3/3 |
| 4 KiB | 31.45 | 55.10 | 23.60 | 3/3 |
| 6 KiB | 36.80 | 54.55 | 18.10 | 3/3 |
| 8 KiB | 39.65 | 54.65 | 15.30 | 3/3 |
| 12 KiB | 45.20 | 51.75 | 6.20 | 3/3 |
| 16 KiB | 47.65 | 49.80 | -0.05 | 3/3 |
| 24 KiB | 54.40 | 49.10 | -8.45 | 0/3 |
| 32 KiB | 58.35 | 45.95 | -15.10 | 0/3 |
| 48 KiB | 67.60 | 42.40 | -28.00 | 0/3 |
| 64 KiB | 78.40 | 41.75 | -39.50 | 0/3 |
| 128 KiB | 115.30 | 46.95 | -68.90 | 0/3 |

### `rows` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 22.75 | 53.70 | 31.45 | 3/3 |
| 1,536 B | 23.80 | 53.90 | 29.85 | 3/3 |
| 2 KiB | 25.30 | 54.50 | 28.70 | 3/3 |
| 3 KiB | 28.05 | 54.90 | 26.80 | 3/3 |
| 4 KiB | 31.00 | 54.40 | 23.85 | 3/3 |
| 6 KiB | 35.80 | 55.05 | 19.15 | 3/3 |
| 8 KiB | 39.45 | 53.70 | 14.50 | 3/3 |
| 12 KiB | 44.40 | 51.80 | 4.35 | 3/3 |
| 16 KiB | 45.75 | 50.55 | 2.00 | 3/3 |
| 24 KiB | 51.00 | 46.95 | -6.80 | 0/3 |
| 32 KiB | 55.80 | 44.95 | -10.55 | 0/3 |
| 48 KiB | 63.50 | 40.35 | -24.25 | 0/3 |
| 64 KiB | 75.10 | 41.75 | -39.80 | 0/3 |
| 128 KiB | 118.15 | 46.40 | -75.95 | 0/3 |

### Android UI thread and frames (latency median / max, rAF median / max) · idle frame 16.7 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| rand | 2 KiB | direct | 22.60 | 5.67 / 7.14 | 16.70 / 16.80 |
| rand | 2 KiB | fetch | 44.70 | 5.69 / 8.97 | 16.70 / 16.80 |
| rand | 8 KiB | direct | 31.90 | 5.46 / 7.48 | 16.80 / 16.80 |
| rand | 8 KiB | fetch | 42.20 | 5.59 / 9.15 | 16.70 / 16.80 |
| rand | 32 KiB | direct | 56.30 | 5.75 / 6.34 | 16.70 / 16.80 |
| rand | 32 KiB | fetch | 41.10 | 5.55 / 7.95 | 16.70 / 16.80 |
| rand | 128 KiB | direct | 128.10 | 8.91 / 11.67 | 33.40 / 50.20 |
| rand | 128 KiB | fetch | 44.30 | 5.83 / 7.53 | 16.80 / 16.80 |
| rows | 2 KiB | direct | 25.60 | 6.33 / 7.79 | 16.70 / 16.80 |
| rows | 2 KiB | fetch | 46.90 | 6.61 / 11.37 | 16.80 / 16.80 |
| rows | 8 KiB | direct | 33.30 | 5.86 / 8.97 | 16.70 / 16.80 |
| rows | 8 KiB | fetch | 48.20 | 5.78 / 12.62 | 16.70 / 16.80 |
| rows | 32 KiB | direct | 54.10 | 5.68 / 6.51 | 16.70 / 16.80 |
| rows | 32 KiB | fetch | 42.50 | 5.30 / 8.85 | 16.80 / 16.80 |
| rows | 128 KiB | direct | 123.20 | 8.85 / 22.33 | 33.40 / 50.10 |
| rows | 128 KiB | fetch | 42.30 | 5.73 / 7.64 | 16.70 / 16.80 |

## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)


### `rand`

| Size | realme (158.0.8127.92) | galaxy (158.0.8127.92) |
|---|---:|---:|
| 1 KiB | 3/3 (4.2) | 3/3 (30.9) |
| 1,536 B | 3/3 (6.0) | 3/3 (29.7) |
| 2 KiB | 3/3 (4.0) | 3/3 (27.9) |
| 3 KiB | 3/3 (3.7) | 3/3 (25.9) |
| 4 KiB | 3/3 (3.5) | 3/3 (23.6) |
| 6 KiB | 3/3 (2.9) | 3/3 (18.1) |
| 8 KiB | 3/3 (2.6) | 3/3 (15.3) |
| 12 KiB | 3/3 (1.4) | 3/3 (6.2) |
| 16 KiB | 3/3 (0.4) | 3/3 (-0.1) |
| 24 KiB | 0/3 (-1.2) | 0/3 (-8.4) |
| 32 KiB | 0/3 (-3.5) | 0/3 (-15.1) |
| 48 KiB | 0/3 (-7.3) | 0/3 (-28.0) |
| 64 KiB | 0/3 (-11.6) | 0/3 (-39.5) |
| 128 KiB | 0/3 (-26.3) | 0/3 (-68.9) |

### `rows`

| Size | realme (158.0.8127.92) | galaxy (158.0.8127.92) |
|---|---:|---:|
| 1 KiB | 3/3 (4.6) | 3/3 (31.5) |
| 1,536 B | 3/3 (4.5) | 3/3 (29.9) |
| 2 KiB | 3/3 (4.4) | 3/3 (28.7) |
| 3 KiB | 3/3 (3.9) | 3/3 (26.8) |
| 4 KiB | 3/3 (3.6) | 3/3 (23.9) |
| 6 KiB | 3/3 (2.8) | 3/3 (19.2) |
| 8 KiB | 3/3 (2.6) | 3/3 (14.5) |
| 12 KiB | 3/3 (1.5) | 3/3 (4.4) |
| 16 KiB | 3/3 (0.4) | 3/3 (2.0) |
| 24 KiB | 0/3 (-1.2) | 0/3 (-6.8) |
| 32 KiB | 0/3 (-3.4) | 0/3 (-10.6) |
| 48 KiB | 0/3 (-7.1) | 0/3 (-24.2) |
| 64 KiB | 0/3 (-11.6) | 0/3 (-39.8) |
| 128 KiB | 0/3 (-24.5) | 0/3 (-76.0) |

## Per-call blocking at 8 and 16 KiB: long tasks, JS thread, frames and Android UI thread

Per call: largest gap between MessageChannel ticks on the JS thread, JS long tasks (PerformanceObserver, >= 50 ms), dropped frames (rAF) and longest Android main Looper message. With the CSS animation, 12 elements animate `left` and `background-color` on the main thread during the calls.

### Summary

Long tasks and dropped frames: affected calls / total, over 8 and 16 KiB and both shapes. The JS tick gap is the median of the per-call maxima for `rows` at 16 KiB.

| Log | WebView | CSS animation | Long tasks direct | Long tasks fetch | Dropped frames direct | Dropped frames fetch | Median largest JS tick gap for `rows` at 16 KiB, direct / fetch |
|---|---|---|---:|---:|---:|---:|---:|
| realme-lt | 158.0.8127.92 | no | 0/240 | 0/240 | 0/240 | 0/240 | 3.20 / 1.15 |
| realme-ltanim | 158.0.8127.92 | yes | 0/240 | 0/240 | 0/240 | 0/240 | 3.10 / 2.20 |
| galaxy-lt | 158.0.8127.92 | no | 0/240 | 0/240 | 0/240 | 2/240 | 9.85 / 4.50 |
| galaxy-ltanim | 158.0.8127.92 | yes | 0/240 | 0/240 | 0/240 | 2/240 | 9.20 / 6.80 |

### Detail

Median / p95 / max in ms; long tasks and dropped frames as affected calls / total.

| Log | WebView | CSS animation | Idle JS tick gap median / max | Shape | Size | Route | Largest JS tick gap | Long tasks | Dropped frames | Android Looper |
|---|---|---|---|---|---|---|---|---:|---:|---|
| realme-lt | 158.0.8127.92 | no | 0.40 / 5.90 | rand | 8 KiB | direct | 2.10 / 2.40 / 7.70 | 0/60 | 0/60 | 0.66 / 0.98 / 1.63 |
| realme-lt | 158.0.8127.92 | no | 0.40 / 5.90 | rand | 8 KiB | fetch | 1.20 / 6.00 / 7.90 | 0/60 | 0/60 | 0.66 / 0.91 / 1.19 |
| realme-lt | 158.0.8127.92 | no | 0.40 / 5.90 | rand | 16 KiB | direct | 3.20 / 3.80 / 8.70 | 0/60 | 0/60 | 0.65 / 0.94 / 3.68 |
| realme-lt | 158.0.8127.92 | no | 0.40 / 5.90 | rand | 16 KiB | fetch | 1.20 / 1.40 / 6.40 | 0/60 | 0/60 | 0.65 / 0.91 / 1.18 |
| realme-lt | 158.0.8127.92 | no | 0.40 / 5.90 | rows | 8 KiB | direct | 2.10 / 2.50 / 7.00 | 0/60 | 0/60 | 0.65 / 1.06 / 3.11 |
| realme-lt | 158.0.8127.92 | no | 0.40 / 5.90 | rows | 8 KiB | fetch | 1.20 / 2.70 / 9.00 | 0/60 | 0/60 | 0.65 / 0.76 / 2.07 |
| realme-lt | 158.0.8127.92 | no | 0.40 / 5.90 | rows | 16 KiB | direct | 3.20 / 5.80 / 8.80 | 0/60 | 0/60 | 0.65 / 1.20 / 4.15 |
| realme-lt | 158.0.8127.92 | no | 0.40 / 5.90 | rows | 16 KiB | fetch | 1.15 / 1.80 / 2.30 | 0/60 | 0/60 | 0.65 / 1.08 / 1.60 |
| realme-ltanim | 158.0.8127.92 | yes | 1.40 / 5.40 | rand | 8 KiB | direct | 2.20 / 2.90 / 10.10 | 0/60 | 0/60 | 1.50 / 1.99 / 2.38 |
| realme-ltanim | 158.0.8127.92 | yes | 1.40 / 5.40 | rand | 8 KiB | fetch | 2.20 / 6.90 / 12.60 | 0/60 | 0/60 | 1.53 / 2.12 / 5.54 |
| realme-ltanim | 158.0.8127.92 | yes | 1.40 / 5.40 | rand | 16 KiB | direct | 3.25 / 3.80 / 7.30 | 0/60 | 0/60 | 1.50 / 2.01 / 2.67 |
| realme-ltanim | 158.0.8127.92 | yes | 1.40 / 5.40 | rand | 16 KiB | fetch | 2.10 / 5.60 / 11.70 | 0/60 | 0/60 | 1.50 / 2.34 / 2.79 |
| realme-ltanim | 158.0.8127.92 | yes | 1.40 / 5.40 | rows | 8 KiB | direct | 2.20 / 3.40 / 7.60 | 0/60 | 0/60 | 1.50 / 2.08 / 3.24 |
| realme-ltanim | 158.0.8127.92 | yes | 1.40 / 5.40 | rows | 8 KiB | fetch | 2.20 / 3.20 / 7.00 | 0/60 | 0/60 | 1.52 / 2.14 / 2.44 |
| realme-ltanim | 158.0.8127.92 | yes | 1.40 / 5.40 | rows | 16 KiB | direct | 3.10 / 3.70 / 9.50 | 0/60 | 0/60 | 1.52 / 2.25 / 4.02 |
| realme-ltanim | 158.0.8127.92 | yes | 1.40 / 5.40 | rows | 16 KiB | fetch | 2.20 / 9.10 / 9.80 | 0/60 | 0/60 | 1.53 / 2.14 / 4.71 |
| galaxy-lt | 158.0.8127.92 | no | 1.00 / 12.00 | rand | 8 KiB | direct | 7.10 / 8.30 / 14.50 | 0/60 | 0/60 | 5.49 / 7.10 / 8.63 |
| galaxy-lt | 158.0.8127.92 | no | 1.00 / 12.00 | rand | 8 KiB | fetch | 4.40 / 5.50 / 30.00 | 0/60 | 0/60 | 6.03 / 8.28 / 8.87 |
| galaxy-lt | 158.0.8127.92 | no | 1.00 / 12.00 | rand | 16 KiB | direct | 9.90 / 10.90 / 24.20 | 0/60 | 0/60 | 5.90 / 7.49 / 9.37 |
| galaxy-lt | 158.0.8127.92 | no | 1.00 / 12.00 | rand | 16 KiB | fetch | 4.25 / 5.20 / 37.80 | 0/60 | 1/60 | 5.38 / 7.85 / 8.48 |
| galaxy-lt | 158.0.8127.92 | no | 1.00 / 12.00 | rows | 8 KiB | direct | 6.95 / 7.80 / 18.20 | 0/60 | 0/60 | 5.44 / 7.43 / 9.58 |
| galaxy-lt | 158.0.8127.92 | no | 1.00 / 12.00 | rows | 8 KiB | fetch | 4.40 / 5.50 / 18.90 | 0/60 | 0/60 | 5.69 / 7.33 / 9.24 |
| galaxy-lt | 158.0.8127.92 | no | 1.00 / 12.00 | rows | 16 KiB | direct | 9.85 / 19.20 / 27.40 | 0/60 | 0/60 | 5.88 / 6.99 / 10.07 |
| galaxy-lt | 158.0.8127.92 | no | 1.00 / 12.00 | rows | 16 KiB | fetch | 4.50 / 18.20 / 33.10 | 0/60 | 1/60 | 5.65 / 8.00 / 14.60 |
| galaxy-ltanim | 158.0.8127.92 | yes | 4.00 / 8.30 | rand | 8 KiB | direct | 6.60 / 7.70 / 32.90 | 0/60 | 0/60 | 7.00 / 9.05 / 10.84 |
| galaxy-ltanim | 158.0.8127.92 | yes | 4.00 / 8.30 | rand | 8 KiB | fetch | 6.50 / 10.80 / 29.20 | 0/60 | 1/60 | 8.20 / 11.15 / 18.20 |
| galaxy-ltanim | 158.0.8127.92 | yes | 4.00 / 8.30 | rand | 16 KiB | direct | 9.35 / 11.40 / 12.80 | 0/60 | 0/60 | 6.86 / 9.73 / 10.82 |
| galaxy-ltanim | 158.0.8127.92 | yes | 4.00 / 8.30 | rand | 16 KiB | fetch | 6.60 / 7.60 / 11.30 | 0/60 | 0/60 | 8.36 / 11.64 / 12.50 |
| galaxy-ltanim | 158.0.8127.92 | yes | 4.00 / 8.30 | rows | 8 KiB | direct | 6.85 / 8.10 / 19.80 | 0/60 | 0/60 | 7.34 / 10.10 / 11.50 |
| galaxy-ltanim | 158.0.8127.92 | yes | 4.00 / 8.30 | rows | 8 KiB | fetch | 6.35 / 8.40 / 28.00 | 0/60 | 0/60 | 7.73 / 12.02 / 16.06 |
| galaxy-ltanim | 158.0.8127.92 | yes | 4.00 / 8.30 | rows | 16 KiB | direct | 9.20 / 23.90 / 33.20 | 0/60 | 0/60 | 6.92 / 9.79 / 10.87 |
| galaxy-ltanim | 158.0.8127.92 | yes | 4.00 / 8.30 | rows | 16 KiB | fetch | 6.80 / 20.50 / 32.60 | 0/60 | 1/60 | 8.32 / 11.23 / 12.52 |

## Calls spaced 6.5 s apart (`rand`, median of 6 calls)

The CORS preflight of the channel fetch is cached for 5 s, so spaced calls pay it again.

| Log | WebView | Size | direct | spaced fetch | back-to-back fetch | extra cost of spaced fetch |
|---|---|---|---:|---:|---:|---:|
| realme | 158.0.8127.92 | 2 KiB | 8.75 | 40.95 | 6.10 | 34.85 |
| realme | 158.0.8127.92 | 8 KiB | 22.95 | 40.25 | 6.45 | 33.80 |
| galaxy | 158.0.8127.92 | 2 KiB | 24.45 | 73.20 | 52.95 | 20.25 |
| galaxy | 158.0.8127.92 | 8 KiB | 42.80 | 72.75 | 54.65 | 18.10 |

## Candidate cuts over every environment

A case is one environment × shape × measured size where `1,024 ≤ n < cut` in bytes. Gain is the median of the per-round medians of the paired differences (fetch − route).

### `direct` vs `fetch` · environments: realme, galaxy

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 2 KiB | 8 | 17.83 | 4.25 (realme/rand/1 KiB) | — |
| 4 KiB | 16 | 15.97 | 3.70 (realme/rand/3 KiB) | — |
| 8 KiB | 24 | 12.05 | 2.85 (realme/rows/6 KiB) | — |
| 16 KiB | 32 | 5.30 | 1.35 (realme/rand/12 KiB) | — |
| 32 KiB | 40 | 4.30 | -8.45 (galaxy/rand/24 KiB) | realme/rand/24 KiB, realme/rows/24 KiB, galaxy/rand/24 KiB, galaxy/rows/24 KiB |
| 64 KiB | 48 | 3.65 | -28.00 (galaxy/rand/48 KiB) | realme/rand/24 KiB, realme/rand/32 KiB, realme/rand/48 KiB, realme/rows/24 KiB, realme/rows/32 KiB, realme/rows/48 KiB, galaxy/rand/24 KiB, galaxy/rand/32 KiB, galaxy/rand/48 KiB, galaxy/rows/24 KiB, galaxy/rows/32 KiB, galaxy/rows/48 KiB |
