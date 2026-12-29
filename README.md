# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52623644379) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/6fdba72106c6362ce5d3659b0005e836f17646b1)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 79.0 | 175.0 | 195.4 | 2.21× † | 2.47× † |
| fannkuch-redux | strict-1to1 | 10 | 131.6 | 177.0 | 170.0 | 1.35× | 1.29× |
| mandelbrot | strict-1to1-ieee754 | 6 | 441.1 | 666.2 | 664.2 | 1.51× | 1.51× |
| spectral-norm | strict-1to1 | 10 | 103.4 | 222.9 | 208.4 | 2.16× † | 2.02× † |
| nbody | strict-1to1-soa | 10 | 137.0 | 132.8 | 142.5 | 0.97× † | 1.04× † |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 29.1 | 33.5 | 33.3 | 39.5 | 34.3 | – | 1.15× | 1.14× | 1.36× | 1.18× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 97.0 | 147.1 | 146.7 | 157.9 | 147.6 | – | 1.52× | 1.51× | 1.63× | 1.52× | – |
| compile-time | nbody | idiomatic-safe | 10 | 120.8 | 131.7 | 134.5 | 243.5 | 125.5 | – | 1.09× † | 1.11× † | 2.02× † | 1.04× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 8.4 | 9.0 | 9.0 | 12.5 | 9.2 | – | 1.07× | 1.07× | 1.49× | 1.08× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 173.8 | 153.1 | – | – | 158.9 | – | 0.88× † | – | – | 0.91× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 160.9 | 147.8 | – | – | 145.5 | – | 0.92× † | – | – | 0.90× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 7 | 332.0 | 157.7 | – | – | 156.7 | – | 0.48× † | – | – | 0.47× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 672.0 | 258.2 | – | – | 246.4 | – | 0.38× † | – | – | 0.37× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 87.2 | – | 118.8 | – | – | – | – | 1.36× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 69.7 | – | 166.5 | – | – | – | – | 2.39× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 91.0 | – | 176.5 | – | – | – | – | 1.94× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 102.1 | – | 185.3 | – | – | – | – | 1.81× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 135.7 | – | 376.6 | – | – | – | – | 2.78× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 17.5 | – | 72.9 | – | – | – | – | 4.17× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 8.6 | – | 7.9 | – | – | – | – | 0.92× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 103.8 | – | 81.0 | – | – | – | – | 0.78× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.9 | – | 5.3 | – | – | – | – | 0.90× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 5.9 | – | 5.8 | – | – | – | – | 0.99× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.2 | – | 1.2 | – | – | – | – | 0.97× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 9.4 | – | 7.6 | – | – | – | – | 0.81× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 9.4 | – | 8.1 | – | – | – | – | 0.87× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 62.3 | – | – | – | 24.8 | 34.5 | – | – | – | 0.40× † | 0.55× † |
| image | dec_photo_4k_png | idiomatic-safe | 7 | 448.0 | 544.6 | – | – | 139.0 | – | 1.22× † | – | – | 0.31× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 100.3 | 353.3 | – | – | 62.0 | – | 3.52× † | – | – | 0.62× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.7 | – | 55.0 | 183.5 | – | – | – | 2.53× † | 8.44× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.7 | – | 27.0 | 122.1 | – | – | – | 1.97× † | 8.90× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 27.2 | – | 61.5 | 215.1 | – | – | – | 2.26× † | 7.90× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.6 | – | 30.8 | 109.4 | – | – | – | 2.45× † | 8.71× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, bvr41, image, toml on Apple M5 Max (Virtual); smhasher3-hash, csv, float-url on Apple M5 Pro (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 88.3 | 137.3 | 180.3 | 1.55× † | 2.04× † |
| fannkuch-redux | strict-1to1 | 10 | 98.0 | 120.0 | 116.8 | 1.22× | 1.19× |
| mandelbrot | strict-1to1-ieee754 | 9 | 332.4 | 428.7 | 428.1 | 1.29× | 1.29× |
| spectral-norm | strict-1to1 | 10 | 47.1 | 179.4 | 142.9 | 3.80× † | 3.03× † |
| nbody | strict-1to1-soa | 10 | 95.4 | 109.7 | 94.6 | 1.15× † | 0.99× † |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 29.2 | 29.6 | 33.4 | 36.7 | 30.7 | – | 1.01× | 1.14× | 1.26× | 1.05× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 89.1 | 161.0 | 134.0 | 165.3 | 134.3 | – | 1.81× | 1.50× | 1.86× | 1.51× | – |
| compile-time | nbody | idiomatic-safe | 10 | 96.7 | 111.7 | 101.6 | 151.3 | 143.9 | – | 1.15× † | 1.05× † | 1.56× † | 1.49× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 12.5 | 13.3 | 12.9 | 17.8 | 13.0 | – | 1.06× | 1.03× | 1.42× | 1.04× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 185.4 | 147.6 | – | – | 151.7 | – | 0.80× † | – | – | 0.82× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 174.1 | 140.2 | – | – | 141.0 | – | 0.81× † | – | – | 0.81× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 272.8 | 136.1 | – | – | 135.4 | – | 0.50× † | – | – | 0.50× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 610.0 | 137.4 | – | – | 137.3 | – | 0.23× † | – | – | 0.23× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 76.9 | – | 119.3 | – | – | – | – | 1.55× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 65.4 | – | 175.0 | – | – | – | – | 2.68× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 86.8 | – | 226.7 | – | – | – | – | 2.61× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 92.3 | – | 200.0 | – | – | – | – | 2.17× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 128.2 | – | 298.1 | – | – | – | – | 2.33× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 14.4 | – | 69.9 | – | – | – | – | 4.87× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 7.5 | – | 5.3 | – | – | – | – | 0.72× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 94.4 | – | 53.4 | – | – | – | – | 0.57× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.4 | – | 4.9 | – | – | – | – | 0.90× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.2 | – | 7.8 | – | – | – | – | 0.95× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.1 | – | 2.2 | – | – | – | – | 1.03× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 12.5 | – | 6.7 | – | – | – | – | 0.54× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 7.4 | – | 5.7 | – | – | – | – | 0.77× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 57.8 | – | – | – | 21.8 | 29.7 | – | – | – | 0.38× † | 0.51× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 416.0 | 450.3 | – | – | 132.2 | – | 1.08× † | – | – | 0.32× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 90.3 | 128.0 | – | – | 60.2 | – | 1.42× † | – | – | 0.67× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.5 | – | 42.0 | 128.7 | – | – | – | 1.95× † | 5.99× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.9 | – | 21.5 | 88.8 | – | – | – | 1.55× † | 6.40× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 23.2 | – | 35.0 | 143.4 | – | – | – | 1.51× † | 6.17× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.8 | – | 24.0 | 72.5 | – | – | – | 1.88× † | 5.67× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.26× | – | AMD EPYC | 1.21× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.53× | – | AMD EPYC | 1.63× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.71× | – | AMD EPYC | 1.44× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 5.23× | – | AMD EPYC | 7.77× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 4.08× | – | AMD EPYC | 3.91× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.66× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.74× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 4.11× | – | AMD EPYC | 4.06× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.21× | – | AMD EPYC | 2.88× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.97× | – | AMD EPYC | 3.12× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.65× | – | AMD EPYC | 3.50× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 4.80× | – | AMD EPYC | 5.39× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 4.50× | – | AMD EPYC | 4.99× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 4.21× | – | AMD EPYC | 2.56× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 5.95× | – | AMD EPYC | 4.51× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 4.18× | – | AMD EPYC | 4.61× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.20× | – | AMD EPYC | 3.60× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.06× | – | AMD EPYC | 3.93× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 5.56× | – | AMD EPYC | 6.69× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.80× | – | AMD EPYC | 2.37× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.15× | – | AMD EPYC | 1.37× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.30× | – | AMD EPYC | 1.32× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.21× | – | AMD EPYC | 1.42× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.39× | – | AMD EPYC | 1.40× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.01× | – | AMD EPYC | 1.56× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.24× | – | AMD EPYC | 2.26× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.87× | – | AMD EPYC | 1.52× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 2.28× | – | AMD EPYC | 2.27× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 5.59× | – | AMD EPYC | 5.53× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.73× | – | AMD EPYC | 1.77× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.57× | – | AMD EPYC | 1.52× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.42× | – | AMD EPYC | 1.41× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.63× | – | AMD EPYC | 1.67× | – | Apple M5 Max (Virtual) |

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
