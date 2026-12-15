## Environments

| Log | Windows host | Architecture | Profile | WebView2 | End | Latency rounds |
|---|---|---|---|---|---|---:|
| win11-4800h-debug-opt-stream | Windows-11-10.0.26300-SP0 | x86_64 | debug-opt | 158.0.4370.61 | DONE | 0 |
| win11-4800h-debug-opt-streamanim | Windows-11-10.0.26300-SP0 | x86_64 | debug-opt | 158.0.4370.61 | DONE | 0 |
| win11-4800h-release-stream | Windows-11-10.0.26300-SP0 | x86_64 | release | 158.0.4370.61 | DONE | 0 |
| win11-4800h-release-streamanim | Windows-11-10.0.26300-SP0 | x86_64 | release | 158.0.4370.61 | DONE | 0 |

## direct vs fetch in every environment (rounds won, paired fetch − direct in ms)


### `rand`

| Size |  |
|---|

### `rows`

| Size |  |
|---|

## Streaming: 1 MiB sent as consecutive Channel messages

Rust sends the payload in chunks without waiting; the time runs from `invoke` to the last chunk. Direct delivery evaluates every chunk; fetch requests every chunk of 1,024 bytes or more. Time: median of the per-round medians, paired fetch − direct and rounds won by direct. Per stream, the median of: dropped frames, the longest frame interval and the largest JS tick gap. Long tasks (>= 50 ms): affected streams.

| Log | CSS animation | Chunk | Chunks | direct ms | fetch ms | fetch − direct | direct faster | Dropped frames, direct / fetch | Longest frame ms, direct / fetch | Largest JS tick gap ms, direct / fetch | Long tasks, direct / fetch |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| win11-4800h-debug-opt-stream | no | 4 KiB | 256 | 64.8 | 177.2 | 112.6 | 3/3 | 3 / 20 | 20.9 / 90.1 | 24.4 / 136.9 | 0/15 / 0/15 |
| win11-4800h-debug-opt-stream | no | 8 KiB | 128 | 61.2 | 99.3 | 35.0 | 3/3 | 2 / 9 | 20.7 / 62.5 | 22.4 / 72.1 | 0/15 / 0/15 |
| win11-4800h-debug-opt-stream | no | 16 KiB | 64 | 66.8 | 54.5 | -11.2 | 0/3 | 3 / 3 | 20.9 / 27.8 | 25.5 / 34.2 | 0/15 / 0/15 |
| win11-4800h-debug-opt-stream | no | 32 KiB | 32 | 65.8 | 32.9 | -30.8 | 0/3 | 2 / 1 | 20.7 / 13.9 | 25.3 / 22.8 | 0/15 / 0/15 |
| win11-4800h-debug-opt-streamanim | yes | 4 KiB | 256 | 68.4 | 193.7 | 122.1 | 3/3 | 3 / 22 | 20.8 / 90.2 | 24.7 / 145.3 | 0/15 / 0/15 |
| win11-4800h-debug-opt-streamanim | yes | 8 KiB | 128 | 70.4 | 102.3 | 37.9 | 3/3 | 3 / 9 | 20.9 / 69.4 | 28.5 / 74.2 | 0/15 / 0/15 |
| win11-4800h-debug-opt-streamanim | yes | 16 KiB | 64 | 70.5 | 60.9 | -9.0 | 0/3 | 3 / 4 | 20.8 / 34.6 | 21.4 / 38.0 | 0/15 / 0/15 |
| win11-4800h-debug-opt-streamanim | yes | 32 KiB | 32 | 69.9 | 38.1 | -32.9 | 0/3 | 3 / 2 | 21.0 / 14.0 | 20.8 / 22.2 | 0/15 / 0/15 |
| win11-4800h-release-stream | no | 4 KiB | 256 | 64.5 | 209.3 | 145.5 | 3/3 | 3 / 23 | 20.8 / 90.2 | 24.9 / 161.4 | 0/15 / 0/15 |
| win11-4800h-release-stream | no | 8 KiB | 128 | 66.1 | 100.6 | 36.5 | 3/3 | 3 / 9 | 27.7 / 69.4 | 29.2 / 73.2 | 0/15 / 0/15 |
| win11-4800h-release-stream | no | 16 KiB | 64 | 61.8 | 53.9 | -7.8 | 0/3 | 2 / 4 | 20.8 / 34.6 | 26.7 / 33.4 | 0/15 / 0/15 |
| win11-4800h-release-stream | no | 32 KiB | 32 | 63.9 | 30.8 | -32.2 | 0/3 | 2 / 1 | 20.8 / 13.9 | 27.8 / 21.3 | 0/15 / 0/15 |
| win11-4800h-release-streamanim | yes | 4 KiB | 256 | 69.1 | 194.8 | 123.8 | 3/3 | 2 / 22 | 20.7 / 90.2 | 32.3 / 146.7 | 0/15 / 0/15 |
| win11-4800h-release-streamanim | yes | 8 KiB | 128 | 66.3 | 102.5 | 38.6 | 3/3 | 2 / 10 | 20.8 / 69.4 | 26.0 / 71.5 | 0/15 / 0/15 |
| win11-4800h-release-streamanim | yes | 16 KiB | 64 | 63.6 | 56.0 | -9.7 | 0/3 | 2 / 4 | 20.8 / 34.6 | 30.8 / 32.9 | 0/15 / 0/15 |
| win11-4800h-release-streamanim | yes | 32 KiB | 32 | 68.1 | 30.6 | -37.5 | 0/3 | 2 / 1 | 20.8 / 13.9 | 20.6 / 20.9 | 0/15 / 0/15 |

## Candidate cuts by build

A case is one environment × shape × measured size where `1,024 ≤ n < cut` in bytes. Gain is the median of the per-round medians of the paired differences (fetch − route).
