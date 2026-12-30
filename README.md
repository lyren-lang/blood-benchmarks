# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52697645885) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/d7a7ef9c9e2323e0a28858d41597a83e019baef8)

Directional measurements on shared runners without a lock. Lyren [`a6a08f6a5`](https://github.com/ubugeeei-prod/lyren/commit/a6a08f6a5f8f058ec4b6af569c556b842f1d0859fc9afcd1a6b132939a99f8d9). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. `#1` names the lowest unrounded median among current implementations, ignoring the baseline; shared-runner results are indicative. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Lyren** | 10 | 79.1 | 171.7 | 80.1 | 2.17× † | 1.01× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 165.0 | 166.8 | 162.4 | 1.01× | 0.98× |
| mandelbrot | strict-1to1-ieee754 | **C** | 5 | 647.3 | 646.1 | 647.6 | 1.00× | 1.00× |
| spectral-norm | strict-1to1 | **Lyren** | 10 | 204.1 | 220.2 | 204.4 | 1.08× | 1.00× |
| nbody | strict-1to1-soa | **C** | 10 | 266.3 | 127.9 | 137.5 | 0.48× | 0.52× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 126.7 | 166.8 | 162.4 | 1.32× † | 1.28× † |
| mandelbrot | experimental-tuned | **Lyren** | 5 | 427.7 | 646.1 | 647.6 | 1.51× † | 1.51× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 203.9 | 220.2 | 204.4 | 1.08× † | 1.00× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 103.3 | 220.2 | 204.4 | 2.13× † | 1.98× † |
| nbody | experimental-simd | **C** | 10 | 130.4 | 127.9 | 137.5 | 0.98× † | 1.05× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 32.1 | 36.3 | 36.8 | 43.4 | 38.1 | – | – | 1.13× | 1.15× | 1.35× | 1.19× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 104.6 | 160.4 | 160.1 | 172.0 | 160.7 | – | – | 1.53× | 1.53× | 1.64× | 1.54× | – | – |
| compile-time | nbody | idiomatic-safe | **Blood** | 10 | 137.9 | 143.4 | 146.0 | 266.3 | 136.7 | – | – | 1.04× † | 1.06× † | 1.93× † | 0.99× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 8.9 | 9.5 | 9.4 | 13.4 | 9.2 | – | – | 1.06× | 1.06× | 1.50× | 1.03× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 170.6 | 148.3 | – | – | 154.0 | – | – | 0.87× † | – | – | 0.90× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **Blood** | 10 | 172.8 | 143.3 | – | – | 141.4 | – | – | 0.83× † | – | – | 0.82× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 7 | 404.2 | 145.4 | – | – | 144.7 | – | – | 0.36× † | – | – | 0.36× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **C** | 4 | 779.2 | 233.6 | – | – | 240.4 | – | – | 0.30× † | – | – | 0.31× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 64.6 | – | 114.0 | – | – | – | – | – | 1.76× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 52.9 | – | 158.6 | – | – | – | – | – | 3.00× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 65.9 | – | 171.0 | – | – | – | – | – | 2.59× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 88.1 | – | 176.5 | – | – | – | – | – | 2.00× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 115.8 | – | 355.6 | – | – | – | – | – | 3.07× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 18.4 | – | 81.2 | – | – | – | – | – | 4.42× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 9.4 | – | 8.6 | – | – | – | – | – | 0.92× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Lyren** | 10 | 80.3 | – | 90.2 | – | – | – | – | – | 1.12× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Rust** | 10 | 6.0 | – | 5.8 | – | – | – | – | – | 0.96× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Lyren** | 10 | 5.9 | – | 6.0 | – | – | – | – | – | 1.02× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 1.2 | – | 1.3 | – | – | – | – | – | 1.05× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 9.4 | – | 7.9 | – | – | – | – | – | 0.84× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 10.0 | – | 8.5 | – | – | – | – | – | 0.85× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 41.1 | – | – | – | 23.4 | 32.6 | – | – | – | – | 0.57× † | 0.79× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 418.4 | 528.4 | – | – | 134.6 | – | – | 1.26× † | – | – | 0.32× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 95.4 | 349.7 | – | – | 61.5 | – | – | 3.67× † | – | – | 0.64× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 20.1 | – | 53.5 | 178.4 | – | – | 71.3 | – | 2.66× † | 8.87× † | – | – | 3.54× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.3 | – | 26.3 | 124.2 | – | – | 38.7 | – | 2.32× † | 10.99× † | – | – | 3.43× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 19.0 | – | 60.7 | 214.4 | – | – | 80.2 | – | 3.19× † | 11.26× † | – | – | 4.21× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.2 | – | 30.1 | 106.7 | – | – | 39.7 | – | 2.69× † | 9.56× † | – | – | 3.56× |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url on Apple M5 Max (Virtual); compile-time, bvr41, image, toml on Apple M5 Pro (Virtual).

| Kernel | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | **Blood** | 10 | 86.7 | 144.8 | 69.0 | 1.67× † | 0.80× † |
| fannkuch-redux | strict-1to1 | **Blood** | 10 | 133.1 | 123.1 | 119.5 | 0.92× | 0.90× |
| mandelbrot | strict-1to1-ieee754 | **Blood** | 7 | 460.7 | 434.2 | 433.4 | 0.94× | 0.94× |
| spectral-norm | strict-1to1 | **Blood** | 10 | 150.9 | 180.3 | 145.1 | 1.19× | 0.96× |
| nbody | strict-1to1-soa | **Blood** | 10 | 159.6 | 110.9 | 95.6 | 0.69× | 0.60× |
| fannkuch-redux | experimental-tuned | **Lyren** | 10 | 99.0 | 123.1 | 119.5 | 1.24× † | 1.21× † |
| mandelbrot | experimental-tuned | **Lyren** | 7 | 341.6 | 434.2 | 433.4 | 1.27× † | 1.27× † |
| spectral-norm | experimental-tuned | **Lyren** | 10 | 59.9 | 180.3 | 145.1 | 3.01× † | 2.42× † |
| spectral-norm | experimental-simd | **Lyren** | 10 | 47.2 | 180.3 | 145.1 | 3.82× † | 3.07× † |
| nbody | experimental-simd | **Blood** | 10 | 103.2 | 110.9 | 95.6 | 1.07× † | 0.93× † |

| Suite | Program | Tier | #1 | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | Rust owned (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren | Rust owned ÷ Lyren |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | **Lyren** | 10 | 30.5 | 32.0 | 35.8 | 38.3 | 32.6 | – | – | 1.05× | 1.17× | 1.26× | 1.07× | – | – |
| compile-time | mandelbrot | idiomatic-safe | **Lyren** | 10 | 89.3 | 162.6 | 135.2 | 166.6 | 135.5 | – | – | 1.82× | 1.51× | 1.87× | 1.52× | – | – |
| compile-time | nbody | idiomatic-safe | **Lyren** | 10 | 96.5 | 112.5 | 99.7 | 152.0 | 146.5 | – | – | 1.17× † | 1.03× † | 1.58× † | 1.52× † | – | – |
| compile-time | sieve | idiomatic-safe | **Lyren** | 10 | 14.3 | 14.5 | 14.8 | 19.7 | 14.7 | – | – | 1.02× | 1.04× | 1.38× | 1.03× | – | – |
| smhasher3-hash | 16b | idiomatic-safe | **C** | 10 | 163.3 | 148.4 | – | – | 152.3 | – | – | 0.91× † | – | – | 0.93× † | – | – |
| smhasher3-hash | 64b | idiomatic-safe | **C** | 10 | 149.8 | 141.1 | – | – | 141.5 | – | – | 0.94× † | – | – | 0.95× † | – | – |
| smhasher3-hash | 256b | idiomatic-safe | **Blood** | 8 | 160.4 | 133.4 | – | – | 132.7 | – | – | 0.83× † | – | – | 0.83× † | – | – |
| smhasher3-hash | 64mib | idiomatic-safe | **C** | 5 | 165.0 | 136.5 | – | – | 136.7 | – | – | 0.83× † | – | – | 0.83× † | – | – |
| csv | heavy_escapes | safe-tuned | **Lyren** | 10 | 56.6 | – | 119.9 | – | – | – | – | – | 2.12× † | – | – | – | – |
| csv | mixed_quotes | safe-tuned | **Lyren** | 10 | 45.5 | – | 172.2 | – | – | – | – | – | 3.78× † | – | – | – | – |
| csv | plain_ascii | safe-tuned | **Lyren** | 10 | 62.0 | – | 220.3 | – | – | – | – | – | 3.55× † | – | – | – | – |
| csv | unicode_utf8 | safe-tuned | **Lyren** | 10 | 75.8 | – | 199.7 | – | – | – | – | – | 2.64× † | – | – | – | – |
| csv | wide_50col | safe-tuned | **Lyren** | 10 | 97.5 | – | 296.4 | – | – | – | – | – | 3.04× † | – | – | – | – |
| bvr41 | bitset_and | strict-1to1 | **Lyren** | 10 | 15.0 | – | 73.4 | – | – | – | – | – | 4.88× | – | – | – | – |
| bvr41 | hashmap | strict-1to1 | **Rust** | 10 | 7.7 | – | 5.7 | – | – | – | – | – | 0.74× | – | – | – | – |
| bvr41 | heapsort | strict-1to1 | **Rust** | 10 | 77.0 | – | 55.2 | – | – | – | – | – | 0.72× | – | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | **Rust** | 10 | 5.8 | – | 5.1 | – | – | – | – | – | 0.88× † | – | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | **Lyren** | 10 | 8.0 | – | 8.2 | – | – | – | – | – | 1.02× † | – | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | **Lyren** | 10 | 2.2 | – | 2.3 | – | – | – | – | – | 1.02× | – | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | **Rust** | 10 | 10.1 | – | 7.3 | – | – | – | – | – | 0.72× † | – | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | **Rust** | 10 | 9.0 | – | 7.1 | – | – | – | – | – | 0.80× | – | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | **Blood** | 10 | 35.5 | – | – | – | 20.9 | 28.8 | – | – | – | – | 0.59× † | 0.81× † | – |
| image | dec_photo_4k_png | idiomatic-safe | **Blood** | 8 | 358.6 | 465.6 | – | – | 131.3 | – | – | 1.30× † | – | – | 0.37× † | – | – |
| image | dec_ui_4k_png | idiomatic-safe | **Blood** | 10 | 81.2 | 128.9 | – | – | 57.3 | – | – | 1.59× † | – | – | 0.71× † | – | – |
| toml | parse_locks_batch_5x | idiomatic-safe | **Lyren** | 10 | 19.6 | – | 43.0 | 130.2 | – | – | 56.6 | – | 2.20× † | 6.64× † | – | – | 2.89× |
| toml | parse_manifests_batch_20x | idiomatic-safe | **Lyren** | 10 | 11.1 | – | 21.6 | 88.6 | – | – | 31.9 | – | 1.95× † | 7.99× † | – | – | 2.88× |
| toml | parse_rich_config_1x | idiomatic-safe | **Lyren** | 10 | 18.0 | – | 36.2 | 143.8 | – | – | 50.9 | – | 2.02× † | 8.01× † | – | – | 2.83× |
| toml | parse_zed_lock_10x | idiomatic-safe | **Lyren** | 10 | 11.6 | – | 24.7 | 73.4 | – | – | 32.9 | – | 2.12× † | 6.31× † | – | – | 2.82× |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.21× | – | AMD EPYC | 1.27× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.17× | – | AMD EPYC | 1.22× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.13× | – | AMD EPYC | 1.06× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.62× | – | AMD EPYC | 2.46× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 2.01× | – | AMD EPYC | 2.36× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.64× | – | AMD EPYC | 1.75× | – | Apple M5 Pro (Virtual) |
| compile-time | mandelbrot | 1.75× | – | AMD EPYC | 1.39× | – | Apple M5 Pro (Virtual) |
| compile-time | nbody | 3.90× | – | AMD EPYC | 4.08× | – | Apple M5 Pro (Virtual) |
| compile-time | sieve | 3.25× | – | AMD EPYC | 2.73× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 16b | 2.92× | – | AMD EPYC | 3.53× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64b | 3.31× | – | AMD EPYC | 4.06× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 256b | 3.66× | – | AMD EPYC | 9.16× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64mib | 3.74× | – | AMD EPYC | 18.34× | – | Apple M5 Max (Virtual) |
| csv | heavy_escapes | 5.45× | – | AMD EPYC | 3.48× | – | Apple M5 Max (Virtual) |
| csv | mixed_quotes | 7.38× | – | AMD EPYC | 6.45× | – | Apple M5 Max (Virtual) |
| csv | plain_ascii | 5.56× | – | AMD EPYC | 6.31× | – | Apple M5 Max (Virtual) |
| csv | unicode_utf8 | 4.70× | – | AMD EPYC | 4.37× | – | Apple M5 Max (Virtual) |
| csv | wide_50col | 4.51× | – | AMD EPYC | 5.15× | – | Apple M5 Max (Virtual) |
| bvr41 | bitset_and | 5.82× | – | AMD EPYC | 6.65× | – | Apple M5 Pro (Virtual) |
| bvr41 | hashmap | 1.87× | – | AMD EPYC | 2.49× | – | Apple M5 Pro (Virtual) |
| bvr41 | heapsort | 1.65× | – | AMD EPYC | 1.71× | – | Apple M5 Pro (Virtual) |
| bvr41 | map_u64_lookup | 1.39× | – | AMD EPYC | 1.33× | – | Apple M5 Pro (Virtual) |
| bvr41 | str_split_lines | 4.59× | – | AMD EPYC | 1.51× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_index_write | 1.49× | – | AMD EPYC | 1.39× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_push_pop | 2.16× | – | AMD EPYC | 1.98× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_sum_i64 | 2.25× | – | AMD EPYC | 2.24× | – | Apple M5 Pro (Virtual) |
| float-url | float-parse | 2.68× | – | AMD EPYC | 2.45× | – | Apple M5 Max (Virtual) |
| image | dec_photo_4k_png | 2.38× | – | AMD EPYC | 2.70× | – | Apple M5 Pro (Virtual) |
| image | dec_ui_4k_png | 5.79× | – | AMD EPYC | 6.25× | – | Apple M5 Pro (Virtual) |
| toml | parse_locks_batch_5x | 1.81× | – | AMD EPYC | 1.98× | – | Apple M5 Pro (Virtual) |
| toml | parse_manifests_batch_20x | 1.83× | – | AMD EPYC | 1.94× | – | Apple M5 Pro (Virtual) |
| toml | parse_rich_config_1x | 1.97× | – | AMD EPYC | 1.92× | – | Apple M5 Pro (Virtual) |
| toml | parse_zed_lock_10x | 1.80× | – | AMD EPYC | 1.90× | – | Apple M5 Pro (Virtual) |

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
