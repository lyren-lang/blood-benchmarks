# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52769299878) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/cab8e8b1cf344afb47031fd2cc5a2caf6872cceb)

Directional measurements on shared runners without a lock. Lyren [`883f0c2d1`](https://github.com/ubugeeei-prod/lyren/commit/883f0c2d14cf28cd501558ed2278f9643b6062a3209990ad2bfe6f66bf2f419e). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 72.1 | 158.2 | 74.1 | 2.19× † | 1.03× † |
| fannkuch-redux | strict-1to1 | **Lyren** | 10 | 147.7 | 153.3 | 148.9 | 1.04× | 1.01× |
| mandelbrot | strict-1to1-ieee754 | **C** | 6 | 601.9 | 588.0 | 589.5 | 0.98× | 0.98× |
| spectral-norm | strict-1to1 | **Lyren** | 10 | 185.5 | 203.0 | 186.8 | 1.09× | 1.01× |
| nbody | strict-1to1-soa | **C** | 10 | 241.8 | 117.0 | 125.9 | 0.48× | 0.52× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 115.5 | 153.3 | 148.9 | 1.33× † | 1.29× † |
| mandelbrot | experimental-tuned | **Lyren** | 6 | 388.9 | 588.0 | 589.5 | 1.51× † | 1.52× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 186.5 | 203.0 | 186.8 | 1.09× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 93.7 | 203.0 | 186.8 | 2.17× † | 1.99× † |
| nbody | experimental-simd | **C** | 10 | 119.2 | 117.0 | 125.9 | 0.98× † | 1.06× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 31.8 | 36.9 | 37.2 | 43.6 | 38.0 | – | – | 1.16× | 1.17× | 1.37× | 1.20× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 105.1 | 161.6 | 161.3 | 173.0 | 161.6 | – | – | 1.54× | 1.53× | 1.65× | 1.54× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 138.5 | 143.6 | 146.7 | 267.6 | 137.2 | – | – | 1.04× † | 1.06× † | 1.93× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 8.8 | 9.4 | 9.6 | 13.3 | 9.4 | – | – | 1.07× | 1.09× | 1.51× | 1.07× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 202.8 | 148.1 | – | – | 153.6 | – | – | 0.73× † | – | – | 0.76× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Blood** | 10 | 194.8 | 143.0 | – | – | 141.2 | – | – | 0.73× † | – | – | 0.72× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 271.1 | 145.2 | – | – | 144.7 | – | – | 0.54× † | – | – | 0.53× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 4 | 502.8 | 262.2 | – | – | 210.1 | – | – | 0.52× † | – | – | 0.42× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 82.6 | – | 115.2 | – | – | – | – | – | 1.40× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 66.1 | – | 160.7 | – | – | – | – | – | 2.43× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 87.8 | – | 169.6 | – | – | – | – | – | 1.93× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 98.4 | – | 178.6 | – | – | – | – | – | 1.82× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 130.7 | – | 355.3 | – | – | – | – | – | 2.72× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 15.6 | – | 81.6 | – | – | – | – | – | 5.24× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 9.1 | – | 8.5 | – | – | – | – | – | 0.94× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 79.5 | – | 92.1 | – | – | – | – | – | 1.16× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.6 | – | 5.7 | – | – | – | – | – | 1.23× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 6.2 | – | 6.1 | – | – | – | – | – | 0.99× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.2 | – | 1.3 | – | – | – | – | – | 1.08× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 8.3 | – | 8.0 | – | – | – | – | – | 0.96× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 10.3 | – | 8.6 | – | – | – | – | – | 0.83× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 47.9 | – | – | – | 23.3 | 32.6 | – | – | – | – | 0.49× † | 0.68× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 7 | 484.8 | 534.3 | – | – | 136.2 | – | – | 1.10× † | – | – | 0.28× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 181.5 | 352.8 | – | – | 63.4 | – | – | 1.94× † | – | – | 0.35× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.8 | – | 54.0 | 182.0 | – | – | 72.1 | – | 2.73× † | 9.21× † | – | – | 3.65× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 13.1 | – | 26.6 | 126.3 | – | – | 39.6 | – | 2.04× † | 9.67× † | – | – | 3.03× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 26.7 | – | 61.9 | 216.9 | – | – | 81.8 | – | 2.32× † | 8.13× † | – | – | 3.07× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.6 | – | 30.5 | 108.3 | – | – | 40.2 | – | 2.63× † | 9.35× † | – | – | 3.47× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M5 Pro (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Blood** | 10 | 86.0 | 147.0 | 71.8 | 1.71× † | 0.83× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 136.6 | 126.4 | 122.8 | 0.93× | 0.90× |
| mandelbrot | strict-1to1-ieee754 | **C** | 7 | 465.8 | 446.8 | 447.8 | 0.96× | 0.96× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 151.5 | 190.4 | 151.2 | 1.26× | 1.00× |
| nbody | strict-1to1-soa | **Blood** | 10 | 154.5 | 111.5 | 95.8 | 0.72× | 0.62× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 103.1 | 126.4 | 122.8 | 1.23× † | 1.19× † |
| mandelbrot | experimental-tuned | **Lyren** | 7 | 344.2 | 446.8 | 447.8 | 1.30× † | 1.30× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 59.9 | 190.4 | 151.2 | 3.18× † | 2.52× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 47.5 | 190.4 | 151.2 | 4.01× † | 3.18× † |
| nbody | experimental-simd | **Blood** | 10 | 103.3 | 111.5 | 95.8 | 1.08× † | 0.93× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 30.0 | 31.4 | 35.4 | 37.9 | 32.2 | – | – | 1.04× | 1.18× | 1.26× | 1.07× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 89.2 | 162.3 | 135.1 | 166.7 | 135.5 | – | – | 1.82× | 1.51× | 1.87× | 1.52× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 96.0 | 113.7 | 99.7 | 151.7 | 144.2 | – | – | 1.18× † | 1.04× † | 1.58× † | 1.50× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 13.1 | 13.4 | 13.9 | 17.9 | 13.6 | – | – | 1.02× | 1.06× | 1.37× | 1.04× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 183.0 | 155.7 | – | – | 159.7 | – | – | 0.85× † | – | – | 0.87× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 165.2 | 147.3 | – | – | 147.8 | – | – | 0.89× † | – | – | 0.89× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 230.8 | 139.8 | – | – | 139.6 | – | – | 0.61× † | – | – | 0.60× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 4 | 502.5 | 138.3 | – | – | 137.7 | – | – | 0.28× † | – | – | 0.27× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 77.9 | – | 119.6 | – | – | – | – | – | 1.54× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 66.6 | – | 172.8 | – | – | – | – | – | 2.59× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 90.9 | – | 224.7 | – | – | – | – | – | 2.47× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 90.7 | – | 200.8 | – | – | – | – | – | 2.21× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 139.6 | – | 299.0 | – | – | – | – | – | 2.14× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 13.2 | – | 73.1 | – | – | – | – | – | 5.55× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 6.1 | – | 6.0 | – | – | – | – | – | 0.98× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 68.5 | – | 54.7 | – | – | – | – | – | 0.80× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.6 | – | 5.2 | – | – | – | – | – | 1.13× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 7.5 | – | 7.3 | – | – | – | – | – | 0.98× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.9 | – | 2.3 | – | – | – | – | – | 1.20× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 7.9 | – | 8.9 | – | – | – | – | – | 1.13× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 7.4 | – | 6.5 | – | – | – | – | – | 0.88× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 47.1 | – | – | – | 22.1 | 30.1 | – | – | – | – | 0.47× † | 0.64× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 442.5 | 468.1 | – | – | 131.4 | – | – | 1.06× † | – | – | 0.30× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 157.9 | 131.6 | – | – | 59.5 | – | – | 0.83× † | – | – | 0.38× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 21.7 | – | 43.5 | 129.5 | – | – | 57.0 | – | 2.01× † | 5.98× † | – | – | 2.63× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 13.7 | – | 21.9 | 89.6 | – | – | 32.5 | – | 1.60× † | 6.56× † | – | – | 2.37× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 23.7 | – | 38.2 | 145.3 | – | – | 51.5 | – | 1.62× † | 6.14× † | – | – | 2.18× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 13.2 | – | 25.2 | 74.0 | – | – | 33.4 | – | 1.91× † | 5.62× † | – | – | 2.54× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.23× | – | AMD EPYC | 1.30× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.19× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.11× | – | AMD EPYC | 1.06× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.64× | – | AMD EPYC | 2.44× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 2.02× | – | AMD EPYC | 2.44× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.66× | – | AMD EPYC | 1.75× | – | Apple M5 Pro (Virtual) |
| compile-time | mandelbrot | 1.76× | – | AMD EPYC | 1.39× | – | Apple M5 Pro (Virtual) |
| compile-time | nbody | 3.89× | – | AMD EPYC | 4.11× | – | Apple M5 Pro (Virtual) |
| compile-time | sieve | 3.31× | – | AMD EPYC | 2.83× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 16b | 2.45× | – | AMD EPYC | 3.18× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 2.93× | – | AMD EPYC | 3.72× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 5.45× | – | AMD EPYC | 6.41× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 5.78× | – | AMD EPYC | 6.06× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 4.29× | – | AMD EPYC | 2.55× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 6.07× | – | AMD EPYC | 4.42× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 4.17× | – | AMD EPYC | 4.39× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.25× | – | AMD EPYC | 3.69× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 3.99× | – | AMD EPYC | 3.63× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 6.89× | – | AMD EPYC | 7.57× | – | Apple M5 Pro (Virtual) |
| bvr41 | hashmap | 1.85× | – | AMD EPYC | 3.16× | – | Apple M5 Pro (Virtual) |
| bvr41 | heapsort | 1.66× | – | AMD EPYC | 1.91× | – | Apple M5 Pro (Virtual) |
| bvr41 | map_u64_lookup | 1.76× | – | AMD EPYC | 1.66× | – | Apple M5 Pro (Virtual) |
| bvr41 | str_split_lines | 4.38× | – | AMD EPYC | 1.43× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_index_write | 1.55× | – | AMD EPYC | 1.61× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_push_pop | 2.45× | – | AMD EPYC | 2.77× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_sum_i64 | 2.18× | – | AMD EPYC | 2.63× | – | Apple M5 Pro (Virtual) |
| float-url | float-parse | 2.31× | – | AMD EPYC | 1.90× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 2.06× | – | AMD EPYC | 2.19× | – | Apple M5 Pro (Virtual) |
| image | dec_ui_4k_png | 3.07× | – | AMD EPYC | 3.21× | – | Apple M5 Pro (Virtual) |
| toml | parse_locks_batch_5x | 1.85× | – | AMD EPYC | 1.81× | – | Apple M5 Pro (Virtual) |
| toml | parse_manifests_batch_20x | 1.62× | – | AMD EPYC | 1.59× | – | Apple M5 Pro (Virtual) |
| toml | parse_rich_config_1x | 1.41× | – | AMD EPYC | 1.42× | – | Apple M5 Pro (Virtual) |
| toml | parse_zed_lock_10x | 1.75× | – | AMD EPYC | 1.69× | – | Apple M5 Pro (Virtual) |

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
