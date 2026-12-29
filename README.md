# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ryoppippi.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ryoppippi/blood-benchmarks/actions/runs/52442297044) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ryoppippi/blood-benchmarks/tree/ff0be6d068476b2118b833d23da6f524b6b4825c)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ryoppippi/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels on Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz; compile-time, bvr41, image, toml on AMD EPYC 9V45 96-Core Processor; smhasher3-hash, csv, float-url on AMD EPYC 9V74 80-Core Processor.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 155.4 | 371.3 | 396.7 | 2.39× † | 2.55× † |
| fannkuch-redux | strict-1to1 | 10 | 302.9 | 215.1 | 216.7 | 0.71× | 0.72× |
| mandelbrot | strict-1to1-ieee754 | 3 | 1,386.6 | 1,322.1 | 1,326.3 | 0.95× | 0.96× |
| spectral-norm | strict-1to1 | 7 | 384.2 | 293.9 | 296.8 | 0.77× | 0.77× |
| nbody | strict-1to1-soa | 7 | 559.9 | 210.9 | 267.6 | 0.38× | 0.48× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 58.5 | 44.4 | 45.0 | 53.3 | 45.9 | – | 0.76× | 0.77× | 0.91× | 0.78× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 191.7 | 190.4 | 190.1 | 204.5 | 191.5 | – | 0.99× | 0.99× | 1.07× | 1.00× | – |
| compile-time | nbody | idiomatic-safe | 9 | 324.7 | 169.6 | 174.1 | 317.5 | 163.6 | – | 0.52× † | 0.54× † | 0.98× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 45.2 | 13.7 | 13.5 | 18.9 | 13.5 | – | 0.30× | 0.30× | 0.42× | 0.30× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 273.7 | 203.5 | – | – | 219.7 | – | 0.74× † | – | – | 0.80× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 247.4 | 197.9 | – | – | 196.8 | – | 0.80× † | – | – | 0.80× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 5 | 518.2 | 239.5 | – | – | 224.7 | – | 0.46× † | – | – | 0.43× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 3 | 1,243.6 | 342.7 | – | – | 362.2 | – | 0.28× † | – | – | 0.29× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 270.9 | – | 202.7 | – | – | – | – | 0.75× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 387.0 | – | 274.8 | – | – | – | – | 0.71× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 514.5 | – | 289.8 | – | – | – | – | 0.56× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 450.3 | – | 300.9 | – | – | – | – | 0.67× † | – | – | – |
| csv | wide_50col | safe-tuned | 8 | 672.0 | – | 565.7 | – | – | – | – | 0.84× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 100.4 | – | 96.2 | – | – | – | – | 0.96× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 16.2 | – | 14.2 | – | – | – | – | 0.88× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 141.6 | – | 108.0 | – | – | – | – | 0.76× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 9.7 | – | 7.5 | – | – | – | – | 0.78× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 10.1 | – | 8.3 | – | – | – | – | 0.83× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.9 | – | 1.8 | – | – | – | – | 0.96× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 18.2 | – | 15.6 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 19.2 | – | 15.9 | – | – | – | – | 0.83× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 102.2 | – | – | – | 40.8 | 53.6 | – | – | – | 0.40× † | 0.52× † |
| image | dec_photo_4k_png | idiomatic-safe | 6 | 668.3 | 604.1 | – | – | 167.7 | – | 0.90× † | – | – | 0.25× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 422.6 | 400.5 | – | – | 80.9 | – | 0.95× † | – | – | 0.19× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 24.7 | – | 64.2 | 187.7 | – | – | – | 2.60× † | 7.59× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 14.9 | – | 29.8 | 121.7 | – | – | – | 2.00× † | 8.18× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 35.8 | – | 91.7 | 242.1 | – | – | – | 2.56× † | 6.76× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 14.6 | – | 36.2 | 106.7 | – | – | – | 2.49× † | 7.33× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M1 (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 196.7 | 305.9 | 407.3 | 1.55× † | 2.07× † |
| fannkuch-redux | strict-1to1 | 10 | 274.0 | 213.3 | 216.9 | 0.78× | 0.79× |
| mandelbrot | strict-1to1-ieee754 | 4 | 1,221.4 | 1,074.3 | 1,101.2 | 0.88× | 0.90× |
| spectral-norm | strict-1to1 | 9 | 293.7 | 363.5 | 283.7 | 1.24× | 0.97× |
| nbody | strict-1to1-soa | 10 | 361.1 | 189.6 | 188.8 | 0.53× | 0.52× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 156.8 | 66.9 | 104.3 | 78.9 | 79.7 | – | 0.43× | 0.67× | 0.50× | 0.51× | – |
| compile-time | mandelbrot | idiomatic-safe | 8 | 320.7 | 375.5 | 331.6 | 405.1 | 355.4 | – | 1.17× | 1.03× | 1.26× | 1.11× | – |
| compile-time | nbody | idiomatic-safe | 7 | 374.1 | 193.9 | 174.1 | 365.5 | 277.1 | – | 0.52× † | 0.47× † | 0.98× † | 0.74× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 64.7 | 27.3 | 24.5 | 31.1 | 24.1 | – | 0.42× | 0.38× | 0.48× | 0.37× | – |
| smhasher3-hash | 16b | idiomatic-safe | 8 | 342.3 | 277.6 | – | – | 291.5 | – | 0.81× † | – | – | 0.85× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 8 | 288.0 | 260.2 | – | – | 286.4 | – | 0.90× † | – | – | 0.99× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 4 | 581.6 | 257.7 | – | – | 279.9 | – | 0.44× † | – | – | 0.48× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 3 | 1,315.1 | 259.9 | – | – | 246.4 | – | 0.20× † | – | – | 0.19× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 301.3 | – | 225.7 | – | – | – | – | 0.75× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 9 | 572.6 | – | 390.2 | – | – | – | – | 0.68× † | – | – | – |
| csv | plain_ascii | safe-tuned | 8 | 732.7 | – | 480.8 | – | – | – | – | 0.66× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 468.0 | – | 336.3 | – | – | – | – | 0.72× † | – | – | – |
| csv | wide_50col | safe-tuned | 7 | 755.8 | – | 514.5 | – | – | – | – | 0.68× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 137.4 | – | 120.9 | – | – | – | – | 0.88× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 36.6 | – | 17.8 | – | – | – | – | 0.49× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 326.6 | – | 192.0 | – | – | – | – | 0.59× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 17.0 | – | 17.1 | – | – | – | – | 1.01× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 17.4 | – | 11.5 | – | – | – | – | 0.66× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 7.6 | – | 5.4 | – | – | – | – | 0.71× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 33.8 | – | 16.8 | – | – | – | – | 0.50× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 28.4 | – | 18.8 | – | – | – | – | 0.66× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 108.2 | – | – | – | 36.3 | 52.4 | – | – | – | 0.34× † | 0.48× † |
| image | dec_photo_4k_png | idiomatic-safe | 4 | 1,277.9 | 825.8 | – | – | 242.0 | – | 0.65× † | – | – | 0.19× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 6 | 777.5 | 510.8 | – | – | 117.1 | – | 0.66× † | – | – | 0.15× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 50.5 | – | 108.0 | 303.0 | – | – | – | 2.14× † | 6.00× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 33.6 | – | 53.1 | 210.3 | – | – | – | 1.58× † | 6.27× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 67.3 | – | 120.8 | 413.1 | – | – | – | 1.79× † | 6.14× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 34.9 | – | 66.0 | 181.2 | – | – | – | 1.89× † | 5.20× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.43× | – | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | 1.23× | – | Apple M1 (Virtual) |
| clbg-kernels | fannkuch-redux | 1.07× | – | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | 1.22× | – | Apple M1 (Virtual) |
| clbg-kernels | mandelbrot | 1.09× | – | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | ≈ 1.04× | – | Apple M1 (Virtual) |
| clbg-kernels | spectral-norm | 3.16× | – | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | 2.68× | – | Apple M1 (Virtual) |
| clbg-kernels | nbody | 2.07× | – | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | 2.48× | – | Apple M1 (Virtual) |
| compile-time | heapsort | 1.10× | – | AMD EPYC 9V45 96-Core Processor | 0.73× | – | Apple M1 (Virtual) |
| compile-time | mandelbrot | 1.13× | – | AMD EPYC 9V45 96-Core Processor | ≈ 1.05× | – | Apple M1 (Virtual) |
| compile-time | nbody | 1.96× | – | AMD EPYC 9V45 96-Core Processor | 2.55× | – | Apple M1 (Virtual) |
| compile-time | sieve | 0.88× | – | AMD EPYC 9V45 96-Core Processor | 1.31× | – | Apple M1 (Virtual) |
| smhasher3-hash | 16b | 3.17× | – | AMD EPYC 9V74 80-Core Processor | 3.42× | – | Apple M1 (Virtual) |
| smhasher3-hash | 64b | 3.85× | – | AMD EPYC 9V74 80-Core Processor | 4.29× | – | Apple M1 (Virtual) |
| smhasher3-hash | 256b | 4.78× | – | AMD EPYC 9V74 80-Core Processor | 6.45× | – | Apple M1 (Virtual) |
| smhasher3-hash | 64mib | 4.07× | – | AMD EPYC 9V74 80-Core Processor | 4.67× | – | Apple M1 (Virtual) |
| csv | heavy_escapes | 1.73× | – | AMD EPYC 9V74 80-Core Processor | 1.30× | – | Apple M1 (Virtual) |
| csv | mixed_quotes | 1.49× | – | AMD EPYC 9V74 80-Core Processor | 1.25× | – | Apple M1 (Virtual) |
| csv | plain_ascii | 1.25× | – | AMD EPYC 9V74 80-Core Processor | 1.22× | – | Apple M1 (Virtual) |
| csv | unicode_utf8 | 1.40× | – | AMD EPYC 9V74 80-Core Processor | 1.20× | – | Apple M1 (Virtual) |
| csv | wide_50col | 1.28× | – | AMD EPYC 9V74 80-Core Processor | 1.22× | – | Apple M1 (Virtual) |
| bvr41 | bitset_and | 1.26× | – | AMD EPYC 9V45 96-Core Processor | 1.29× | – | Apple M1 (Virtual) |
| bvr41 | hashmap | 1.50× | – | AMD EPYC 9V45 96-Core Processor | 1.36× | – | Apple M1 (Virtual) |
| bvr41 | heapsort | 1.13× | – | AMD EPYC 9V45 96-Core Processor | 0.88× | – | Apple M1 (Virtual) |
| bvr41 | map_u64_lookup | 1.26× | – | AMD EPYC 9V45 96-Core Processor | 1.51× | – | Apple M1 (Virtual) |
| bvr41 | str_split_lines | 3.27× | – | AMD EPYC 9V45 96-Core Processor | 1.26× | – | Apple M1 (Virtual) |
| bvr41 | vec_index_write | 1.22× | – | AMD EPYC 9V45 96-Core Processor | ≈ 1.19× | – | Apple M1 (Virtual) |
| bvr41 | vec_push_pop | 1.97× | – | AMD EPYC 9V45 96-Core Processor | ≈ 1.17× | – | Apple M1 (Virtual) |
| bvr41 | vec_sum_i64 | 2.00× | – | AMD EPYC 9V45 96-Core Processor | 1.47× | – | Apple M1 (Virtual) |
| float-url | float-parse | 1.68× | – | AMD EPYC 9V74 80-Core Processor | 1.49× | – | Apple M1 (Virtual) |
| image | dec_photo_4k_png | 1.69× | – | AMD EPYC 9V45 96-Core Processor | 1.67× | – | Apple M1 (Virtual) |
| image | dec_ui_4k_png | 1.50× | – | AMD EPYC 9V45 96-Core Processor | 1.67× | – | Apple M1 (Virtual) |
| toml | parse_locks_batch_5x | 1.68× | – | AMD EPYC 9V45 96-Core Processor | 1.88× | – | Apple M1 (Virtual) |
| toml | parse_manifests_batch_20x | 1.56× | – | AMD EPYC 9V45 96-Core Processor | 1.59× | – | Apple M1 (Virtual) |
| toml | parse_rich_config_1x | 1.35× | – | AMD EPYC 9V45 96-Core Processor | 1.54× | – | Apple M1 (Virtual) |
| toml | parse_zed_lock_10x | 1.58× | – | AMD EPYC 9V45 96-Core Processor | 1.64× | – | Apple M1 (Virtual) |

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
