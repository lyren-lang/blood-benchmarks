# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52671562826) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/41d57c736c911e76cfe5cb259f8755dd2588c848)

Directional measurements on shared runners without a lock. Lyren [`80252d729`](https://github.com/ubugeeei-prod/lyren/commit/80252d7290277b59c15467cb517e1d1e242211a6551c5fb66897c3fe9693c956). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 83.2 | 184.1 | 84.1 | 2.21× † | 1.01× † |
| fannkuch-redux | strict-1to1 | 10 | 133.5 | 175.5 | 171.8 | 1.32× | 1.29× |
| mandelbrot | strict-1to1-ieee754 | 6 | 450.2 | 676.8 | 676.8 | 1.50× | 1.50× |
| spectral-norm | strict-1to1 | 10 | 108.4 | 228.8 | 212.9 | 2.11× † | 1.96× † |
| nbody | strict-1to1-soa | 10 | 145.1 | 133.4 | 143.3 | 0.92× † | 0.99× † |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 34.7 | 39.3 | 40.6 | 47.1 | 41.1 | – | 1.13× | 1.17× | 1.36× | 1.19× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 113.9 | 174.7 | 175.9 | 189.1 | 175.9 | – | 1.53× | 1.55× | 1.66× | 1.54× | – |
| compile-time | nbody | idiomatic-safe | 10 | 144.1 | 149.7 | 153.7 | 282.2 | 143.9 | – | 1.04× † | 1.07× † | 1.96× † | 1.00× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 9.2 | 10.1 | 10.1 | 14.1 | 9.8 | – | 1.10× | 1.10× | 1.54× | 1.07× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 210.2 | 157.7 | – | – | 165.4 | – | 0.75× † | – | – | 0.79× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 185.0 | 155.7 | – | – | 154.7 | – | 0.84× † | – | – | 0.84× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 7 | 305.6 | 156.9 | – | – | 154.7 | – | 0.51× † | – | – | 0.51× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 610.5 | 251.4 | – | – | 238.3 | – | 0.41× † | – | – | 0.39× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 64.2 | – | 114.7 | – | – | – | – | 1.79× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 54.5 | – | 164.5 | – | – | – | – | 3.02× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 67.3 | – | 178.5 | – | – | – | – | 2.65× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 91.2 | – | 178.7 | – | – | – | – | 1.96× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 115.3 | – | 355.9 | – | – | – | – | 3.09× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 19.6 | – | 85.7 | – | – | – | – | 4.37× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.0 | – | 8.8 | – | – | – | – | 0.88× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 80.6 | – | 93.8 | – | – | – | – | 1.16× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.4 | – | 5.9 | – | – | – | – | 0.92× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 6.4 | – | 6.4 | – | – | – | – | 1.00× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.3 | – | 1.3 | – | – | – | – | 1.06× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 9.6 | – | 7.9 | – | – | – | – | 0.83× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 10.0 | – | 8.7 | – | – | – | – | 0.87× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 51.2 | – | – | – | 22.8 | 32.3 | – | – | – | 0.45× † | 0.63× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 425.4 | 530.2 | – | – | 135.7 | – | 1.25× † | – | – | 0.32× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 98.8 | 353.9 | – | – | 61.6 | – | 3.58× † | – | – | 0.62× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 19.2 | – | 54.3 | 181.7 | – | – | – | 2.82× † | 9.44× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 11.2 | – | 26.6 | 124.9 | – | – | – | 2.38× † | 11.18× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 19.2 | – | 61.3 | 217.2 | – | – | – | 3.20× † | 11.33× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 10.7 | – | 30.1 | 105.9 | – | – | – | 2.81× † | 9.87× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels on Apple M5 Max (Virtual); compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M5 Pro (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.27 (ms) | C ÷ Lyren | Blood 0.0.27 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 87.5 | 137.0 | 69.1 | 1.56× † | 0.79× † |
| fannkuch-redux | strict-1to1 | 10 | 107.0 | 132.6 | 129.4 | 1.24× | 1.21× |
| mandelbrot | strict-1to1-ieee754 | 9 | 341.1 | 433.2 | 435.6 | 1.27× | 1.28× |
| spectral-norm | strict-1to1 | 10 | 47.5 | 180.3 | 144.4 | 3.80× † | 3.04× † |
| nbody | strict-1to1-soa | 10 | 97.3 | 111.1 | 95.6 | 1.14× † | 0.98× † |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.27 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.27 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 29.6 | 30.5 | 34.1 | 37.2 | 31.4 | – | 1.03× | 1.15× | 1.26× | 1.06× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 88.9 | 161.9 | 134.5 | 166.1 | 135.0 | – | 1.82× | 1.51× | 1.87× | 1.52× | – |
| compile-time | nbody | idiomatic-safe | 10 | 96.1 | 111.8 | 99.2 | 151.8 | 146.3 | – | 1.16× † | 1.03× † | 1.58× † | 1.52× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 12.4 | 12.9 | 12.8 | 17.7 | 13.0 | – | 1.03× | 1.03× | 1.42× | 1.04× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 194.5 | 147.8 | – | – | 152.1 | – | 0.76× † | – | – | 0.78× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 173.3 | 140.9 | – | – | 141.2 | – | 0.81× † | – | – | 0.81× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 285.4 | 132.4 | – | – | 134.1 | – | 0.46× † | – | – | 0.47× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 605.2 | 136.1 | – | – | 135.4 | – | 0.22× † | – | – | 0.22× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 54.9 | – | 117.8 | – | – | – | – | 2.15× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 45.8 | – | 170.9 | – | – | – | – | 3.73× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 60.6 | – | 215.4 | – | – | – | – | 3.56× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 75.1 | – | 199.8 | – | – | – | – | 2.66× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 95.6 | – | 288.8 | – | – | – | – | 3.02× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 14.7 | – | 71.8 | – | – | – | – | 4.89× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 9.3 | – | 7.8 | – | – | – | – | 0.83× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 75.2 | – | 54.0 | – | – | – | – | 0.72× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.8 | – | 5.0 | – | – | – | – | 0.87× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 7.4 | – | 7.6 | – | – | – | – | 1.02× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.4 | – | 2.4 | – | – | – | – | 1.01× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 12.6 | – | 10.2 | – | – | – | – | 0.81× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 9.1 | – | 6.6 | – | – | – | – | 0.73× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 42.6 | – | – | – | 21.1 | 28.8 | – | – | – | 0.50× † | 0.68× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 353.3 | 465.1 | – | – | 133.1 | – | 1.32× † | – | – | 0.38× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 88.5 | 130.3 | – | – | 59.8 | – | 1.47× † | – | – | 0.68× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 19.1 | – | 42.6 | 128.2 | – | – | – | 2.22× † | 6.70× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 10.6 | – | 21.4 | 87.9 | – | – | – | 2.02× † | 8.31× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 18.0 | – | 34.7 | 142.7 | – | – | – | 1.93× † | 7.91× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 10.8 | – | 24.1 | 72.5 | – | – | – | 2.24× † | 6.74× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.20× | – | AMD EPYC | 1.24× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.53× | – | AMD EPYC | 1.59× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.71× | – | AMD EPYC | 1.42× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 5.17× | – | AMD EPYC | 7.76× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 3.86× | – | AMD EPYC | 3.87× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.66× | – | AMD EPYC | 1.75× | – | Apple M5 Pro (Virtual) |
| compile-time | mandelbrot | 1.75× | – | AMD EPYC | 1.39× | – | Apple M5 Pro (Virtual) |
| compile-time | nbody | 3.92× | – | AMD EPYC | 4.09× | – | Apple M5 Pro (Virtual) |
| compile-time | sieve | 3.30× | – | AMD EPYC | 2.87× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 16b | 2.54× | – | AMD EPYC | 2.93× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.37× | – | AMD EPYC | 3.50× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 5.19× | – | AMD EPYC | 5.11× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 5.05× | – | AMD EPYC | 5.00× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 5.60× | – | AMD EPYC | 3.55× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 7.62× | – | AMD EPYC | 6.37× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 5.61× | – | AMD EPYC | 6.38× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.56× | – | AMD EPYC | 4.47× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.56× | – | AMD EPYC | 5.15× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 5.79× | – | AMD EPYC | 6.70× | – | Apple M5 Pro (Virtual) |
| bvr41 | hashmap | 1.86× | – | AMD EPYC | 2.29× | – | Apple M5 Pro (Virtual) |
| bvr41 | heapsort | 1.69× | – | AMD EPYC | 1.73× | – | Apple M5 Pro (Virtual) |
| bvr41 | map_u64_lookup | 1.28× | – | AMD EPYC | 1.32× | – | Apple M5 Pro (Virtual) |
| bvr41 | str_split_lines | 4.45× | – | AMD EPYC | 1.51× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_index_write | 1.49× | – | AMD EPYC | 1.36× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_push_pop | 2.10× | – | AMD EPYC | 1.88× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_sum_i64 | 2.26× | – | AMD EPYC | 2.03× | – | Apple M5 Pro (Virtual) |
| float-url | float-parse | 2.14× | – | AMD EPYC | 2.05× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 2.35× | – | AMD EPYC | 2.73× | – | Apple M5 Pro (Virtual) |
| image | dec_ui_4k_png | 5.69× | – | AMD EPYC | 5.75× | – | Apple M5 Pro (Virtual) |
| toml | parse_locks_batch_5x | 1.91× | – | AMD EPYC | 2.01× | – | Apple M5 Pro (Virtual) |
| toml | parse_manifests_batch_20x | 1.88× | – | AMD EPYC | 2.01× | – | Apple M5 Pro (Virtual) |
| toml | parse_rich_config_1x | 1.96× | – | AMD EPYC | 1.84× | – | Apple M5 Pro (Virtual) |
| toml | parse_zed_lock_10x | 1.89× | – | AMD EPYC | 2.01× | – | Apple M5 Pro (Virtual) |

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
