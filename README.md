# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52766171248) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/e8b6da8255a7306b419c89e45134716c1dbd5c82)

Directional measurements on shared runners without a lock. Lyren [`8b14ffd94`](https://github.com/ubugeeei-prod/lyren/commit/8b14ffd94daff9574b0fb014f6307aa80cded63cfa8111490624da59d3aa825b). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 75.6 | 168.9 | 77.4 | 2.23× † | 1.02× † |
| fannkuch-redux | strict-1to1 | **Lyren** | 10 | 155.3 | 160.1 | 156.3 | 1.03× | 1.01× |
| mandelbrot | strict-1to1-ieee754 | **C** | 6 | 626.8 | 612.1 | 614.1 | 0.98× | 0.98× |
| spectral-norm | strict-1to1 | **Lyren** | 10 | 195.2 | 212.6 | 195.5 | 1.09× | 1.00× |
| nbody | strict-1to1-soa | **C** | 10 | 234.4 | 122.2 | 131.7 | 0.52× | 0.56× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 120.2 | 160.1 | 156.3 | 1.33× † | 1.30× † |
| mandelbrot | experimental-tuned | **Lyren** | 6 | 406.4 | 612.1 | 614.1 | 1.51× † | 1.51× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 195.2 | 212.6 | 195.5 | 1.09× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 98.7 | 212.6 | 195.5 | 2.15× † | 1.98× † |
| nbody | experimental-simd | **C** | 10 | 124.7 | 122.2 | 131.7 | 0.98× † | 1.06× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 32.8 | 37.6 | 37.9 | 44.3 | 38.8 | – | – | 1.15× | 1.16× | 1.35× | 1.18× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 106.0 | 162.9 | 162.5 | 174.5 | 163.1 | – | – | 1.54× | 1.53× | 1.65× | 1.54× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 140.0 | 145.3 | 148.1 | 262.6 | 138.8 | – | – | 1.04× † | 1.06× † | 1.88× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 8.9 | 9.7 | 9.7 | 13.5 | 9.5 | – | – | 1.09× | 1.09× | 1.52× | 1.07× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 180.6 | 134.2 | – | – | 138.9 | – | – | 0.74× † | – | – | 0.77× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Blood** | 10 | 170.1 | 129.1 | – | – | 128.4 | – | – | 0.76× † | – | – | 0.76× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 9 | 166.4 | 132.7 | – | – | 131.1 | – | – | 0.80× † | – | – | 0.79× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 203.2 | 200.7 | – | – | 179.4 | – | – | 0.99× † | – | – | 0.88× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 59.0 | – | 106.4 | – | – | – | – | – | 1.81× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 48.2 | – | 152.2 | – | – | – | – | – | 3.15× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 60.1 | – | 162.8 | – | – | – | – | – | 2.71× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 79.9 | – | 168.7 | – | – | – | – | – | 2.11× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 104.3 | – | 334.7 | – | – | – | – | – | 3.21× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 15.7 | – | 81.7 | – | – | – | – | – | 5.20× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 9.9 | – | 8.9 | – | – | – | – | – | 0.90× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 79.5 | – | 91.4 | – | – | – | – | – | 1.15× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.6 | – | 5.7 | – | – | – | – | – | 1.24× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 6.6 | – | 6.2 | – | – | – | – | – | 0.93× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.2 | – | 1.3 | – | – | – | – | – | 1.08× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 8.4 | – | 8.0 | – | – | – | – | – | 0.95× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 10.0 | – | 8.8 | – | – | – | – | – | 0.87× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 36.9 | – | – | – | 20.6 | 28.9 | – | – | – | – | 0.56× † | 0.78× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 297.2 | 564.8 | – | – | 144.7 | – | – | 1.90× † | – | – | 0.49× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 96.3 | 375.2 | – | – | 65.1 | – | – | 3.89× † | – | – | 0.68× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 20.6 | – | 58.3 | 191.9 | – | – | 77.5 | – | 2.83× † | 9.32× † | – | – | 3.76× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.9 | – | 28.1 | 131.1 | – | – | 41.6 | – | 2.37× † | 11.05× † | – | – | 3.51× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 19.6 | – | 62.8 | 219.5 | – | – | 81.4 | – | 3.20× † | 11.19× † | – | – | 4.15× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.6 | – | 32.5 | 112.7 | – | – | 43.3 | – | 2.80× † | 9.70× † | – | – | 3.72× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url, image, toml on Apple M5 Pro (Virtual); compile-time, bvr41 on Apple M5 Max (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Blood** | 10 | 82.8 | 135.0 | 67.0 | 1.63× † | 0.81× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 129.3 | 118.8 | 115.6 | 0.92× | 0.89× |
| mandelbrot | strict-1to1-ieee754 | **C** | 8 | 445.1 | 421.4 | 421.6 | 0.95× | 0.95× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 144.6 | 179.8 | 142.4 | 1.24× | 0.98× |
| nbody | strict-1to1-soa | **Blood** | 10 | 151.8 | 105.8 | 92.5 | 0.70× | 0.61× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 96.4 | 118.8 | 115.6 | 1.23× † | 1.20× † |
| mandelbrot | experimental-tuned | **Lyren** | 8 | 327.5 | 421.4 | 421.6 | 1.29× † | 1.29× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 57.5 | 179.8 | 142.4 | 3.13× † | 2.48× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 46.0 | 179.8 | 142.4 | 3.91× † | 3.09× † |
| nbody | experimental-simd | **Blood** | 10 | 99.3 | 105.8 | 92.5 | 1.07× † | 0.93× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 28.2 | 29.6 | 33.3 | 36.2 | 30.3 | – | – | 1.05× | 1.18× | 1.28× | 1.07× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 87.4 | 155.7 | 130.1 | 161.4 | 130.4 | – | – | 1.78× | 1.49× | 1.85× | 1.49× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 95.2 | 110.1 | 98.8 | 149.2 | 142.2 | – | – | 1.16× † | 1.04× † | 1.57× † | 1.49× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 11.8 | 12.6 | 12.3 | 17.4 | 12.7 | – | – | 1.06× | 1.04× | 1.47× | 1.07× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 169.2 | 153.8 | – | – | 156.7 | – | – | 0.91× † | – | – | 0.93× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 155.7 | 143.7 | – | – | 143.9 | – | – | 0.92× † | – | – | 0.92× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 163.2 | 139.1 | – | – | 138.7 | – | – | 0.85× † | – | – | 0.85× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 165.5 | 137.1 | – | – | 134.9 | – | – | 0.83× † | – | – | 0.81× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 59.1 | – | 122.6 | – | – | – | – | – | 2.07× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 47.9 | – | 174.2 | – | – | – | – | – | 3.64× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 63.0 | – | 226.4 | – | – | – | – | – | 3.60× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 76.2 | – | 199.7 | – | – | – | – | – | 2.62× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 97.7 | – | 300.6 | – | – | – | – | – | 3.08× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 13.0 | – | 69.5 | – | – | – | – | – | 5.36× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 7.0 | – | 6.8 | – | – | – | – | – | 0.97× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 65.6 | – | 53.0 | – | – | – | – | – | 0.81× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.3 | – | 4.8 | – | – | – | – | – | 1.11× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 7.3 | – | 7.0 | – | – | – | – | – | 0.97× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 2.0 | – | 2.3 | – | – | – | – | – | 1.14× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 8.2 | – | 9.7 | – | – | – | – | – | 1.18× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 7.1 | – | 6.6 | – | – | – | – | – | 0.93× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 35.7 | – | – | – | 21.4 | 29.3 | – | – | – | – | 0.60× † | 0.82× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 260.4 | 444.5 | – | – | 129.6 | – | – | 1.71× † | – | – | 0.50× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 75.0 | 127.7 | – | – | 59.2 | – | – | 1.70× † | – | – | 0.79× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.0 | – | 42.7 | 127.3 | – | – | 56.3 | – | 2.25× † | 6.71× † | – | – | 2.97× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 10.7 | – | 21.6 | 87.0 | – | – | 32.0 | – | 2.01× † | 8.11× † | – | – | 2.99× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 17.1 | – | 34.6 | 142.4 | – | – | 49.5 | – | 2.02× † | 8.32× † | – | – | 2.89× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.2 | – | 24.6 | 73.1 | – | – | 32.8 | – | 2.20× † | 6.52× † | – | – | 2.92× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.23× | – | AMD EPYC | 1.27× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.19× | – | AMD EPYC | 1.20× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.11× | – | AMD EPYC | 1.05× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.62× | – | AMD EPYC | 2.50× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 2.18× | – | AMD EPYC | 2.42× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.65× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.76× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 3.89× | – | AMD EPYC | 4.08× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.29× | – | AMD EPYC | 2.91× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.50× | – | AMD EPYC | 3.42× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.05× | – | AMD EPYC | 3.94× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 8.08× | – | AMD EPYC | 9.05× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 13.00× | – | AMD EPYC | 18.34× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 5.44× | – | AMD EPYC | 3.39× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 7.57× | – | AMD EPYC | 6.22× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 5.59× | – | AMD EPYC | 6.29× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.70× | – | AMD EPYC | 4.40× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.58× | – | AMD EPYC | 5.21× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 6.86× | – | AMD EPYC | 7.30× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.80× | – | AMD EPYC | 2.77× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.68× | – | AMD EPYC | 1.91× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.82× | – | AMD EPYC | 1.65× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.09× | – | AMD EPYC | 1.45× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.55× | – | AMD EPYC | 1.54× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.40× | – | AMD EPYC | 2.76× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.27× | – | AMD EPYC | 2.67× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 2.71× | – | AMD EPYC | 2.47× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 3.60× | – | AMD EPYC | 3.61× | – | Apple M5 Pro (Virtual) |
| image | dec_ui_4k_png | 6.17× | – | AMD EPYC | 6.64× | – | Apple M5 Pro (Virtual) |
| toml | parse_locks_batch_5x | 1.92× | – | AMD EPYC | 2.01× | – | Apple M5 Pro (Virtual) |
| toml | parse_manifests_batch_20x | 1.87× | – | AMD EPYC | 1.98× | – | Apple M5 Pro (Virtual) |
| toml | parse_rich_config_1x | 1.95× | – | AMD EPYC | 1.91× | – | Apple M5 Pro (Virtual) |
| toml | parse_zed_lock_10x | 1.87× | – | AMD EPYC | 1.93× | – | Apple M5 Pro (Virtual) |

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
