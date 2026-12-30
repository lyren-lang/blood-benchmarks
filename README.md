# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52710187737) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/c8f1f3bd1f8e763b248d26fb8cba2dfd6024c03b)

Directional measurements on shared runners without a lock. Lyren [`a6a08f6a5`](https://github.com/ubugeeei-prod/lyren/commit/a6a08f6a5f8f058ec4b6af569c556b842f1d0859fc9afcd1a6b132939a99f8d9). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 79.7 | 171.4 | 80.7 | 2.15× † | 1.01× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 164.7 | 169.1 | 163.7 | 1.03× | 0.99× |
| mandelbrot | strict-1to1-ieee754 | **C** | 5 | 650.8 | 650.2 | 651.2 | 1.00× | 1.00× |
| spectral-norm | strict-1to1 | **Lyren** | 10 | 203.4 | 223.0 | 204.9 | 1.10× | 1.01× |
| nbody | strict-1to1-soa | **C** | 10 | 267.5 | 128.0 | 138.0 | 0.48× | 0.52× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 127.3 | 169.1 | 163.7 | 1.33× † | 1.29× † |
| mandelbrot | experimental-tuned | **Lyren** | 5 | 430.3 | 650.2 | 651.2 | 1.51× † | 1.51× † |
| spectral-norm | experimental-tuned | **Blood** | 10 | 205.4 | 223.0 | 204.9 | 1.09× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 103.8 | 223.0 | 204.9 | 2.15× † | 1.97× † |
| nbody | experimental-simd | **C** | 10 | 130.5 | 128.0 | 138.0 | 0.98× † | 1.06× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 32.1 | 37.2 | 37.7 | 43.8 | 38.0 | – | – | 1.16× | 1.17× | 1.36× | 1.18× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 105.3 | 161.6 | 161.6 | 173.5 | 161.9 | – | – | 1.53× | 1.53× | 1.65× | 1.54× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 140.9 | 146.2 | 149.0 | 272.0 | 139.2 | – | – | 1.04× † | 1.06× † | 1.93× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 8.9 | 9.7 | 9.5 | 13.3 | 9.4 | – | – | 1.09× | 1.07× | 1.50× | 1.06× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 161.9 | 140.4 | – | – | 145.8 | – | – | 0.87× † | – | – | 0.90× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Blood** | 10 | 162.9 | 134.8 | – | – | 133.4 | – | – | 0.83× † | – | – | 0.82× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 379.4 | 138.4 | – | – | 137.2 | – | – | 0.36× † | – | – | 0.36× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 4 | 733.7 | 225.3 | – | – | 213.9 | – | – | 0.31× † | – | – | 0.29× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 65.7 | – | 120.5 | – | – | – | – | – | 1.84× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 52.8 | – | 162.8 | – | – | – | – | – | 3.09× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 65.4 | – | 174.0 | – | – | – | – | – | 2.66× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 85.7 | – | 182.4 | – | – | – | – | – | 2.13× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 114.1 | – | 358.8 | – | – | – | – | – | 3.14× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 15.9 | – | 82.2 | – | – | – | – | – | 5.17× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 9.8 | – | 8.8 | – | – | – | – | – | 0.90× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 80.6 | – | 93.0 | – | – | – | – | – | 1.15× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.5 | – | 5.8 | – | – | – | – | – | 1.29× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 6.3 | – | 6.3 | – | – | – | – | – | 1.00× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.2 | – | 1.3 | – | – | – | – | – | 1.07× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 8.8 | – | 8.1 | – | – | – | – | – | 0.92× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 10.3 | – | 9.0 | – | – | – | – | – | 0.87× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 39.3 | – | – | – | 21.9 | 30.3 | – | – | – | – | 0.56× † | 0.77× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 391.0 | 489.0 | – | – | 123.4 | – | – | 1.25× † | – | – | 0.32× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 91.5 | 321.4 | – | – | 55.1 | – | – | 3.51× † | – | – | 0.60× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.1 | – | 51.2 | 151.2 | – | – | 68.3 | – | 2.69× † | 7.93× † | – | – | 3.58× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 10.6 | – | 25.2 | 103.8 | – | – | 37.4 | – | 2.39× † | 9.82× † | – | – | 3.53× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 18.2 | – | 56.4 | 191.1 | – | – | 73.8 | – | 3.09× † | 10.47× † | – | – | 4.04× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 10.7 | – | 28.7 | 86.3 | – | – | 38.1 | – | 2.67× † | 8.03× † | – | – | 3.55× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels on Apple M5 Pro (Virtual); compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Blood** | 10 | 87.8 | 145.4 | 71.9 | 1.66× † | 0.82× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 136.8 | 126.3 | 123.0 | 0.92× | 0.90× |
| mandelbrot | strict-1to1-ieee754 | **Blood** | 7 | 467.2 | 447.6 | 447.4 | 0.96× | 0.96× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 153.0 | 189.7 | 150.7 | 1.24× | 0.99× |
| nbody | strict-1to1-soa | **Blood** | 10 | 159.8 | 111.5 | 95.6 | 0.70× | 0.60× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 102.8 | 126.3 | 123.0 | 1.23× † | 1.20× † |
| mandelbrot | experimental-tuned | **Lyren** | 7 | 345.6 | 447.6 | 447.4 | 1.30× † | 1.29× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 60.0 | 189.7 | 150.7 | 3.16× † | 2.51× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 47.4 | 189.7 | 150.7 | 4.00× † | 3.18× † |
| nbody | experimental-simd | **Blood** | 10 | 103.3 | 111.5 | 95.6 | 1.08× † | 0.93× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 28.9 | 29.7 | 33.3 | 36.9 | 30.6 | – | – | 1.03× | 1.15× | 1.28× | 1.06× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 89.0 | 160.4 | 133.6 | 164.8 | 133.9 | – | – | 1.80× | 1.50× | 1.85× | 1.50× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 95.8 | 111.1 | 99.2 | 150.3 | 142.9 | – | – | 1.16× † | 1.04× † | 1.57× † | 1.49× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 12.4 | 12.8 | 13.0 | 17.7 | 12.9 | – | – | 1.03× | 1.05× | 1.43× | 1.04× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 162.9 | 147.6 | – | – | 152.0 | – | – | 0.91× † | – | – | 0.93× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 150.1 | 140.3 | – | – | 141.0 | – | – | 0.93× † | – | – | 0.94× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 161.3 | 134.0 | – | – | 133.9 | – | – | 0.83× † | – | – | 0.83× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 163.7 | 134.9 | – | – | 134.6 | – | – | 0.82× † | – | – | 0.82× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 56.8 | – | 120.9 | – | – | – | – | – | 2.13× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 45.6 | – | 172.0 | – | – | – | – | – | 3.77× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 60.7 | – | 219.7 | – | – | – | – | – | 3.62× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 74.5 | – | 199.0 | – | – | – | – | – | 2.67× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 96.1 | – | 294.8 | – | – | – | – | – | 3.07× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 12.8 | – | 69.3 | – | – | – | – | – | 5.39× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 5.6 | – | 5.4 | – | – | – | – | – | 0.97× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 66.0 | – | 53.5 | – | – | – | – | – | 0.81× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.6 | – | 5.1 | – | – | – | – | – | 1.12× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 7.6 | – | 7.5 | – | – | – | – | – | 0.99× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.9 | – | 2.2 | – | – | – | – | – | 1.16× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 6.8 | – | 7.5 | – | – | – | – | – | 1.10× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 6.8 | – | 6.1 | – | – | – | – | – | 0.90× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 34.7 | – | – | – | 20.3 | 28.1 | – | – | – | – | 0.59× † | 0.81× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 353.5 | 449.8 | – | – | 129.2 | – | – | 1.27× † | – | – | 0.37× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 82.2 | 127.5 | – | – | 58.2 | – | – | 1.55× † | – | – | 0.71× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.2 | – | 42.6 | 128.8 | – | – | 56.0 | – | 2.22× † | 6.70× † | – | – | 2.91× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 10.7 | – | 21.7 | 89.4 | – | – | 31.7 | – | 2.03× † | 8.39× † | – | – | 2.98× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 17.2 | – | 33.9 | 143.2 | – | – | 48.9 | – | 1.97× † | 8.34× † | – | – | 2.85× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.5 | – | 24.7 | 73.4 | – | – | 32.9 | – | 2.15× † | 6.38× † | – | – | 2.85× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.21× | – | AMD EPYC | 1.26× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.18× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.13× | – | AMD EPYC | 1.05× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.63× | – | AMD EPYC | 2.43× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 2.00× | – | AMD EPYC | 2.37× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.66× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.76× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 3.89× | – | AMD EPYC | 4.11× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.25× | – | AMD EPYC | 2.86× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.92× | – | AMD EPYC | 3.54× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64b | 3.31× | – | AMD EPYC | 4.07× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 256b | 3.69× | – | AMD EPYC | 9.13× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64mib | 3.78× | – | AMD EPYC | 18.45× | – | Apple M5 Max (Virtual) |
| csv | heavy_escapes | 5.17× | – | AMD EPYC | 3.57× | – | Apple M5 Max (Virtual) |
| csv | mixed_quotes | 7.29× | – | AMD EPYC | 6.45× | – | Apple M5 Max (Virtual) |
| csv | plain_ascii | 5.62× | – | AMD EPYC | 6.46× | – | Apple M5 Max (Virtual) |
| csv | unicode_utf8 | 4.73× | – | AMD EPYC | 4.47× | – | Apple M5 Max (Virtual) |
| csv | wide_50col | 4.54× | – | AMD EPYC | 5.21× | – | Apple M5 Max (Virtual) |
| bvr41 | bitset_and | 6.86× | – | AMD EPYC | 7.41× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.91× | – | AMD EPYC | 3.12× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.67× | – | AMD EPYC | 1.94× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.85× | – | AMD EPYC | 1.69× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.37× | – | AMD EPYC | 1.48× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.54× | – | AMD EPYC | 1.61× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.34× | – | AMD EPYC | 2.93× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.30× | – | AMD EPYC | 2.59× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 2.64× | – | AMD EPYC | 2.50× | – | Apple M5 Max (Virtual) |
| image | dec_photo_4k_png | 2.38× | – | AMD EPYC | 2.68× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 5.66× | – | AMD EPYC | 6.15× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.80× | – | AMD EPYC | 1.99× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.84× | – | AMD EPYC | 2.01× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.93× | – | AMD EPYC | 1.87× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.77× | – | AMD EPYC | 1.89× | – | Apple M5 Max (Virtual) |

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
