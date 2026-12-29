# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ryoppippi.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ryoppippi/blood-benchmarks/actions/runs/52432996628) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ryoppippi/blood-benchmarks/tree/7fc9cf6276df9d01cfd0d314b951e9faa3b70e39)

Directional measurements on shared runners without a lock. Lyren [`46be5d931`](https://github.com/ubugeeei-prod/lyren/commit/46be5d931c4b33a869d92d677e6249579195c52dbd06a452257b306f845e3133). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ryoppippi/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels on AMD EPYC 9V74 80-Core Processor; compile-time, smhasher3-hash, csv, bvr41, float-url on AMD EPYC 7763 64-Core Processor; image, toml on AMD EPYC 9V45 96-Core Processor.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 120.4 | 297.2 | 322.3 | 2.47× † | 2.68× † |
| fannkuch-redux | strict-1to1 | 10 | 231.6 | 219.3 | 204.9 | 0.95× | 0.88× |
| mandelbrot | strict-1to1-ieee754 | 4 | 1,009.4 | 981.6 | 983.3 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 9 | 331.6 | 310.6 | 323.6 | 0.94× | 0.98× |
| nbody | strict-1to1-soa | 9 | 496.7 | 174.9 | 203.1 | 0.35× | 0.41× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 77.0 | 56.0 | 70.6 | 71.1 | 59.3 | – | 0.73× | 0.92× | 0.92× | 0.77× | – |
| compile-time | mandelbrot | idiomatic-safe | 9 | 285.3 | 277.9 | 277.3 | 287.4 | 278.3 | – | 0.97× | 0.97× | 1.01× | 0.98× | – |
| compile-time | nbody | idiomatic-safe | 6 | 566.7 | 251.6 | 259.3 | 423.7 | 246.4 | – | 0.44× † | 0.46× † | 0.75× † | 0.43× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 55.9 | 25.2 | 19.5 | 31.4 | 19.6 | – | 0.45× | 0.35× | 0.56× | 0.35× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 302.9 | 226.4 | – | – | 250.2 | – | 0.75× † | – | – | 0.83× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 9 | 280.3 | 226.4 | – | – | 225.3 | – | 0.81× † | – | – | 0.80× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 4 | 626.6 | 278.3 | – | – | 255.7 | – | 0.44× † | – | – | 0.41× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 3 | 1,505.0 | 564.4 | – | – | 589.4 | – | 0.38× † | – | – | 0.39× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 335.6 | – | 277.9 | – | – | – | – | 0.83× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 480.1 | – | 364.5 | – | – | – | – | 0.76× † | – | – | – |
| csv | plain_ascii | safe-tuned | 9 | 647.9 | – | 389.4 | – | – | – | – | 0.60× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 9 | 562.2 | – | 402.3 | – | – | – | – | 0.72× † | – | – | – |
| csv | wide_50col | safe-tuned | 6 | 804.0 | – | 695.1 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 127.3 | – | 110.0 | – | – | – | – | 0.86× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 24.1 | – | 18.3 | – | – | – | – | 0.76× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 192.9 | – | 132.1 | – | – | – | – | 0.68× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 13.9 | – | 14.4 | – | – | – | – | 1.04× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 18.7 | – | 12.3 | – | – | – | – | 0.66× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.8 | – | 2.2 | – | – | – | – | 0.76× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 26.7 | – | 21.1 | – | – | – | – | 0.79× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 28.9 | – | 22.3 | – | – | – | – | 0.77× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 128.1 | – | – | – | 49.3 | 74.8 | – | – | – | 0.38× † | 0.58× † |
| image | dec_photo_4k_png | idiomatic-safe | 6 | 644.4 | 618.8 | – | – | 173.0 | – | 0.96× † | – | – | 0.27× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 427.9 | 408.7 | – | – | 82.6 | – | 0.96× † | – | – | 0.19× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 26.3 | – | 66.7 | 197.5 | – | – | – | 2.54× † | 7.50× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 15.0 | – | 30.5 | 125.5 | – | – | – | 2.03× † | 8.35× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 36.6 | – | 93.4 | 245.8 | – | – | – | 2.55× † | 6.72× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 15.6 | – | 37.7 | 111.9 | – | – | – | 2.42× † | 7.19× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M1 (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 218.6 | 375.2 | 492.8 | 1.72× † | 2.25× † |
| fannkuch-redux | strict-1to1 | 10 | 292.0 | 226.2 | 219.2 | 0.77× | 0.75× |
| mandelbrot | strict-1to1-ieee754 | 3 | 1,364.0 | 1,189.2 | 1,260.4 | 0.87× | 0.92× |
| spectral-norm | strict-1to1 | 7 | 385.9 | 410.5 | 337.9 | 1.06× | 0.88× |
| nbody | strict-1to1-soa | 9 | 384.5 | 221.8 | 199.9 | 0.58× | 0.52× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 84.3 | 45.4 | 61.9 | 55.3 | 46.0 | – | 0.54× | 0.73× | 0.66× | 0.55× | – |
| compile-time | mandelbrot | idiomatic-safe | 9 | 249.2 | 304.4 | 271.2 | 316.4 | 263.8 | – | 1.22× | 1.09× | 1.27× | 1.06× | – |
| compile-time | nbody | idiomatic-safe | 9 | 299.2 | 156.5 | 148.8 | 274.0 | 216.0 | – | 0.52× † | 0.50× † | 0.92× † | 0.72× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 47.3 | 18.2 | 18.6 | 21.8 | 15.7 | – | 0.38× | 0.39× | 0.46× | 0.33× | – |
| smhasher3-hash | 16b | idiomatic-safe | 8 | 323.4 | 275.7 | – | – | 272.1 | – | 0.85× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 8 | 293.6 | 248.1 | – | – | 245.7 | – | 0.85× † | – | – | 0.84× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 4 | 585.9 | 238.5 | – | – | 241.0 | – | 0.41× † | – | – | 0.41× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 3 | 1,441.1 | 341.9 | – | – | 276.2 | – | 0.24× † | – | – | 0.19× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 291.2 | – | 204.5 | – | – | – | – | 0.70× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 452.1 | – | 326.9 | – | – | – | – | 0.72× † | – | – | – |
| csv | plain_ascii | safe-tuned | 8 | 695.1 | – | 477.9 | – | – | – | – | 0.69× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 513.3 | – | 366.8 | – | – | – | – | 0.71× † | – | – | – |
| csv | wide_50col | safe-tuned | 7 | 907.3 | – | 591.6 | – | – | – | – | 0.65× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 111.6 | – | 104.1 | – | – | – | – | 0.93× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 19.6 | – | 10.4 | – | – | – | – | 0.53× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 198.3 | – | 86.4 | – | – | – | – | 0.44× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 9.4 | – | 9.7 | – | – | – | – | 1.03× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 14.3 | – | 9.3 | – | – | – | – | 0.65× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 5.8 | – | 4.5 | – | – | – | – | 0.77× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 27.4 | – | 12.2 | – | – | – | – | 0.44× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 20.3 | – | 15.3 | – | – | – | – | 0.75× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 105.9 | – | – | – | 35.3 | 50.4 | – | – | – | 0.33× † | 0.48× † |
| image | dec_photo_4k_png | idiomatic-safe | 4 | 1,225.8 | 903.6 | – | – | 296.5 | – | 0.74× † | – | – | 0.24× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 7 | 706.7 | 442.3 | – | – | 110.8 | – | 0.63× † | – | – | 0.16× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 48.3 | – | 95.0 | 263.4 | – | – | – | 1.97× † | 5.45× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 33.5 | – | 45.1 | 175.6 | – | – | – | 1.35× † | 5.25× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 46.9 | – | 71.0 | 279.7 | – | – | – | 1.51× † | 5.96× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 28.0 | – | 57.5 | 158.1 | – | – | – | 2.06× † | 5.65× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.32× | – | AMD EPYC 9V74 80-Core Processor | 1.33× | – | Apple M1 (Virtual) |
| clbg-kernels | fannkuch-redux | 1.08× | – | AMD EPYC 9V74 80-Core Processor | 1.11× | – | Apple M1 (Virtual) |
| clbg-kernels | mandelbrot | 1.04× | – | AMD EPYC 9V74 80-Core Processor | 1.02× | – | Apple M1 (Virtual) |
| clbg-kernels | spectral-norm | 2.64× | – | AMD EPYC 9V74 80-Core Processor | 2.73× | – | Apple M1 (Virtual) |
| clbg-kernels | nbody | 1.86× | – | AMD EPYC 9V74 80-Core Processor | 2.47× | – | Apple M1 (Virtual) |
| compile-time | heapsort | 1.10× | – | AMD EPYC 7763 64-Core Processor | ≈ 0.92× | – | Apple M1 (Virtual) |
| compile-time | mandelbrot | 1.06× | – | AMD EPYC 7763 64-Core Processor | 1.05× | – | Apple M1 (Virtual) |
| compile-time | nbody | 2.08× | – | AMD EPYC 7763 64-Core Processor | 2.42× | – | Apple M1 (Virtual) |
| compile-time | sieve | 1.15× | – | AMD EPYC 7763 64-Core Processor | 1.26× | – | Apple M1 (Virtual) |
| smhasher3-hash | 16b | 2.64× | – | AMD EPYC 7763 64-Core Processor | 3.19× | – | Apple M1 (Virtual) |
| smhasher3-hash | 64b | 3.65× | – | AMD EPYC 7763 64-Core Processor | 4.26× | – | Apple M1 (Virtual) |
| smhasher3-hash | 256b | 4.33× | – | AMD EPYC 7763 64-Core Processor | 5.18× | – | Apple M1 (Virtual) |
| smhasher3-hash | 64mib | 3.80× | – | AMD EPYC 7763 64-Core Processor | 4.61× | – | Apple M1 (Virtual) |
| csv | heavy_escapes | 1.63× | – | AMD EPYC 7763 64-Core Processor | 1.26× | – | Apple M1 (Virtual) |
| csv | mixed_quotes | 1.44× | – | AMD EPYC 7763 64-Core Processor | 1.28× | – | Apple M1 (Virtual) |
| csv | plain_ascii | 1.24× | – | AMD EPYC 7763 64-Core Processor | 1.23× | – | Apple M1 (Virtual) |
| csv | unicode_utf8 | 1.38× | – | AMD EPYC 7763 64-Core Processor | 1.21× | – | Apple M1 (Virtual) |
| csv | wide_50col | 1.30× | – | AMD EPYC 7763 64-Core Processor | ≈ 1.21× | – | Apple M1 (Virtual) |
| bvr41 | bitset_and | 1.24× | – | AMD EPYC 7763 64-Core Processor | 1.32× | – | Apple M1 (Virtual) |
| bvr41 | hashmap | 1.51× | – | AMD EPYC 7763 64-Core Processor | 1.33× | – | Apple M1 (Virtual) |
| bvr41 | heapsort | 1.09× | – | AMD EPYC 7763 64-Core Processor | ≈ 1.01× | – | Apple M1 (Virtual) |
| bvr41 | map_u64_lookup | 1.33× | – | AMD EPYC 7763 64-Core Processor | 1.31× | – | Apple M1 (Virtual) |
| bvr41 | str_split_lines | 2.59× | – | AMD EPYC 7763 64-Core Processor | 1.25× | – | Apple M1 (Virtual) |
| bvr41 | vec_index_write | 1.16× | – | AMD EPYC 7763 64-Core Processor | ≈ 1.06× | – | Apple M1 (Virtual) |
| bvr41 | vec_push_pop | 1.81× | – | AMD EPYC 7763 64-Core Processor | ≈ 0.96× | – | Apple M1 (Virtual) |
| bvr41 | vec_sum_i64 | 1.95× | – | AMD EPYC 7763 64-Core Processor | 1.55× | – | Apple M1 (Virtual) |
| float-url | float-parse | 1.68× | – | AMD EPYC 7763 64-Core Processor | 1.48× | – | Apple M1 (Virtual) |
| image | dec_photo_4k_png | 1.82× | – | AMD EPYC 9V45 96-Core Processor | 1.90× | – | Apple M1 (Virtual) |
| image | dec_ui_4k_png | 1.51× | – | AMD EPYC 9V45 96-Core Processor | 1.56× | – | Apple M1 (Virtual) |
| toml | parse_locks_batch_5x | 1.63× | – | AMD EPYC 9V45 96-Core Processor | 1.76× | – | Apple M1 (Virtual) |
| toml | parse_manifests_batch_20x | 1.60× | – | AMD EPYC 9V45 96-Core Processor | 1.42× | – | Apple M1 (Virtual) |
| toml | parse_rich_config_1x | 1.35× | – | AMD EPYC 9V45 96-Core Processor | 1.59× | – | Apple M1 (Virtual) |
| toml | parse_zed_lock_10x | 1.55× | – | AMD EPYC 9V45 96-Core Processor | 1.74× | – | Apple M1 (Virtual) |

† The design differs from that of the Lyren port:

| Suite | Program | Language | Difference from the Lyren port |
| --- | --- | --- | --- |
| clbg-kernels | binary-trees | C | takes each node from malloc; the port has the allocator of Lyren |
| clbg-kernels | binary-trees | Blood | takes each node from the allocator of Blood |
| compile-time | nbody | C, Rust, Go, Blood | keeps an array of five bodies; the port keeps one array for each field |
| smhasher3-hash | all | C, Blood | reads whole words from a buffer that is allocated once; the port puts each word together from bytes and grows its buffer |
| csv | all | Rust | allocates and frees a String for each field; the port gives each row an arena |
| bvr41 | map_u64_lookup | Rust | std HashMap with SipHash; the port has env.std.hash_map with hash.mix |
| bvr41 | vec_push_pop | Rust | its Vec reallocates; the arena of the port keeps the buffers it outgrew |
| bvr41 | str_split_lines | Rust | reserves the input text at once; the port grows it in an arena |
| float-url | float-parse | Blood, C++ | parses bytes with Eisel-Lemire; the port checks that the file is UTF-8 first and takes the parser of the standard library of its revision |
| image | all | C, Blood | decodes every kind of PNG with a library; the port has its own inflate and reads the 8-bit RGBA of the corpus |
| toml | all | Rust | builds the borrowed toml::de::DeTable of toml 1.2 in BTreeMaps, not the owned toml::Table; the port copies the text once, keeps the order of the entries and hashes only large tables |
| toml | all | Go | BurntSushi/toml decodes into a map[string]any; the port keeps the entries in the order of the text in nodes of its own |
