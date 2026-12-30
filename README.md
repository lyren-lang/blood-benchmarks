# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52719665745) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/32b596985cb6b18065324582aeb8a9d85b9c29e0)

Directional measurements on shared runners without a lock. Lyren [`8b14ffd94`](https://github.com/ubugeeei-prod/lyren/commit/8b14ffd94daff9574b0fb014f6307aa80cded63cfa8111490624da59d3aa825b). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 78.3 | 172.2 | 80.0 | 2.20× † | 1.02× † |
| fannkuch-redux | strict-1to1 | **Lyren** | 10 | 163.7 | 168.0 | 164.9 | 1.03× | 1.01× |
| mandelbrot | strict-1to1-ieee754 | **C** | 5 | 664.2 | 651.9 | 654.3 | 0.98× | 0.99× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 205.5 | 220.9 | 205.4 | 1.08× | 1.00× |
| nbody | strict-1to1-soa | **C** | 10 | 269.9 | 129.3 | 139.2 | 0.48× | 0.52× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 127.7 | 168.0 | 164.9 | 1.32× † | 1.29× † |
| mandelbrot | experimental-tuned | **Lyren** | 5 | 429.9 | 651.9 | 654.3 | 1.52× † | 1.52× † |
| spectral-norm | experimental-tuned | **Blood** | 10 | 206.1 | 220.9 | 205.4 | 1.07× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 104.0 | 220.9 | 205.4 | 2.12× † | 1.97× † |
| nbody | experimental-simd | **C** | 10 | 131.4 | 129.3 | 139.2 | 0.98× † | 1.06× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 32.2 | 37.2 | 37.7 | 43.8 | 38.2 | – | – | 1.15× | 1.17× | 1.36× | 1.18× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 105.1 | 161.6 | 161.3 | 173.4 | 161.8 | – | – | 1.54× | 1.53× | 1.65× | 1.54× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 139.1 | 144.7 | 147.5 | 269.1 | 138.1 | – | – | 1.04× † | 1.06× † | 1.93× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 9.1 | 9.8 | 9.6 | 13.5 | 9.6 | – | – | 1.08× | 1.06× | 1.49× | 1.05× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 201.6 | 148.6 | – | – | 155.8 | – | – | 0.74× † | – | – | 0.77× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Blood** | 10 | 187.8 | 143.5 | – | – | 141.7 | – | – | 0.76× † | – | – | 0.75× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 184.6 | 145.8 | – | – | 144.8 | – | – | 0.79× † | – | – | 0.78× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 242.1 | 245.0 | – | – | 229.1 | – | – | 1.01× † | – | – | 0.95× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 64.6 | – | 115.2 | – | – | – | – | – | 1.78× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 53.7 | – | 161.7 | – | – | – | – | – | 3.01× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 66.5 | – | 173.4 | – | – | – | – | – | 2.61× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 89.2 | – | 179.6 | – | – | – | – | – | 2.01× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 115.2 | – | 357.3 | – | – | – | – | – | 3.10× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 15.7 | – | 82.1 | – | – | – | – | – | 5.23× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 9.2 | – | 8.8 | – | – | – | – | – | 0.96× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 80.1 | – | 91.1 | – | – | – | – | – | 1.14× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.6 | – | 5.8 | – | – | – | – | – | 1.27× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 6.2 | – | 6.1 | – | – | – | – | – | 0.97× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.2 | – | 1.3 | – | – | – | – | – | 1.08× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 8.2 | – | 7.7 | – | – | – | – | – | 0.94× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 9.9 | – | 8.7 | – | – | – | – | – | 0.88× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 40.9 | – | – | – | 23.3 | 32.6 | – | – | – | – | 0.57× † | 0.80× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 296.4 | 483.6 | – | – | 121.7 | – | – | 1.63× † | – | – | 0.41× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 87.7 | 317.3 | – | – | 53.3 | – | – | 3.62× † | – | – | 0.61× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 17.8 | – | 51.6 | 148.5 | – | – | 67.4 | – | 2.90× † | 8.33× † | – | – | 3.78× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 10.3 | – | 25.8 | 103.2 | – | – | 37.0 | – | 2.51× † | 10.02× † | – | – | 3.60× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 17.9 | – | 55.7 | 184.0 | – | – | 71.2 | – | 3.11× † | 10.28× † | – | – | 3.98× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 10.0 | – | 28.7 | 83.4 | – | – | 37.5 | – | 2.88× † | 8.37× † | – | – | 3.76× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url, image, toml on Apple M5 Pro (Virtual); compile-time, bvr41 on Apple M5 Max (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Blood** | 10 | 86.9 | 146.4 | 71.3 | 1.68× † | 0.82× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 135.0 | 123.9 | 120.5 | 0.92× | 0.89× |
| mandelbrot | strict-1to1-ieee754 | **C** | 7 | 470.7 | 444.2 | 445.8 | 0.94× | 0.95× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 152.5 | 184.8 | 149.4 | 1.21× | 0.98× |
| nbody | strict-1to1-soa | **Blood** | 10 | 159.9 | 111.4 | 95.6 | 0.70× | 0.60× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 100.1 | 123.9 | 120.5 | 1.24× † | 1.20× † |
| mandelbrot | experimental-tuned | **Lyren** | 7 | 344.0 | 444.2 | 445.8 | 1.29× † | 1.30× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 59.8 | 184.8 | 149.4 | 3.09× † | 2.50× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 47.3 | 184.8 | 149.4 | 3.91× † | 3.16× † |
| nbody | experimental-simd | **Blood** | 10 | 103.1 | 111.4 | 95.6 | 1.08× † | 0.93× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 28.3 | 29.5 | 33.2 | 36.2 | 30.3 | – | – | 1.04× | 1.17× | 1.28× | 1.07× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 87.3 | 155.5 | 129.8 | 160.6 | 130.1 | – | – | 1.78× | 1.49× | 1.84× | 1.49× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 94.4 | 109.7 | 97.9 | 148.1 | 141.3 | – | – | 1.16× † | 1.04× † | 1.57× † | 1.50× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 11.8 | 12.5 | 12.4 | 17.4 | 13.0 | – | – | 1.05× | 1.05× | 1.47× | 1.09× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 165.5 | 147.8 | – | – | 152.1 | – | – | 0.89× † | – | – | 0.92× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 151.1 | 141.2 | – | – | 141.2 | – | – | 0.93× † | – | – | 0.94× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 162.5 | 136.2 | – | – | 135.8 | – | – | 0.84× † | – | – | 0.84× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 5 | 169.2 | 152.8 | – | – | 149.2 | – | – | 0.90× † | – | – | 0.88× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 57.9 | – | 120.6 | – | – | – | – | – | 2.08× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 44.6 | – | 176.1 | – | – | – | – | – | 3.95× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 66.0 | – | 225.0 | – | – | – | – | – | 3.41× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 77.7 | – | 201.1 | – | – | – | – | – | 2.59× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 99.7 | – | 302.5 | – | – | – | – | – | 3.04× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 12.3 | – | 68.7 | – | – | – | – | – | 5.58× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 5.7 | – | 5.7 | – | – | – | – | – | 0.99× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 64.5 | – | 51.8 | – | – | – | – | – | 0.80× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.3 | – | 4.7 | – | – | – | – | – | 1.09× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 7.1 | – | 7.0 | – | – | – | – | – | 0.99× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.8 | – | 2.2 | – | – | – | – | – | 1.22× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 7.8 | – | 8.6 | – | – | – | – | – | 1.11× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Lyren** | 10 | 5.4 | – | 5.4 | – | – | – | – | – | 1.00× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 37.5 | – | – | – | 22.8 | 30.5 | – | – | – | – | 0.61× † | 0.81× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 292.7 | 476.4 | – | – | 136.3 | – | – | 1.63× † | – | – | 0.47× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 87.7 | 137.6 | – | – | 64.2 | – | – | 1.57× † | – | – | 0.73× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.5 | – | 43.8 | 129.8 | – | – | 57.2 | – | 2.25× † | 6.67× † | – | – | 2.94× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 10.8 | – | 21.8 | 88.6 | – | – | 32.1 | – | 2.01× † | 8.20× † | – | – | 2.97× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 18.0 | – | 34.5 | 147.3 | – | – | 47.9 | – | 1.92× † | 8.20× † | – | – | 2.67× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.7 | – | 24.6 | 74.1 | – | – | 32.8 | – | 2.11× † | 6.35× † | – | – | 2.81× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.23× | – | AMD EPYC | 1.27× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.19× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.11× | – | AMD EPYC | 1.04× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.62× | – | AMD EPYC | 2.43× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 2.01× | – | AMD EPYC | 2.36× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.65× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.76× | – | AMD EPYC | 1.38× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 3.90× | – | AMD EPYC | 4.13× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.22× | – | AMD EPYC | 2.93× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.49× | – | AMD EPYC | 3.48× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.05× | – | AMD EPYC | 4.05× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 8.04× | – | AMD EPYC | 9.07× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 12.14× | – | AMD EPYC | 18.04× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 5.51× | – | AMD EPYC | 3.47× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 7.54× | – | AMD EPYC | 6.71× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 5.61× | – | AMD EPYC | 6.13× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.67× | – | AMD EPYC | 4.35× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.60× | – | AMD EPYC | 5.09× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 6.86× | – | AMD EPYC | 7.60× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.97× | – | AMD EPYC | 3.11× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.67× | – | AMD EPYC | 1.92× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.79× | – | AMD EPYC | 1.65× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.33× | – | AMD EPYC | 1.45× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.54× | – | AMD EPYC | 1.63× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.51× | – | AMD EPYC | 2.84× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.33× | – | AMD EPYC | 2.97× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 2.70× | – | AMD EPYC | 2.39× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 3.11× | – | AMD EPYC | 3.33× | – | Apple M5 Pro (Virtual) |
| image | dec_ui_4k_png | 5.80× | – | AMD EPYC | 5.88× | – | Apple M5 Pro (Virtual) |
| toml | parse_locks_batch_5x | 1.90× | – | AMD EPYC | 2.01× | – | Apple M5 Pro (Virtual) |
| toml | parse_manifests_batch_20x | 1.87× | – | AMD EPYC | 1.99× | – | Apple M5 Pro (Virtual) |
| toml | parse_rich_config_1x | 1.96× | – | AMD EPYC | 1.84× | – | Apple M5 Pro (Virtual) |
| toml | parse_zed_lock_10x | 1.88× | – | AMD EPYC | 1.88× | – | Apple M5 Pro (Virtual) |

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
