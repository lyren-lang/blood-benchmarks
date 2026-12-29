# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ryoppippi.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ryoppippi/blood-benchmarks/actions/runs/52424574703) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ryoppippi/blood-benchmarks/tree/1fcdde70ad6a86fd087943338d66885ed086347f)

Directional measurements on shared runners without a lock. Lyren [`46be5d931`](https://github.com/ubugeeei-prod/lyren/commit/46be5d931c4b33a869d92d677e6249579195c52dbd06a452257b306f845e3133). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ryoppippi/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels on AMD EPYC 9V74 80-Core Processor; compile-time, bvr41, image, toml on AMD EPYC 9V45 96-Core Processor; smhasher3-hash, csv, float-url on AMD EPYC 7763 64-Core Processor.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 155.0 | 384.0 | 414.9 | 2.48× † | 2.68× † |
| fannkuch-redux | strict-1to1 | 10 | 298.7 | 277.6 | 258.0 | 0.93× | 0.86× |
| mandelbrot | strict-1to1-ieee754 | 3 | 1,300.0 | 1,263.5 | 1,266.4 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 7 | 420.6 | 398.2 | 417.0 | 0.95× | 0.99× |
| nbody | strict-1to1-soa | 7 | 639.5 | 225.7 | 260.6 | 0.35× | 0.41× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 58.7 | 45.3 | 46.3 | 53.5 | 46.6 | – | 0.77× | 0.79× | 0.91× | 0.79× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 184.9 | 188.5 | 189.9 | 198.6 | 186.2 | – | 1.02× | 1.03× | 1.07× | 1.01× | – |
| compile-time | nbody | idiomatic-safe | 9 | 314.3 | 166.9 | 170.4 | 304.4 | 157.4 | – | 0.53× † | 0.54× † | 0.97× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 46.1 | 14.0 | 14.2 | 20.2 | 14.1 | – | 0.30× | 0.31× | 0.44× | 0.30× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 302.7 | 226.2 | – | – | 250.1 | – | 0.75× † | – | – | 0.83× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 9 | 279.2 | 226.4 | – | – | 225.4 | – | 0.81× † | – | – | 0.81× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 4 | 626.9 | 278.1 | – | – | 255.3 | – | 0.44× † | – | – | 0.41× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 3 | 1,503.3 | 541.7 | – | – | 548.9 | – | 0.36× † | – | – | 0.37× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 334.6 | – | 280.3 | – | – | – | – | 0.84× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 479.2 | – | 367.4 | – | – | – | – | 0.77× † | – | – | – |
| csv | plain_ascii | safe-tuned | 9 | 648.0 | – | 390.4 | – | – | – | – | 0.60× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 9 | 560.7 | – | 404.2 | – | – | – | – | 0.72× † | – | – | – |
| csv | wide_50col | safe-tuned | 6 | 805.0 | – | 708.2 | – | – | – | – | 0.88× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 105.4 | – | 96.3 | – | – | – | – | 0.91× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 21.0 | – | 15.7 | – | – | – | – | 0.75× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 144.4 | – | 107.1 | – | – | – | – | 0.74× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 9.8 | – | 7.7 | – | – | – | – | 0.79× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 10.6 | – | 8.8 | – | – | – | – | 0.83× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.8 | – | 1.7 | – | – | – | – | 0.95× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 19.4 | – | 15.8 | – | – | – | – | 0.82× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 19.5 | – | 16.4 | – | – | – | – | 0.84× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 126.6 | – | – | – | 48.5 | 74.1 | – | – | – | 0.38× † | 0.59× † |
| image | dec_photo_4k_png | idiomatic-safe | 6 | 641.6 | 624.6 | – | – | 177.8 | – | 0.97× † | – | – | 0.28× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 440.0 | 418.8 | – | – | 85.4 | – | 0.95× † | – | – | 0.19× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 25.8 | – | 66.4 | 191.8 | – | – | – | 2.57× † | 7.44× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 14.9 | – | 31.0 | 125.9 | – | – | – | 2.08× † | 8.45× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 36.6 | – | 94.1 | 266.9 | – | – | – | 2.57× † | 7.28× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 15.2 | – | 37.6 | 110.5 | – | – | – | 2.47× † | 7.25× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M1 (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 203.1 | 369.8 | 462.7 | 1.82× † | 2.28× † |
| fannkuch-redux | strict-1to1 | 10 | 294.7 | 232.2 | 222.7 | 0.79× | 0.76× |
| mandelbrot | strict-1to1-ieee754 | 4 | 1,189.3 | 1,223.2 | 1,161.0 | 1.03× | 0.98× |
| spectral-norm | strict-1to1 | 8 | 344.7 | 391.4 | 333.1 | 1.14× | 0.97× |
| nbody | strict-1to1-soa | 7 | 502.8 | 265.9 | 242.1 | 0.53× | 0.48× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 135.7 | 74.5 | 105.8 | 78.5 | 86.4 | – | 0.55× | 0.78× | 0.58× | 0.64× | – |
| compile-time | mandelbrot | idiomatic-safe | 8 | 316.8 | 357.8 | 318.5 | 353.4 | 308.3 | – | 1.13× | 1.01× | 1.12× | 0.97× | – |
| compile-time | nbody | idiomatic-safe | 6 | 409.4 | 205.7 | 198.6 | 380.6 | 278.0 | – | 0.50× † | 0.49× † | 0.93× † | 0.68× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 63.8 | 28.3 | 26.7 | 35.9 | 24.7 | – | 0.44× | 0.42× | 0.56× | 0.39× | – |
| smhasher3-hash | 16b | idiomatic-safe | 8 | 367.0 | 282.5 | – | – | 285.5 | – | 0.77× † | – | – | 0.78× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 7 | 306.7 | 253.3 | – | – | 252.1 | – | 0.83× † | – | – | 0.82× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 4 | 640.8 | 289.0 | – | – | 280.5 | – | 0.45× † | – | – | 0.44× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 3 | 1,429.1 | 283.8 | – | – | 243.3 | – | 0.20× † | – | – | 0.17× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 301.5 | – | 222.1 | – | – | – | – | 0.74× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 453.7 | – | 344.0 | – | – | – | – | 0.76× † | – | – | – |
| csv | plain_ascii | safe-tuned | 7 | 793.1 | – | 470.5 | – | – | – | – | 0.59× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 519.5 | – | 368.5 | – | – | – | – | 0.71× † | – | – | – |
| csv | wide_50col | safe-tuned | 7 | 870.0 | – | 623.5 | – | – | – | – | 0.72× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 156.0 | – | 146.1 | – | – | – | – | 0.94× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 46.8 | – | 20.3 | – | – | – | – | 0.43× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 588.0 | – | 373.1 | – | – | – | – | 0.63× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 30.2 | – | 32.5 | – | – | – | – | 1.08× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 19.9 | – | 12.7 | – | – | – | – | 0.64× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 9.0 | – | 6.3 | – | – | – | – | 0.70× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 35.1 | – | 18.3 | – | – | – | – | 0.52× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 29.8 | – | 18.7 | – | – | – | – | 0.63× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 126.1 | – | – | – | 43.2 | 65.5 | – | – | – | 0.34× † | 0.52× † |
| image | dec_photo_4k_png | idiomatic-safe | 5 | 977.1 | 675.3 | – | – | 200.1 | – | 0.69× † | – | – | 0.20× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 8 | 626.6 | 391.7 | – | – | 90.5 | – | 0.63× † | – | – | 0.14× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 38.7 | – | 76.1 | 219.0 | – | – | – | 1.97× † | 5.66× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 25.6 | – | 37.5 | 146.6 | – | – | – | 1.46× † | 5.72× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 43.2 | – | 65.0 | 242.4 | – | – | – | 1.50× † | 5.61× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 22.6 | – | 43.1 | 119.6 | – | – | – | 1.90× † | 5.29× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.32× | – | AMD EPYC 9V74 80-Core Processor | 1.40× | – | Apple M1 (Virtual) |
| clbg-kernels | fannkuch-redux | 1.08× | – | AMD EPYC 9V74 80-Core Processor | ≈ 1.16× | – | Apple M1 (Virtual) |
| clbg-kernels | mandelbrot | 1.04× | – | AMD EPYC 9V74 80-Core Processor | ≈ 0.99× | – | Apple M1 (Virtual) |
| clbg-kernels | spectral-norm | 2.68× | – | AMD EPYC 9V74 80-Core Processor | 2.60× | – | Apple M1 (Virtual) |
| clbg-kernels | nbody | 1.86× | – | AMD EPYC 9V74 80-Core Processor | 2.31× | – | Apple M1 (Virtual) |
| compile-time | heapsort | 1.11× | – | AMD EPYC 9V45 96-Core Processor | 0.83× | – | Apple M1 (Virtual) |
| compile-time | mandelbrot | 1.14× | – | AMD EPYC 9V45 96-Core Processor | ≈ 0.96× | – | Apple M1 (Virtual) |
| compile-time | nbody | 1.96× | – | AMD EPYC 9V45 96-Core Processor | 2.54× | – | Apple M1 (Virtual) |
| compile-time | sieve | 0.87× | – | AMD EPYC 9V45 96-Core Processor | ≈ 1.23× | – | Apple M1 (Virtual) |
| smhasher3-hash | 16b | 2.64× | – | AMD EPYC 7763 64-Core Processor | 3.09× | – | Apple M1 (Virtual) |
| smhasher3-hash | 64b | 3.66× | – | AMD EPYC 7763 64-Core Processor | 4.29× | – | Apple M1 (Virtual) |
| smhasher3-hash | 256b | 4.32× | – | AMD EPYC 7763 64-Core Processor | 5.25× | – | Apple M1 (Virtual) |
| smhasher3-hash | 64mib | 3.80× | – | AMD EPYC 7763 64-Core Processor | 4.66× | – | Apple M1 (Virtual) |
| csv | heavy_escapes | 1.64× | – | AMD EPYC 7763 64-Core Processor | 1.26× | – | Apple M1 (Virtual) |
| csv | mixed_quotes | 1.43× | – | AMD EPYC 7763 64-Core Processor | 1.32× | – | Apple M1 (Virtual) |
| csv | plain_ascii | 1.24× | – | AMD EPYC 7763 64-Core Processor | ≈ 1.11× | – | Apple M1 (Virtual) |
| csv | unicode_utf8 | 1.38× | – | AMD EPYC 7763 64-Core Processor | 1.21× | – | Apple M1 (Virtual) |
| csv | wide_50col | 1.30× | – | AMD EPYC 7763 64-Core Processor | 1.16× | – | Apple M1 (Virtual) |
| bvr41 | bitset_and | 1.20× | – | AMD EPYC 9V45 96-Core Processor | 1.28× | – | Apple M1 (Virtual) |
| bvr41 | hashmap | 1.46× | – | AMD EPYC 9V45 96-Core Processor | 1.37× | – | Apple M1 (Virtual) |
| bvr41 | heapsort | 1.14× | – | AMD EPYC 9V45 96-Core Processor | 0.84× | – | Apple M1 (Virtual) |
| bvr41 | map_u64_lookup | 1.26× | – | AMD EPYC 9V45 96-Core Processor | 1.47× | – | Apple M1 (Virtual) |
| bvr41 | str_split_lines | 3.18× | – | AMD EPYC 9V45 96-Core Processor | 1.26× | – | Apple M1 (Virtual) |
| bvr41 | vec_index_write | 1.21× | – | AMD EPYC 9V45 96-Core Processor | ≈ 0.98× | – | Apple M1 (Virtual) |
| bvr41 | vec_push_pop | 1.89× | – | AMD EPYC 9V45 96-Core Processor | 1.24× | – | Apple M1 (Virtual) |
| bvr41 | vec_sum_i64 | 1.99× | – | AMD EPYC 9V45 96-Core Processor | 1.52× | – | Apple M1 (Virtual) |
| float-url | float-parse | 1.69× | – | AMD EPYC 7763 64-Core Processor | 1.61× | – | Apple M1 (Virtual) |
| image | dec_photo_4k_png | 1.82× | – | AMD EPYC 9V45 96-Core Processor | 1.77× | – | Apple M1 (Virtual) |
| image | dec_ui_4k_png | 1.50× | – | AMD EPYC 9V45 96-Core Processor | 1.49× | – | Apple M1 (Virtual) |
| toml | parse_locks_batch_5x | 1.65× | – | AMD EPYC 9V45 96-Core Processor | 1.85× | – | Apple M1 (Virtual) |
| toml | parse_manifests_batch_20x | 1.60× | – | AMD EPYC 9V45 96-Core Processor | 1.55× | – | Apple M1 (Virtual) |
| toml | parse_rich_config_1x | 1.36× | – | AMD EPYC 9V45 96-Core Processor | 1.49× | – | Apple M1 (Virtual) |
| toml | parse_zed_lock_10x | 1.55× | – | AMD EPYC 9V45 96-Core Processor | 1.73× | – | Apple M1 (Virtual) |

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
