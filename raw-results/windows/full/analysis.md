## Environments

| Log | Windows host | Architecture | Profile | WebView2 | End | Latency rounds |
|---|---|---|---|---|---|---:|
| win11-4800h-debug-opt-full | Windows-11-10.0.26300-SP0 | x86_64 | debug-opt | 158.0.4370.61 | DONE | 3 |
| win11-4800h-debug-opt-lt | Windows-11-10.0.26300-SP0 | x86_64 | debug-opt | 158.0.4370.61 | DONE | 0 |
| win11-4800h-debug-opt-ltanim | Windows-11-10.0.26300-SP0 | x86_64 | debug-opt | 158.0.4370.61 | DONE | 0 |
| win11-4800h-release-full | Windows-11-10.0.26300-SP0 | x86_64 | release | 158.0.4370.61 | DONE | 3 |
| win11-4800h-release-lt | Windows-11-10.0.26300-SP0 | x86_64 | release | 158.0.4370.61 | DONE | 0 |
| win11-4800h-release-ltanim | Windows-11-10.0.26300-SP0 | x86_64 | release | 158.0.4370.61 | DONE | 0 |

## win11-4800h-debug-opt-full · WebView 158.0.4370.61


### `rand` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 1.30 | 3.25 | 1.95 | 3/3 |
| 1,536 B | 1.50 | 3.40 | 1.90 | 3/3 |
| 2 KiB | 1.50 | 3.30 | 1.80 | 3/3 |
| 3 KiB | 1.60 | 3.50 | 1.80 | 3/3 |
| 4 KiB | 1.75 | 3.40 | 1.60 | 3/3 |
| 6 KiB | 2.00 | 3.50 | 1.50 | 3/3 |
| 8 KiB | 2.20 | 3.50 | 1.20 | 3/3 |
| 12 KiB | 2.75 | 3.60 | 0.70 | 3/3 |
| 16 KiB | 3.20 | 3.70 | 0.50 | 2/3 |
| 24 KiB | 4.20 | 3.80 | -0.60 | 0/3 |
| 32 KiB | 5.05 | 4.00 | -1.10 | 0/3 |
| 48 KiB | 7.25 | 4.20 | -2.95 | 0/3 |
| 64 KiB | 9.10 | 4.50 | -4.60 | 0/3 |
| 128 KiB | 19.75 | 5.40 | -14.40 | 0/3 |

### `rows` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 1.40 | 3.50 | 2.00 | 3/3 |
| 1,536 B | 1.40 | 3.40 | 1.90 | 3/3 |
| 2 KiB | 1.50 | 3.30 | 1.80 | 3/3 |
| 3 KiB | 1.60 | 3.40 | 1.75 | 3/3 |
| 4 KiB | 1.70 | 3.40 | 1.70 | 3/3 |
| 6 KiB | 1.90 | 3.45 | 1.50 | 3/3 |
| 8 KiB | 2.10 | 3.50 | 1.40 | 3/3 |
| 12 KiB | 2.60 | 3.65 | 1.00 | 3/3 |
| 16 KiB | 3.15 | 3.55 | 0.60 | 3/3 |
| 24 KiB | 4.00 | 3.80 | -0.10 | 0/3 |
| 32 KiB | 4.80 | 4.00 | -0.80 | 0/3 |
| 48 KiB | 7.00 | 4.20 | -2.90 | 0/3 |
| 64 KiB | 8.95 | 4.60 | -4.50 | 0/3 |
| 128 KiB | 18.75 | 5.65 | -12.60 | 0/3 |

### WebView2 frames (latency median / max, rAF median / max) · idle frame 6.9 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| rand | 2 KiB | direct | 2.10 | N/A | 6.90 / 7.30 |
| rand | 2 KiB | fetch | 4.00 | N/A | 7.00 / 7.30 |
| rand | 8 KiB | direct | 2.90 | N/A | 7.00 / 7.00 |
| rand | 8 KiB | fetch | 4.30 | N/A | 6.90 / 7.30 |
| rand | 32 KiB | direct | 5.60 | N/A | 6.90 / 7.10 |
| rand | 32 KiB | fetch | 4.40 | N/A | 7.00 / 7.10 |
| rand | 128 KiB | direct | 18.50 | N/A | 7.00 / 7.60 |
| rand | 128 KiB | fetch | 5.90 | N/A | 6.90 / 7.00 |
| rows | 2 KiB | direct | 2.40 | N/A | 7.00 / 7.10 |
| rows | 2 KiB | fetch | 4.00 | N/A | 6.90 / 7.10 |
| rows | 8 KiB | direct | 2.90 | N/A | 7.00 / 7.00 |
| rows | 8 KiB | fetch | 4.10 | N/A | 6.90 / 7.00 |
| rows | 32 KiB | direct | 5.10 | N/A | 6.90 / 7.00 |
| rows | 32 KiB | fetch | 4.50 | N/A | 6.90 / 7.00 |
| rows | 128 KiB | direct | 17.10 | N/A | 7.00 / 7.20 |
| rows | 128 KiB | fetch | 5.90 | N/A | 6.90 / 7.00 |

## win11-4800h-release-full · WebView 158.0.4370.61


### `rand` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 1.50 | 3.60 | 2.20 | 3/3 |
| 1,536 B | 1.60 | 3.70 | 2.05 | 3/3 |
| 2 KiB | 1.60 | 3.60 | 2.00 | 3/3 |
| 3 KiB | 1.80 | 3.60 | 1.80 | 3/3 |
| 4 KiB | 1.90 | 3.60 | 1.80 | 3/3 |
| 6 KiB | 2.10 | 3.70 | 1.60 | 3/3 |
| 8 KiB | 2.40 | 3.90 | 1.45 | 3/3 |
| 12 KiB | 2.80 | 3.85 | 1.00 | 3/3 |
| 16 KiB | 3.30 | 4.00 | 0.70 | 3/3 |
| 24 KiB | 4.15 | 4.10 | -0.20 | 1/3 |
| 32 KiB | 5.00 | 4.20 | -0.90 | 0/3 |
| 48 KiB | 7.00 | 4.40 | -3.00 | 0/3 |
| 64 KiB | 9.45 | 4.70 | -4.60 | 0/3 |
| 128 KiB | 19.10 | 5.50 | -13.45 | 0/3 |

### `rows` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 1.40 | 3.30 | 2.00 | 3/3 |
| 1,536 B | 1.40 | 3.30 | 1.90 | 3/3 |
| 2 KiB | 1.50 | 3.30 | 1.80 | 3/3 |
| 3 KiB | 1.60 | 3.50 | 1.70 | 3/3 |
| 4 KiB | 1.70 | 3.40 | 1.70 | 3/3 |
| 6 KiB | 2.00 | 3.65 | 1.60 | 3/3 |
| 8 KiB | 2.20 | 3.65 | 1.45 | 3/3 |
| 12 KiB | 2.60 | 3.60 | 1.00 | 3/3 |
| 16 KiB | 3.00 | 3.80 | 0.80 | 3/3 |
| 24 KiB | 3.90 | 3.90 | -0.20 | 1/3 |
| 32 KiB | 4.70 | 4.00 | -0.70 | 0/3 |
| 48 KiB | 7.10 | 4.75 | -2.50 | 0/3 |
| 64 KiB | 8.45 | 4.60 | -4.05 | 0/3 |
| 128 KiB | 17.20 | 5.40 | -11.70 | 0/3 |

### WebView2 frames (latency median / max, rAF median / max) · idle frame 6.9 ms

| Shape | Size | Route | Latency ms | Longest Looper message ms | Longest rAF interval ms |
|---|---|---|---:|---:|---:|
| rand | 2 KiB | direct | 1.90 | N/A | 6.90 / 7.00 |
| rand | 2 KiB | fetch | 4.00 | N/A | 7.00 / 7.00 |
| rand | 8 KiB | direct | 2.90 | N/A | 6.90 / 7.00 |
| rand | 8 KiB | fetch | 4.70 | N/A | 6.90 / 7.30 |
| rand | 32 KiB | direct | 5.40 | N/A | 6.90 / 7.00 |
| rand | 32 KiB | fetch | 4.60 | N/A | 6.90 / 7.00 |
| rand | 128 KiB | direct | 19.40 | N/A | 7.00 / 7.20 |
| rand | 128 KiB | fetch | 6.20 | N/A | 6.90 / 7.10 |
| rows | 2 KiB | direct | 2.00 | N/A | 7.00 / 7.10 |
| rows | 2 KiB | fetch | 4.10 | N/A | 7.00 / 7.10 |
| rows | 8 KiB | direct | 2.70 | N/A | 7.00 / 7.00 |
| rows | 8 KiB | fetch | 4.10 | N/A | 6.90 / 7.20 |
| rows | 32 KiB | direct | 4.90 | N/A | 7.00 / 7.10 |
| rows | 32 KiB | fetch | 4.40 | N/A | 7.00 / 7.10 |
| rows | 128 KiB | direct | 17.80 | N/A | 7.00 / 7.50 |
| rows | 128 KiB | fetch | 6.40 | N/A | 6.90 / 7.10 |

## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)


### `rand`

| Size | win11-4800h-debug-opt-full (158.0.4370.61) | win11-4800h-release-full (158.0.4370.61) |
|---|---:|---:|
| 1 KiB | 3/3 (1.9) | 3/3 (2.2) |
| 1,536 B | 3/3 (1.9) | 3/3 (2.0) |
| 2 KiB | 3/3 (1.8) | 3/3 (2.0) |
| 3 KiB | 3/3 (1.8) | 3/3 (1.8) |
| 4 KiB | 3/3 (1.6) | 3/3 (1.8) |
| 6 KiB | 3/3 (1.5) | 3/3 (1.6) |
| 8 KiB | 3/3 (1.2) | 3/3 (1.5) |
| 12 KiB | 3/3 (0.7) | 3/3 (1.0) |
| 16 KiB | 2/3 (0.5) | 3/3 (0.7) |
| 24 KiB | 0/3 (-0.6) | 1/3 (-0.2) |
| 32 KiB | 0/3 (-1.1) | 0/3 (-0.9) |
| 48 KiB | 0/3 (-3.0) | 0/3 (-3.0) |
| 64 KiB | 0/3 (-4.6) | 0/3 (-4.6) |
| 128 KiB | 0/3 (-14.4) | 0/3 (-13.4) |

### `rows`

| Size | win11-4800h-debug-opt-full (158.0.4370.61) | win11-4800h-release-full (158.0.4370.61) |
|---|---:|---:|
| 1 KiB | 3/3 (2.0) | 3/3 (2.0) |
| 1,536 B | 3/3 (1.9) | 3/3 (1.9) |
| 2 KiB | 3/3 (1.8) | 3/3 (1.8) |
| 3 KiB | 3/3 (1.8) | 3/3 (1.7) |
| 4 KiB | 3/3 (1.7) | 3/3 (1.7) |
| 6 KiB | 3/3 (1.5) | 3/3 (1.6) |
| 8 KiB | 3/3 (1.4) | 3/3 (1.5) |
| 12 KiB | 3/3 (1.0) | 3/3 (1.0) |
| 16 KiB | 3/3 (0.6) | 3/3 (0.8) |
| 24 KiB | 0/3 (-0.1) | 1/3 (-0.2) |
| 32 KiB | 0/3 (-0.8) | 0/3 (-0.7) |
| 48 KiB | 0/3 (-2.9) | 0/3 (-2.5) |
| 64 KiB | 0/3 (-4.5) | 0/3 (-4.0) |
| 128 KiB | 0/3 (-12.6) | 0/3 (-11.7) |

## WebView2 per-call blocking at 8 and 16 KiB

Android Looper timing is unavailable on Windows. The frame and JS measurements cover the WebView renderer.

Per call: largest gap between MessageChannel ticks on the JS thread, JS long tasks (PerformanceObserver, >= 50 ms), and dropped frames (rAF). With the CSS animation, 12 elements animate `left` and `background-color` on the main thread during the calls.

### Summary

Long tasks and dropped frames: affected calls / total, over 8 and 16 KiB and both shapes. The JS tick gap is the median of the per-call maxima for `rows` at 16 KiB.

| Log | WebView | CSS animation | Long tasks direct | Long tasks fetch | Dropped frames direct | Dropped frames fetch | Median largest JS tick gap for `rows` at 16 KiB, direct / fetch |
|---|---|---|---:|---:|---:|---:|---:|
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 0/240 | 0/240 | 0/240 | 0/240 | 1.10 / 0.80 |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 0/240 | 0/240 | 0/240 | 0/240 | 1.10 / 1.00 |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0/240 | 0/240 | 0/240 | 0/240 | 1.00 / 0.70 |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 0/240 | 0/240 | 0/240 | 0/240 | 1.00 / 1.00 |

### Detail

Median / p95 / max in ms; long tasks and dropped frames as affected calls / total.

| Log | WebView | CSS animation | Idle JS tick gap median / max | Shape | Size | Route | Largest JS tick gap | Long tasks | Dropped frames | Android Looper |
|---|---|---|---|---|---|---|---|---:|---:|---|
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 1.40 / 6.40 | rand | 8 KiB | direct | 0.70 / 1.10 / 1.30 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 1.40 / 6.40 | rand | 8 KiB | fetch | 0.70 / 1.40 / 7.00 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 1.40 / 6.40 | rand | 16 KiB | direct | 1.10 / 7.30 / 8.40 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 1.40 / 6.40 | rand | 16 KiB | fetch | 0.70 / 4.40 / 7.80 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 1.40 / 6.40 | rows | 8 KiB | direct | 0.70 / 1.00 / 1.20 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 1.40 / 6.40 | rows | 8 KiB | fetch | 0.70 / 1.00 / 1.40 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 1.40 / 6.40 | rows | 16 KiB | direct | 1.10 / 5.20 / 7.60 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-lt | 158.0.4370.61 | no | 1.40 / 6.40 | rows | 16 KiB | fetch | 0.80 / 1.10 / 7.60 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.80 / 6.30 | rand | 8 KiB | direct | 1.00 / 1.90 / 7.90 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.80 / 6.30 | rand | 8 KiB | fetch | 1.00 / 1.80 / 6.40 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.80 / 6.30 | rand | 16 KiB | direct | 1.10 / 5.00 / 7.70 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.80 / 6.30 | rand | 16 KiB | fetch | 1.00 / 2.20 / 7.20 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.80 / 6.30 | rows | 8 KiB | direct | 1.00 / 3.40 / 7.80 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.80 / 6.30 | rows | 8 KiB | fetch | 1.00 / 1.30 / 2.90 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.80 / 6.30 | rows | 16 KiB | direct | 1.10 / 1.80 / 8.30 | 0/60 | 0/60 | N/A |
| win11-4800h-debug-opt-ltanim | 158.0.4370.61 | yes | 1.80 / 6.30 | rows | 16 KiB | fetch | 1.00 / 1.20 / 2.80 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.00 | rand | 8 KiB | direct | 0.60 / 1.00 / 7.30 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.00 | rand | 8 KiB | fetch | 0.70 / 0.80 / 0.90 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.00 | rand | 16 KiB | direct | 1.00 / 1.20 / 7.90 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.00 | rand | 16 KiB | fetch | 0.65 / 5.60 / 7.20 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.00 | rows | 8 KiB | direct | 0.60 / 0.90 / 6.90 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.00 | rows | 8 KiB | fetch | 0.70 / 4.60 / 7.10 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.00 | rows | 16 KiB | direct | 1.00 / 1.40 / 8.00 | 0/60 | 0/60 | N/A |
| win11-4800h-release-lt | 158.0.4370.61 | no | 0.30 / 6.00 | rows | 16 KiB | fetch | 0.70 / 0.90 / 5.60 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.55 / 8.10 | rand | 8 KiB | direct | 1.00 / 1.50 / 4.50 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.55 / 8.10 | rand | 8 KiB | fetch | 1.00 / 1.80 / 2.90 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.55 / 8.10 | rand | 16 KiB | direct | 1.10 / 1.90 / 7.40 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.55 / 8.10 | rand | 16 KiB | fetch | 1.10 / 4.80 / 6.90 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.55 / 8.10 | rows | 8 KiB | direct | 1.00 / 2.00 / 4.60 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.55 / 8.10 | rows | 8 KiB | fetch | 1.00 / 1.40 / 7.10 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.55 / 8.10 | rows | 16 KiB | direct | 1.00 / 2.50 / 7.40 | 0/60 | 0/60 | N/A |
| win11-4800h-release-ltanim | 158.0.4370.61 | yes | 1.55 / 8.10 | rows | 16 KiB | fetch | 1.00 / 1.30 / 7.50 | 0/60 | 0/60 | N/A |

## Calls spaced 6.5 s apart (`rand`, median of 6 calls)

| Log | WebView | Size | direct | spaced fetch | back-to-back fetch | extra cost of spaced fetch |
|---|---|---|---:|---:|---:|---:|
| win11-4800h-debug-opt-full | 158.0.4370.61 | 2 KiB | 3.15 | 6.05 | 3.30 | 2.75 |
| win11-4800h-debug-opt-full | 158.0.4370.61 | 8 KiB | 3.75 | 5.70 | 3.50 | 2.20 |
| win11-4800h-release-full | 158.0.4370.61 | 2 KiB | 3.40 | 6.15 | 3.60 | 2.55 |
| win11-4800h-release-full | 158.0.4370.61 | 8 KiB | 4.05 | 6.25 | 3.90 | 2.35 |

## Candidate cuts by build

A case is one environment × shape × measured size where `1,024 ≤ n < cut` in bytes. Gain is the median of the per-round medians of the paired differences (fetch − route).

## Candidate cuts · win11-4800h-debug-opt-full

### `direct` vs `fetch` · environments: win11-4800h-debug-opt-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 2 KiB | 4 | 1.93 | 1.90 (win11-4800h-debug-opt-full/rand/1,536 B) | — |
| 4 KiB | 8 | 1.85 | 1.75 (win11-4800h-debug-opt-full/rows/3 KiB) | — |
| 8 KiB | 12 | 1.80 | 1.50 (win11-4800h-debug-opt-full/rows/6 KiB) | — |
| 16 KiB | 16 | 1.73 | 0.70 (win11-4800h-debug-opt-full/rand/12 KiB) | — |
| 32 KiB | 20 | 1.55 | -0.60 (win11-4800h-debug-opt-full/rand/24 KiB) | win11-4800h-debug-opt-full/rand/24 KiB, win11-4800h-debug-opt-full/rows/24 KiB |
| 64 KiB | 24 | 1.45 | -2.95 (win11-4800h-debug-opt-full/rand/48 KiB) | win11-4800h-debug-opt-full/rand/24 KiB, win11-4800h-debug-opt-full/rand/32 KiB, win11-4800h-debug-opt-full/rand/48 KiB, win11-4800h-debug-opt-full/rows/24 KiB, win11-4800h-debug-opt-full/rows/32 KiB, win11-4800h-debug-opt-full/rows/48 KiB |

## Candidate cuts · win11-4800h-release-full

### `direct` vs `fetch` · environments: win11-4800h-release-full

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 2 KiB | 4 | 2.02 | 1.90 (win11-4800h-release-full/rows/1,536 B) | — |
| 4 KiB | 8 | 1.95 | 1.70 (win11-4800h-release-full/rows/3 KiB) | — |
| 8 KiB | 12 | 1.80 | 1.60 (win11-4800h-release-full/rand/6 KiB) | — |
| 16 KiB | 16 | 1.75 | 1.00 (win11-4800h-release-full/rand/12 KiB) | — |
| 32 KiB | 20 | 1.65 | -0.20 (win11-4800h-release-full/rand/24 KiB) | win11-4800h-release-full/rand/24 KiB, win11-4800h-release-full/rows/24 KiB |
| 64 KiB | 24 | 1.53 | -3.00 (win11-4800h-release-full/rand/48 KiB) | win11-4800h-release-full/rand/24 KiB, win11-4800h-release-full/rand/32 KiB, win11-4800h-release-full/rand/48 KiB, win11-4800h-release-full/rows/24 KiB, win11-4800h-release-full/rows/32 KiB, win11-4800h-release-full/rows/48 KiB |
