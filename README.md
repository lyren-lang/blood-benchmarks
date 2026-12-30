# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52751195867) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/5cc995a37ec239db6eecfcc6ba41c4753654dbaf)

Directional measurements on shared runners without a lock. Lyren [`8b14ffd94`](https://github.com/ubugeeei-prod/lyren/commit/8b14ffd94daff9574b0fb014f6307aa80cded63cfa8111490624da59d3aa825b). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 72.1 | 154.4 | 74.3 | 2.14× † | 1.03× † |
| fannkuch-redux | strict-1to1 | **Lyren** | 10 | 147.6 | 152.8 | 148.7 | 1.03× | 1.01× |
| mandelbrot | strict-1to1-ieee754 | **C** | 6 | 598.5 | 586.3 | 586.6 | 0.98× | 0.98× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 186.2 | 201.5 | 185.5 | 1.08× | 1.00× |
| nbody | strict-1to1-soa | **C** | 10 | 223.8 | 116.4 | 125.4 | 0.52× | 0.56× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 114.5 | 152.8 | 148.7 | 1.33× † | 1.30× † |
| mandelbrot | experimental-tuned | **Lyren** | 6 | 387.9 | 586.3 | 586.6 | 1.51× † | 1.51× † |
| spectral-norm | experimental-tuned | **Blood** | 10 | 186.3 | 201.5 | 185.5 | 1.08× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 93.9 | 201.5 | 185.5 | 2.15× † | 1.98× † |
| nbody | experimental-simd | **C** | 10 | 118.7 | 116.4 | 125.4 | 0.98× † | 1.06× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 35.7 | 41.2 | 41.7 | 48.7 | 42.5 | – | – | 1.15× | 1.17× | 1.36× | 1.19× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 114.3 | 175.5 | 176.2 | 189.6 | 177.4 | – | – | 1.54× | 1.54× | 1.66× | 1.55× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 151.1 | 157.0 | 160.4 | 294.2 | 150.2 | – | – | 1.04× † | 1.06× † | 1.95× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 10.3 | 11.1 | 10.9 | 15.2 | 10.7 | – | – | 1.08× | 1.06× | 1.48× | 1.04× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 201.3 | 149.8 | – | – | 155.1 | – | – | 0.74× † | – | – | 0.77× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Blood** | 10 | 191.3 | 145.4 | – | – | 143.6 | – | – | 0.76× † | – | – | 0.75× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 183.9 | 146.3 | – | – | 145.0 | – | – | 0.80× † | – | – | 0.79× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 246.2 | 244.3 | – | – | 235.8 | – | – | 0.99× † | – | – | 0.96× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 64.3 | – | 115.6 | – | – | – | – | – | 1.80× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 52.7 | – | 160.0 | – | – | – | – | – | 3.04× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 65.7 | – | 172.4 | – | – | – | – | – | 2.62× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 88.7 | – | 177.7 | – | – | – | – | – | 2.00× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 116.8 | – | 355.5 | – | – | – | – | – | 3.04× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 17.2 | – | 88.7 | – | – | – | – | – | 5.17× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 10.3 | – | 9.2 | – | – | – | – | – | 0.89× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 89.0 | – | 102.9 | – | – | – | – | – | 1.16× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 5.2 | – | 6.4 | – | – | – | – | – | 1.23× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 6.8 | – | 6.6 | – | – | – | – | – | 0.97× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.3 | – | 1.5 | – | – | – | – | – | 1.09× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 9.2 | – | 8.7 | – | – | – | – | – | 0.94× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 10.9 | – | 9.3 | – | – | – | – | – | 0.86× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 41.2 | – | – | – | 23.7 | 33.1 | – | – | – | – | 0.58× † | 0.80× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 305.8 | 528.5 | – | – | 135.4 | – | – | 1.73× † | – | – | 0.44× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 90.7 | 350.4 | – | – | 61.6 | – | – | 3.86× † | – | – | 0.68× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.2 | – | 54.5 | 181.9 | – | – | 72.2 | – | 2.85× † | 9.49× † | – | – | 3.77× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.1 | – | 26.4 | 124.8 | – | – | 39.2 | – | 2.39× † | 11.28× † | – | – | 3.54× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 19.2 | – | 60.8 | 215.0 | – | – | 80.9 | – | 3.16× † | 11.18× † | – | – | 4.20× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 10.7 | – | 30.4 | 108.7 | – | – | 40.2 | – | 2.85× † | 10.19× † | – | – | 3.77× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url on Apple M5 Pro (Virtual); image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Blood** | 10 | 86.5 | 141.2 | 70.6 | 1.63× † | 0.82× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 135.8 | 125.3 | 121.8 | 0.92× | 0.90× |
| mandelbrot | strict-1to1-ieee754 | **C** | 7 | 470.0 | 444.6 | 445.6 | 0.95× | 0.95× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 152.5 | 188.1 | 150.2 | 1.23× | 0.99× |
| nbody | strict-1to1-soa | **Blood** | 10 | 154.9 | 111.0 | 95.4 | 0.72× | 0.62× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 101.3 | 125.3 | 121.8 | 1.24× † | 1.20× † |
| mandelbrot | experimental-tuned | **Lyren** | 7 | 343.3 | 444.6 | 445.6 | 1.29× † | 1.30× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 59.7 | 188.1 | 150.2 | 3.15× † | 2.52× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 47.3 | 188.1 | 150.2 | 3.98× † | 3.17× † |
| nbody | experimental-simd | **Blood** | 10 | 102.8 | 111.0 | 95.4 | 1.08× † | 0.93× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 29.7 | 30.8 | 34.8 | 37.5 | 31.7 | – | – | 1.04× | 1.17× | 1.26× | 1.07× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 89.0 | 162.2 | 134.7 | 166.4 | 135.4 | – | – | 1.82× | 1.51× | 1.87× | 1.52× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 96.1 | 111.9 | 99.3 | 151.6 | 144.1 | – | – | 1.17× † | 1.03× † | 1.58× † | 1.50× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 12.8 | 13.2 | 13.1 | 17.9 | 13.3 | – | – | 1.03× | 1.02× | 1.40× | 1.04× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 173.3 | 157.3 | – | – | 161.6 | – | – | 0.91× † | – | – | 0.93× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 158.5 | 149.4 | – | – | 149.9 | – | – | 0.94× † | – | – | 0.95× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **C** | 8 | 164.2 | 140.4 | – | – | 140.5 | – | – | 0.86× † | – | – | 0.86× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 166.3 | 138.4 | – | – | 137.5 | – | – | 0.83× † | – | – | 0.83× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 56.6 | – | 121.7 | – | – | – | – | – | 2.15× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 45.0 | – | 172.8 | – | – | – | – | – | 3.84× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 63.0 | – | 223.7 | – | – | – | – | – | 3.55× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 77.3 | – | 204.1 | – | – | – | – | – | 2.64× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 98.2 | – | 300.4 | – | – | – | – | – | 3.06× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 12.9 | – | 71.5 | – | – | – | – | – | 5.53× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 6.1 | – | 5.8 | – | – | – | – | – | 0.96× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 66.3 | – | 53.7 | – | – | – | – | – | 0.81× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.3 | – | 4.9 | – | – | – | – | – | 1.15× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 7.5 | – | 7.3 | – | – | – | – | – | 0.97× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.9 | – | 2.2 | – | – | – | – | – | 1.19× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 9.0 | – | 9.4 | – | – | – | – | – | 1.04× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Lyren** | 10 | 6.1 | – | 6.3 | – | – | – | – | – | 1.05× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 37.0 | – | – | – | 22.8 | 30.4 | – | – | – | – | 0.61× † | 0.82× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 288.5 | 454.7 | – | – | 132.4 | – | – | 1.58× † | – | – | 0.46× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 80.1 | 127.1 | – | – | 58.7 | – | – | 1.59× † | – | – | 0.73× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.2 | – | 43.1 | 131.9 | – | – | 56.8 | – | 2.24× † | 6.86× † | – | – | 2.95× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 10.8 | – | 21.6 | 88.3 | – | – | 31.5 | – | 2.01× † | 8.20× † | – | – | 2.93× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 18.0 | – | 34.7 | 147.4 | – | – | 50.6 | – | 1.93× † | 8.20× † | – | – | 2.82× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.3 | – | 24.6 | 73.8 | – | – | 32.8 | – | 2.17× † | 6.51× † | – | – | 2.89× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.22× | – | AMD EPYC | 1.28× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.19× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.11× | – | AMD EPYC | 1.04× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.62× | – | AMD EPYC | 2.42× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 2.18× | – | AMD EPYC | 2.43× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.66× | – | AMD EPYC | 1.76× | – | Apple M5 Pro (Virtual) |
| compile-time | mandelbrot | 1.76× | – | AMD EPYC | 1.39× | – | Apple M5 Pro (Virtual) |
| compile-time | nbody | 3.90× | – | AMD EPYC | 4.12× | – | Apple M5 Pro (Virtual) |
| compile-time | sieve | 3.19× | – | AMD EPYC | 2.86× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 16b | 2.50× | – | AMD EPYC | 3.36× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.04× | – | AMD EPYC | 3.88× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 8.06× | – | AMD EPYC | 9.01× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 11.83× | – | AMD EPYC | 18.30× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 5.53× | – | AMD EPYC | 3.50× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 7.61× | – | AMD EPYC | 6.55× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 5.61× | – | AMD EPYC | 6.33× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.66× | – | AMD EPYC | 4.35× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.50× | – | AMD EPYC | 5.16× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 6.84× | – | AMD EPYC | 7.57× | – | Apple M5 Pro (Virtual) |
| bvr41 | hashmap | 1.91× | – | AMD EPYC | 3.21× | – | Apple M5 Pro (Virtual) |
| bvr41 | heapsort | 1.67× | – | AMD EPYC | 1.95× | – | Apple M5 Pro (Virtual) |
| bvr41 | map_u64_lookup | 1.76× | – | AMD EPYC | 1.67× | – | Apple M5 Pro (Virtual) |
| bvr41 | str_split_lines | 4.30× | – | AMD EPYC | 1.43× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_index_write | 1.56× | – | AMD EPYC | 1.62× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_push_pop | 2.45× | – | AMD EPYC | 2.60× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_sum_i64 | 2.29× | – | AMD EPYC | 2.85× | – | Apple M5 Pro (Virtual) |
| float-url | float-parse | 2.69× | – | AMD EPYC | 2.42× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 3.27× | – | AMD EPYC | 3.32× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 6.12× | – | AMD EPYC | 6.33× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.91× | – | AMD EPYC | 2.00× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.88× | – | AMD EPYC | 1.98× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.97× | – | AMD EPYC | 1.89× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.91× | – | AMD EPYC | 1.94× | – | Apple M5 Max (Virtual) |

† The design differs from that of the Lyren port:

| Suite | Program | Language | Difference from the Lyren port |
| --- | --- | --- | --- |
| clbg-kernels | binary-trees | C | takes each node from malloc; the port has the allocator of Lyren |
| clbg-kernels | binary-trees | Blood | takes each node from the allocator of Blood |
| clbg-kernels · tuned | fannkuch-redux | C, Blood | the tuned port caches the first item and unrolls swaps |
| clbg-kernels · tuned | mandelbrot | C, Blood | the tuned port advances two pixel orbits together |
| clbg-kernels · tuned | spectral-norm | C, Blood | the tuned port shares input loads across five rows |
| clbg-kernels · simd | nbody | C, Blood | uses scalar component arrays while the port pairs bodies in SIMD lanes |
| clbg-kernels · simd | spectral-norm | C, Blood | evaluates matrix rows in scalar loops; the port divides pairs of denominators across sixteen rows in 128-bit SIMD lanes while preserving each row's summation order |
| compile-time | nbody | C, Rust, Go, Blood | keeps an array of five bodies in scalar loops; the port packs body pairs into 128-bit SIMD registers in encounter order |
| smhasher3-hash | all | C, Blood | reads whole words from a buffer that is allocated once; the port puts each word together from bytes and grows its buffer |
| csv | all | Rust | allocates and frees a String for each field; the port slices unescaped fields zero-copy, reuses one scratch buffer for escaped quotes and folds fields inline |
| bvr41 | map_u64_lookup | Rust | std HashMap with SipHash; the port has env.std.hash_map with hash.mix |
| bvr41 | vec_push_pop | Rust | its Vec reallocates; the arena of the port keeps the buffers it outgrew |
| bvr41 | str_split_lines | Rust | reserves the input text at once; the port grows it in an arena |
| float-url | float-parse | Blood, C++ | parses bytes with Eisel-Lemire; the port checks that the file is UTF-8 first and takes the parser of the standard library of its revision |
| image | all | C, Blood | decodes every kind of PNG with a library; the port has its own inflate and reads the 8-bit RGBA of the corpus |
| toml | all | Rust | builds the borrowed toml::de::DeTable of toml 1.2 in BTreeMaps, not the owned toml::Table; the port copies the text once, keeps the order of the entries and hashes only large tables |
| toml | all | Go | BurntSushi/toml decodes into a map[string]any; the port keeps the entries in the order of the text in nodes of its own |
