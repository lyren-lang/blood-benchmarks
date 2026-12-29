# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52633540590) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/248faa3f9779a0dfd6796ee8a0b030a18f4de47c)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 80.0 | 178.1 | 197.3 | 2.22× † | 2.47× † |
| fannkuch-redux | strict-1to1 | 10 | 128.6 | 171.2 | 167.6 | 1.33× | 1.30× |
| mandelbrot | strict-1to1-ieee754 | 6 | 442.2 | 665.1 | 665.5 | 1.50× | 1.51× |
| spectral-norm | strict-1to1 | 10 | 104.0 | 225.7 | 209.2 | 2.17× † | 2.01× † |
| nbody | strict-1to1-soa | 10 | 133.3 | 130.1 | 139.2 | 0.98× † | 1.04× † |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 32.4 | 36.7 | 37.2 | 43.5 | 37.9 | – | 1.14× | 1.15× | 1.34× | 1.17× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 106.8 | 161.8 | 161.5 | 173.3 | 162.1 | – | 1.52× | 1.51× | 1.62× | 1.52× | – |
| compile-time | nbody | idiomatic-safe | 10 | 132.7 | 144.5 | 147.5 | 268.3 | 138.1 | – | 1.09× † | 1.11× † | 2.02× † | 1.04× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 8.8 | 9.4 | 9.4 | 13.3 | 9.4 | – | 1.07× | 1.07× | 1.52× | 1.07× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 176.0 | 154.8 | – | – | 160.9 | – | 0.88× † | – | – | 0.91× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 170.2 | 152.9 | – | – | 151.9 | – | 0.90× † | – | – | 0.89× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 7 | 322.0 | 149.0 | – | – | 149.7 | – | 0.46× † | – | – | 0.46× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 659.2 | 251.9 | – | – | 243.6 | – | 0.38× † | – | – | 0.37× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 85.2 | – | 116.0 | – | – | – | – | 1.36× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 67.1 | – | 164.1 | – | – | – | – | 2.45× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 89.8 | – | 177.2 | – | – | – | – | 1.97× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 102.0 | – | 184.2 | – | – | – | – | 1.81× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 134.0 | – | 371.6 | – | – | – | – | 2.77× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 19.1 | – | 82.4 | – | – | – | – | 4.32× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.2 | – | 9.0 | – | – | – | – | 0.89× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 77.8 | – | 91.2 | – | – | – | – | 1.17× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.4 | – | 5.8 | – | – | – | – | 0.90× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 6.1 | – | 6.1 | – | – | – | – | 0.99× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.3 | – | 1.3 | – | – | – | – | 1.00× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 10.2 | – | 8.3 | – | – | – | – | 0.81× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 10.0 | – | 8.8 | – | – | – | – | 0.88× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 60.3 | – | – | – | 23.6 | 33.3 | – | – | – | 0.39× † | 0.55× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 391.7 | 476.1 | – | – | 119.5 | – | 1.22× † | – | – | 0.31× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 92.2 | 313.3 | – | – | 52.8 | – | 3.40× † | – | – | 0.57× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 19.7 | – | 49.6 | 147.1 | – | – | – | 2.52× † | 7.48× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 12.3 | – | 24.6 | 106.1 | – | – | – | 2.00× † | 8.62× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 24.6 | – | 54.8 | 189.7 | – | – | – | 2.22× † | 7.70× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 11.3 | – | 27.9 | 85.5 | – | – | – | 2.46× † | 7.54× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url, image, toml on Apple M5 Pro (Virtual); compile-time, bvr41 on Apple M5 Max (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 91.4 | 139.1 | 182.3 | 1.52× † | 1.99× † |
| fannkuch-redux | strict-1to1 | 10 | 105.2 | 128.8 | 124.3 | 1.22× | 1.18× |
| mandelbrot | strict-1to1-ieee754 | 9 | 340.7 | 446.4 | 447.8 | 1.31× | 1.31× |
| spectral-norm | strict-1to1 | 10 | 47.7 | 190.3 | 151.1 | 3.99× † | 3.17× † |
| nbody | strict-1to1-soa | 10 | 96.5 | 111.6 | 95.8 | 1.16× † | 0.99× † |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 29.9 | 30.7 | 34.6 | 37.4 | 31.7 | – | 1.03× | 1.16× | 1.25× | 1.06× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 89.1 | 161.6 | 134.2 | 165.7 | 134.3 | – | 1.81× | 1.51× | 1.86× | 1.51× | – |
| compile-time | nbody | idiomatic-safe | 10 | 96.5 | 111.5 | 99.0 | 151.3 | 146.8 | – | 1.16× † | 1.03× † | 1.57× † | 1.52× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 12.6 | 12.7 | 12.7 | 17.7 | 12.9 | – | 1.01× | 1.01× | 1.41× | 1.03× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 180.8 | 147.9 | – | – | 152.4 | – | 0.82× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 167.0 | 140.4 | – | – | 141.0 | – | 0.84× † | – | – | 0.84× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 259.7 | 132.4 | – | – | 132.4 | – | 0.51× † | – | – | 0.51× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 594.8 | 142.3 | – | – | 140.1 | – | 0.24× † | – | – | 0.24× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 78.6 | – | 118.9 | – | – | – | – | 1.51× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 65.8 | – | 172.0 | – | – | – | – | 2.61× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 91.1 | – | 220.7 | – | – | – | – | 2.42× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 92.5 | – | 195.7 | – | – | – | – | 2.12× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 128.8 | – | 290.8 | – | – | – | – | 2.26× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 14.1 | – | 70.5 | – | – | – | – | 4.99× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 8.8 | – | 7.2 | – | – | – | – | 0.82× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 72.8 | – | 53.0 | – | – | – | – | 0.73× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.3 | – | 4.8 | – | – | – | – | 0.91× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 7.2 | – | 7.0 | – | – | – | – | 0.98× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.0 | – | 2.1 | – | – | – | – | 1.01× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 13.4 | – | 8.1 | – | – | – | – | 0.60× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 7.7 | – | 5.9 | – | – | – | – | 0.77× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 56.7 | – | – | – | 21.7 | 29.5 | – | – | – | 0.38× † | 0.52× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 425.9 | 479.1 | – | – | 135.7 | – | 1.12× † | – | – | 0.32× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 94.0 | 135.8 | – | – | 63.5 | – | 1.44× † | – | – | 0.67× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 22.3 | – | 43.2 | 130.3 | – | – | – | 1.94× † | 5.84× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 14.2 | – | 21.8 | 89.9 | – | – | – | 1.54× † | 6.34× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 23.8 | – | 34.2 | 142.7 | – | – | – | 1.44× † | 6.00× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 13.0 | – | 24.5 | 73.6 | – | – | – | 1.89× † | 5.67× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.24× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.53× | – | AMD EPYC | 1.62× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.71× | – | AMD EPYC | 1.44× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 5.25× | – | AMD EPYC | 7.75× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 4.08× | – | AMD EPYC | 3.91× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.64× | – | AMD EPYC | 1.73× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.73× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 4.10× | – | AMD EPYC | 4.08× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.29× | – | AMD EPYC | 2.86× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.97× | – | AMD EPYC | 3.03× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.59× | – | AMD EPYC | 3.51× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 4.75× | – | AMD EPYC | 5.47× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 4.50× | – | AMD EPYC | 4.95× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 4.23× | – | AMD EPYC | 2.50× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 5.94× | – | AMD EPYC | 4.39× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 4.19× | – | AMD EPYC | 4.26× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.24× | – | AMD EPYC | 3.50× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.06× | – | AMD EPYC | 3.80× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 5.65× | – | AMD EPYC | 6.88× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.89× | – | AMD EPYC | 2.35× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.71× | – | AMD EPYC | 1.77× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.27× | – | AMD EPYC | 1.33× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.40× | – | AMD EPYC | 1.46× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.43× | – | AMD EPYC | 1.42× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.08× | – | AMD EPYC | 1.58× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.42× | – | AMD EPYC | 2.25× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.88× | – | AMD EPYC | 1.51× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 2.32× | – | AMD EPYC | 2.28× | – | Apple M5 Pro (Virtual) |
| image | dec_ui_4k_png | 5.43× | – | AMD EPYC | 5.46× | – | Apple M5 Pro (Virtual) |
| toml | parse_locks_batch_5x | 1.70× | – | AMD EPYC | 1.75× | – | Apple M5 Pro (Virtual) |
| toml | parse_manifests_batch_20x | 1.54× | – | AMD EPYC | 1.53× | – | Apple M5 Pro (Virtual) |
| toml | parse_rich_config_1x | 1.41× | – | AMD EPYC | 1.39× | – | Apple M5 Pro (Virtual) |
| toml | parse_zed_lock_10x | 1.63× | – | AMD EPYC | 1.68× | – | Apple M5 Pro (Virtual) |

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
