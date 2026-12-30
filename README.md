# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52797297245) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/94235068eddbfff3383d0a0a47d82c233a864e22)

Directional measurements on shared runners without a lock. Lyren [`893a624db`](https://github.com/ubugeeei-prod/lyren/commit/893a624db6a71f6f5d44baaac2c15b95cb7bbba38508d66ffb9dd69766cb3361). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 60.0 | 169.7 | 79.9 | 2.83× † | 1.33× † |
| fannkuch-redux | strict-1to1 | **Lyren** | 10 | 163.4 | 167.9 | 163.5 | 1.03× | 1.00× |
| mandelbrot | strict-1to1-ieee754 | **C** | 5 | 664.8 | 648.2 | 648.5 | 0.97× | 0.98× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 207.5 | 221.1 | 204.1 | 1.07× | 0.98× |
| nbody | strict-1to1-soa | **C** | 10 | 193.1 | 127.8 | 137.2 | 0.66× | 0.71× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 127.2 | 167.9 | 163.5 | 1.32× † | 1.28× † |
| mandelbrot | experimental-tuned | **Lyren** | 5 | 425.9 | 648.2 | 648.5 | 1.52× † | 1.52× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 204.1 | 221.1 | 204.1 | 1.08× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 102.0 | 221.1 | 204.1 | 2.17× † | 2.00× † |
| nbody | experimental-simd | **C** | 10 | 130.2 | 127.8 | 137.2 | 0.98× † | 1.05× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 28.9 | 33.8 | 34.2 | 39.6 | 34.4 | – | – | 1.17× | 1.18× | 1.37× | 1.19× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 96.4 | 146.6 | 146.1 | 157.6 | 146.5 | – | – | 1.52× | 1.52× | 1.63× | 1.52× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 127.5 | 132.8 | 135.7 | 244.6 | 126.1 | – | – | 1.04× † | 1.06× † | 1.92× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 8.4 | 9.2 | 9.2 | 12.5 | 9.1 | – | – | 1.10× | 1.10× | 1.49× | 1.08× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 155.9 | 150.8 | – | – | 155.7 | – | – | 0.97× † | – | – | 1.00× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Lyren** | 10 | 140.9 | 144.6 | – | – | 142.9 | – | – | 1.03× † | – | – | 1.01× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 162.4 | 146.7 | – | – | 146.4 | – | – | 0.90× † | – | – | 0.90× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Lyren** | 5 | 233.3 | 240.3 | – | – | 243.4 | – | – | 1.03× † | – | – | 1.04× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 65.6 | – | 114.4 | – | – | – | – | – | 1.74× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 53.7 | – | 163.1 | – | – | – | – | – | 3.04× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 66.3 | – | 167.9 | – | – | – | – | – | 2.53× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 88.8 | – | 180.7 | – | – | – | – | – | 2.04× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 115.5 | – | 360.7 | – | – | – | – | – | 3.12× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 14.3 | – | 73.0 | – | – | – | – | – | 5.09× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 8.1 | – | 8.1 | – | – | – | – | – | 0.99× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 71.2 | – | 82.5 | – | – | – | – | – | 1.16× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.6 | – | 5.3 | – | – | – | – | – | 1.17× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Lyren** | 10 | 5.2 | – | 5.8 | – | – | – | – | – | 1.10× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.1 | – | 1.2 | – | – | – | – | – | 1.07× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 7.8 | – | 7.7 | – | – | – | – | – | 0.99× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 9.3 | – | 8.4 | – | – | – | – | – | 0.90× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 39.3 | – | – | – | 23.6 | 32.8 | – | – | – | – | 0.60× † | 0.83× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 284.0 | 542.5 | – | – | 137.3 | – | – | 1.91× † | – | – | 0.48× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 91.6 | 361.1 | – | – | 63.0 | – | – | 3.94× † | – | – | 0.69× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 16.1 | – | 56.7 | 187.2 | – | – | 75.1 | – | 3.52× † | 11.63× † | – | – | 4.66× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 10.2 | – | 27.2 | 130.1 | – | – | 40.7 | – | 2.66× † | 12.73× † | – | – | 3.98× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 19.6 | – | 62.0 | 224.4 | – | – | 82.9 | – | 3.17× † | 11.48× † | – | – | 4.24× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 8.8 | – | 31.7 | 111.5 | – | – | 42.2 | – | 3.58× † | 12.62× † | – | – | 4.77× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 54.5 | 134.8 | 67.6 | 2.47× † | 1.24× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 137.6 | 125.6 | 122.9 | 0.91× | 0.89× |
| mandelbrot | strict-1to1-ieee754 | **C** | 8 | 441.8 | 422.4 | 424.7 | 0.96× | 0.96× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 146.5 | 180.7 | 143.0 | 1.23× | 0.98× |
| nbody | strict-1to1-soa | **Blood** | 10 | 126.9 | 107.7 | 94.2 | 0.85× | 0.74× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 98.8 | 125.6 | 122.9 | 1.27× † | 1.24× † |
| mandelbrot | experimental-tuned | **Lyren** | 8 | 330.4 | 422.4 | 424.7 | 1.28× † | 1.29× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 58.9 | 180.7 | 143.0 | 3.07× † | 2.43× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 46.7 | 180.7 | 143.0 | 3.87× † | 3.06× † |
| nbody | experimental-simd | **Blood** | 10 | 97.7 | 107.7 | 94.2 | 1.10× † | 0.96× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 28.1 | 29.4 | 33.1 | 35.8 | 30.1 | – | – | 1.04× | 1.18× | 1.27× | 1.07× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 87.6 | 157.4 | 131.2 | 162.5 | 131.4 | – | – | 1.80× | 1.50× | 1.86× | 1.50× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 94.8 | 110.0 | 98.0 | 149.2 | 142.6 | – | – | 1.16× † | 1.03× † | 1.57× † | 1.50× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 11.7 | 12.1 | 12.3 | 17.2 | 12.4 | – | – | 1.03× | 1.05× | 1.46× | 1.06× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 154.8 | 147.7 | – | – | 151.8 | – | – | 0.95× † | – | – | 0.98× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 146.2 | 140.8 | – | – | 141.4 | – | – | 0.96× † | – | – | 0.97× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 155.4 | 132.5 | – | – | 132.3 | – | – | 0.85× † | – | – | 0.85× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **C** | 5 | 146.0 | 135.3 | – | – | 138.2 | – | – | 0.93× † | – | – | 0.95× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 55.9 | – | 119.5 | – | – | – | – | – | 2.14× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 45.1 | – | 171.9 | – | – | – | – | – | 3.81× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 61.7 | – | 220.5 | – | – | – | – | – | 3.58× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 73.8 | – | 200.6 | – | – | – | – | – | 2.72× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 96.4 | – | 294.4 | – | – | – | – | – | 3.05× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 12.5 | – | 68.9 | – | – | – | – | – | 5.50× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Lyren** | 10 | 7.1 | – | 7.2 | – | – | – | – | – | 1.00× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 65.4 | – | 53.0 | – | – | – | – | – | 0.81× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 3.9 | – | 4.6 | – | – | – | – | – | 1.16× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Lyren** | 10 | 6.8 | – | 7.3 | – | – | – | – | – | 1.06× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 2.1 | – | 2.4 | – | – | – | – | – | 1.15× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 7.9 | – | 9.3 | – | – | – | – | – | 1.18× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Lyren** | 10 | 7.7 | – | 7.8 | – | – | – | – | – | 1.02× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 31.7 | – | – | – | 20.3 | 28.4 | – | – | – | – | 0.64× † | 0.90× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 249.4 | 456.3 | – | – | 134.8 | – | – | 1.83× † | – | – | 0.54× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 76.8 | 128.1 | – | – | 59.5 | – | – | 1.67× † | – | – | 0.78× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 15.9 | – | 42.7 | 129.9 | – | – | 56.0 | – | 2.69× † | 8.17× † | – | – | 3.52× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 9.7 | – | 21.6 | 88.7 | – | – | 31.8 | – | 2.23× † | 9.17× † | – | – | 3.28× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 17.5 | – | 35.2 | 149.0 | – | – | 50.6 | – | 2.01× † | 8.50× † | – | – | 2.89× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 9.4 | – | 24.5 | 73.5 | – | – | 32.9 | – | 2.60× † | 7.80× † | – | – | 3.49× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.59× | – | AMD EPYC | 1.94× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.18× | – | AMD EPYC | 1.18× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.10× | – | AMD EPYC | 1.07× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.57× | – | AMD EPYC | 2.49× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 2.75× | – | AMD EPYC | 2.93× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.69× | – | AMD EPYC | 1.77× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.75× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 3.91× | – | AMD EPYC | 4.09× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.21× | – | AMD EPYC | 2.91× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 3.26× | – | AMD EPYC | 3.64× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64b | 4.12× | – | AMD EPYC | 4.13× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 256b | 9.18× | – | AMD EPYC | 9.39× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64mib | 12.55× | – | AMD EPYC | 20.61× | – | Apple M5 Max (Virtual) |
| csv | heavy_escapes | 5.45× | – | AMD EPYC | 3.62× | – | Apple M5 Max (Virtual) |
| csv | mixed_quotes | 7.52× | – | AMD EPYC | 6.46× | – | Apple M5 Max (Virtual) |
| csv | plain_ascii | 5.61× | – | AMD EPYC | 6.35× | – | Apple M5 Max (Virtual) |
| csv | unicode_utf8 | 4.80× | – | AMD EPYC | 4.48× | – | Apple M5 Max (Virtual) |
| csv | wide_50col | 4.59× | – | AMD EPYC | 5.20× | – | Apple M5 Max (Virtual) |
| bvr41 | bitset_and | 6.81× | – | AMD EPYC | 7.52× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.94× | – | AMD EPYC | 2.75× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.68× | – | AMD EPYC | 1.93× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.73× | – | AMD EPYC | 1.70× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.66× | – | AMD EPYC | 1.60× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.58× | – | AMD EPYC | 1.53× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.40× | – | AMD EPYC | 2.72× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.31× | – | AMD EPYC | 2.70× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 2.82× | – | AMD EPYC | 2.74× | – | Apple M5 Max (Virtual) |
| image | dec_photo_4k_png | 3.62× | – | AMD EPYC | 3.85× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 6.21× | – | AMD EPYC | 6.57× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 2.41× | – | AMD EPYC | 2.42× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 2.11× | – | AMD EPYC | 2.20× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 2.01× | – | AMD EPYC | 1.90× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 2.40× | – | AMD EPYC | 2.31× | – | Apple M5 Max (Virtual) |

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
