# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52717716035) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/b02a4d50c2ae0f376e5a61c0a3f7949656098c1a)

Directional measurements on shared runners without a lock. Lyren [`578f06b46`](https://github.com/ubugeeei-prod/lyren/commit/578f06b4624975722b611fa46ccc88b012ccea7e853e34155321e84d0f4781f6). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 78.3 | 170.5 | 80.9 | 2.18× † | 1.03× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 162.7 | 168.4 | 162.7 | 1.04× | 1.00× |
| mandelbrot | strict-1to1-ieee754 | **C** | 5 | 661.0 | 647.1 | 649.5 | 0.98× | 0.98× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 204.8 | 220.4 | 204.5 | 1.08× | 1.00× |
| nbody | strict-1to1-soa | **C** | 10 | 266.6 | 127.9 | 137.1 | 0.48× | 0.51× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 126.7 | 168.4 | 162.7 | 1.33× † | 1.28× † |
| mandelbrot | experimental-tuned | **Lyren** | 5 | 427.4 | 647.1 | 649.5 | 1.51× † | 1.52× † |
| spectral-norm | experimental-tuned | **Blood** | 10 | 205.0 | 220.4 | 204.5 | 1.08× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 103.3 | 220.4 | 204.5 | 2.13× † | 1.98× † |
| nbody | experimental-simd | **C** | 10 | 130.3 | 127.9 | 137.1 | 0.98× † | 1.05× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 32.6 | 37.4 | 37.8 | 44.4 | 38.8 | – | – | 1.15× | 1.16× | 1.36× | 1.19× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 108.1 | 165.0 | 166.7 | 178.6 | 167.9 | – | – | 1.53× | 1.54× | 1.65× | 1.55× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 143.3 | 149.0 | 153.2 | 278.4 | 143.9 | – | – | 1.04× † | 1.07× † | 1.94× † | 1.00× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 9.1 | 9.6 | 9.6 | 13.4 | 9.5 | – | – | 1.06× | 1.06× | 1.48× | 1.05× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 183.8 | 136.4 | – | – | 141.6 | – | – | 0.74× † | – | – | 0.77× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Blood** | 10 | 172.2 | 131.5 | – | – | 130.2 | – | – | 0.76× † | – | – | 0.76× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 248.0 | 134.1 | – | – | 133.2 | – | – | 0.54× † | – | – | 0.54× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 303.7 | 233.8 | – | – | 223.9 | – | – | 0.77× † | – | – | 0.74× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 60.5 | – | 109.7 | – | – | – | – | – | 1.81× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 49.9 | – | 155.3 | – | – | – | – | – | 3.11× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 61.7 | – | 163.0 | – | – | – | – | – | 2.64× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 82.5 | – | 171.2 | – | – | – | – | – | 2.08× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 107.6 | – | 341.8 | – | – | – | – | – | 3.18× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 15.8 | – | 81.9 | – | – | – | – | – | 5.19× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 9.8 | – | 9.2 | – | – | – | – | – | 0.94× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 81.7 | – | 92.9 | – | – | – | – | – | 1.14× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.9 | – | 5.9 | – | – | – | – | – | 1.22× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 6.3 | – | 6.1 | – | – | – | – | – | 0.96× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.2 | – | 1.3 | – | – | – | – | – | 1.08× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 8.7 | – | 8.1 | – | – | – | – | – | 0.93× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 10.2 | – | 9.0 | – | – | – | – | – | 0.88× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 38.4 | – | – | – | 21.9 | 30.0 | – | – | – | – | 0.57× † | 0.78× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 330.5 | 541.2 | – | – | 138.7 | – | – | 1.64× † | – | – | 0.42× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 95.5 | 356.9 | – | – | 62.6 | – | – | 3.74× † | – | – | 0.66× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.6 | – | 55.3 | 185.4 | – | – | 73.6 | – | 2.82× † | 9.44× † | – | – | 3.75× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.3 | – | 27.1 | 128.6 | – | – | 39.9 | – | 2.40× † | 11.36× † | – | – | 3.52× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 19.5 | – | 61.9 | 218.0 | – | – | 81.0 | – | 3.18× † | 11.20× † | – | – | 4.16× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.0 | – | 31.2 | 109.4 | – | – | 41.5 | – | 2.83× † | 9.94× † | – | – | 3.77× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, image, toml on Apple M5 Pro (Virtual); compile-time, smhasher3-hash, csv, bvr41, float-url on Apple M5 Max (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Blood** | 10 | 86.8 | 144.3 | 70.2 | 1.66× † | 0.81× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 137.5 | 126.6 | 122.7 | 0.92× | 0.89× |
| mandelbrot | strict-1to1-ieee754 | **C** | 7 | 472.6 | 446.1 | 447.7 | 0.94× | 0.95× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 153.0 | 189.9 | 150.9 | 1.24× | 0.99× |
| nbody | strict-1to1-soa | **Blood** | 10 | 159.6 | 111.5 | 95.8 | 0.70× | 0.60× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 102.8 | 126.6 | 122.7 | 1.23× † | 1.19× † |
| mandelbrot | experimental-tuned | **Lyren** | 7 | 343.8 | 446.1 | 447.7 | 1.30× † | 1.30× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 60.4 | 189.9 | 150.9 | 3.14× † | 2.50× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 47.6 | 189.9 | 150.9 | 3.99× † | 3.17× † |
| nbody | experimental-simd | **Blood** | 10 | 103.3 | 111.5 | 95.8 | 1.08× † | 0.93× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 28.3 | 29.4 | 33.1 | 36.1 | 30.1 | – | – | 1.04× | 1.17× | 1.28× | 1.07× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 87.3 | 156.5 | 130.2 | 161.6 | 130.5 | – | – | 1.79× | 1.49× | 1.85× | 1.49× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 94.5 | 109.7 | 97.9 | 148.3 | 141.1 | – | – | 1.16× † | 1.04× † | 1.57× † | 1.49× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 12.0 | 12.4 | 12.5 | 17.3 | 12.8 | – | – | 1.04× | 1.04× | 1.44× | 1.07× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 173.3 | 153.5 | – | – | 162.2 | – | – | 0.89× † | – | – | 0.94× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 151.5 | 140.4 | – | – | 141.0 | – | – | 0.93× † | – | – | 0.93× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 161.1 | 137.4 | – | – | 136.5 | – | – | 0.85× † | – | – | 0.85× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **C** | 5 | 164.0 | 135.1 | – | – | 135.4 | – | – | 0.82× † | – | – | 0.83× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 54.9 | – | 118.2 | – | – | – | – | – | 2.16× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 43.0 | – | 170.9 | – | – | – | – | – | 3.97× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 58.9 | – | 219.8 | – | – | – | – | – | 3.73× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 74.1 | – | 200.7 | – | – | – | – | – | 2.71× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 95.7 | – | 296.4 | – | – | – | – | – | 3.10× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 12.5 | – | 68.9 | – | – | – | – | – | 5.49× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 5.6 | – | 5.3 | – | – | – | – | – | 0.96× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 65.3 | – | 52.6 | – | – | – | – | – | 0.81× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.0 | – | 4.6 | – | – | – | – | – | 1.16× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 7.4 | – | 7.2 | – | – | – | – | – | 0.98× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.7 | – | 2.1 | – | – | – | – | – | 1.19× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 6.7 | – | 6.9 | – | – | – | – | – | 1.03× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 6.0 | – | 5.6 | – | – | – | – | – | 0.93× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 35.5 | – | – | – | 20.7 | 28.6 | – | – | – | – | 0.58× † | 0.81× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 287.4 | 455.2 | – | – | 132.7 | – | – | 1.58× † | – | – | 0.46× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 84.5 | 130.3 | – | – | 61.1 | – | – | 1.54× † | – | – | 0.72× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.6 | – | 43.5 | 130.1 | – | – | 56.9 | – | 2.22× † | 6.64× † | – | – | 2.90× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 10.8 | – | 21.8 | 88.5 | – | – | 32.1 | – | 2.01× † | 8.16× † | – | – | 2.96× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 17.3 | – | 34.4 | 144.0 | – | – | 49.9 | – | 1.98× † | 8.31× † | – | – | 2.88× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.4 | – | 24.2 | 73.0 | – | – | 32.4 | – | 2.12× † | 6.40× † | – | – | 2.84× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.22× | – | AMD EPYC | 1.28× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.19× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.11× | – | AMD EPYC | 1.04× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.62× | – | AMD EPYC | 2.42× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 2.00× | – | AMD EPYC | 2.37× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.67× | – | AMD EPYC | 1.77× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.76× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 3.91× | – | AMD EPYC | 4.13× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.23× | – | AMD EPYC | 2.93× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.50× | – | AMD EPYC | 3.40× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64b | 3.07× | – | AMD EPYC | 4.01× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 256b | 5.53× | – | AMD EPYC | 9.10× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64mib | 8.90× | – | AMD EPYC | 18.41× | – | Apple M5 Max (Virtual) |
| csv | heavy_escapes | 5.44× | – | AMD EPYC | 3.53× | – | Apple M5 Max (Virtual) |
| csv | mixed_quotes | 7.53× | – | AMD EPYC | 6.66× | – | Apple M5 Max (Virtual) |
| csv | plain_ascii | 5.52× | – | AMD EPYC | 6.56× | – | Apple M5 Max (Virtual) |
| csv | unicode_utf8 | 4.68× | – | AMD EPYC | 4.48× | – | Apple M5 Max (Virtual) |
| csv | wide_50col | 4.55× | – | AMD EPYC | 5.21× | – | Apple M5 Max (Virtual) |
| bvr41 | bitset_and | 6.87× | – | AMD EPYC | 7.49× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.91× | – | AMD EPYC | 3.13× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.66× | – | AMD EPYC | 1.92× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.71× | – | AMD EPYC | 1.70× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.31× | – | AMD EPYC | 1.48× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.54× | – | AMD EPYC | 1.65× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.41× | – | AMD EPYC | 2.85× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.22× | – | AMD EPYC | 2.83× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 2.67× | – | AMD EPYC | 2.46× | – | Apple M5 Max (Virtual) |
| image | dec_photo_4k_png | 3.08× | – | AMD EPYC | 3.35× | – | Apple M5 Pro (Virtual) |
| image | dec_ui_4k_png | 5.92× | – | AMD EPYC | 6.03× | – | Apple M5 Pro (Virtual) |
| toml | parse_locks_batch_5x | 1.89× | – | AMD EPYC | 1.99× | – | Apple M5 Pro (Virtual) |
| toml | parse_manifests_batch_20x | 1.89× | – | AMD EPYC | 1.99× | – | Apple M5 Pro (Virtual) |
| toml | parse_rich_config_1x | 2.01× | – | AMD EPYC | 1.89× | – | Apple M5 Pro (Virtual) |
| toml | parse_zed_lock_10x | 1.88× | – | AMD EPYC | 1.90× | – | Apple M5 Pro (Virtual) |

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
