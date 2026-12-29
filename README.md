# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52635455805) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/40c46c59917f3d621fa32558d058969642cac7a9)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 76.4 | 170.4 | 186.3 | 2.23× † | 2.44× † |
| fannkuch-redux | strict-1to1 | 10 | 125.6 | 168.5 | 163.1 | 1.34× | 1.30× |
| mandelbrot | strict-1to1-ieee754 | 7 | 426.9 | 643.8 | 644.7 | 1.51× | 1.51× |
| spectral-norm | strict-1to1 | 10 | 101.6 | 220.6 | 204.1 | 2.17× † | 2.01× † |
| nbody | strict-1to1-soa | 10 | 131.1 | 127.8 | 137.3 | 0.97× † | 1.05× † |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 35.4 | 40.4 | 40.5 | 47.4 | 40.8 | – | 1.14× | 1.14× | 1.34× | 1.15× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 113.8 | 173.2 | 174.3 | 186.4 | 172.3 | – | 1.52× | 1.53× | 1.64× | 1.51× | – |
| compile-time | nbody | idiomatic-safe | 10 | 145.1 | 158.2 | 160.7 | 288.9 | 149.2 | – | 1.09× † | 1.11× † | 1.99× † | 1.03× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 9.5 | 10.2 | 9.9 | 14.2 | 10.0 | – | 1.08× | 1.04× | 1.50× | 1.05× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 154.2 | 134.4 | – | – | 139.2 | – | 0.87× † | – | – | 0.90× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 144.6 | 130.6 | – | – | 129.8 | – | 0.90× † | – | – | 0.90× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 286.9 | 132.7 | – | – | 131.8 | – | 0.46× † | – | – | 0.46× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 598.2 | 237.6 | – | – | 223.3 | – | 0.40× † | – | – | 0.37× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 78.9 | – | 109.0 | – | – | – | – | 1.38× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 62.7 | – | 157.5 | – | – | – | – | 2.51× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 82.4 | – | 167.0 | – | – | – | – | 2.03× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 92.0 | – | 176.4 | – | – | – | – | 1.92× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 120.5 | – | 339.8 | – | – | – | – | 2.82× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 21.7 | – | 91.7 | – | – | – | – | 4.22× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.3 | – | 9.4 | – | – | – | – | 0.91× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 86.0 | – | 99.0 | – | – | – | – | 1.15× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 7.1 | – | 6.5 | – | – | – | – | 0.92× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 6.5 | – | 6.8 | – | – | – | – | 1.05× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.5 | – | 1.5 | – | – | – | – | 1.01× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 10.8 | – | 8.9 | – | – | – | – | 0.82× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.0 | – | 9.5 | – | – | – | – | 0.86× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 54.5 | – | – | – | 21.6 | 29.7 | – | – | – | 0.40× † | 0.55× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 391.7 | 476.0 | – | – | 120.7 | – | 1.22× † | – | – | 0.31× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 93.0 | 312.0 | – | – | 53.7 | – | 3.36× † | – | – | 0.58× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 19.5 | – | 49.6 | 146.0 | – | – | – | 2.54× † | 7.48× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 12.2 | – | 24.5 | 101.7 | – | – | – | 2.01× † | 8.35× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 24.8 | – | 56.7 | 196.8 | – | – | – | 2.29× † | 7.94× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 11.2 | – | 27.8 | 86.8 | – | – | – | 2.48× † | 7.74× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, bvr41 on Apple M5 Max (Virtual); smhasher3-hash, csv, float-url, image, toml on Apple M5 Pro (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 89.5 | 141.4 | 184.2 | 1.58× † | 2.06× † |
| fannkuch-redux | strict-1to1 | 10 | 99.9 | 123.3 | 120.0 | 1.23× | 1.20× |
| mandelbrot | strict-1to1-ieee754 | 9 | 337.2 | 437.1 | 437.2 | 1.30× | 1.30× |
| spectral-norm | strict-1to1 | 10 | 47.8 | 180.6 | 145.5 | 3.78× † | 3.04× † |
| nbody | strict-1to1-soa | 10 | 96.3 | 111.0 | 95.4 | 1.15× † | 0.99× † |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 30.1 | 30.7 | 35.3 | 39.3 | 32.9 | – | 1.02× | 1.18× | 1.31× | 1.09× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 89.1 | 160.7 | 135.1 | 165.7 | 136.6 | – | 1.81× | 1.52× | 1.86× | 1.53× | – |
| compile-time | nbody | idiomatic-safe | 10 | 96.5 | 111.3 | 101.1 | 150.6 | 143.2 | – | 1.15× † | 1.05× † | 1.56× † | 1.48× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 12.7 | 13.3 | 14.1 | 18.6 | 15.6 | – | 1.05× | 1.11× | 1.47× | 1.23× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 190.7 | 154.1 | – | – | 158.3 | – | 0.81× † | – | – | 0.83× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 177.1 | 145.7 | – | – | 145.7 | – | 0.82× † | – | – | 0.82× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 279.2 | 139.3 | – | – | 140.3 | – | 0.50× † | – | – | 0.50× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 613.9 | 138.8 | – | – | 140.5 | – | 0.23× † | – | – | 0.23× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 82.7 | – | 122.7 | – | – | – | – | 1.48× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 66.7 | – | 173.1 | – | – | – | – | 2.60× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 86.8 | – | 228.6 | – | – | – | – | 2.63× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 94.2 | – | 199.6 | – | – | – | – | 2.12× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 128.7 | – | 301.0 | – | – | – | – | 2.34× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 13.9 | – | 69.0 | – | – | – | – | 4.97× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 7.1 | – | 5.5 | – | – | – | – | 0.77× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 72.3 | – | 52.1 | – | – | – | – | 0.72× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.3 | – | 4.7 | – | – | – | – | 0.88× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 6.8 | – | 6.9 | – | – | – | – | 1.02× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.4 | – | 2.4 | – | – | – | – | 1.02× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 9.5 | – | 6.5 | – | – | – | – | 0.68× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 7.8 | – | 5.5 | – | – | – | – | 0.70× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 58.1 | – | – | – | 21.3 | 29.2 | – | – | – | 0.37× † | 0.50× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 434.0 | 476.9 | – | – | 144.9 | – | 1.10× † | – | – | 0.33× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 101.5 | 141.5 | – | – | 69.1 | – | 1.39× † | – | – | 0.68× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 22.8 | – | 44.2 | 131.6 | – | – | – | 1.94× † | 5.78× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 14.3 | – | 21.9 | 89.1 | – | – | – | 1.53× † | 6.23× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 27.1 | – | 46.9 | 156.6 | – | – | – | 1.73× † | 5.79× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 13.2 | – | 24.8 | 73.7 | – | – | – | 1.88× † | 5.57× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.25× | – | AMD EPYC | 1.21× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.53× | – | AMD EPYC | 1.63× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.71× | – | AMD EPYC | 1.44× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 5.24× | – | AMD EPYC | 7.72× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 4.07× | – | AMD EPYC | 3.92× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.64× | – | AMD EPYC | 1.73× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.75× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 4.07× | – | AMD EPYC | 4.05× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.23× | – | AMD EPYC | 2.84× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.96× | – | AMD EPYC | 3.05× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.64× | – | AMD EPYC | 3.47× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 4.74× | – | AMD EPYC | 5.28× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 4.48× | – | AMD EPYC | 4.97× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 4.14× | – | AMD EPYC | 2.51× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 5.89× | – | AMD EPYC | 4.51× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 4.13× | – | AMD EPYC | 4.58× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.15× | – | AMD EPYC | 3.57× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.01× | – | AMD EPYC | 3.96× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 5.54× | – | AMD EPYC | 6.80× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.94× | – | AMD EPYC | 2.49× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.71× | – | AMD EPYC | 1.74× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.28× | – | AMD EPYC | 1.32× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.57× | – | AMD EPYC | 1.51× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.43× | – | AMD EPYC | 1.37× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.07× | – | AMD EPYC | 1.95× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.32× | – | AMD EPYC | 2.14× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.87× | – | AMD EPYC | 1.53× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 2.32× | – | AMD EPYC | 2.27× | – | Apple M5 Pro (Virtual) |
| image | dec_ui_4k_png | 5.38× | – | AMD EPYC | 5.17× | – | Apple M5 Pro (Virtual) |
| toml | parse_locks_batch_5x | 1.71× | – | AMD EPYC | 1.73× | – | Apple M5 Pro (Virtual) |
| toml | parse_manifests_batch_20x | 1.56× | – | AMD EPYC | 1.51× | – | Apple M5 Pro (Virtual) |
| toml | parse_rich_config_1x | 1.47× | – | AMD EPYC | 1.32× | – | Apple M5 Pro (Virtual) |
| toml | parse_zed_lock_10x | 1.66× | – | AMD EPYC | 1.66× | – | Apple M5 Pro (Virtual) |

† The design differs from that of the Lyren port:

| Suite | Program | Language | Difference from the Lyren port |
| --- | --- | --- | --- |
| clbg-kernels | binary-trees | C | takes each node from malloc; the port has the allocator of Lyren |
| clbg-kernels | binary-trees | Blood | takes each node from the allocator of Blood |
| clbg-kernels | nbody | C, Blood | keeps an array of five bodies in scalar loops; the port packs body pairs into 128-bit SIMD registers in encounter order |
| clbg-kernels | spectral-norm | C, Blood | evaluates matrix rows in scalar loops; the port divides pairs of denominators across sixteen rows in 128-bit SIMD lanes while preserving each row's summation order |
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
