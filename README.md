# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ryoppippi.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ryoppippi/blood-benchmarks/actions/runs/52298952691) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · Measured at `7b27de9f5` · [Reproduce with `c2b8df2d3`](https://github.com/ryoppippi/blood-benchmarks/tree/c2b8df2d3c34790706575b73ce58ca1aa4a2a75f)

Directional measurements on shared runners without a lock. Lyren [`aa6578974`](https://github.com/ubugeeei-prod/lyren/commit/aa6578974f38c16eb33e626af3cc40175402faa7c7a0a94368b4337517b2cf31). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ryoppippi/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels on Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz; compile-time, bvr41 on Intel(R) Xeon(R) 6975P-C; smhasher3-hash, csv, float-url on AMD EPYC 7763 64-Core Processor; image, toml on AMD EPYC 9V74 80-Core Processor.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.25 (ms) | C ÷ Lyren | Blood 0.0.25 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 220.6 | 368.9 | 394.2 | 1.67× † | 1.79× † |
| fannkuch-redux | strict-1to1 | 10 | 324.2 | 214.0 | 243.4 | 0.66× | 0.75× |
| mandelbrot | strict-1to1-ieee754 | 3 | 1,460.6 | 1,321.3 | 1,326.2 | 0.90× | 0.91× |
| spectral-norm | strict-1to1 | 7 | 525.9 | 295.0 | 296.9 | 0.56× | 0.56× |
| nbody | strict-1to1-soa | 7 | 834.3 | 210.9 | 267.5 | 0.25× | 0.32× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.25 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.25 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 81.8 | 52.8 | 60.6 | 62.3 | 57.6 | – | 0.65× | 0.74× | 0.76× | 0.70× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 229.7 | 202.6 | 202.5 | 212.5 | 203.0 | – | 0.88× | 0.88× | 0.93× | 0.88× | – |
| compile-time | nbody | idiomatic-safe | 7 | 592.3 | 166.9 | 195.1 | 343.4 | 155.9 | – | 0.28× † | 0.33× † | 0.58× † | 0.26× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 60.4 | 36.4 | 36.2 | 41.9 | 35.9 | – | 0.60× | 0.60× | 0.69× | 0.59× | – |
| smhasher3-hash | 16b | idiomatic-safe | 9 | 410.6 | 226.4 | – | – | 242.0 | – | 0.55× † | – | – | 0.59× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 8 | 442.9 | 226.4 | – | – | 227.1 | – | 0.51× † | – | – | 0.51× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 4 | 1,071.8 | 278.3 | – | – | 255.2 | – | 0.26× † | – | – | 0.24× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 3 | 2,191.9 | 595.1 | – | – | 571.7 | – | 0.27× † | – | – | 0.26× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 394.8 | – | 278.5 | – | – | – | – | 0.71× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 583.0 | – | 365.2 | – | – | – | – | 0.63× † | – | – | – |
| csv | plain_ascii | safe-tuned | 8 | 809.6 | – | 388.3 | – | – | – | – | 0.48× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 9 | 689.2 | – | 402.0 | – | – | – | – | 0.58× † | – | – | – |
| csv | wide_50col | safe-tuned | 6 | 1,008.1 | – | 705.7 | – | – | – | – | 0.70× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 124.1 | – | 107.2 | – | – | – | – | 0.86× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 21.8 | – | 14.8 | – | – | – | – | 0.68× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 210.7 | – | 133.8 | – | – | – | – | 0.63× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 13.8 | – | 9.3 | – | – | – | – | 0.68× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 13.0 | – | 8.9 | – | – | – | – | 0.69× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.3 | – | 1.4 | – | – | – | – | 0.62× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 22.3 | – | 14.7 | – | – | – | – | 0.66× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 25.1 | – | 14.3 | – | – | – | – | 0.57× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 189.7 | – | – | – | 49.2 | 74.6 | – | – | – | 0.26× † | 0.39× † |
| image | dec_photo_4k_png | idiomatic-safe | 4 | 1,209.6 | 799.4 | – | – | 227.2 | – | 0.66× † | – | – | 0.19× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 7 | 611.8 | 527.0 | – | – | 106.1 | – | 0.86× † | – | – | 0.17× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 47.6 | – | 98.7 | 288.3 | – | – | – | 2.07× † | 6.06× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 27.7 | – | 46.1 | 192.5 | – | – | – | 1.67× † | 6.96× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 66.0 | – | 137.9 | 382.2 | – | – | – | 2.09× † | 5.79× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 31.3 | – | 56.8 | 163.1 | – | – | – | 1.81× † | 5.20× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M1 (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.25 (ms) | C ÷ Lyren | Blood 0.0.25 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 242.0 | 328.0 | 438.1 | 1.36× † | 1.81× † |
| fannkuch-redux | strict-1to1 | 10 | 348.6 | 233.3 | 224.2 | 0.67× | 0.64× |
| mandelbrot | strict-1to1-ieee754 | 4 | 1,244.9 | 1,216.3 | 1,151.6 | 0.98× | 0.93× |
| spectral-norm | strict-1to1 | 7 | 506.2 | 409.7 | 319.5 | 0.81× | 0.63× |
| nbody | strict-1to1-soa | 8 | 660.7 | 211.6 | 186.7 | 0.32× | 0.28× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.25 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.25 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 134.9 | 85.6 | 145.9 | 94.0 | 104.8 | – | 0.63× | 1.08× | 0.70× | 0.78× | – |
| compile-time | mandelbrot | idiomatic-safe | 7 | 366.1 | 417.3 | 377.9 | 417.3 | 361.1 | – | 1.14× | 1.03× | 1.14× | 0.99× | – |
| compile-time | nbody | idiomatic-safe | 5 | 837.2 | 235.3 | 225.6 | 401.6 | 328.3 | – | 0.28× † | 0.27× † | 0.48× † | 0.39× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 85.6 | 28.1 | 29.8 | 36.0 | 29.2 | – | 0.33× | 0.35× | 0.42× | 0.34× | – |
| smhasher3-hash | 16b | idiomatic-safe | 6 | 652.1 | 338.0 | – | – | 329.6 | – | 0.52× † | – | – | 0.51× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 6 | 632.2 | 301.5 | – | – | 302.7 | – | 0.48× † | – | – | 0.48× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 3 | 1,382.3 | 337.5 | – | – | 318.4 | – | 0.24× † | – | – | 0.23× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 3 | 3,022.1 | 374.7 | – | – | 375.9 | – | 0.12× † | – | – | 0.12× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 372.4 | – | 209.1 | – | – | – | – | 0.56× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 9 | 611.8 | – | 376.9 | – | – | – | – | 0.62× † | – | – | – |
| csv | plain_ascii | safe-tuned | 7 | 835.3 | – | 479.5 | – | – | – | – | 0.57× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 8 | 754.6 | – | 467.2 | – | – | – | – | 0.62× † | – | – | – |
| csv | wide_50col | safe-tuned | 6 | 941.1 | – | 543.6 | – | – | – | – | 0.58× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 181.8 | – | 141.7 | – | – | – | – | 0.78× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 47.0 | – | 20.5 | – | – | – | – | 0.44× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 408.1 | – | 353.3 | – | – | – | – | 0.87× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 33.6 | – | 28.5 | – | – | – | – | 0.85× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 25.6 | – | 16.6 | – | – | – | – | 0.65× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 11.6 | – | 9.3 | – | – | – | – | 0.80× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 41.9 | – | 21.1 | – | – | – | – | 0.50× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 35.9 | – | 21.2 | – | – | – | – | 0.59× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 178.4 | – | – | – | 41.4 | 57.3 | – | – | – | 0.23× † | 0.32× † |
| image | dec_photo_4k_png | idiomatic-safe | 4 | 1,093.8 | 801.6 | – | – | 247.3 | – | 0.73× † | – | – | 0.23× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 7 | 713.2 | 444.2 | – | – | 113.1 | – | 0.62× † | – | – | 0.16× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 64.5 | – | 107.3 | 288.7 | – | – | – | 1.66× † | 4.48× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 30.4 | – | 39.9 | 174.5 | – | – | – | 1.31× † | 5.74× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 61.5 | – | 87.1 | 363.5 | – | – | – | 1.42× † | 5.91× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 34.6 | – | 59.7 | 150.9 | – | – | – | 1.72× † | 4.36× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `7faf27d92` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | ≈ 1.00× | – | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | 1.13× | – | Apple M1 (Virtual) |
| clbg-kernels | fannkuch-redux | 0.99× | – | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | ≈ 0.93× | – | Apple M1 (Virtual) |
| clbg-kernels | mandelbrot | 1.04× | – | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | 1.10× | – | Apple M1 (Virtual) |
| clbg-kernels | spectral-norm | 2.31× | – | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | 1.80× | – | Apple M1 (Virtual) |
| clbg-kernels | nbody | 1.39× | – | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | 1.32× | – | Apple M1 (Virtual) |
| compile-time | heapsort | 1.05× | 1.04× | Intel(R) Xeon(R) 6975P-C | ≈ 0.97× | – | Apple M1 (Virtual) |
| compile-time | mandelbrot | 1.07× | 1.32× | Intel(R) Xeon(R) 6975P-C | ≈ 1.01× | – | Apple M1 (Virtual) |
| compile-time | nbody | 1.35× | 1.32× | Intel(R) Xeon(R) 6975P-C | 1.35× | – | Apple M1 (Virtual) |
| compile-time | sieve | 1.14× | 1.15× | Intel(R) Xeon(R) 6975P-C | ≈ 1.01× | – | Apple M1 (Virtual) |
| smhasher3-hash | 16b | 1.95× | – | AMD EPYC 7763 64-Core Processor | 2.18× | – | Apple M1 (Virtual) |
| smhasher3-hash | 64b | 2.32× | – | AMD EPYC 7763 64-Core Processor | 2.46× | – | Apple M1 (Virtual) |
| smhasher3-hash | 256b | 2.53× | – | AMD EPYC 7763 64-Core Processor | 3.53× | – | Apple M1 (Virtual) |
| smhasher3-hash | 64mib | 2.61× | – | AMD EPYC 7763 64-Core Processor | 2.82× | – | Apple M1 (Virtual) |
| csv | heavy_escapes | 1.39× | – | AMD EPYC 7763 64-Core Processor | ≈ 1.08× | – | Apple M1 (Virtual) |
| csv | mixed_quotes | 1.18× | – | AMD EPYC 7763 64-Core Processor | ≈ 1.05× | – | Apple M1 (Virtual) |
| csv | plain_ascii | 0.99× | – | AMD EPYC 7763 64-Core Processor | ≈ 0.99× | – | Apple M1 (Virtual) |
| csv | unicode_utf8 | 1.12× | – | AMD EPYC 7763 64-Core Processor | ≈ 1.05× | – | Apple M1 (Virtual) |
| csv | wide_50col | 1.04× | – | AMD EPYC 7763 64-Core Processor | 1.10× | – | Apple M1 (Virtual) |
| bvr41 | bitset_and | 1.14× | 1.76× | Intel(R) Xeon(R) 6975P-C | 1.13× | – | Apple M1 (Virtual) |
| bvr41 | hashmap | 1.25× | 1.31× | Intel(R) Xeon(R) 6975P-C | ≈ 1.34× | – | Apple M1 (Virtual) |
| bvr41 | heapsort | ≈ 1.00× | 1.08× | Intel(R) Xeon(R) 6975P-C | ≈ 1.06× | – | Apple M1 (Virtual) |
| bvr41 | map_u64_lookup | 1.16× | 1.20× | Intel(R) Xeon(R) 6975P-C | ≈ 1.22× | – | Apple M1 (Virtual) |
| bvr41 | str_split_lines | 2.76× | 1.36× | Intel(R) Xeon(R) 6975P-C | 1.35× | – | Apple M1 (Virtual) |
| bvr41 | vec_index_write | ≈ 0.99× | 1.00× | Intel(R) Xeon(R) 6975P-C | ≈ 1.03× | – | Apple M1 (Virtual) |
| bvr41 | vec_push_pop | 1.71× | 1.45× | Intel(R) Xeon(R) 6975P-C | 1.11× | – | Apple M1 (Virtual) |
| bvr41 | vec_sum_i64 | 1.60× | 1.61× | Intel(R) Xeon(R) 6975P-C | 1.46× | – | Apple M1 (Virtual) |
| float-url | float-parse | 1.13× | – | AMD EPYC 7763 64-Core Processor | ≈ 1.04× | – | Apple M1 (Virtual) |
| image | dec_photo_4k_png | 1.62× | – | AMD EPYC 9V74 80-Core Processor | 1.97× | – | Apple M1 (Virtual) |
| image | dec_ui_4k_png | 1.50× | – | AMD EPYC 9V74 80-Core Processor | 1.56× | – | Apple M1 (Virtual) |
| toml | parse_locks_batch_5x | 1.40× | – | AMD EPYC 9V74 80-Core Processor | 1.48× | – | Apple M1 (Virtual) |
| toml | parse_manifests_batch_20x | 1.34× | – | AMD EPYC 9V74 80-Core Processor | 1.41× | – | Apple M1 (Virtual) |
| toml | parse_rich_config_1x | 1.18× | – | AMD EPYC 9V74 80-Core Processor | ≈ 1.28× | – | Apple M1 (Virtual) |
| toml | parse_zed_lock_10x | 1.20× | – | AMD EPYC 9V74 80-Core Processor | 1.41× | – | Apple M1 (Virtual) |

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
