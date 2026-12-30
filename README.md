# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52788478826) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/11273cbd7a2cee398c603b5e7cc078d0dd2b8e84)

Directional measurements on shared runners without a lock. Lyren [`4544fcb36`](https://github.com/ubugeeei-prod/lyren/commit/4544fcb36023b439b398d3370b682d7e0bfaccff9948657b930813ada8b54325). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 60.9 | 175.4 | 81.7 | 2.88× † | 1.34× † |
| fannkuch-redux | strict-1to1 | **Lyren** | 10 | 167.9 | 174.8 | 168.5 | 1.04× | 1.00× |
| mandelbrot | strict-1to1-ieee754 | **C** | 5 | 688.8 | 666.4 | 669.7 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 214.3 | 229.0 | 210.9 | 1.07× | 0.98× |
| nbody | strict-1to1-soa | **C** | 10 | 199.0 | 131.6 | 142.1 | 0.66× | 0.71× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 130.4 | 174.8 | 168.5 | 1.34× † | 1.29× † |
| mandelbrot | experimental-tuned | **Lyren** | 5 | 451.0 | 666.4 | 669.7 | 1.48× † | 1.48× † |
| spectral-norm | experimental-tuned | **Blood** | 10 | 212.2 | 229.0 | 210.9 | 1.08× † | 0.99× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 105.6 | 229.0 | 210.9 | 2.17× † | 2.00× † |
| nbody | experimental-simd | **C** | 10 | 133.1 | 131.6 | 142.1 | 0.99× † | 1.07× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 30.6 | 35.4 | 35.5 | 41.4 | 36.0 | – | – | 1.16× | 1.16× | 1.35× | 1.18× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 100.7 | 154.4 | 153.6 | 164.8 | 154.2 | – | – | 1.53× | 1.53× | 1.64× | 1.53× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 133.0 | 137.6 | 140.8 | 254.1 | 131.2 | – | – | 1.03× † | 1.06× † | 1.91× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 8.9 | 9.6 | 9.4 | 13.1 | 9.2 | – | – | 1.08× | 1.05× | 1.47× | 1.03× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 153.3 | 147.8 | – | – | 153.7 | – | – | 0.96× † | – | – | 1.00× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Lyren** | 10 | 138.4 | 142.8 | – | – | 141.2 | – | – | 1.03× † | – | – | 1.02× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 160.8 | 145.2 | – | – | 144.5 | – | – | 0.90× † | – | – | 0.90× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 228.0 | 242.6 | – | – | 219.1 | – | – | 1.06× † | – | – | 0.96× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 65.1 | – | 113.7 | – | – | – | – | – | 1.75× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 53.6 | – | 159.9 | – | – | – | – | – | 2.98× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 67.4 | – | 173.2 | – | – | – | – | – | 2.57× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 86.0 | – | 176.3 | – | – | – | – | – | 2.05× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 114.1 | – | 352.4 | – | – | – | – | – | 3.09× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 15.1 | – | 76.1 | – | – | – | – | – | 5.05× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Lyren** | 10 | 8.2 | – | 8.2 | – | – | – | – | – | 1.01× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 74.9 | – | 84.6 | – | – | – | – | – | 1.13× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.7 | – | 5.5 | – | – | – | – | – | 1.17× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Lyren** | 10 | 6.1 | – | 6.2 | – | – | – | – | – | 1.03× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.2 | – | 1.3 | – | – | – | – | – | 1.09× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 8.0 | – | 7.4 | – | – | – | – | – | 0.92× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 9.2 | – | 8.4 | – | – | – | – | – | 0.91× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 39.9 | – | – | – | 22.8 | 32.3 | – | – | – | – | 0.57× † | 0.81× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 249.5 | 482.0 | – | – | 121.2 | – | – | 1.93× † | – | – | 0.49× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 83.0 | 313.6 | – | – | 53.1 | – | – | 3.78× † | – | – | 0.64× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 17.6 | – | 50.3 | 148.2 | – | – | 67.2 | – | 2.86× † | 8.41× † | – | – | 3.81× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 10.3 | – | 25.0 | 114.4 | – | – | 37.0 | – | 2.44× † | 11.15× † | – | – | 3.60× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 17.7 | – | 54.9 | 190.2 | – | – | 72.2 | – | 3.10× † | 10.73× † | – | – | 4.07× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 9.8 | – | 28.1 | 83.5 | – | – | 37.7 | – | 2.86× † | 8.49× † | – | – | 3.83× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 54.8 | 137.6 | 69.7 | 2.51× † | 1.27× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 133.6 | 123.8 | 120.4 | 0.93× | 0.90× |
| mandelbrot | strict-1to1-ieee754 | **C** | 7 | 462.6 | 438.1 | 438.9 | 0.95× | 0.95× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 151.6 | 180.7 | 146.7 | 1.19× | 0.97× |
| nbody | strict-1to1-soa | **Blood** | 10 | 129.2 | 111.0 | 95.4 | 0.86× | 0.74× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 100.0 | 123.8 | 120.4 | 1.24× † | 1.20× † |
| mandelbrot | experimental-tuned | **Lyren** | 7 | 341.2 | 438.1 | 438.9 | 1.28× † | 1.29× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 59.7 | 180.7 | 146.7 | 3.03× † | 2.46× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 47.3 | 180.7 | 146.7 | 3.82× † | 3.10× † |
| nbody | experimental-simd | **Blood** | 10 | 102.7 | 111.0 | 95.4 | 1.08× † | 0.93× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 28.9 | 29.8 | 33.4 | 36.7 | 30.6 | – | – | 1.03× | 1.16× | 1.27× | 1.06× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 88.7 | 161.1 | 134.1 | 165.3 | 134.3 | – | – | 1.82× | 1.51× | 1.86× | 1.51× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 96.0 | 111.6 | 101.3 | 151.0 | 143.6 | – | – | 1.16× † | 1.05× † | 1.57× † | 1.50× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 12.3 | 12.7 | 12.6 | 17.4 | 12.6 | – | – | 1.03× | 1.02× | 1.41× | 1.02× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 166.4 | 153.5 | – | – | 160.7 | – | – | 0.92× † | – | – | 0.97× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 151.6 | 141.0 | – | – | 143.5 | – | – | 0.93× † | – | – | 0.95× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **C** | 8 | 158.5 | 133.1 | – | – | 133.3 | – | – | 0.84× † | – | – | 0.84× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 162.7 | 134.8 | – | – | 134.0 | – | – | 0.83× † | – | – | 0.82× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 55.3 | – | 116.9 | – | – | – | – | – | 2.11× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 45.1 | – | 178.8 | – | – | – | – | – | 3.96× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 58.4 | – | 218.7 | – | – | – | – | – | 3.75× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 74.6 | – | 200.4 | – | – | – | – | – | 2.68× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 95.9 | – | 293.8 | – | – | – | – | – | 3.07× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 12.9 | – | 69.2 | – | – | – | – | – | 5.35× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 6.6 | – | 6.2 | – | – | – | – | – | 0.94× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 66.3 | – | 53.5 | – | – | – | – | – | 0.81× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.7 | – | 5.0 | – | – | – | – | – | 1.06× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 7.5 | – | 7.1 | – | – | – | – | – | 0.95× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 2.0 | – | 2.4 | – | – | – | – | – | 1.16× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 5.8 | – | 6.5 | – | – | – | – | – | 1.13× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Lyren** | 10 | 7.8 | – | 7.8 | – | – | – | – | – | 1.01× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 34.6 | – | – | – | 20.6 | 28.4 | – | – | – | – | 0.60× † | 0.82× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 246.0 | 450.7 | – | – | 132.2 | – | – | 1.83× † | – | – | 0.54× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 77.3 | 126.9 | – | – | 58.3 | – | – | 1.64× † | – | – | 0.75× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.0 | – | 42.4 | 127.8 | – | – | 55.4 | – | 2.23× † | 6.72× † | – | – | 2.91× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.5 | – | 22.8 | 96.1 | – | – | 33.1 | – | 1.99× † | 8.37× † | – | – | 2.88× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 18.8 | – | 37.2 | 151.2 | – | – | 54.9 | – | 1.97× † | 8.03× † | – | – | 2.92× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.1 | – | 23.8 | 72.8 | – | – | 31.9 | – | 2.15× † | 6.58× † | – | – | 2.88× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.62× | – | AMD EPYC | 1.99× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.18× | – | AMD EPYC | 1.22× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.12× | – | AMD EPYC | 1.06× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.57× | – | AMD EPYC | 2.43× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 2.76× | – | AMD EPYC | 2.91× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.66× | – | AMD EPYC | 1.77× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.75× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 3.90× | – | AMD EPYC | 4.08× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.17× | – | AMD EPYC | 2.85× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 3.24× | – | AMD EPYC | 3.55× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64b | 4.11× | – | AMD EPYC | 4.12× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 256b | 9.17× | – | AMD EPYC | 9.26× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64mib | 12.73× | – | AMD EPYC | 18.51× | – | Apple M5 Max (Virtual) |
| csv | heavy_escapes | 5.38× | – | AMD EPYC | 3.52× | – | Apple M5 Max (Virtual) |
| csv | mixed_quotes | 7.27× | – | AMD EPYC | 6.77× | – | Apple M5 Max (Virtual) |
| csv | plain_ascii | 5.45× | – | AMD EPYC | 6.61× | – | Apple M5 Max (Virtual) |
| csv | unicode_utf8 | 4.79× | – | AMD EPYC | 4.45× | – | Apple M5 Max (Virtual) |
| csv | wide_50col | 4.55× | – | AMD EPYC | 5.19× | – | Apple M5 Max (Virtual) |
| bvr41 | bitset_and | 6.73× | – | AMD EPYC | 7.39× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.94× | – | AMD EPYC | 2.81× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.66× | – | AMD EPYC | 1.95× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.71× | – | AMD EPYC | 1.65× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.29× | – | AMD EPYC | 1.45× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.52× | – | AMD EPYC | 1.56× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.36× | – | AMD EPYC | 3.25× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.32× | – | AMD EPYC | 2.63× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 2.74× | – | AMD EPYC | 2.50× | – | Apple M5 Max (Virtual) |
| image | dec_photo_4k_png | 3.70× | – | AMD EPYC | 3.86× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 6.09× | – | AMD EPYC | 6.48× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.91× | – | AMD EPYC | 2.01× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.87× | – | AMD EPYC | 1.96× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.98× | – | AMD EPYC | 1.84× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.90× | – | AMD EPYC | 1.94× | – | Apple M5 Max (Virtual) |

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
