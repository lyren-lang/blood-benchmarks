# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52618874792) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/6982d79168755f41eea448fd529ddd916ab16637)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 76.9 | 173.8 | 189.7 | 2.26× † | 2.47× † |
| fannkuch-redux | strict-1to1 | 10 | 191.0 | 170.6 | 165.7 | 0.89× | 0.87× |
| mandelbrot | strict-1to1-ieee754 | 6 | 646.1 | 656.0 | 654.7 | 1.02× | 1.01× |
| spectral-norm | strict-1to1 | 10 | 207.4 | 223.0 | 208.0 | 1.08× | 1.00× |
| nbody | strict-1to1-soa | 10 | 276.6 | 128.4 | 138.7 | 0.46× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 32.5 | 36.8 | 36.9 | 43.3 | 38.0 | – | 1.13× | 1.14× | 1.33× | 1.17× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 105.9 | 160.7 | 160.6 | 172.5 | 161.0 | – | 1.52× | 1.52× | 1.63× | 1.52× | – |
| compile-time | nbody | idiomatic-safe | 10 | 131.7 | 143.3 | 146.3 | 266.9 | 136.7 | – | 1.09× † | 1.11× † | 2.03× † | 1.04× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 9.9 | 9.6 | 9.4 | 13.3 | 9.2 | – | 0.96× | 0.95× | 1.34× | 0.93× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 169.8 | 150.2 | – | – | 156.0 | – | 0.88× † | – | – | 0.92× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 157.2 | 144.2 | – | – | 143.0 | – | 0.92× † | – | – | 0.91× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 312.5 | 147.6 | – | – | 147.5 | – | 0.47× † | – | – | 0.47× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 655.4 | 240.2 | – | – | 228.0 | – | 0.37× † | – | – | 0.35× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 86.0 | – | 115.9 | – | – | – | – | 1.35× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 68.0 | – | 162.9 | – | – | – | – | 2.40× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 89.5 | – | 172.5 | – | – | – | – | 1.93× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 100.6 | – | 179.7 | – | – | – | – | 1.79× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 130.4 | – | 359.9 | – | – | – | – | 2.76× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 19.2 | – | 81.9 | – | – | – | – | 4.28× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 9.5 | – | 8.3 | – | – | – | – | 0.87× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 117.6 | – | 92.2 | – | – | – | – | 0.78× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.3 | – | 5.8 | – | – | – | – | 0.91× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 6.3 | – | 6.1 | – | – | – | – | 0.98× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.3 | – | 1.3 | – | – | – | – | 1.00× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 10.1 | – | 7.6 | – | – | – | – | 0.75× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 10.0 | – | 8.6 | – | – | – | – | 0.87× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 59.2 | – | – | – | 23.1 | 32.6 | – | – | – | 0.39× † | 0.55× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 435.8 | 529.2 | – | – | 136.8 | – | 1.21× † | – | – | 0.31× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 100.7 | 356.0 | – | – | 63.5 | – | 3.54× † | – | – | 0.63× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.7 | – | 54.8 | 180.3 | – | – | – | 2.52× † | 8.30× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.3 | – | 26.7 | 126.2 | – | – | – | 2.00× † | 9.48× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 27.0 | – | 62.0 | 215.8 | – | – | – | 2.30× † | 8.01× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.5 | – | 30.6 | 110.9 | – | – | – | 2.45× † | 8.90× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url, image, toml on Apple M5 Max (Virtual); compile-time, bvr41 on Apple M5 Pro (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 87.9 | 136.9 | 180.8 | 1.56× † | 2.06× † |
| fannkuch-redux | strict-1to1 | 10 | 140.6 | 120.2 | 116.7 | 0.85× | 0.83× |
| mandelbrot | strict-1to1-ieee754 | 9 | 442.5 | 427.5 | 427.7 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 147.2 | 179.7 | 143.0 | 1.22× | 0.97× |
| nbody | strict-1to1-soa | 10 | 158.9 | 109.8 | 95.1 | 0.69× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 28.7 | 29.5 | 33.2 | 36.1 | 30.3 | – | 1.03× | 1.16× | 1.26× | 1.05× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 86.2 | 152.8 | 127.2 | 157.8 | 127.3 | – | 1.77× | 1.48× | 1.83× | 1.48× | – |
| compile-time | nbody | idiomatic-safe | 10 | 93.7 | 107.7 | 96.9 | 146.4 | 139.1 | – | 1.15× † | 1.03× † | 1.56× † | 1.48× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 13.3 | 12.9 | 12.8 | 17.8 | 13.0 | – | 0.97× | 0.97× | 1.35× | 0.98× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 180.4 | 147.5 | – | – | 152.1 | – | 0.82× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 175.7 | 148.6 | – | – | 149.9 | – | 0.85× † | – | – | 0.85× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 266.0 | 132.2 | – | – | 132.3 | – | 0.50× † | – | – | 0.50× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 595.3 | 132.2 | – | – | 132.1 | – | 0.22× † | – | – | 0.22× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 75.0 | – | 117.2 | – | – | – | – | 1.56× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 64.3 | – | 169.1 | – | – | – | – | 2.63× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 82.0 | – | 218.8 | – | – | – | – | 2.67× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 88.9 | – | 193.7 | – | – | – | – | 2.18× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 124.6 | – | 290.2 | – | – | – | – | 2.33× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 13.7 | – | 69.0 | – | – | – | – | 5.02× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 9.4 | – | 7.4 | – | – | – | – | 0.79× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 92.3 | – | 51.6 | – | – | – | – | 0.56× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.1 | – | 5.1 | – | – | – | – | 0.83× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 7.3 | – | 7.1 | – | – | – | – | 0.96× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.3 | – | 2.3 | – | – | – | – | 1.00× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 13.1 | – | 8.1 | – | – | – | – | 0.62× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 9.4 | – | 7.7 | – | – | – | – | 0.82× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 55.8 | – | – | – | 20.2 | 28.0 | – | – | – | 0.36× † | 0.50× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 416.0 | 449.7 | – | – | 131.9 | – | 1.08× † | – | – | 0.32× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 89.6 | 128.8 | – | – | 60.8 | – | 1.44× † | – | – | 0.68× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.8 | – | 42.4 | 129.6 | – | – | – | 1.95× † | 5.95× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.8 | – | 21.2 | 88.3 | – | – | – | 1.54× † | 6.41× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 23.3 | – | 34.4 | 147.5 | – | – | – | 1.48× † | 6.34× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.7 | – | 24.1 | 72.6 | – | – | – | 1.90× † | 5.72× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.25× | – | AMD EPYC | 1.21× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.02× | – | AMD EPYC | 1.13× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.15× | – | AMD EPYC | 1.08× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.61× | – | AMD EPYC | 2.49× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 1.96× | – | AMD EPYC | 2.36× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.62× | – | AMD EPYC | 1.72× | – | Apple M5 Pro (Virtual) |
| compile-time | mandelbrot | 1.74× | – | AMD EPYC | 1.37× | – | Apple M5 Pro (Virtual) |
| compile-time | nbody | 4.09× | – | AMD EPYC | 4.08× | – | Apple M5 Pro (Virtual) |
| compile-time | sieve | 2.90× | – | AMD EPYC | 2.63× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 16b | 2.96× | – | AMD EPYC | 3.11× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64b | 3.66× | – | AMD EPYC | 3.51× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 256b | 4.79× | – | AMD EPYC | 5.46× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64mib | 4.47× | – | AMD EPYC | 5.01× | – | Apple M5 Max (Virtual) |
| csv | heavy_escapes | 4.14× | – | AMD EPYC | 2.57× | – | Apple M5 Max (Virtual) |
| csv | mixed_quotes | 5.90× | – | AMD EPYC | 4.46× | – | Apple M5 Max (Virtual) |
| csv | plain_ascii | 4.17× | – | AMD EPYC | 4.66× | – | Apple M5 Max (Virtual) |
| csv | unicode_utf8 | 4.22× | – | AMD EPYC | 3.61× | – | Apple M5 Max (Virtual) |
| csv | wide_50col | 4.05× | – | AMD EPYC | 3.89× | – | Apple M5 Max (Virtual) |
| bvr41 | bitset_and | 5.59× | – | AMD EPYC | 6.83× | – | Apple M5 Pro (Virtual) |
| bvr41 | hashmap | 1.87× | – | AMD EPYC | 2.21× | – | Apple M5 Pro (Virtual) |
| bvr41 | heapsort | 1.13× | – | AMD EPYC | 1.33× | – | Apple M5 Pro (Virtual) |
| bvr41 | map_u64_lookup | 1.31× | – | AMD EPYC | 1.31× | – | Apple M5 Pro (Virtual) |
| bvr41 | str_split_lines | 4.37× | – | AMD EPYC | 1.41× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_index_write | 1.43× | – | AMD EPYC | 1.36× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_push_pop | 2.09× | – | AMD EPYC | 1.57× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_sum_i64 | 2.32× | – | AMD EPYC | 2.18× | – | Apple M5 Pro (Virtual) |
| float-url | float-parse | 1.87× | – | AMD EPYC | 1.54× | – | Apple M5 Max (Virtual) |
| image | dec_photo_4k_png | 2.29× | – | AMD EPYC | 2.26× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 5.56× | – | AMD EPYC | 5.64× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.73× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.57× | – | AMD EPYC | 1.53× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.41× | – | AMD EPYC | 1.41× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.64× | – | AMD EPYC | 1.69× | – | Apple M5 Max (Virtual) |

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
