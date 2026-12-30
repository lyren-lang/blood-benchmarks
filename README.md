# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52775785701) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/69d0e678c6eaae66717fb1f5dfdcc74241e03b6f)

Directional measurements on shared runners without a lock. Lyren [`4544fcb36`](https://github.com/ubugeeei-prod/lyren/commit/4544fcb36023b439b398d3370b682d7e0bfaccff9948657b930813ada8b54325). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 60.2 | 170.8 | 79.8 | 2.84× † | 1.32× † |
| fannkuch-redux | strict-1to1 | **Lyren** | 10 | 163.8 | 168.6 | 163.8 | 1.03× | 1.00× |
| mandelbrot | strict-1to1-ieee754 | **C** | 5 | 663.1 | 649.5 | 650.8 | 0.98× | 0.98× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 209.3 | 222.0 | 205.8 | 1.06× | 0.98× |
| nbody | strict-1to1-soa | **C** | 10 | 194.0 | 128.5 | 138.0 | 0.66× | 0.71× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 127.2 | 168.6 | 163.8 | 1.32× † | 1.29× † |
| mandelbrot | experimental-tuned | **Lyren** | 5 | 428.8 | 649.5 | 650.8 | 1.51× † | 1.52× † |
| spectral-norm | experimental-tuned | **Blood** | 10 | 206.3 | 222.0 | 205.8 | 1.08× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 102.3 | 222.0 | 205.8 | 2.17× † | 2.01× † |
| nbody | experimental-simd | **C** | 10 | 130.8 | 128.5 | 138.0 | 0.98× † | 1.06× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 33.9 | 40.1 | 39.5 | 47.0 | 41.0 | – | – | 1.18× | 1.17× | 1.39× | 1.21× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 113.7 | 177.8 | 176.2 | 189.3 | 176.2 | – | – | 1.56× | 1.55× | 1.67× | 1.55× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 150.9 | 156.0 | 160.1 | 289.8 | 147.4 | – | – | 1.03× † | 1.06× † | 1.92× † | 0.98× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 9.3 | 10.2 | 10.1 | 14.2 | 10.0 | – | – | 1.09× | 1.08× | 1.52× | 1.07× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 141.2 | 136.3 | – | – | 141.3 | – | – | 0.97× † | – | – | 1.00× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Lyren** | 10 | 128.2 | 132.0 | – | – | 130.6 | – | – | 1.03× † | – | – | 1.02× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 9 | 148.9 | 134.2 | – | – | 133.5 | – | – | 0.90× † | – | – | 0.90× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 182.1 | 190.1 | – | – | 178.4 | – | – | 1.04× † | – | – | 0.98× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 60.4 | – | 108.3 | – | – | – | – | – | 1.79× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 49.2 | – | 154.5 | – | – | – | – | – | 3.14× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 61.3 | – | 165.1 | – | – | – | – | – | 2.69× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 80.4 | – | 172.2 | – | – | – | – | – | 2.14× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 106.0 | – | 341.0 | – | – | – | – | – | 3.22× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 16.1 | – | 84.3 | – | – | – | – | – | 5.22× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 9.9 | – | 8.7 | – | – | – | – | – | 0.88× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 84.1 | – | 95.5 | – | – | – | – | – | 1.14× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.8 | – | 5.9 | – | – | – | – | – | 1.22× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 6.7 | – | 6.3 | – | – | – | – | – | 0.94× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.2 | – | 1.3 | – | – | – | – | – | 1.08× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 8.9 | – | 8.3 | – | – | – | – | – | 0.93× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 10.0 | – | 8.6 | – | – | – | – | – | 0.86× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 37.5 | – | – | – | 21.6 | 29.4 | – | – | – | – | 0.58× † | 0.79× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 279.0 | 535.4 | – | – | 137.4 | – | – | 1.92× † | – | – | 0.49× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 90.2 | 353.5 | – | – | 62.3 | – | – | 3.92× † | – | – | 0.69× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.0 | – | 54.3 | 179.7 | – | – | 71.9 | – | 2.85× † | 9.45× † | – | – | 3.78× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.0 | – | 26.4 | 120.6 | – | – | 39.2 | – | 2.41× † | 11.00× † | – | – | 3.58× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 19.0 | – | 58.6 | 216.5 | – | – | 80.6 | – | 3.09× † | 11.41× † | – | – | 4.25× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 10.6 | – | 30.2 | 107.9 | – | – | 40.3 | – | 2.84× † | 10.14× † | – | – | 3.79× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M5 Pro (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 56.2 | 139.1 | 69.8 | 2.47× † | 1.24× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 132.1 | 122.3 | 119.0 | 0.93× | 0.90× |
| mandelbrot | strict-1to1-ieee754 | **C** | 7 | 462.9 | 441.7 | 443.0 | 0.95× | 0.96× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 151.0 | 180.4 | 146.8 | 1.19× | 0.97× |
| nbody | strict-1to1-soa | **Blood** | 10 | 129.5 | 111.0 | 95.4 | 0.86× | 0.74× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 98.3 | 122.3 | 119.0 | 1.24× † | 1.21× † |
| mandelbrot | experimental-tuned | **Lyren** | 7 | 342.5 | 441.7 | 443.0 | 1.29× † | 1.29× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 59.7 | 180.4 | 146.8 | 3.02× † | 2.46× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 47.3 | 180.4 | 146.8 | 3.81× † | 3.10× † |
| nbody | experimental-simd | **Blood** | 10 | 102.9 | 111.0 | 95.4 | 1.08× † | 0.93× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 29.9 | 31.2 | 35.0 | 37.7 | 31.9 | – | – | 1.04× | 1.17× | 1.26× | 1.07× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 89.1 | 162.4 | 135.0 | 166.4 | 135.3 | – | – | 1.82× | 1.51× | 1.87× | 1.52× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 96.6 | 112.6 | 100.4 | 151.7 | 144.3 | – | – | 1.17× † | 1.04× † | 1.57× † | 1.49× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 12.9 | 13.1 | 13.3 | 18.0 | 13.4 | – | – | 1.01× | 1.03× | 1.39× | 1.04× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 164.8 | 156.4 | – | – | 161.4 | – | – | 0.95× † | – | – | 0.98× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 155.0 | 149.2 | – | – | 149.9 | – | – | 0.96× † | – | – | 0.97× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **C** | 8 | 161.4 | 140.1 | – | – | 140.2 | – | – | 0.87× † | – | – | 0.87× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 165.9 | 139.3 | – | – | 139.0 | – | – | 0.84× † | – | – | 0.84× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 57.1 | – | 122.9 | – | – | – | – | – | 2.15× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 47.7 | – | 177.0 | – | – | – | – | – | 3.71× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 62.2 | – | 229.2 | – | – | – | – | – | 3.68× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 77.8 | – | 203.9 | – | – | – | – | – | 2.62× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 98.0 | – | 303.0 | – | – | – | – | – | 3.09× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 13.0 | – | 72.5 | – | – | – | – | – | 5.57× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 6.3 | – | 6.1 | – | – | – | – | – | 0.96× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 69.2 | – | 55.6 | – | – | – | – | – | 0.80× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.5 | – | 4.9 | – | – | – | – | – | 1.11× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 7.9 | – | 7.8 | – | – | – | – | – | 0.98× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 2.1 | – | 2.4 | – | – | – | – | – | 1.14× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 6.5 | – | 7.6 | – | – | – | – | – | 1.17× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Lyren** | 10 | 8.2 | – | 8.2 | – | – | – | – | – | 1.01× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 35.7 | – | – | – | 21.6 | 29.6 | – | – | – | – | 0.61× † | 0.83× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 271.7 | 474.2 | – | – | 134.9 | – | – | 1.75× † | – | – | 0.50× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 79.8 | 136.4 | – | – | 63.8 | – | – | 1.71× † | – | – | 0.80× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 20.7 | – | 46.0 | 131.6 | – | – | 59.1 | – | 2.22× † | 6.35× † | – | – | 2.85× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.8 | – | 22.2 | 93.9 | – | – | 33.0 | – | 1.88× † | 7.96× † | – | – | 2.79× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 18.3 | – | 35.5 | 143.9 | – | – | 50.1 | – | 1.94× † | 7.87× † | – | – | 2.74× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.5 | – | 24.6 | 73.5 | – | – | 32.6 | – | 2.13× † | 6.36× † | – | – | 2.83× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.60× | – | AMD EPYC | 1.95× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.18× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.11× | – | AMD EPYC | 1.06× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.57× | – | AMD EPYC | 2.45× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 2.76× | – | AMD EPYC | 2.91× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.68× | – | AMD EPYC | 1.76× | – | Apple M5 Pro (Virtual) |
| compile-time | mandelbrot | 1.76× | – | AMD EPYC | 1.39× | – | Apple M5 Pro (Virtual) |
| compile-time | nbody | 3.88× | – | AMD EPYC | 4.08× | – | Apple M5 Pro (Virtual) |
| compile-time | sieve | 3.32× | – | AMD EPYC | 2.84× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 16b | 3.25× | – | AMD EPYC | 3.52× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 4.12× | – | AMD EPYC | 3.97× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 9.19× | – | AMD EPYC | 9.17× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 14.77× | – | AMD EPYC | 18.32× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 5.43× | – | AMD EPYC | 3.52× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 7.53× | – | AMD EPYC | 6.31× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 5.59× | – | AMD EPYC | 6.41× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.83× | – | AMD EPYC | 4.35× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.63× | – | AMD EPYC | 5.18× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 6.83× | – | AMD EPYC | 7.60× | – | Apple M5 Pro (Virtual) |
| bvr41 | hashmap | 1.85× | – | AMD EPYC | 3.00× | – | Apple M5 Pro (Virtual) |
| bvr41 | heapsort | 1.66× | – | AMD EPYC | 1.91× | – | Apple M5 Pro (Virtual) |
| bvr41 | map_u64_lookup | 1.75× | – | AMD EPYC | 1.63× | – | Apple M5 Pro (Virtual) |
| bvr41 | str_split_lines | 4.17× | – | AMD EPYC | 1.43× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_index_write | 1.54× | – | AMD EPYC | 1.55× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_push_pop | 2.38× | – | AMD EPYC | 3.10× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_sum_i64 | 2.27× | – | AMD EPYC | 2.67× | – | Apple M5 Pro (Virtual) |
| float-url | float-parse | 2.72× | – | AMD EPYC | 2.47× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 3.59× | – | AMD EPYC | 3.57× | – | Apple M5 Pro (Virtual) |
| image | dec_ui_4k_png | 6.17× | – | AMD EPYC | 6.47× | – | Apple M5 Pro (Virtual) |
| toml | parse_locks_batch_5x | 1.92× | – | AMD EPYC | 1.93× | – | Apple M5 Pro (Virtual) |
| toml | parse_manifests_batch_20x | 1.90× | – | AMD EPYC | 1.87× | – | Apple M5 Pro (Virtual) |
| toml | parse_rich_config_1x | 1.99× | – | AMD EPYC | 1.83× | – | Apple M5 Pro (Virtual) |
| toml | parse_zed_lock_10x | 1.89× | – | AMD EPYC | 1.88× | – | Apple M5 Pro (Virtual) |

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
