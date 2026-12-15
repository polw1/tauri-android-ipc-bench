## Environments

| Log | Windows host | Architecture | Profile | WebView2 | End | Latency rounds |
|---|---|---|---|---|---|---:|
| win11-4800h-debug-opt-full | Windows-11-10.0.26200-SP0 | x86_64 | debug-opt | 158.0.4370.61 | DONE | 3 |
| win11-4800h-debug-opt-lt | Windows-11-10.0.26200-SP0 | x86_64 | debug-opt | 158.0.4370.61 | DONE | 0 |
| win11-4800h-debug-opt-ltanim | Windows-11-10.0.26200-SP0 | x86_64 | debug-opt | 158.0.4370.61 | DONE | 0 |
| win11-4800h-release-full | Windows-11-10.0.26200-SP0 | x86_64 | release | 158.0.4370.61 | DONE | 3 |
| win11-4800h-release-lt | Windows-11-10.0.26200-SP0 | x86_64 | release | 158.0.4370.61 | DONE | 0 |
| win11-4800h-release-ltanim | Windows-11-10.0.26200-SP0 | x86_64 | release | 158.0.4370.61 | DONE | 0 |

## win11-4800h-debug-opt-full · WebView 158.0.4370.61


### `rows` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 1.85 | 1.90 | 4.00 | 4.00 | 2.10 | 3/3 | 3/3 |
| 12 KiB | 1.90 | 1.80 | 3.80 | 3.80 | 1.90 | 3/3 | 3/3 |
| 16 KiB | 2.00 | 1.90 | 3.80 | 3.70 | 1.70 | 3/3 | 3/3 |
| 24 KiB | 2.40 | 2.20 | 3.95 | 3.90 | 1.65 | 3/3 | 3/3 |
| 32 KiB | 2.80 | 2.60 | 4.40 | 4.30 | 1.60 | 3/3 | 3/3 |
| 48 KiB | 3.70 | 3.30 | 4.70 | 4.70 | 0.95 | 3/3 | 3/3 |
| 64 KiB | 4.75 | 4.10 | 5.20 | 5.00 | 0.40 | 3/3 | 3/3 |
| 96 KiB | 6.80 | 6.00 | 5.90 | 5.85 | -0.70 | 0/3 | 2/3 |
| 128 KiB | 8.50 | 7.50 | 6.55 | 6.50 | -1.90 | 0/3 | 0/3 |
| 192 KiB | 12.20 | 10.85 | 8.30 | 7.90 | -3.95 | 0/3 | 0/3 |
| 256 KiB | 15.50 | 13.15 | 9.20 | 8.70 | -6.15 | 0/3 | 0/3 |
| 384 KiB | 23.15 | 19.20 | 12.45 | 11.25 | -10.75 | 0/3 | 0/3 |
| 512 KiB | 32.10 | 25.95 | 13.90 | 12.95 | -18.45 | 0/3 | 0/3 |
| 1 MiB | 64.00 | 50.80 | 24.15 | 22.50 | -39.70 | 0/3 | 0/3 |

### `str` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 1.60 | 1.60 | 3.90 | 4.00 | 2.30 | 3/3 | 3/3 |
| 12 KiB | 1.70 | 1.70 | 4.00 | 3.90 | 2.30 | 3/3 | 3/3 |
| 16 KiB | 1.70 | 1.80 | 3.90 | 3.90 | 2.15 | 3/3 | 3/3 |
| 24 KiB | 1.90 | 2.00 | 4.15 | 4.20 | 2.20 | 3/3 | 3/3 |
| 32 KiB | 2.10 | 2.20 | 4.40 | 4.30 | 2.25 | 3/3 | 3/3 |
| 48 KiB | 2.40 | 2.50 | 4.45 | 4.50 | 2.10 | 3/3 | 3/3 |
| 64 KiB | 2.70 | 2.90 | 4.80 | 4.90 | 2.10 | 3/3 | 3/3 |
| 96 KiB | 3.40 | 3.60 | 5.45 | 5.50 | 2.00 | 3/3 | 3/3 |
| 128 KiB | 4.15 | 4.70 | 6.00 | 6.35 | 1.85 | 3/3 | 3/3 |
| 192 KiB | 5.60 | 6.60 | 7.10 | 7.10 | 1.30 | 3/3 | 3/3 |
| 256 KiB | 7.60 | 8.50 | 8.20 | 8.40 | 0.65 | 3/3 | 0/3 |
| 384 KiB | 10.50 | 11.40 | 9.35 | 9.40 | -0.95 | 0/3 | 0/3 |
| 512 KiB | 14.40 | 15.55 | 10.70 | 11.15 | -3.35 | 0/3 | 0/3 |
| 1 MiB | 28.55 | 30.95 | 17.80 | 18.05 | -10.90 | 0/3 | 0/3 |

### WebView2 frames (latency median / max, rAF median / max) · idle frame 6.9 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 2.40 | N/A | 6.90 / 7.10 |
| str | 16 KiB | parse | 2.50 | N/A | 7.00 / 7.20 |
| str | 16 KiB | fetch | 4.40 | N/A | 6.90 / 7.00 |
| str | 16 KiB | binary | 4.60 | N/A | 6.90 / 7.10 |
| str | 64 KiB | direct | 3.40 | N/A | 6.90 / 7.10 |
| str | 64 KiB | parse | 3.60 | N/A | 6.90 / 7.20 |
| str | 64 KiB | fetch | 5.20 | N/A | 6.90 / 7.10 |
| str | 64 KiB | binary | 5.20 | N/A | 6.90 / 7.10 |
| str | 256 KiB | direct | 8.00 | N/A | 6.90 / 7.20 |
| str | 256 KiB | parse | 8.80 | N/A | 7.00 / 7.50 |
| str | 256 KiB | fetch | 7.90 | N/A | 7.00 / 7.30 |
| str | 256 KiB | binary | 8.80 | N/A | 7.00 / 7.10 |
| str | 1 MiB | direct | 28.30 | N/A | 7.00 / 7.10 |
| str | 1 MiB | parse | 30.70 | N/A | 7.00 / 7.60 |
| str | 1 MiB | fetch | 17.20 | N/A | 7.00 / 27.80 |
| str | 1 MiB | binary | 17.60 | N/A | 7.00 / 7.10 |
| rows | 16 KiB | direct | 2.90 | N/A | 7.00 / 7.40 |
| rows | 16 KiB | parse | 2.70 | N/A | 6.90 / 7.20 |
| rows | 16 KiB | fetch | 4.60 | N/A | 6.90 / 7.10 |
| rows | 16 KiB | binary | 4.70 | N/A | 6.90 / 7.20 |
| rows | 64 KiB | direct | 5.30 | N/A | 6.90 / 7.00 |
| rows | 64 KiB | parse | 4.50 | N/A | 6.90 / 7.00 |
| rows | 64 KiB | fetch | 5.30 | N/A | 6.90 / 7.10 |
| rows | 64 KiB | binary | 5.80 | N/A | 6.90 / 7.00 |
| rows | 256 KiB | direct | 16.30 | N/A | 7.00 / 7.20 |
| rows | 256 KiB | parse | 13.20 | N/A | 7.00 / 7.10 |
| rows | 256 KiB | fetch | 9.20 | N/A | 7.00 / 7.10 |
| rows | 256 KiB | binary | 9.20 | N/A | 7.00 / 7.20 |
| rows | 1 MiB | direct | 57.80 | N/A | 7.00 / 7.30 |
| rows | 1 MiB | parse | 44.30 | N/A | 7.00 / 7.40 |
| rows | 1 MiB | fetch | 22.20 | N/A | 7.10 / 7.50 |
| rows | 1 MiB | binary | 19.80 | N/A | 7.00 / 7.10 |

## win11-4800h-release-full · WebView 158.0.4370.61


### `rows` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 1.90 | 1.90 | 4.10 | 4.10 | 2.15 | 3/3 | 3/3 |
| 12 KiB | 2.00 | 1.90 | 4.00 | 4.10 | 2.00 | 3/3 | 3/3 |
| 16 KiB | 2.30 | 2.20 | 4.10 | 4.15 | 1.90 | 3/3 | 3/3 |
| 24 KiB | 2.80 | 2.60 | 4.40 | 4.40 | 1.60 | 3/3 | 3/3 |
| 32 KiB | 2.90 | 2.80 | 4.50 | 4.50 | 1.60 | 3/3 | 3/3 |
| 48 KiB | 3.90 | 3.60 | 4.90 | 4.90 | 1.10 | 3/3 | 3/3 |
| 64 KiB | 4.85 | 4.50 | 5.60 | 5.50 | 0.65 | 3/3 | 3/3 |
| 96 KiB | 6.25 | 5.65 | 5.95 | 5.85 | -0.35 | 0/3 | 2/3 |
| 128 KiB | 8.15 | 7.25 | 6.40 | 6.40 | -1.60 | 0/3 | 0/3 |
| 192 KiB | 12.00 | 10.80 | 8.40 | 7.65 | -3.60 | 0/3 | 0/3 |
| 256 KiB | 15.30 | 13.05 | 9.40 | 8.55 | -6.15 | 0/3 | 0/3 |
| 384 KiB | 23.25 | 19.55 | 12.15 | 11.10 | -10.95 | 0/3 | 0/3 |
| 512 KiB | 30.15 | 24.30 | 13.30 | 12.25 | -17.25 | 0/3 | 0/3 |
| 1 MiB | 61.20 | 48.20 | 23.90 | 21.85 | -37.10 | 0/3 | 0/3 |

### `str` · median of the per-round medians (ms)

| Size | direct | parse | fetch | binary | fetch − direct (paired) | direct < fetch | parse < fetch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 KiB | 1.65 | 1.70 | 4.00 | 4.00 | 2.30 | 3/3 | 3/3 |
| 12 KiB | 1.80 | 1.80 | 4.30 | 4.30 | 2.50 | 3/3 | 3/3 |
| 16 KiB | 1.95 | 2.10 | 4.40 | 4.45 | 2.40 | 3/3 | 3/3 |
| 24 KiB | 2.00 | 2.10 | 4.20 | 4.40 | 2.25 | 3/3 | 3/3 |
| 32 KiB | 2.20 | 2.30 | 4.45 | 4.45 | 2.20 | 3/3 | 3/3 |
| 48 KiB | 2.50 | 2.70 | 4.60 | 4.75 | 2.10 | 3/3 | 3/3 |
| 64 KiB | 2.70 | 3.00 | 4.90 | 4.80 | 2.10 | 3/3 | 3/3 |
| 96 KiB | 3.35 | 3.50 | 5.20 | 5.30 | 1.90 | 3/3 | 3/3 |
| 128 KiB | 4.00 | 4.20 | 5.40 | 5.75 | 1.50 | 3/3 | 3/3 |
| 192 KiB | 5.60 | 6.20 | 6.90 | 6.80 | 1.30 | 3/3 | 3/3 |
| 256 KiB | 6.70 | 7.55 | 7.40 | 7.20 | 0.70 | 3/3 | 0/3 |
| 384 KiB | 9.85 | 10.90 | 8.80 | 8.75 | -0.80 | 0/3 | 0/3 |
| 512 KiB | 13.15 | 14.05 | 10.15 | 9.90 | -3.15 | 0/3 | 0/3 |
| 1 MiB | 27.85 | 30.05 | 17.85 | 17.95 | -10.20 | 0/3 | 0/3 |

### WebView2 frames (latency median / max, rAF median / max) · idle frame 6.9 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| str | 16 KiB | direct | 2.40 | N/A | 6.90 / 7.00 |
| str | 16 KiB | parse | 2.50 | N/A | 6.90 / 7.00 |
| str | 16 KiB | fetch | 4.70 | N/A | 7.00 / 7.10 |
| str | 16 KiB | binary | 5.00 | N/A | 6.90 / 7.00 |
| str | 64 KiB | direct | 3.70 | N/A | 6.90 / 7.00 |
| str | 64 KiB | parse | 3.50 | N/A | 6.90 / 7.00 |
| str | 64 KiB | fetch | 5.30 | N/A | 6.90 / 7.10 |
| str | 64 KiB | binary | 5.70 | N/A | 6.90 / 7.00 |
| str | 256 KiB | direct | 7.30 | N/A | 6.90 / 7.00 |
| str | 256 KiB | parse | 8.00 | N/A | 6.90 / 7.10 |
| str | 256 KiB | fetch | 7.90 | N/A | 7.00 / 7.10 |
| str | 256 KiB | binary | 8.10 | N/A | 7.00 / 7.10 |
| str | 1 MiB | direct | 28.30 | N/A | 7.00 / 7.50 |
| str | 1 MiB | parse | 30.40 | N/A | 7.00 / 7.20 |
| str | 1 MiB | fetch | 18.20 | N/A | 7.00 / 21.00 |
| str | 1 MiB | binary | 17.90 | N/A | 7.00 / 7.20 |
| rows | 16 KiB | direct | 3.00 | N/A | 6.90 / 7.30 |
| rows | 16 KiB | parse | 2.70 | N/A | 6.90 / 7.40 |
| rows | 16 KiB | fetch | 4.80 | N/A | 6.90 / 7.10 |
| rows | 16 KiB | binary | 4.70 | N/A | 6.90 / 7.00 |
| rows | 64 KiB | direct | 5.20 | N/A | 6.90 / 7.10 |
| rows | 64 KiB | parse | 4.70 | N/A | 6.90 / 7.10 |
| rows | 64 KiB | fetch | 6.00 | N/A | 6.90 / 7.10 |
| rows | 64 KiB | binary | 5.90 | N/A | 6.90 / 7.00 |
| rows | 256 KiB | direct | 15.30 | N/A | 7.00 / 7.30 |
| rows | 256 KiB | parse | 13.30 | N/A | 7.00 / 7.10 |
| rows | 256 KiB | fetch | 8.90 | N/A | 7.00 / 7.20 |
| rows | 256 KiB | binary | 8.60 | N/A | 7.00 / 7.10 |
| rows | 1 MiB | direct | 58.20 | N/A | 7.00 / 7.30 |
| rows | 1 MiB | parse | 46.00 | N/A | 7.10 / 7.30 |
| rows | 1 MiB | fetch | 21.80 | N/A | 7.00 / 7.20 |
| rows | 1 MiB | binary | 20.30 | N/A | 7.00 / 7.10 |

## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)


### `str`

| Size | win11-4800h-debug-opt-full (158.0.4370.61) | win11-4800h-release-full (158.0.4370.61) |
|---|---:|---:|
| 8 KiB | 3/3 (2.3) | 3/3 (2.3) |
| 12 KiB | 3/3 (2.3) | 3/3 (2.5) |
| 16 KiB | 3/3 (2.1) | 3/3 (2.4) |
| 24 KiB | 3/3 (2.2) | 3/3 (2.2) |
| 32 KiB | 3/3 (2.2) | 3/3 (2.2) |
| 48 KiB | 3/3 (2.1) | 3/3 (2.1) |
| 64 KiB | 3/3 (2.1) | 3/3 (2.1) |
| 96 KiB | 3/3 (2.0) | 3/3 (1.9) |
| 128 KiB | 3/3 (1.8) | 3/3 (1.5) |
| 192 KiB | 3/3 (1.3) | 3/3 (1.3) |
| 256 KiB | 3/3 (0.6) | 3/3 (0.7) |
| 384 KiB | 0/3 (-1.0) | 0/3 (-0.8) |
| 512 KiB | 0/3 (-3.4) | 0/3 (-3.1) |
| 1 MiB | 0/3 (-10.9) | 0/3 (-10.2) |

### `rows`

| Size | win11-4800h-debug-opt-full (158.0.4370.61) | win11-4800h-release-full (158.0.4370.61) |
|---|---:|---:|
| 8 KiB | 3/3 (2.1) | 3/3 (2.1) |
| 12 KiB | 3/3 (1.9) | 3/3 (2.0) |
| 16 KiB | 3/3 (1.7) | 3/3 (1.9) |
| 24 KiB | 3/3 (1.6) | 3/3 (1.6) |
| 32 KiB | 3/3 (1.6) | 3/3 (1.6) |
| 48 KiB | 3/3 (1.0) | 3/3 (1.1) |
| 64 KiB | 3/3 (0.4) | 3/3 (0.6) |
| 96 KiB | 0/3 (-0.7) | 0/3 (-0.3) |
| 128 KiB | 0/3 (-1.9) | 0/3 (-1.6) |
| 192 KiB | 0/3 (-3.9) | 0/3 (-3.6) |
| 256 KiB | 0/3 (-6.2) | 0/3 (-6.2) |
| 384 KiB | 0/3 (-10.8) | 0/3 (-10.9) |
| 512 KiB | 0/3 (-18.5) | 0/3 (-17.2) |
| 1 MiB | 0/3 (-39.7) | 0/3 (-37.1) |

## WebView2 per-call blocking at 32 and 64 KiB

Android Looper timing is unavailable on Windows. The frame and JS measurements cover the WebView renderer.

Per call: largest gap between MessageChannel ticks on the JS thread, JS long tasks (PerformanceObserver, >= 50 ms), and dropped frames (rAF). With the CSS animation, 12 elements animate `left` and `background-color` on the main thread during the calls.

### Summary

Long tasks and dropped frames: affected calls / total, over 32 and 64 KiB and both shapes. The JS tick gap is the median of the per-call maxima for `rows` at 64 KiB.

| Log | WebView | CSS animation | Long tasks direct | Long tasks fetch | Dropped frames direct | Dropped frames fetch | Median largest JS tick gap for `rows` at 64 KiB, direct / fetch |
|---|---|---|---:|---:|---:|---:|---:|
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 0/240 | 0/240 | 0/240 | 0/240 | 1.30 / 0.80 |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 0/240 | 0/240 | 0/240 | 0/240 | 1.30 / 1.20 |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0/240 | 0/240 | 0/240 | 0/240 | 1.30 / 0.80 |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 0/240 | 0/240 | 0/240 | 0/240 | 1.35 / 1.10 |

### Detail

Median / p95 / max in ms; long tasks and dropped frames as affected calls / total.

| Log | WebView | CSS animation | Idle JS tick gap median / max | Shape | Size | Route | Largest JS tick gap | Long tasks | Dropped frames | Android Looper |
|---|---|---|---|---|---|---|---|---:|---:|---|
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 0.60 / 5.90 | str | 32 KiB | direct | 0.70 / 0.90 / 6.10 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 0.60 / 5.90 | str | 32 KiB | fetch | 0.80 / 4.00 / 7.20 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 0.60 / 5.90 | str | 64 KiB | direct | 0.70 / 0.90 / 7.50 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 0.60 / 5.90 | str | 64 KiB | fetch | 0.80 / 5.90 / 8.40 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 0.60 / 5.90 | rows | 32 KiB | direct | 0.80 / 1.00 / 6.10 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 0.60 / 5.90 | rows | 32 KiB | fetch | 0.80 / 1.30 / 7.30 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 0.60 / 5.90 | rows | 64 KiB | direct | 1.30 / 7.90 / 8.70 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 0.60 / 5.90 | rows | 64 KiB | fetch | 0.80 / 1.00 / 2.50 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.95 / 6.20 | str | 32 KiB | direct | 1.20 / 1.80 / 7.00 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.95 / 6.20 | str | 32 KiB | fetch | 1.20 / 1.50 / 7.20 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.95 / 6.20 | str | 64 KiB | direct | 1.30 / 5.50 / 8.00 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.95 / 6.20 | str | 64 KiB | fetch | 1.25 / 5.00 / 8.10 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.95 / 6.20 | rows | 32 KiB | direct | 1.20 / 2.40 / 7.20 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.95 / 6.20 | rows | 32 KiB | fetch | 1.20 / 1.60 / 2.20 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.95 / 6.20 | rows | 64 KiB | direct | 1.30 / 5.20 / 10.80 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.95 / 6.20 | rows | 64 KiB | fetch | 1.20 / 1.60 / 7.10 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.10 | str | 32 KiB | direct | 0.70 / 3.10 / 5.70 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.10 | str | 32 KiB | fetch | 0.70 / 1.10 / 7.60 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.10 | str | 64 KiB | direct | 0.70 / 5.50 / 7.10 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.10 | str | 64 KiB | fetch | 0.70 / 1.40 / 7.30 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.10 | rows | 32 KiB | direct | 0.80 / 1.00 / 8.60 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.10 | rows | 32 KiB | fetch | 0.70 / 1.60 / 7.10 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.10 | rows | 64 KiB | direct | 1.30 / 6.00 / 8.30 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.10 | rows | 64 KiB | fetch | 0.80 / 4.20 / 6.90 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.80 / 6.20 | str | 32 KiB | direct | 1.10 / 1.40 / 6.40 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.80 / 6.20 | str | 32 KiB | fetch | 1.10 / 2.70 / 7.40 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.80 / 6.20 | str | 64 KiB | direct | 1.15 / 2.60 / 7.50 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.80 / 6.20 | str | 64 KiB | fetch | 1.10 / 1.60 / 2.40 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.80 / 6.20 | rows | 32 KiB | direct | 1.15 / 7.10 / 8.10 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.80 / 6.20 | rows | 32 KiB | fetch | 1.10 / 1.40 / 1.70 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.80 / 6.20 | rows | 64 KiB | direct | 1.35 / 4.40 / 6.30 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.80 / 6.20 | rows | 64 KiB | fetch | 1.10 / 1.50 / 5.20 | 0/60 | 0/60 | N/A |

## Calls spaced 6.5 s apart (`str`, median of 6 calls)

| Log | WebView | Size | direct | spaced fetch | back-to-back fetch | extra cost of spaced fetch |
|---|---|---|---:|---:|---:|---:|
| win11-4800h-debug-opt-full | 158.0.4370.61 | 16 KiB | 3.15 | 6.80 | 3.90 | 2.90 |
| win11-4800h-debug-opt-full | 158.0.4370.61 | 64 KiB | 5.55 | 7.70 | 4.80 | 2.90 |
| win11-4800h-release-full | 158.0.4370.61 | 16 KiB | 3.70 | 7.20 | 4.40 | 2.80 |
| win11-4800h-release-full | 158.0.4370.61 | 64 KiB | 4.85 | 7.35 | 4.90 | 2.45 |

## Candidate cuts by build

A case is one environment × shape × measured size where `8,192 ≤ n < cut` in bytes. Gain is the median of the per-round medians of the paired differences (fetch − route).

## Candidate cuts · win11-4800h-debug-opt-full

### `direct` vs `fetch` · environments: win11-4800h-debug-opt-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 2.20 | 1.90 (win11-4800h-debug-opt-full/rows/12 KiB) | — |
| 32 KiB | 8 | 2.12 | 1.65 (win11-4800h-debug-opt-full/rows/24 KiB) | — |
| 64 KiB | 12 | 2.10 | 0.95 (win11-4800h-debug-opt-full/rows/48 KiB) | — |
| 128 KiB | 16 | 2.05 | -0.70 (win11-4800h-debug-opt-full/rows/96 KiB) | win11-4800h-debug-opt-full/rows/96 KiB |
| 256 KiB | 20 | 1.88 | -3.95 (win11-4800h-debug-opt-full/rows/192 KiB) | win11-4800h-debug-opt-full/rows/96 KiB, win11-4800h-debug-opt-full/rows/128 KiB, win11-4800h-debug-opt-full/rows/192 KiB |
| 512 KiB | 24 | 1.68 | -10.75 (win11-4800h-debug-opt-full/rows/384 KiB) | win11-4800h-debug-opt-full/rows/96 KiB, win11-4800h-debug-opt-full/rows/128 KiB, win11-4800h-debug-opt-full/rows/192 KiB, win11-4800h-debug-opt-full/rows/256 KiB, win11-4800h-debug-opt-full/rows/384 KiB, win11-4800h-debug-opt-full/str/384 KiB |

### `parse` vs `fetch` · environments: win11-4800h-debug-opt-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `parse` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 2.20 | 1.95 (win11-4800h-debug-opt-full/rows/12 KiB) | — |
| 32 KiB | 8 | 2.10 | 1.80 (win11-4800h-debug-opt-full/rows/24 KiB) | — |
| 64 KiB | 12 | 2.02 | 1.40 (win11-4800h-debug-opt-full/rows/48 KiB) | — |
| 128 KiB | 16 | 1.88 | 0.10 (win11-4800h-debug-opt-full/rows/96 KiB) | — |
| 256 KiB | 20 | 1.80 | -2.35 (win11-4800h-debug-opt-full/rows/192 KiB) | win11-4800h-debug-opt-full/rows/128 KiB, win11-4800h-debug-opt-full/rows/192 KiB |
| 512 KiB | 24 | 1.75 | -6.80 (win11-4800h-debug-opt-full/rows/384 KiB) | win11-4800h-debug-opt-full/rows/128 KiB, win11-4800h-debug-opt-full/rows/192 KiB, win11-4800h-debug-opt-full/rows/256 KiB, win11-4800h-debug-opt-full/rows/384 KiB, win11-4800h-debug-opt-full/str/256 KiB, win11-4800h-debug-opt-full/str/384 KiB |

## Candidate cuts · win11-4800h-release-full

### `direct` vs `fetch` · environments: win11-4800h-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 2.22 | 2.00 (win11-4800h-release-full/rows/12 KiB) | — |
| 32 KiB | 8 | 2.20 | 1.60 (win11-4800h-release-full/rows/24 KiB) | — |
| 64 KiB | 12 | 2.12 | 1.10 (win11-4800h-release-full/rows/48 KiB) | — |
| 128 KiB | 16 | 2.05 | -0.35 (win11-4800h-release-full/rows/96 KiB) | win11-4800h-release-full/rows/96 KiB |
| 256 KiB | 20 | 1.90 | -3.60 (win11-4800h-release-full/rows/192 KiB) | win11-4800h-release-full/rows/96 KiB, win11-4800h-release-full/rows/128 KiB, win11-4800h-release-full/rows/192 KiB |
| 512 KiB | 24 | 1.60 | -10.95 (win11-4800h-release-full/rows/384 KiB) | win11-4800h-release-full/rows/96 KiB, win11-4800h-release-full/rows/128 KiB, win11-4800h-release-full/rows/192 KiB, win11-4800h-release-full/rows/256 KiB, win11-4800h-release-full/rows/384 KiB, win11-4800h-release-full/str/384 KiB |

### `parse` vs `fetch` · environments: win11-4800h-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `parse` is not faster |
|---|---:|---:|---:|---|
| 16 KiB | 4 | 2.25 | 2.00 (win11-4800h-release-full/rows/12 KiB) | — |
| 32 KiB | 8 | 2.15 | 1.80 (win11-4800h-release-full/rows/24 KiB) | — |
| 64 KiB | 12 | 2.05 | 1.25 (win11-4800h-release-full/rows/48 KiB) | — |
| 128 KiB | 16 | 2.00 | 0.50 (win11-4800h-release-full/rows/96 KiB) | — |
| 256 KiB | 20 | 1.85 | -2.50 (win11-4800h-release-full/rows/192 KiB) | win11-4800h-release-full/rows/128 KiB, win11-4800h-release-full/rows/192 KiB |
| 512 KiB | 24 | 1.70 | -6.95 (win11-4800h-release-full/rows/384 KiB) | win11-4800h-release-full/rows/128 KiB, win11-4800h-release-full/rows/192 KiB, win11-4800h-release-full/rows/256 KiB, win11-4800h-release-full/rows/384 KiB, win11-4800h-release-full/str/256 KiB, win11-4800h-release-full/str/384 KiB |
