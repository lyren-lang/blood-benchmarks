# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52617273826) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/ca0ebac6bded21e6329e13d7ca612ac3a75fe550)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 83.6 | 187.9 | 206.8 | 2.25× † | 2.47× † |
| fannkuch-redux | strict-1to1 | 10 | 217.8 | 192.3 | 188.1 | 0.88× | 0.86× |
| mandelbrot | strict-1to1-ieee754 | 6 | 690.9 | 701.7 | 703.6 | 1.02× | 1.02× |
| spectral-norm | strict-1to1 | 10 | 228.7 | 249.3 | 228.9 | 1.09× | 1.00× |
| nbody | strict-1to1-soa | 10 | 319.7 | 147.8 | 160.2 | 0.46× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 33.4 | 38.7 | 38.6 | 45.1 | 39.3 | – | 1.16× | 1.15× | 1.35× | 1.17× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 108.8 | 165.1 | 165.1 | 177.0 | 165.4 | – | 1.52× | 1.52× | 1.63× | 1.52× | – |
| compile-time | nbody | idiomatic-safe | 10 | 135.2 | 147.1 | 150.2 | 273.1 | 140.3 | – | 1.09× † | 1.11× † | 2.02× † | 1.04× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 10.3 | 10.1 | 9.8 | 14.2 | 9.9 | – | 0.98× | 0.94× | 1.37× | 0.96× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 169.7 | 150.5 | – | – | 155.9 | – | 0.89× † | – | – | 0.92× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 157.7 | 143.9 | – | – | 144.3 | – | 0.91× † | – | – | 0.91× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 310.3 | 145.6 | – | – | 145.4 | – | 0.47× † | – | – | 0.47× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 651.7 | 249.6 | – | – | 239.1 | – | 0.38× † | – | – | 0.37× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 83.5 | – | 113.3 | – | – | – | – | 1.36× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 66.3 | – | 159.1 | – | – | – | – | 2.40× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 87.9 | – | 172.3 | – | – | – | – | 1.96× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 99.3 | – | 176.9 | – | – | – | – | 1.78× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 129.1 | – | 355.3 | – | – | – | – | 2.75× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 85.2 | – | 82.3 | – | – | – | – | 0.97× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 12.6 | – | 8.4 | – | – | – | – | 0.66× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 121.2 | – | 90.4 | – | – | – | – | 0.75× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.4 | – | 5.8 | – | – | – | – | 0.91× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 7.9 | – | 6.2 | – | – | – | – | 0.79× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.5 | – | 1.3 | – | – | – | – | 0.85× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 10.3 | – | 7.9 | – | – | – | – | 0.77× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.4 | – | 8.7 | – | – | – | – | 0.76× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 59.6 | – | – | – | 23.8 | 33.3 | – | – | – | 0.40× † | 0.56× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 391.8 | 476.7 | – | – | 120.2 | – | 1.22× † | – | – | 0.31× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 92.2 | 312.7 | – | – | 52.0 | – | 3.39× † | – | – | 0.56× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 19.4 | – | 49.8 | 146.6 | – | – | – | 2.57× † | 7.56× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 12.0 | – | 24.7 | 101.0 | – | – | – | 2.05× † | 8.39× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 24.5 | – | 54.2 | 185.9 | – | – | – | 2.21× † | 7.59× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 11.2 | – | 28.0 | 82.8 | – | – | – | 2.49× † | 7.38× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels on Apple M5 Pro (Virtual); compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 91.3 | 138.7 | 181.9 | 1.52× † | 1.99× † |
| fannkuch-redux | strict-1to1 | 10 | 146.7 | 126.6 | 123.0 | 0.86× | 0.84× |
| mandelbrot | strict-1to1-ieee754 | 9 | 461.4 | 447.2 | 447.4 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 150.7 | 190.8 | 151.2 | 1.27× | 1.00× |
| nbody | strict-1to1-soa | 10 | 160.3 | 111.5 | 95.8 | 0.70× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 28.8 | 29.5 | 33.1 | 36.7 | 30.1 | – | 1.02× | 1.15× | 1.28× | 1.05× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 88.6 | 158.7 | 132.7 | 163.4 | 132.5 | – | 1.79× | 1.50× | 1.84× | 1.50× | – |
| compile-time | nbody | idiomatic-safe | 10 | 96.1 | 110.5 | 98.2 | 149.8 | 142.4 | – | 1.15× † | 1.02× † | 1.56× † | 1.48× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 12.7 | 12.4 | 12.6 | 17.3 | 12.7 | – | 0.98× | 1.00× | 1.36× | 1.01× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 181.1 | 147.6 | – | – | 152.2 | – | 0.81× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 169.3 | 140.7 | – | – | 141.6 | – | 0.83× † | – | – | 0.84× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 269.5 | 132.2 | – | – | 132.2 | – | 0.49× † | – | – | 0.49× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 601.5 | 132.6 | – | – | 132.8 | – | 0.22× † | – | – | 0.22× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 76.3 | – | 120.7 | – | – | – | – | 1.58× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 61.0 | – | 167.5 | – | – | – | – | 2.75× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 85.9 | – | 221.9 | – | – | – | – | 2.58× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 90.2 | – | 195.7 | – | – | – | – | 2.17× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 125.6 | – | 290.5 | – | – | – | – | 2.31× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 76.1 | – | 68.8 | – | – | – | – | 0.90× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.0 | – | 5.4 | – | – | – | – | 0.54× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 95.1 | – | 52.0 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.4 | – | 4.7 | – | – | – | – | 0.87× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.1 | – | 7.0 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.9 | – | 2.3 | – | – | – | – | 0.79× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 13.4 | – | 6.9 | – | – | – | – | 0.52× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 12.0 | – | 7.5 | – | – | – | – | 0.63× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 56.5 | – | – | – | 21.2 | 28.9 | – | – | – | 0.37× † | 0.51× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 406.9 | 448.8 | – | – | 129.5 | – | 1.10× † | – | – | 0.32× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 85.4 | 126.0 | – | – | 57.4 | – | 1.47× † | – | – | 0.67× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.2 | – | 40.8 | 126.1 | – | – | – | 1.93× † | 5.96× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.4 | – | 20.7 | 88.5 | – | – | – | 1.54× † | 6.59× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 21.9 | – | 31.6 | 134.3 | – | – | – | 1.44× † | 6.14× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.8 | – | 23.4 | 71.6 | – | – | – | 1.83× † | 5.59× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.26× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.02× | – | AMD EPYC | 1.14× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.16× | – | AMD EPYC | 1.06× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.61× | – | AMD EPYC | 2.46× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 1.94× | – | AMD EPYC | 2.36× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.64× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.74× | – | AMD EPYC | 1.38× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 4.09× | – | AMD EPYC | 4.08× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 2.94× | – | AMD EPYC | 2.78× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.98× | – | AMD EPYC | 3.16× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64b | 3.66× | – | AMD EPYC | 3.58× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 256b | 4.78× | – | AMD EPYC | 5.43× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64mib | 4.50× | – | AMD EPYC | 5.00× | – | Apple M5 Max (Virtual) |
| csv | heavy_escapes | 4.27× | – | AMD EPYC | 2.60× | – | Apple M5 Max (Virtual) |
| csv | mixed_quotes | 6.11× | – | AMD EPYC | 4.68× | – | Apple M5 Max (Virtual) |
| csv | plain_ascii | 4.22× | – | AMD EPYC | 4.52× | – | Apple M5 Max (Virtual) |
| csv | unicode_utf8 | 4.19× | – | AMD EPYC | 3.63× | – | Apple M5 Max (Virtual) |
| csv | wide_50col | 4.04× | – | AMD EPYC | 3.91× | – | Apple M5 Max (Virtual) |
| bvr41 | bitset_and | 1.27× | – | AMD EPYC | 1.24× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.40× | – | AMD EPYC | 1.73× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.10× | – | AMD EPYC | 1.32× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.31× | – | AMD EPYC | 1.27× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 3.46× | – | AMD EPYC | 1.30× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.21× | – | AMD EPYC | 1.08× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.00× | – | AMD EPYC | 1.45× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.05× | – | AMD EPYC | 1.68× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.87× | – | AMD EPYC | 1.54× | – | Apple M5 Max (Virtual) |
| image | dec_photo_4k_png | 2.33× | – | AMD EPYC | 2.27× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 5.43× | – | AMD EPYC | 5.70× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.73× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.58× | – | AMD EPYC | 1.52× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.41× | – | AMD EPYC | 1.41× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.65× | – | AMD EPYC | 1.65× | – | Apple M5 Max (Virtual) |

† The design differs from that of the Lyren port:

| Suite | Program | Language | Difference from the Lyren port |
| --- | --- | --- | --- |
| clbg-kernels | binary-trees | C | takes each node from malloc; the port has the allocator of Lyren |
| clbg-kernels | binary-trees | Blood | takes each node from the allocator of Blood |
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
