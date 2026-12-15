## Environments

| Log | Windows host | Architecture | Profile | WebView2 | End | Latency rounds |
|---|---|---|---|---|---|---:|
| win11-4800h-debug | Windows-11-10.0.26300-SP0 | x86_64 | debug | 158.0.4370.61 | DONE | 3 |
| win11-4800h-debug-opt | Windows-11-10.0.26300-SP0 | x86_64 | debug-opt | 158.0.4370.61 | DONE | 3 |
| win11-4800h-release | Windows-11-10.0.26300-SP0 | x86_64 | release | 158.0.4370.61 | DONE | 3 |

## win11-4800h-debug · WebView 158.0.4370.61


### `rand` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 2.20 | 4.40 | 2.05 | 3/3 |
| 1,536 B | 2.70 | 4.50 | 1.80 | 3/3 |
| 2 KiB | 2.90 | 4.35 | 1.50 | 3/3 |
| 3 KiB | 3.20 | 4.10 | 0.90 | 3/3 |
| 4 KiB | 3.70 | 4.20 | 0.40 | 3/3 |
| 6 KiB | 4.90 | 4.20 | -0.60 | 0/3 |
| 8 KiB | 5.85 | 4.40 | -1.40 | 0/3 |
| 12 KiB | 7.70 | 4.40 | -3.30 | 0/3 |
| 16 KiB | 9.80 | 4.40 | -5.30 | 0/3 |
| 24 KiB | 13.45 | 4.60 | -8.80 | 0/3 |
| 32 KiB | 17.90 | 4.75 | -12.80 | 0/3 |
| 48 KiB | 25.60 | 5.00 | -20.50 | 0/3 |
| 64 KiB | 32.40 | 5.10 | -27.25 | 0/3 |
| 128 KiB | 65.35 | 5.90 | -58.50 | 0/3 |

### `rows` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 2.00 | 3.90 | 1.90 | 3/3 |
| 1,536 B | 2.40 | 4.10 | 1.70 | 3/3 |
| 2 KiB | 2.60 | 3.90 | 1.30 | 3/3 |
| 3 KiB | 3.05 | 4.10 | 1.00 | 3/3 |
| 4 KiB | 3.60 | 4.00 | 0.40 | 3/3 |
| 6 KiB | 4.65 | 4.30 | -0.30 | 0/3 |
| 8 KiB | 5.60 | 4.20 | -1.40 | 0/3 |
| 12 KiB | 7.50 | 4.50 | -2.90 | 0/3 |
| 16 KiB | 9.20 | 4.55 | -4.60 | 0/3 |
| 24 KiB | 12.80 | 4.70 | -8.05 | 0/3 |
| 32 KiB | 16.50 | 4.80 | -12.05 | 0/3 |
| 48 KiB | 24.20 | 5.05 | -19.15 | 0/3 |
| 64 KiB | 31.10 | 5.35 | -26.00 | 0/3 |
| 128 KiB | 61.50 | 6.20 | -55.05 | 0/3 |

## win11-4800h-debug-opt · WebView 158.0.4370.61


### `rand` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 1.50 | 3.80 | 2.30 | 3/3 |
| 1,536 B | 1.60 | 3.50 | 1.90 | 3/3 |
| 2 KiB | 1.65 | 3.55 | 1.90 | 3/3 |
| 3 KiB | 1.70 | 3.35 | 1.60 | 3/3 |
| 4 KiB | 1.85 | 3.55 | 1.80 | 3/3 |
| 6 KiB | 2.05 | 3.60 | 1.55 | 3/3 |
| 8 KiB | 2.30 | 3.60 | 1.35 | 3/3 |
| 12 KiB | 2.70 | 3.70 | 1.00 | 3/3 |
| 16 KiB | 3.20 | 3.80 | 0.55 | 3/3 |
| 24 KiB | 4.20 | 3.85 | -0.30 | 0/3 |
| 32 KiB | 5.25 | 4.10 | -1.00 | 0/3 |
| 48 KiB | 7.80 | 4.35 | -3.30 | 0/3 |
| 64 KiB | 10.05 | 4.80 | -5.25 | 0/3 |
| 128 KiB | 19.10 | 5.50 | -13.60 | 0/3 |

### `rows` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 1.35 | 3.30 | 1.90 | 3/3 |
| 1,536 B | 1.50 | 3.40 | 1.90 | 3/3 |
| 2 KiB | 1.50 | 3.40 | 1.90 | 3/3 |
| 3 KiB | 1.60 | 3.40 | 1.80 | 3/3 |
| 4 KiB | 1.80 | 3.40 | 1.70 | 3/3 |
| 6 KiB | 2.00 | 3.60 | 1.60 | 3/3 |
| 8 KiB | 2.30 | 3.60 | 1.35 | 3/3 |
| 12 KiB | 2.70 | 3.70 | 1.00 | 3/3 |
| 16 KiB | 3.10 | 3.90 | 0.80 | 3/3 |
| 24 KiB | 4.00 | 3.90 | -0.10 | 0/3 |
| 32 KiB | 4.85 | 4.10 | -0.85 | 0/3 |
| 48 KiB | 7.30 | 4.60 | -3.00 | 0/3 |
| 64 KiB | 9.10 | 4.80 | -4.35 | 0/3 |
| 128 KiB | 17.80 | 5.70 | -12.35 | 0/3 |

## win11-4800h-release · WebView 158.0.4370.61


### `rand` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 1.50 | 3.70 | 2.20 | 3/3 |
| 1,536 B | 1.60 | 3.80 | 2.10 | 3/3 |
| 2 KiB | 1.70 | 3.85 | 2.20 | 3/3 |
| 3 KiB | 1.80 | 3.80 | 1.95 | 3/3 |
| 4 KiB | 1.90 | 3.60 | 1.75 | 3/3 |
| 6 KiB | 2.20 | 3.80 | 1.50 | 3/3 |
| 8 KiB | 2.30 | 3.70 | 1.45 | 3/3 |
| 12 KiB | 2.70 | 3.70 | 0.95 | 3/3 |
| 16 KiB | 3.30 | 3.75 | 0.55 | 3/3 |
| 24 KiB | 4.20 | 3.95 | -0.20 | 0/3 |
| 32 KiB | 5.20 | 4.30 | -1.10 | 0/3 |
| 48 KiB | 7.70 | 4.60 | -3.35 | 0/3 |
| 64 KiB | 9.80 | 4.85 | -5.05 | 0/3 |
| 128 KiB | 19.75 | 5.60 | -14.20 | 0/3 |

### `rows` · median of the per-round medians (ms)

| Size | direct | fetch | fetch − direct (paired) | direct < fetch |
|---|---:|---:|---:|---:|
| 1 KiB | 1.50 | 3.55 | 2.15 | 3/3 |
| 1,536 B | 1.60 | 3.60 | 2.10 | 3/3 |
| 2 KiB | 1.60 | 3.55 | 1.90 | 3/3 |
| 3 KiB | 1.70 | 3.50 | 1.80 | 3/3 |
| 4 KiB | 1.80 | 3.60 | 1.80 | 3/3 |
| 6 KiB | 2.20 | 3.90 | 1.75 | 3/3 |
| 8 KiB | 2.20 | 3.70 | 1.45 | 3/3 |
| 12 KiB | 3.00 | 3.90 | 1.00 | 3/3 |
| 16 KiB | 3.10 | 4.00 | 0.80 | 3/3 |
| 24 KiB | 3.95 | 3.90 | 0.00 | 2/3 |
| 32 KiB | 4.75 | 4.10 | -0.80 | 0/3 |
| 48 KiB | 7.05 | 4.40 | -2.55 | 0/3 |
| 64 KiB | 9.05 | 4.60 | -4.50 | 0/3 |
| 128 KiB | 17.20 | 5.55 | -11.40 | 0/3 |

## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)


### `rand`

| Size | win11-4800h-debug (158.0.4370.61) | win11-4800h-debug-opt (158.0.4370.61) | win11-4800h-release (158.0.4370.61) |
|---|---:|---:|---:|
| 1 KiB | 3/3 (2.0) | 3/3 (2.3) | 3/3 (2.2) |
| 1,536 B | 3/3 (1.8) | 3/3 (1.9) | 3/3 (2.1) |
| 2 KiB | 3/3 (1.5) | 3/3 (1.9) | 3/3 (2.2) |
| 3 KiB | 3/3 (0.9) | 3/3 (1.6) | 3/3 (1.9) |
| 4 KiB | 3/3 (0.4) | 3/3 (1.8) | 3/3 (1.8) |
| 6 KiB | 0/3 (-0.6) | 3/3 (1.5) | 3/3 (1.5) |
| 8 KiB | 0/3 (-1.4) | 3/3 (1.4) | 3/3 (1.5) |
| 12 KiB | 0/3 (-3.3) | 3/3 (1.0) | 3/3 (0.9) |
| 16 KiB | 0/3 (-5.3) | 3/3 (0.5) | 3/3 (0.5) |
| 24 KiB | 0/3 (-8.8) | 0/3 (-0.3) | 0/3 (-0.2) |
| 32 KiB | 0/3 (-12.8) | 0/3 (-1.0) | 0/3 (-1.1) |
| 48 KiB | 0/3 (-20.5) | 0/3 (-3.3) | 0/3 (-3.3) |
| 64 KiB | 0/3 (-27.2) | 0/3 (-5.2) | 0/3 (-5.1) |
| 128 KiB | 0/3 (-58.5) | 0/3 (-13.6) | 0/3 (-14.2) |

### `rows`

| Size | win11-4800h-debug (158.0.4370.61) | win11-4800h-debug-opt (158.0.4370.61) | win11-4800h-release (158.0.4370.61) |
|---|---:|---:|---:|
| 1 KiB | 3/3 (1.9) | 3/3 (1.9) | 3/3 (2.2) |
| 1,536 B | 3/3 (1.7) | 3/3 (1.9) | 3/3 (2.1) |
| 2 KiB | 3/3 (1.3) | 3/3 (1.9) | 3/3 (1.9) |
| 3 KiB | 3/3 (1.0) | 3/3 (1.8) | 3/3 (1.8) |
| 4 KiB | 3/3 (0.4) | 3/3 (1.7) | 3/3 (1.8) |
| 6 KiB | 0/3 (-0.3) | 3/3 (1.6) | 3/3 (1.8) |
| 8 KiB | 0/3 (-1.4) | 3/3 (1.4) | 3/3 (1.4) |
| 12 KiB | 0/3 (-2.9) | 3/3 (1.0) | 3/3 (1.0) |
| 16 KiB | 0/3 (-4.6) | 3/3 (0.8) | 3/3 (0.8) |
| 24 KiB | 0/3 (-8.1) | 0/3 (-0.1) | 2/3 (0.0) |
| 32 KiB | 0/3 (-12.0) | 0/3 (-0.9) | 0/3 (-0.8) |
| 48 KiB | 0/3 (-19.2) | 0/3 (-3.0) | 0/3 (-2.5) |
| 64 KiB | 0/3 (-26.0) | 0/3 (-4.3) | 0/3 (-4.5) |
| 128 KiB | 0/3 (-55.0) | 0/3 (-12.3) | 0/3 (-11.4) |

## Candidate cuts by build

A case is one environment × shape × measured size where `1,024 ≤ n < cut` in bytes. Gain is the median of the per-round medians of the paired differences (fetch − route).

## Candidate cuts · win11-4800h-debug

### `direct` vs `fetch` · environments: win11-4800h-debug

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 2 KiB | 4 | 1.85 | 1.70 (win11-4800h-debug/rows/1,536 B) | — |
| 4 KiB | 8 | 1.60 | 0.90 (win11-4800h-debug/rand/3 KiB) | — |
| 8 KiB | 12 | 1.15 | -0.60 (win11-4800h-debug/rand/6 KiB) | win11-4800h-debug/rand/6 KiB, win11-4800h-debug/rows/6 KiB |
| 16 KiB | 16 | 0.65 | -3.30 (win11-4800h-debug/rand/12 KiB) | win11-4800h-debug/rand/6 KiB, win11-4800h-debug/rand/8 KiB, win11-4800h-debug/rand/12 KiB, win11-4800h-debug/rows/6 KiB, win11-4800h-debug/rows/8 KiB, win11-4800h-debug/rows/12 KiB |
| 32 KiB | 20 | 0.05 | -8.80 (win11-4800h-debug/rand/24 KiB) | win11-4800h-debug/rand/6 KiB, win11-4800h-debug/rand/8 KiB, win11-4800h-debug/rand/12 KiB, win11-4800h-debug/rand/16 KiB, win11-4800h-debug/rand/24 KiB, win11-4800h-debug/rows/6 KiB, win11-4800h-debug/rows/8 KiB, win11-4800h-debug/rows/12 KiB, win11-4800h-debug/rows/16 KiB, win11-4800h-debug/rows/24 KiB |
| 64 KiB | 24 | -1.00 | -20.50 (win11-4800h-debug/rand/48 KiB) | win11-4800h-debug/rand/6 KiB, win11-4800h-debug/rand/8 KiB, win11-4800h-debug/rand/12 KiB, win11-4800h-debug/rand/16 KiB, win11-4800h-debug/rand/24 KiB, win11-4800h-debug/rand/32 KiB, win11-4800h-debug/rand/48 KiB, win11-4800h-debug/rows/6 KiB, win11-4800h-debug/rows/8 KiB, win11-4800h-debug/rows/12 KiB, win11-4800h-debug/rows/16 KiB, win11-4800h-debug/rows/24 KiB, win11-4800h-debug/rows/32 KiB, win11-4800h-debug/rows/48 KiB |

## Candidate cuts · win11-4800h-debug-opt

### `direct` vs `fetch` · environments: win11-4800h-debug-opt

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 2 KiB | 4 | 1.90 | 1.90 (win11-4800h-debug-opt/rand/1,536 B) | — |
| 4 KiB | 8 | 1.90 | 1.60 (win11-4800h-debug-opt/rand/3 KiB) | — |
| 8 KiB | 12 | 1.85 | 1.55 (win11-4800h-debug-opt/rand/6 KiB) | — |
| 16 KiB | 16 | 1.75 | 1.00 (win11-4800h-debug-opt/rand/12 KiB) | — |
| 32 KiB | 20 | 1.60 | -0.30 (win11-4800h-debug-opt/rand/24 KiB) | win11-4800h-debug-opt/rand/24 KiB, win11-4800h-debug-opt/rows/24 KiB |
| 64 KiB | 24 | 1.45 | -3.30 (win11-4800h-debug-opt/rand/48 KiB) | win11-4800h-debug-opt/rand/24 KiB, win11-4800h-debug-opt/rand/32 KiB, win11-4800h-debug-opt/rand/48 KiB, win11-4800h-debug-opt/rows/24 KiB, win11-4800h-debug-opt/rows/32 KiB, win11-4800h-debug-opt/rows/48 KiB |

## Candidate cuts · win11-4800h-release

### `direct` vs `fetch` · environments: win11-4800h-release

| Cut | Cases below the cut | Median gain (ms) | Worst case (ms) | Cases where `direct` is not faster |
|---|---:|---:|---:|---|
| 2 KiB | 4 | 2.12 | 2.10 (win11-4800h-release/rows/1,536 B) | — |
| 4 KiB | 8 | 2.10 | 1.80 (win11-4800h-release/rows/3 KiB) | — |
| 8 KiB | 12 | 1.93 | 1.50 (win11-4800h-release/rand/6 KiB) | — |
| 16 KiB | 16 | 1.80 | 0.95 (win11-4800h-release/rand/12 KiB) | — |
| 32 KiB | 20 | 1.75 | -0.20 (win11-4800h-release/rand/24 KiB) | win11-4800h-release/rand/24 KiB |
| 64 KiB | 24 | 1.48 | -3.35 (win11-4800h-release/rand/48 KiB) | win11-4800h-release/rand/24 KiB, win11-4800h-release/rand/32 KiB, win11-4800h-release/rand/48 KiB, win11-4800h-release/rows/32 KiB, win11-4800h-release/rows/48 KiB |
