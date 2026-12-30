# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52810833409) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/e6085f0ec95363d40064fe91fa1bc576385870ff)

Directional measurements on shared runners without a lock. Lyren [`a7da8d340`](https://github.com/ubugeeei-prod/lyren/commit/a7da8d340b6caf60d96a522d78a64f66f2f4cd7d58f786e79a93938923159077). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 62.8 | 179.2 | 83.4 | 2.85× † | 1.33× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 171.3 | 170.6 | 167.7 | 1.00× | 0.98× |
| mandelbrot | strict-1to1-ieee754 | **Blood** | 5 | 678.4 | 666.2 | 666.1 | 0.98× | 0.98× |
| spectral-norm | strict-1to1 | **Lyren** | 10 | 209.1 | 229.7 | 213.0 | 1.10× | 1.02× |
| nbody | strict-1to1-soa | **C** | 10 | 199.6 | 130.9 | 140.7 | 0.66× | 0.70× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 133.5 | 170.6 | 167.7 | 1.28× † | 1.26× † |
| mandelbrot | experimental-tuned | **Lyren** | 5 | 442.2 | 666.2 | 666.1 | 1.51× † | 1.51× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 212.2 | 229.7 | 213.0 | 1.08× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 106.1 | 229.7 | 213.0 | 2.16× † | 2.01× † |
| nbody | experimental-simd | **C** | 10 | 134.4 | 130.9 | 140.7 | 0.97× † | 1.05× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 29.3 | 34.0 | 33.9 | 39.7 | 35.0 | – | – | 1.16× | 1.16× | 1.36× | 1.19× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 97.2 | 148.7 | 148.3 | 159.3 | 149.1 | – | – | 1.53× | 1.53× | 1.64× | 1.53× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 128.3 | 133.2 | 135.9 | 245.5 | 126.8 | – | – | 1.04× † | 1.06× † | 1.91× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 8.4 | 9.3 | 8.9 | 12.6 | 9.0 | – | – | 1.11× | 1.06× | 1.49× | 1.07× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 141.0 | 135.6 | – | – | 140.7 | – | – | 0.96× † | – | – | 1.00× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Lyren** | 10 | 127.4 | 131.4 | – | – | 129.4 | – | – | 1.03× † | – | – | 1.02× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 9 | 147.5 | 134.4 | – | – | 133.5 | – | – | 0.91× † | – | – | 0.90× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 173.0 | 184.3 | – | – | 169.8 | – | – | 1.07× † | – | – | 0.98× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 60.1 | – | 108.6 | – | – | – | – | – | 1.81× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 49.7 | – | 153.3 | – | – | – | – | – | 3.09× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 61.8 | – | 165.6 | – | – | – | – | – | 2.68× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 83.2 | – | 170.7 | – | – | – | – | – | 2.05× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 105.8 | – | 341.4 | – | – | – | – | – | 3.23× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 14.5 | – | 73.7 | – | – | – | – | – | 5.07× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 8.3 | – | 8.1 | – | – | – | – | – | 0.98× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 73.4 | – | 81.3 | – | – | – | – | – | 1.11× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.3 | – | 5.3 | – | – | – | – | – | 1.23× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Lyren** | 10 | 5.2 | – | 5.8 | – | – | – | – | – | 1.11× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.1 | – | 1.2 | – | – | – | – | – | 1.09× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 8.1 | – | 7.5 | – | – | – | – | – | 0.92× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 9.2 | – | 8.4 | – | – | – | – | – | 0.91× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 35.3 | – | – | – | 22.0 | 30.0 | – | – | – | – | 0.62× † | 0.85× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 246.7 | 482.3 | – | – | 121.6 | – | – | 1.95× † | – | – | 0.49× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 83.5 | 313.6 | – | – | 53.4 | – | – | 3.76× † | – | – | 0.64× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 13.9 | – | 50.7 | 148.8 | – | – | 67.3 | – | 3.66× † | 10.73× † | – | – | 4.85× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 9.2 | – | 25.1 | 103.1 | – | – | 37.0 | – | 2.74× † | 11.24× † | – | – | 4.03× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 17.5 | – | 56.2 | 184.6 | – | – | 73.6 | – | 3.21× † | 10.54× † | – | – | 4.20× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 7.8 | – | 28.9 | 89.5 | – | – | 37.7 | – | 3.71× † | 11.47× † | – | – | 4.83× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, image, toml on Apple M5 Max (Virtual); compile-time, smhasher3-hash, csv, bvr41, float-url on Apple M5 Pro (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 54.3 | 139.2 | 68.4 | 2.57× † | 1.26× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 131.3 | 120.7 | 117.1 | 0.92× | 0.89× |
| mandelbrot | strict-1to1-ieee754 | **Blood** | 8 | 452.4 | 431.4 | 430.5 | 0.95× | 0.95× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 148.1 | 180.1 | 144.0 | 1.22× | 0.97× |
| nbody | strict-1to1-soa | **Blood** | 10 | 128.8 | 110.3 | 95.3 | 0.86× | 0.74× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 97.6 | 120.7 | 117.1 | 1.24× † | 1.20× † |
| mandelbrot | experimental-tuned | **Lyren** | 8 | 340.3 | 431.4 | 430.5 | 1.27× † | 1.26× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 59.5 | 180.1 | 144.0 | 3.03× † | 2.42× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 47.2 | 180.1 | 144.0 | 3.81× † | 3.05× † |
| nbody | experimental-simd | **Blood** | 10 | 99.4 | 110.3 | 95.3 | 1.11× † | 0.96× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 30.3 | 31.9 | 35.9 | 38.3 | 32.6 | – | – | 1.05× | 1.19× | 1.27× | 1.08× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 89.0 | 162.8 | 135.1 | 167.1 | 135.8 | – | – | 1.83× | 1.52× | 1.88× | 1.53× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 96.6 | 113.8 | 100.0 | 152.1 | 144.6 | – | – | 1.18× † | 1.04× † | 1.57× † | 1.50× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 13.8 | 15.2 | 15.0 | 20.0 | 14.8 | – | – | 1.10× | 1.08× | 1.45× | 1.07× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 165.0 | 156.4 | – | – | 161.3 | – | – | 0.95× † | – | – | 0.98× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 154.6 | 148.3 | – | – | 148.9 | – | – | 0.96× † | – | – | 0.96× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 160.7 | 140.3 | – | – | 140.0 | – | – | 0.87× † | – | – | 0.87× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **C** | 5 | 145.1 | 136.6 | – | – | 138.5 | – | – | 0.94× † | – | – | 0.95× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 62.1 | – | 124.7 | – | – | – | – | – | 2.01× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 48.6 | – | 178.6 | – | – | – | – | – | 3.68× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 62.5 | – | 225.2 | – | – | – | – | – | 3.61× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 77.3 | – | 205.3 | – | – | – | – | – | 2.66× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 100.2 | – | 303.7 | – | – | – | – | – | 3.03× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 13.7 | – | 74.0 | – | – | – | – | – | 5.41× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 6.7 | – | 6.6 | – | – | – | – | – | 0.99× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 70.3 | – | 57.0 | – | – | – | – | – | 0.81× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 5.0 | – | 5.4 | – | – | – | – | – | 1.08× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Lyren** | 10 | 7.9 | – | 8.3 | – | – | – | – | – | 1.06× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 2.2 | – | 2.5 | – | – | – | – | – | 1.16× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 10.7 | – | 13.1 | – | – | – | – | – | 1.23× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 13.6 | – | 13.6 | – | – | – | – | – | 1.00× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 33.1 | – | – | – | 21.6 | 29.8 | – | – | – | – | 0.65× † | 0.90× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 256.0 | 456.1 | – | – | 133.3 | – | – | 1.78× † | – | – | 0.52× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 76.2 | 126.1 | – | – | 58.2 | – | – | 1.66× † | – | – | 0.76× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 15.3 | – | 42.1 | 127.7 | – | – | 55.3 | – | 2.75× † | 8.34× † | – | – | 3.61× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 9.5 | – | 21.2 | 87.7 | – | – | 31.3 | – | 2.24× † | 9.26× † | – | – | 3.31× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 17.6 | – | 34.4 | 138.1 | – | – | 47.2 | – | 1.95× † | 7.85× † | – | – | 2.68× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 9.2 | – | 24.5 | 73.6 | – | – | 32.5 | – | 2.67× † | 8.01× † | – | – | 3.54× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.60× | – | AMD EPYC | 1.99× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.18× | – | AMD EPYC | 1.22× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.13× | – | AMD EPYC | 1.06× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.66× | – | AMD EPYC | 2.48× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 2.76× | – | AMD EPYC | 2.91× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.67× | – | AMD EPYC | 1.76× | – | Apple M5 Pro (Virtual) |
| compile-time | mandelbrot | 1.75× | – | AMD EPYC | 1.40× | – | Apple M5 Pro (Virtual) |
| compile-time | nbody | 3.91× | – | AMD EPYC | 4.08× | – | Apple M5 Pro (Virtual) |
| compile-time | sieve | 3.24× | – | AMD EPYC | 2.87× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 16b | 3.26× | – | AMD EPYC | 3.53× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 4.15× | – | AMD EPYC | 3.97× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 9.26× | – | AMD EPYC | 9.21× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 15.55× | – | AMD EPYC | 20.90× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 5.44× | – | AMD EPYC | 3.36× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 7.46× | – | AMD EPYC | 6.20× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 5.55× | – | AMD EPYC | 6.40× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.62× | – | AMD EPYC | 4.34× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.60× | – | AMD EPYC | 5.11× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 6.76× | – | AMD EPYC | 7.36× | – | Apple M5 Pro (Virtual) |
| bvr41 | hashmap | 1.95× | – | AMD EPYC | 3.06× | – | Apple M5 Pro (Virtual) |
| bvr41 | heapsort | 1.65× | – | AMD EPYC | 1.90× | – | Apple M5 Pro (Virtual) |
| bvr41 | map_u64_lookup | 1.79× | – | AMD EPYC | 1.66× | – | Apple M5 Pro (Virtual) |
| bvr41 | str_split_lines | 4.75× | – | AMD EPYC | 1.54× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_index_write | 1.59× | – | AMD EPYC | 1.53× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_push_pop | 2.39× | – | AMD EPYC | 2.71× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_sum_i64 | 2.34× | – | AMD EPYC | 2.20× | – | Apple M5 Pro (Virtual) |
| float-url | float-parse | 2.88× | – | AMD EPYC | 2.68× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 3.74× | – | AMD EPYC | 3.76× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 6.07× | – | AMD EPYC | 6.64× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 2.45× | – | AMD EPYC | 2.48× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 2.10× | – | AMD EPYC | 2.23× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 2.00× | – | AMD EPYC | 1.92× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 2.41× | – | AMD EPYC | 2.37× | – | Apple M5 Max (Virtual) |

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
