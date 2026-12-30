# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52761829829) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/f38c559baca36258a2f3cc4ae167f10659cab9ff)

Directional measurements on shared runners without a lock. Lyren [`8b14ffd94`](https://github.com/ubugeeei-prod/lyren/commit/8b14ffd94daff9574b0fb014f6307aa80cded63cfa8111490624da59d3aa825b). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 78.3 | 170.4 | 80.3 | 2.18× † | 1.03× † |
| fannkuch-redux | strict-1to1 | **Lyren** | 10 | 162.8 | 169.4 | 163.8 | 1.04× | 1.01× |
| mandelbrot | strict-1to1-ieee754 | **C** | 5 | 662.1 | 646.2 | 654.0 | 0.98× | 0.99× |
| spectral-norm | strict-1to1 | **Lyren** | 10 | 204.3 | 220.6 | 204.6 | 1.08× | 1.00× |
| nbody | strict-1to1-soa | **C** | 10 | 245.5 | 127.9 | 137.5 | 0.52× | 0.56× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 126.6 | 169.4 | 163.8 | 1.34× † | 1.29× † |
| mandelbrot | experimental-tuned | **Lyren** | 5 | 426.2 | 646.2 | 654.0 | 1.52× † | 1.53× † |
| spectral-norm | experimental-tuned | **Blood** | 10 | 204.8 | 220.6 | 204.6 | 1.08× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 103.4 | 220.6 | 204.6 | 2.13× † | 1.98× † |
| nbody | experimental-simd | **C** | 10 | 130.4 | 127.9 | 137.5 | 0.98× † | 1.05× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 32.4 | 37.1 | 37.3 | 44.0 | 37.8 | – | – | 1.15× | 1.15× | 1.36× | 1.17× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 105.4 | 161.9 | 161.8 | 173.7 | 162.1 | – | – | 1.54× | 1.54× | 1.65× | 1.54× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 138.7 | 144.1 | 147.0 | 268.4 | 137.4 | – | – | 1.04× † | 1.06× † | 1.94× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 9.0 | 9.9 | 9.6 | 13.6 | 9.4 | – | – | 1.09× | 1.07× | 1.51× | 1.04× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 215.0 | 161.9 | – | – | 168.3 | – | – | 0.75× † | – | – | 0.78× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Blood** | 10 | 203.5 | 156.0 | – | – | 153.5 | – | – | 0.77× † | – | – | 0.75× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 197.6 | 156.2 | – | – | 156.0 | – | – | 0.79× † | – | – | 0.79× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **Blood** | 4 | 236.4 | 255.1 | – | – | 223.3 | – | – | 1.08× † | – | – | 0.94× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 65.4 | – | 115.5 | – | – | – | – | – | 1.77× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 55.1 | – | 166.3 | – | – | – | – | – | 3.02× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 67.8 | – | 174.7 | – | – | – | – | – | 2.58× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 89.2 | – | 182.8 | – | – | – | – | – | 2.05× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 118.9 | – | 367.3 | – | – | – | – | – | 3.09× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 15.6 | – | 82.1 | – | – | – | – | – | 5.25× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 9.5 | – | 8.6 | – | – | – | – | – | 0.91× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 80.4 | – | 89.8 | – | – | – | – | – | 1.12× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.5 | – | 5.8 | – | – | – | – | – | 1.28× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 6.2 | – | 6.1 | – | – | – | – | – | 0.98× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.2 | – | 1.3 | – | – | – | – | – | 1.10× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 8.3 | – | 7.9 | – | – | – | – | – | 0.95× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 10.1 | – | 8.9 | – | – | – | – | – | 0.88× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 42.3 | – | – | – | 24.4 | 33.2 | – | – | – | – | 0.58× † | 0.79× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 283.3 | 537.3 | – | – | 138.0 | – | – | 1.90× † | – | – | 0.49× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 92.3 | 355.3 | – | – | 62.6 | – | – | 3.85× † | – | – | 0.68× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.2 | – | 54.3 | 182.6 | – | – | 72.2 | – | 2.83× † | 9.51× † | – | – | 3.76× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.1 | – | 26.5 | 125.4 | – | – | 39.0 | – | 2.38× † | 11.28× † | – | – | 3.51× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 19.2 | – | 60.7 | 218.6 | – | – | 81.4 | – | 3.16× † | 11.38× † | – | – | 4.24× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 10.9 | – | 30.3 | 106.6 | – | – | 40.4 | – | 2.79× † | 9.80× † | – | – | 3.71× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url on Apple M5 Pro (Virtual); compile-time, bvr41, image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Blood** | 10 | 87.1 | 146.0 | 70.3 | 1.68× † | 0.81× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 136.9 | 126.3 | 122.5 | 0.92× | 0.90× |
| mandelbrot | strict-1to1-ieee754 | **C** | 7 | 474.2 | 446.1 | 447.1 | 0.94× | 0.94× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 154.6 | 193.2 | 152.6 | 1.25× | 0.99× |
| nbody | strict-1to1-soa | **Blood** | 10 | 155.7 | 111.6 | 95.8 | 0.72× | 0.62× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 101.8 | 126.3 | 122.5 | 1.24× † | 1.20× † |
| mandelbrot | experimental-tuned | **Lyren** | 7 | 344.4 | 446.1 | 447.1 | 1.30× † | 1.30× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 60.7 | 193.2 | 152.6 | 3.18× † | 2.51× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 48.6 | 193.2 | 152.6 | 3.98× † | 3.14× † |
| nbody | experimental-simd | **Blood** | 10 | 103.4 | 111.6 | 95.8 | 1.08× † | 0.93× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 28.4 | 29.5 | 33.2 | 36.3 | 30.5 | – | – | 1.04× | 1.17× | 1.28× | 1.07× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 85.6 | 153.4 | 127.3 | 157.9 | 127.7 | – | – | 1.79× | 1.49× | 1.84× | 1.49× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 93.1 | 107.3 | 96.6 | 146.0 | 138.5 | – | – | 1.15× † | 1.04× † | 1.57× † | 1.49× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 12.2 | 12.5 | 12.5 | 17.4 | 12.6 | – | – | 1.02× | 1.02× | 1.43× | 1.03× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 165.1 | 148.2 | – | – | 152.3 | – | – | 0.90× † | – | – | 0.92× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 152.4 | 141.1 | – | – | 141.3 | – | – | 0.93× † | – | – | 0.93× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **C** | 8 | 162.8 | 137.1 | – | – | 137.2 | – | – | 0.84× † | – | – | 0.84× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **C** | 5 | 165.5 | 137.7 | – | – | 138.1 | – | – | 0.83× † | – | – | 0.83× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 56.7 | – | 122.3 | – | – | – | – | – | 2.16× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 45.9 | – | 176.4 | – | – | – | – | – | 3.84× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 63.2 | – | 227.0 | – | – | – | – | – | 3.59× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 75.1 | – | 198.8 | – | – | – | – | – | 2.65× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 97.9 | – | 297.8 | – | – | – | – | – | 3.04× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 12.7 | – | 69.4 | – | – | – | – | – | 5.48× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 6.1 | – | 6.0 | – | – | – | – | – | 0.99× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 65.0 | – | 52.4 | – | – | – | – | – | 0.81× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Lyren** | 10 | 4.9 | – | 5.1 | – | – | – | – | – | 1.03× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Rust** | 10 | 7.8 | – | 7.6 | – | – | – | – | – | 0.98× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 2.0 | – | 2.4 | – | – | – | – | – | 1.15× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Lyren** | 10 | 8.1 | – | 9.4 | – | – | – | – | – | 1.16× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Lyren** | 10 | 8.0 | – | 8.1 | – | – | – | – | – | 1.02× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 35.7 | – | – | – | 21.3 | 29.2 | – | – | – | – | 0.60× † | 0.82× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 9 | 262.9 | 450.2 | – | – | 129.6 | – | – | 1.71× † | – | – | 0.49× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 78.6 | 128.2 | – | – | 59.4 | – | – | 1.63× † | – | – | 0.76× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 18.7 | – | 41.8 | 126.3 | – | – | 54.6 | – | 2.24× † | 6.76× † | – | – | 2.93× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 10.3 | – | 21.0 | 87.6 | – | – | 30.9 | – | 2.04× † | 8.51× † | – | – | 3.00× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 17.6 | – | 36.8 | 143.7 | – | – | 51.2 | – | 2.09× † | 8.17× † | – | – | 2.91× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 10.6 | – | 23.5 | 71.7 | – | – | 31.4 | – | 2.21× † | 6.74× † | – | – | 2.95× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.22× | – | AMD EPYC | 1.27× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.19× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.11× | – | AMD EPYC | 1.04× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.62× | – | AMD EPYC | 2.43× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 2.18× | – | AMD EPYC | 2.43× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.65× | – | AMD EPYC | 1.74× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.76× | – | AMD EPYC | 1.38× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 3.90× | – | AMD EPYC | 4.13× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.22× | – | AMD EPYC | 2.85× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.52× | – | AMD EPYC | 3.49× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.04× | – | AMD EPYC | 4.03× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 8.07× | – | AMD EPYC | 9.05× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 13.11× | – | AMD EPYC | 18.34× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 5.54× | – | AMD EPYC | 3.49× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 7.64× | – | AMD EPYC | 6.38× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 5.61× | – | AMD EPYC | 6.24× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.76× | – | AMD EPYC | 4.46× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.50× | – | AMD EPYC | 5.15× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 6.89× | – | AMD EPYC | 7.45× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.92× | – | AMD EPYC | 2.99× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.65× | – | AMD EPYC | 1.91× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.80× | – | AMD EPYC | 1.64× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.33× | – | AMD EPYC | 1.43× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.56× | – | AMD EPYC | 1.53× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.48× | – | AMD EPYC | 2.84× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.22× | – | AMD EPYC | 2.56× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 2.70× | – | AMD EPYC | 2.47× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 3.58× | – | AMD EPYC | 3.56× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 6.09× | – | AMD EPYC | 6.25× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.93× | – | AMD EPYC | 2.00× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.87× | – | AMD EPYC | 2.01× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.97× | – | AMD EPYC | 1.86× | – | Apple M5 Max (Virtual) |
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
