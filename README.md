# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52695770381) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/722b7253bf4026a8632ca690d8b618559077170e)

Directional measurements on shared runners without a lock. Lyren [`80252d729`](https://github.com/ubugeeei-prod/lyren/commit/80252d7290277b59c15467cb517e1d1e242211a6551c5fb66897c3fe9693c956). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 77.8 | 172.0 | 80.7 | 2.21× † | 1.04× † |
| fannkuch-redux | strict-1to1 | **Lyren** | 10 | 166.8 | 173.0 | 168.1 | 1.04× | 1.01× |
| mandelbrot | strict-1to1-ieee754 | **C** | 5 | 651.9 | 649.7 | 652.8 | 1.00× | 1.00× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 206.7 | 223.2 | 206.6 | 1.08× | 1.00× |
| nbody | strict-1to1-soa | **C** | 10 | 268.7 | 128.9 | 139.7 | 0.48× | 0.52× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 129.6 | 173.0 | 168.1 | 1.34× † | 1.30× † |
| mandelbrot | experimental-tuned | **Lyren** | 5 | 428.9 | 649.7 | 652.8 | 1.51× † | 1.52× † |
| spectral-norm | experimental-tuned | **Blood** | 10 | 207.0 | 223.2 | 206.6 | 1.08× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 103.6 | 223.2 | 206.6 | 2.16× † | 2.00× † |
| nbody | experimental-simd | **C** | 10 | 139.6 | 128.9 | 139.7 | 0.92× † | 1.00× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 32.0 | 36.6 | 37.2 | 43.4 | 37.9 | – | – | 1.14× | 1.16× | 1.36× | 1.19× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 105.0 | 160.9 | 161.0 | 172.5 | 161.4 | – | – | 1.53× | 1.53× | 1.64× | 1.54× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 138.7 | 144.0 | 146.7 | 267.6 | 137.2 | – | – | 1.04× † | 1.06× † | 1.93× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 8.7 | 9.6 | 9.5 | 13.5 | 9.3 | – | – | 1.10× | 1.09× | 1.54× | 1.07× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 194.4 | 148.0 | – | – | 153.6 | – | – | 0.76× † | – | – | 0.79× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Blood** | 10 | 169.4 | 142.5 | – | – | 140.9 | – | – | 0.84× † | – | – | 0.83× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 286.0 | 144.7 | – | – | 144.1 | – | – | 0.51× † | – | – | 0.50× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 4 | 578.7 | 235.9 | – | – | 221.1 | – | – | 0.41× † | – | – | 0.38× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 63.2 | – | 113.8 | – | – | – | – | – | 1.80× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 52.3 | – | 159.3 | – | – | – | – | – | 3.05× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 65.7 | – | 172.8 | – | – | – | – | – | 2.63× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 90.4 | – | 176.7 | – | – | – | – | – | 1.96× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 114.7 | – | 353.1 | – | – | – | – | – | 3.08× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 18.4 | – | 82.1 | – | – | – | – | – | 4.46× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 9.7 | – | 8.9 | – | – | – | – | – | 0.91× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 78.8 | – | 91.7 | – | – | – | – | – | 1.16× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Rust** | 10 | 6.2 | – | 5.7 | – | – | – | – | – | 0.92× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Lyren** | 10 | 6.0 | – | 6.1 | – | – | – | – | – | 1.01× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.2 | – | 1.3 | – | – | – | – | – | 1.05× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 9.4 | – | 8.3 | – | – | – | – | – | 0.88× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 10.0 | – | 8.8 | – | – | – | – | – | 0.88× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 51.7 | – | – | – | 23.3 | 32.7 | – | – | – | – | 0.45× † | 0.63× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 424.4 | 528.4 | – | – | 136.1 | – | – | 1.25× † | – | – | 0.32× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 97.7 | 349.2 | – | – | 61.7 | – | – | 3.57× † | – | – | 0.63× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 18.9 | – | 54.1 | 179.3 | – | – | 72.1 | – | 2.85× † | 9.47× † | – | – | 3.81× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.2 | – | 26.3 | 125.6 | – | – | 38.9 | – | 2.35× † | 11.25× † | – | – | 3.49× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 18.9 | – | 61.5 | 217.0 | – | – | 80.0 | – | 3.26× † | 11.50× † | – | – | 4.24× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 10.8 | – | 30.2 | 105.1 | – | – | 40.2 | – | 2.81× † | 9.76× † | – | – | 3.74× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url on Apple M5 Pro (Virtual); image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Blood** | 10 | 86.1 | 140.6 | 70.0 | 1.63× † | 0.81× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 133.2 | 121.6 | 118.1 | 0.91× | 0.89× |
| mandelbrot | strict-1to1-ieee754 | **C** | 7 | 459.9 | 439.9 | 441.0 | 0.96× | 0.96× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 150.9 | 180.6 | 146.1 | 1.20× | 0.97× |
| nbody | strict-1to1-soa | **Blood** | 10 | 159.6 | 111.0 | 95.6 | 0.70× | 0.60× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 97.8 | 121.6 | 118.1 | 1.24× † | 1.21× † |
| mandelbrot | experimental-tuned | **Lyren** | 7 | 343.8 | 439.9 | 441.0 | 1.28× † | 1.28× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 59.5 | 180.6 | 146.1 | 3.04× † | 2.46× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 47.2 | 180.6 | 146.1 | 3.82× † | 3.09× † |
| nbody | experimental-simd | **Blood** | 10 | 96.9 | 111.0 | 95.6 | 1.15× † | 0.99× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 32.1 | 33.2 | 37.4 | 39.7 | 34.7 | – | – | 1.03× | 1.16× | 1.23× | 1.08× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 89.4 | 162.4 | 135.0 | 166.7 | 135.4 | – | – | 1.82× | 1.51× | 1.86× | 1.51× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 96.6 | 112.3 | 99.3 | 151.9 | 146.4 | – | – | 1.16× † | 1.03× † | 1.57× † | 1.52× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 13.3 | 14.3 | 14.5 | 18.8 | 14.4 | – | – | 1.08× | 1.09× | 1.41× | 1.08× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 205.9 | 155.4 | – | – | 159.8 | – | – | 0.75× † | – | – | 0.78× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 179.1 | 147.6 | – | – | 148.1 | – | – | 0.82× † | – | – | 0.83× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **C** | 8 | 292.0 | 139.9 | – | – | 140.2 | – | – | 0.48× † | – | – | 0.48× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **C** | 4 | 614.6 | 138.1 | – | – | 139.7 | – | – | 0.22× † | – | – | 0.23× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 59.7 | – | 124.7 | – | – | – | – | – | 2.09× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 47.2 | – | 178.5 | – | – | – | – | – | 3.78× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 64.7 | – | 229.7 | – | – | – | – | – | 3.55× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 77.6 | – | 202.8 | – | – | – | – | – | 2.61× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 98.8 | – | 300.8 | – | – | – | – | – | 3.05× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 14.4 | – | 72.5 | – | – | – | – | – | 5.02× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 8.1 | – | 6.6 | – | – | – | – | – | 0.81× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 76.6 | – | 55.0 | – | – | – | – | – | 0.72× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Rust** | 10 | 6.0 | – | 5.1 | – | – | – | – | – | 0.85× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Lyren** | 10 | 7.3 | – | 7.5 | – | – | – | – | – | 1.02× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 2.2 | – | 2.3 | – | – | – | – | – | 1.04× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 12.7 | – | 11.0 | – | – | – | – | – | 0.87× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 13.9 | – | 12.3 | – | – | – | – | – | 0.88× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 45.2 | – | – | – | 23.6 | 31.5 | – | – | – | – | 0.52× † | 0.70× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 344.9 | 450.0 | – | – | 129.2 | – | – | 1.30× † | – | – | 0.37× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 84.4 | 125.4 | – | – | 57.3 | – | – | 1.49× † | – | – | 0.68× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.2 | – | 42.9 | 128.9 | – | – | 56.1 | – | 2.23× † | 6.70× † | – | – | 2.92× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 10.6 | – | 21.6 | 89.6 | – | – | 32.1 | – | 2.04× † | 8.48× † | – | – | 3.04× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 17.1 | – | 33.8 | 141.9 | – | – | 49.9 | – | 1.98× † | 8.29× † | – | – | 2.92× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.0 | – | 24.5 | 73.7 | – | – | 32.6 | – | 2.24× † | 6.72× † | – | – | 2.97× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.25× | – | AMD EPYC | 1.26× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.19× | – | AMD EPYC | 1.20× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.13× | – | AMD EPYC | 1.06× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.62× | – | AMD EPYC | 2.44× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 2.01× | – | AMD EPYC | 2.35× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.65× | – | AMD EPYC | 1.72× | – | Apple M5 Pro (Virtual) |
| compile-time | mandelbrot | 1.75× | – | AMD EPYC | 1.39× | – | Apple M5 Pro (Virtual) |
| compile-time | nbody | 3.89× | – | AMD EPYC | 4.08× | – | Apple M5 Pro (Virtual) |
| compile-time | sieve | 3.31× | – | AMD EPYC | 2.98× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 16b | 2.55× | – | AMD EPYC | 2.82× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.36× | – | AMD EPYC | 3.44× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 5.14× | – | AMD EPYC | 5.05× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 5.02× | – | AMD EPYC | 4.94× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 5.58× | – | AMD EPYC | 3.46× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 7.66× | – | AMD EPYC | 6.32× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 5.60× | – | AMD EPYC | 6.29× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.59× | – | AMD EPYC | 4.37× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.62× | – | AMD EPYC | 5.17× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 5.85× | – | AMD EPYC | 6.86× | – | Apple M5 Pro (Virtual) |
| bvr41 | hashmap | 1.91× | – | AMD EPYC | 2.46× | – | Apple M5 Pro (Virtual) |
| bvr41 | heapsort | 1.68× | – | AMD EPYC | 1.71× | – | Apple M5 Pro (Virtual) |
| bvr41 | map_u64_lookup | 1.34× | – | AMD EPYC | 1.32× | – | Apple M5 Pro (Virtual) |
| bvr41 | str_split_lines | 4.46× | – | AMD EPYC | 1.51× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_index_write | 1.49× | – | AMD EPYC | 1.42× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_push_pop | 2.14× | – | AMD EPYC | 2.02× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_sum_i64 | 2.27× | – | AMD EPYC | 1.99× | – | Apple M5 Pro (Virtual) |
| float-url | float-parse | 2.13× | – | AMD EPYC | 2.01× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 2.35× | – | AMD EPYC | 2.74× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 5.64× | – | AMD EPYC | 5.94× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.92× | – | AMD EPYC | 2.00× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.87× | – | AMD EPYC | 2.02× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.98× | – | AMD EPYC | 1.91× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.87× | – | AMD EPYC | 1.98× | – | Apple M5 Max (Virtual) |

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
