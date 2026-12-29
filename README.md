# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ryoppippi.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ryoppippi/blood-benchmarks/actions/runs/52442041804) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ryoppippi/blood-benchmarks/tree/ff0be6d068476b2118b833d23da6f524b6b4825c)

Directional measurements on shared runners without a lock. Lyren [`46be5d931`](https://github.com/ubugeeei-prod/lyren/commit/46be5d931c4b33a869d92d677e6249579195c52dbd06a452257b306f845e3133). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ryoppippi/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url, image, toml on AMD EPYC 7763 64-Core Processor; compile-time, bvr41 on Intel(R) Xeon(R) 6973P-C.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 153.4 | 394.7 | 425.8 | 2.57× † | 2.78× † |
| fannkuch-redux | strict-1to1 | 10 | 256.0 | 244.4 | 216.6 | 0.95× | 0.85× |
| mandelbrot | strict-1to1-ieee754 | 4 | 1,116.6 | 1,116.5 | 1,116.3 | 1.00× | 1.00× |
| spectral-norm | strict-1to1 | 8 | 355.1 | 352.4 | 360.9 | 0.99× | 1.02× |
| nbody | strict-1to1-soa | 7 | 578.9 | 203.8 | 247.4 | 0.35× | 0.43× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 67.7 | 48.4 | 57.2 | 58.1 | 52.6 | – | 0.72× | 0.85× | 0.86× | 0.78× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 190.1 | 186.8 | 186.5 | 196.6 | 187.4 | – | 0.98× | 0.98× | 1.03× | 0.99× | – |
| compile-time | nbody | idiomatic-safe | 9 | 300.7 | 154.5 | 180.0 | 317.3 | 144.1 | – | 0.51× † | 0.60× † | 1.06× † | 0.48× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 55.7 | 33.1 | 33.1 | 40.3 | 34.2 | – | 0.60× | 0.59× | 0.72× | 0.61× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 303.1 | 226.4 | – | – | 250.3 | – | 0.75× † | – | – | 0.83× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 9 | 279.2 | 226.5 | – | – | 225.1 | – | 0.81× † | – | – | 0.81× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 4 | 628.3 | 278.2 | – | – | 255.4 | – | 0.44× † | – | – | 0.41× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 3 | 1,500.0 | 565.2 | – | – | 569.5 | – | 0.38× † | – | – | 0.38× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 336.5 | – | 278.2 | – | – | – | – | 0.83× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 480.9 | – | 364.3 | – | – | – | – | 0.76× † | – | – | – |
| csv | plain_ascii | safe-tuned | 9 | 648.3 | – | 387.8 | – | – | – | – | 0.60× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 9 | 563.3 | – | 400.8 | – | – | – | – | 0.71× † | – | – | – |
| csv | wide_50col | safe-tuned | 6 | 807.2 | – | 703.9 | – | – | – | – | 0.87× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 111.8 | – | 98.9 | – | – | – | – | 0.88× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 17.4 | – | 14.4 | – | – | – | – | 0.83× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 178.7 | – | 124.3 | – | – | – | – | 0.70× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 11.8 | – | 9.6 | – | – | – | – | 0.81× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 10.6 | – | 8.3 | – | – | – | – | 0.78× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.6 | – | 1.3 | – | – | – | – | 0.81× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 16.6 | – | 13.3 | – | – | – | – | 0.80× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 20.4 | – | 13.8 | – | – | – | – | 0.67× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 128.4 | – | – | – | 49.1 | 74.4 | – | – | – | 0.38× † | 0.58× † |
| image | dec_photo_4k_png | idiomatic-safe | 4 | 951.1 | 866.5 | – | – | 247.5 | – | 0.91× † | – | – | 0.26× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 7 | 633.9 | 553.6 | – | – | 110.7 | – | 0.87× † | – | – | 0.17× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 44.6 | – | 106.6 | 349.8 | – | – | – | 2.39× † | 7.84× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 25.9 | – | 51.6 | 225.6 | – | – | – | 1.99× † | 8.71× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 61.2 | – | 135.3 | 412.2 | – | – | – | 2.21× † | 6.74× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 29.4 | – | 59.8 | 198.8 | – | – | – | 2.03× † | 6.75× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M1 (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 186.4 | 324.2 | 428.6 | 1.74× † | 2.30× † |
| fannkuch-redux | strict-1to1 | 10 | 296.0 | 230.6 | 224.9 | 0.78× | 0.76× |
| mandelbrot | strict-1to1-ieee754 | 3 | 1,226.6 | 1,233.8 | 1,226.0 | 1.01× | 1.00× |
| spectral-norm | strict-1to1 | 8 | 373.9 | 407.5 | 309.0 | 1.09× | 0.83× |
| nbody | strict-1to1-soa | 9 | 351.3 | 217.1 | 199.2 | 0.62× | 0.57× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 116.2 | 64.8 | 87.0 | 69.6 | 73.9 | – | 0.56× | 0.75× | 0.60× | 0.64× | – |
| compile-time | mandelbrot | idiomatic-safe | 8 | 285.5 | 373.8 | 319.3 | 364.7 | 313.3 | – | 1.31× | 1.12× | 1.28× | 1.10× | – |
| compile-time | nbody | idiomatic-safe | 6 | 426.0 | 226.0 | 184.3 | 350.0 | 275.8 | – | 0.53× † | 0.43× † | 0.82× † | 0.65× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 62.3 | 19.7 | 23.2 | 32.3 | 26.4 | – | 0.32× | 0.37× | 0.52× | 0.42× | – |
| smhasher3-hash | 16b | idiomatic-safe | 7 | 402.3 | 322.1 | – | – | 314.0 | – | 0.80× † | – | – | 0.78× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 7 | 319.3 | 262.3 | – | – | 259.3 | – | 0.82× † | – | – | 0.81× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 4 | 542.1 | 237.4 | – | – | 245.1 | – | 0.44× † | – | – | 0.45× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 3 | 1,275.8 | 260.9 | – | – | 268.8 | – | 0.20× † | – | – | 0.21× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 382.6 | – | 289.9 | – | – | – | – | 0.76× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 9 | 550.7 | – | 385.4 | – | – | – | – | 0.70× † | – | – | – |
| csv | plain_ascii | safe-tuned | 6 | 804.5 | – | 575.5 | – | – | – | – | 0.72× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 533.4 | – | 388.4 | – | – | – | – | 0.73× † | – | – | – |
| csv | wide_50col | safe-tuned | 7 | 861.6 | – | 576.5 | – | – | – | – | 0.67× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 130.6 | – | 111.4 | – | – | – | – | 0.85× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 28.1 | – | 13.7 | – | – | – | – | 0.49× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 361.4 | – | 190.0 | – | – | – | – | 0.53× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 13.8 | – | 13.7 | – | – | – | – | 1.00× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 17.0 | – | 10.9 | – | – | – | – | 0.64× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 9.4 | – | 6.5 | – | – | – | – | 0.69× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 32.5 | – | 19.7 | – | – | – | – | 0.60× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 31.9 | – | 21.7 | – | – | – | – | 0.68× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 117.8 | – | – | – | 38.0 | 55.4 | – | – | – | 0.32× † | 0.47× † |
| image | dec_photo_4k_png | idiomatic-safe | 4 | 1,046.3 | 757.2 | – | – | 230.8 | – | 0.72× † | – | – | 0.22× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 7 | 643.1 | 412.1 | – | – | 102.1 | – | 0.64× † | – | – | 0.16× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 56.7 | – | 112.1 | 352.6 | – | – | – | 1.98× † | 6.22× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 38.7 | – | 53.9 | 214.5 | – | – | – | 1.39× † | 5.54× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 65.3 | – | 93.1 | 364.8 | – | – | – | 1.43× † | 5.59× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 29.1 | – | 58.5 | 152.6 | – | – | – | 2.01× † | 5.24× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.43× | – | AMD EPYC 7763 64-Core Processor | 1.47× | – | Apple M1 (Virtual) |
| clbg-kernels | fannkuch-redux | 1.12× | – | AMD EPYC 7763 64-Core Processor | 1.16× | – | Apple M1 (Virtual) |
| clbg-kernels | mandelbrot | 1.07× | – | AMD EPYC 7763 64-Core Processor | 1.11× | – | Apple M1 (Virtual) |
| clbg-kernels | spectral-norm | 2.89× | – | AMD EPYC 7763 64-Core Processor | 2.69× | – | Apple M1 (Virtual) |
| clbg-kernels | nbody | 2.01× | – | AMD EPYC 7763 64-Core Processor | 2.86× | – | Apple M1 (Virtual) |
| compile-time | heapsort | 1.16× | – | Intel(R) Xeon(R) 6973P-C | ≈ 0.92× | – | Apple M1 (Virtual) |
| compile-time | mandelbrot | 1.19× | – | Intel(R) Xeon(R) 6973P-C | ≈ 1.13× | – | Apple M1 (Virtual) |
| compile-time | nbody | 2.46× | – | Intel(R) Xeon(R) 6973P-C | 2.48× | – | Apple M1 (Virtual) |
| compile-time | sieve | 1.14× | – | Intel(R) Xeon(R) 6973P-C | ≈ 1.20× | – | Apple M1 (Virtual) |
| smhasher3-hash | 16b | 2.64× | – | AMD EPYC 7763 64-Core Processor | 3.19× | – | Apple M1 (Virtual) |
| smhasher3-hash | 64b | 3.66× | – | AMD EPYC 7763 64-Core Processor | 4.42× | – | Apple M1 (Virtual) |
| smhasher3-hash | 256b | 4.32× | – | AMD EPYC 7763 64-Core Processor | 5.72× | – | Apple M1 (Virtual) |
| smhasher3-hash | 64mib | 3.81× | – | AMD EPYC 7763 64-Core Processor | 5.03× | – | Apple M1 (Virtual) |
| csv | heavy_escapes | 1.63× | – | AMD EPYC 7763 64-Core Processor | 1.34× | – | Apple M1 (Virtual) |
| csv | mixed_quotes | 1.43× | – | AMD EPYC 7763 64-Core Processor | 1.29× | – | Apple M1 (Virtual) |
| csv | plain_ascii | 1.24× | – | AMD EPYC 7763 64-Core Processor | 1.37× | – | Apple M1 (Virtual) |
| csv | unicode_utf8 | 1.37× | – | AMD EPYC 7763 64-Core Processor | 1.20× | – | Apple M1 (Virtual) |
| csv | wide_50col | 1.30× | – | AMD EPYC 7763 64-Core Processor | 1.18× | – | Apple M1 (Virtual) |
| bvr41 | bitset_and | 1.17× | – | Intel(R) Xeon(R) 6973P-C | 1.20× | – | Apple M1 (Virtual) |
| bvr41 | hashmap | 1.52× | – | Intel(R) Xeon(R) 6973P-C | 1.28× | – | Apple M1 (Virtual) |
| bvr41 | heapsort | 1.10× | – | Intel(R) Xeon(R) 6973P-C | 0.79× | – | Apple M1 (Virtual) |
| bvr41 | map_u64_lookup | 1.32× | – | Intel(R) Xeon(R) 6973P-C | 1.37× | – | Apple M1 (Virtual) |
| bvr41 | str_split_lines | 3.11× | – | Intel(R) Xeon(R) 6973P-C | 1.23× | – | Apple M1 (Virtual) |
| bvr41 | vec_index_write | 1.31× | – | Intel(R) Xeon(R) 6973P-C | ≈ 1.34× | – | Apple M1 (Virtual) |
| bvr41 | vec_push_pop | 2.09× | – | Intel(R) Xeon(R) 6973P-C | 1.23× | – | Apple M1 (Virtual) |
| bvr41 | vec_sum_i64 | 1.92× | – | Intel(R) Xeon(R) 6973P-C | 1.45× | – | Apple M1 (Virtual) |
| float-url | float-parse | 1.67× | – | AMD EPYC 7763 64-Core Processor | 1.41× | – | Apple M1 (Virtual) |
| image | dec_photo_4k_png | 2.14× | – | AMD EPYC 7763 64-Core Processor | 1.86× | – | Apple M1 (Virtual) |
| image | dec_ui_4k_png | 1.50× | – | AMD EPYC 7763 64-Core Processor | 1.58× | – | Apple M1 (Virtual) |
| toml | parse_locks_batch_5x | 1.81× | – | AMD EPYC 7763 64-Core Processor | 1.78× | – | Apple M1 (Virtual) |
| toml | parse_manifests_batch_20x | 1.65× | – | AMD EPYC 7763 64-Core Processor | 1.33× | – | Apple M1 (Virtual) |
| toml | parse_rich_config_1x | 1.42× | – | AMD EPYC 7763 64-Core Processor | 1.42× | – | Apple M1 (Virtual) |
| toml | parse_zed_lock_10x | 1.51× | – | AMD EPYC 7763 64-Core Processor | 1.99× | – | Apple M1 (Virtual) |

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
