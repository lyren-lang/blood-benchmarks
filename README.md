# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52773729984) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/8766151b186f4765b3a49dc16b40607463e5d6cc)

Directional measurements on shared runners without a lock. Lyren [`4544fcb36`](https://github.com/ubugeeei-prod/lyren/commit/4544fcb36023b439b398d3370b682d7e0bfaccff9948657b930813ada8b54325). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 57.8 | 167.8 | 77.0 | 2.90× † | 1.33× † |
| fannkuch-redux | strict-1to1 | **Lyren** | 10 | 156.4 | 160.9 | 156.4 | 1.03× | 1.00× |
| mandelbrot | strict-1to1-ieee754 | **Blood** | 6 | 636.1 | 621.9 | 620.9 | 0.98× | 0.98× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 199.7 | 214.2 | 196.7 | 1.07× | 0.99× |
| nbody | strict-1to1-soa | **C** | 10 | 236.0 | 122.6 | 131.9 | 0.52× | 0.56× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 122.1 | 160.9 | 156.4 | 1.32× † | 1.28× † |
| mandelbrot | experimental-tuned | **Lyren** | 6 | 408.6 | 621.9 | 620.9 | 1.52× † | 1.52× † |
| spectral-norm | experimental-tuned | **Blood** | 10 | 197.9 | 214.2 | 196.7 | 1.08× † | 0.99× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 98.9 | 214.2 | 196.7 | 2.17× † | 1.99× † |
| nbody | experimental-simd | **C** | 10 | 125.4 | 122.6 | 131.9 | 0.98× † | 1.05× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 28.5 | 33.1 | 33.0 | 39.0 | 34.0 | – | – | 1.16× | 1.16× | 1.37× | 1.19× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 94.4 | 145.0 | 144.9 | 155.7 | 145.4 | – | – | 1.54× | 1.54× | 1.65× | 1.54× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 125.5 | 130.3 | 132.9 | 241.0 | 124.1 | – | – | 1.04× † | 1.06× † | 1.92× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 8.4 | 9.1 | 9.1 | 12.4 | 8.9 | – | – | 1.09× | 1.08× | 1.48× | 1.05× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 155.3 | 149.6 | – | – | 155.3 | – | – | 0.96× † | – | – | 1.00× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Lyren** | 10 | 140.0 | 144.3 | – | – | 142.6 | – | – | 1.03× † | – | – | 1.02× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 161.9 | 147.2 | – | – | 146.8 | – | – | 0.91× † | – | – | 0.91× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 259.4 | 249.9 | – | – | 230.0 | – | – | 0.96× † | – | – | 0.89× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 65.3 | – | 115.4 | – | – | – | – | – | 1.77× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 53.9 | – | 160.7 | – | – | – | – | – | 2.98× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 66.1 | – | 172.1 | – | – | – | – | – | 2.60× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 88.4 | – | 180.5 | – | – | – | – | – | 2.04× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 116.3 | – | 359.2 | – | – | – | – | – | 3.09× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 14.1 | – | 71.5 | – | – | – | – | – | 5.07× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 8.4 | – | 8.3 | – | – | – | – | – | 0.99× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 70.1 | – | 78.7 | – | – | – | – | – | 1.12× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.6 | – | 5.3 | – | – | – | – | – | 1.17× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 5.9 | – | 5.8 | – | – | – | – | – | 0.99× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.1 | – | 1.2 | – | – | – | – | – | 1.08× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 7.9 | – | 7.8 | – | – | – | – | – | 0.99× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 9.3 | – | 8.6 | – | – | – | – | – | 0.92× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 40.5 | – | – | – | 22.9 | 32.5 | – | – | – | – | 0.56× † | 0.80× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 277.7 | 529.5 | – | – | 135.4 | – | – | 1.91× † | – | – | 0.49× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 89.3 | 350.0 | – | – | 60.8 | – | – | 3.92× † | – | – | 0.68× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.1 | – | 53.9 | 181.2 | – | – | 71.6 | – | 2.82× † | 9.49× † | – | – | 3.75× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.0 | – | 26.2 | 124.0 | – | – | 39.1 | – | 2.40× † | 11.32× † | – | – | 3.57× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 19.3 | – | 62.0 | 219.8 | – | – | 80.6 | – | 3.21× † | 11.39× † | – | – | 4.18× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 10.7 | – | 30.3 | 106.4 | – | – | 40.2 | – | 2.83× † | 9.96× † | – | – | 3.77× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url, image, toml on Apple M5 Pro (Virtual); compile-time, bvr41 on Apple M5 Max (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 56.9 | 142.6 | 70.9 | 2.51× † | 1.25× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 136.7 | 126.4 | 123.0 | 0.92× | 0.90× |
| mandelbrot | strict-1to1-ieee754 | **C** | 7 | 467.1 | 447.0 | 447.2 | 0.96× | 0.96× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 155.1 | 190.3 | 151.0 | 1.23× | 0.97× |
| nbody | strict-1to1-soa | **Blood** | 10 | 154.2 | 111.5 | 95.9 | 0.72× | 0.62× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 102.7 | 126.4 | 123.0 | 1.23× † | 1.20× † |
| mandelbrot | experimental-tuned | **Lyren** | 7 | 344.4 | 447.0 | 447.2 | 1.30× † | 1.30× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 59.9 | 190.3 | 151.0 | 3.18× † | 2.52× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 47.4 | 190.3 | 151.0 | 4.01× † | 3.18× † |
| nbody | experimental-simd | **Blood** | 10 | 103.4 | 111.5 | 95.9 | 1.08× † | 0.93× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 28.3 | 29.4 | 33.2 | 36.2 | 30.5 | – | – | 1.04× | 1.17× | 1.28× | 1.08× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 87.6 | 156.5 | 130.7 | 161.1 | 130.5 | – | – | 1.79× | 1.49× | 1.84× | 1.49× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 94.6 | 109.9 | 98.0 | 148.6 | 141.3 | – | – | 1.16× † | 1.04× † | 1.57× † | 1.49× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 12.1 | 12.3 | 12.7 | 17.2 | 12.6 | – | – | 1.02× | 1.05× | 1.42× | 1.04× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 164.5 | 157.1 | – | – | 161.2 | – | – | 0.95× † | – | – | 0.98× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 154.8 | 149.7 | – | – | 150.0 | – | – | 0.97× † | – | – | 0.97× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **C** | 8 | 161.5 | 140.2 | – | – | 140.2 | – | – | 0.87× † | – | – | 0.87× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **C** | 5 | 165.3 | 140.1 | – | – | 141.0 | – | – | 0.85× † | – | – | 0.85× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 57.5 | – | 123.2 | – | – | – | – | – | 2.14× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 47.9 | – | 177.5 | – | – | – | – | – | 3.70× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 63.5 | – | 229.5 | – | – | – | – | – | 3.61× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 76.7 | – | 202.9 | – | – | – | – | – | 2.64× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 98.3 | – | 304.3 | – | – | – | – | – | 3.10× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 12.7 | – | 69.1 | – | – | – | – | – | 5.44× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 7.8 | – | 7.3 | – | – | – | – | – | 0.95× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 64.9 | – | 52.2 | – | – | – | – | – | 0.80× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Rust** | 10 | 5.6 | – | 5.5 | – | – | – | – | – | 1.00× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 7.7 | – | 7.5 | – | – | – | – | – | 0.98× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.9 | – | 2.2 | – | – | – | – | – | 1.18× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 8.2 | – | 9.8 | – | – | – | – | – | 1.19× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 7.4 | – | 7.3 | – | – | – | – | – | 0.99× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 36.0 | – | – | – | 21.7 | 29.7 | – | – | – | – | 0.60× † | 0.83× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 263.9 | 459.5 | – | – | 129.4 | – | – | 1.74× † | – | – | 0.49× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 75.6 | 131.5 | – | – | 59.0 | – | – | 1.74× † | – | – | 0.78× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.5 | – | 43.6 | 128.5 | – | – | 57.2 | – | 2.24× † | 6.60× † | – | – | 2.94× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.1 | – | 22.0 | 88.9 | – | – | 32.2 | – | 1.98× † | 7.98× † | – | – | 2.89× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 18.7 | – | 36.2 | 144.9 | – | – | 50.1 | – | 1.94× † | 7.74× † | – | – | 2.68× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.9 | – | 25.1 | 73.8 | – | – | 33.4 | – | 2.10× † | 6.18× † | – | – | 2.80× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.60× | – | AMD EPYC | 1.95× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.19× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.11× | – | AMD EPYC | 1.05× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.59× | – | AMD EPYC | 2.41× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 2.17× | – | AMD EPYC | 2.45× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.68× | – | AMD EPYC | 1.77× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.76× | – | AMD EPYC | 1.38× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 3.90× | – | AMD EPYC | 4.10× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.18× | – | AMD EPYC | 2.86× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 3.23× | – | AMD EPYC | 3.53× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 4.12× | – | AMD EPYC | 3.97× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 9.19× | – | AMD EPYC | 9.15× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 11.29× | – | AMD EPYC | 18.42× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 5.44× | – | AMD EPYC | 3.54× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 7.45× | – | AMD EPYC | 6.22× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 5.58× | – | AMD EPYC | 6.30× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.74× | – | AMD EPYC | 4.40× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.53× | – | AMD EPYC | 5.18× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 6.78× | – | AMD EPYC | 7.44× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.88× | – | AMD EPYC | 2.65× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.67× | – | AMD EPYC | 1.93× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.71× | – | AMD EPYC | 1.62× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.12× | – | AMD EPYC | 1.46× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.53× | – | AMD EPYC | 1.59× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.39× | – | AMD EPYC | 2.88× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.25× | – | AMD EPYC | 2.68× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 2.72× | – | AMD EPYC | 2.47× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 3.60× | – | AMD EPYC | 3.64× | – | Apple M5 Pro (Virtual) |
| image | dec_ui_4k_png | 6.19× | – | AMD EPYC | 6.73× | – | Apple M5 Pro (Virtual) |
| toml | parse_locks_batch_5x | 1.91× | – | AMD EPYC | 1.99× | – | Apple M5 Pro (Virtual) |
| toml | parse_manifests_batch_20x | 1.90× | – | AMD EPYC | 1.94× | – | Apple M5 Pro (Virtual) |
| toml | parse_rich_config_1x | 1.95× | – | AMD EPYC | 1.78× | – | Apple M5 Pro (Virtual) |
| toml | parse_zed_lock_10x | 1.89× | – | AMD EPYC | 1.86× | – | Apple M5 Pro (Virtual) |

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
