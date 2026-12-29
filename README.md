# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52600354406) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/e5f76bcc1b72bed38506e2b4b46f9b74ca217c13)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 71.6 | 159.5 | 182.8 | 2.23× † | 2.55× † |
| fannkuch-redux | strict-1to1 | 10 | 174.3 | 154.9 | 151.4 | 0.89× | 0.87× |
| mandelbrot | strict-1to1-ieee754 | 7 | 584.1 | 592.8 | 593.1 | 1.01× | 1.02× |
| spectral-norm | strict-1to1 | 10 | 190.5 | 205.6 | 189.0 | 1.08× | 0.99× |
| nbody | strict-1to1-soa | 10 | 254.6 | 118.8 | 127.9 | 0.47× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 44.2 | 34.3 | 34.7 | 39.9 | 34.9 | – | 0.78× | 0.79× | 0.90× | 0.79× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 151.2 | 149.9 | 149.7 | 160.6 | 150.1 | – | 0.99× | 0.99× | 1.06× | 0.99× | – |
| compile-time | nbody | idiomatic-safe | 10 | 254.8 | 133.7 | 135.9 | 243.8 | 127.2 | – | 0.52× † | 0.53× † | 0.96× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 9.5 | 9.4 | 9.3 | 12.8 | 9.2 | – | 0.99× | 0.98× | 1.34× | 0.96× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 170.7 | 149.5 | – | – | 155.7 | – | 0.88× † | – | – | 0.91× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 159.3 | 146.5 | – | – | 145.0 | – | 0.92× † | – | – | 0.91× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 312.2 | 146.8 | – | – | 146.4 | – | 0.47× † | – | – | 0.47× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 650.5 | 256.5 | – | – | 246.9 | – | 0.39× † | – | – | 0.38× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 153.9 | – | 114.5 | – | – | – | – | 0.74× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 225.5 | – | 158.9 | – | – | – | – | 0.70× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 307.4 | – | 174.1 | – | – | – | – | 0.57× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 264.2 | – | 176.7 | – | – | – | – | 0.67× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 440.1 | – | 355.6 | – | – | – | – | 0.81× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 76.8 | – | 73.6 | – | – | – | – | 0.96× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 11.0 | – | 8.4 | – | – | – | – | 0.76× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 108.5 | – | 82.8 | – | – | – | – | 0.76× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.1 | – | 5.4 | – | – | – | – | 0.89× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 7.4 | – | 5.9 | – | – | – | – | 0.80× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.4 | – | 1.2 | – | – | – | – | 0.86× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 9.8 | – | 7.6 | – | – | – | – | 0.78× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 10.6 | – | 8.6 | – | – | – | – | 0.81× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 63.2 | – | – | – | 23.0 | 32.5 | – | – | – | 0.36× † | 0.51× † |
| image | dec_photo_4k_png | idiomatic-safe | 7 | 486.7 | 544.6 | – | – | 139.8 | – | 1.12× † | – | – | 0.29× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 111.9 | 369.4 | – | – | 65.9 | – | 3.30× † | – | – | 0.59× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.5 | – | 55.1 | 183.5 | – | – | – | 2.56× † | 8.54× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.5 | – | 26.7 | 124.5 | – | – | – | 1.98× † | 9.24× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 27.3 | – | 62.1 | 221.8 | – | – | – | 2.27× † | 8.12× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.6 | – | 31.1 | 111.1 | – | – | – | 2.46× † | 8.79× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels on Apple M5 Pro (Virtual); compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 90.7 | 141.7 | 186.0 | 1.56× † | 2.05× † |
| fannkuch-redux | strict-1to1 | 10 | 146.6 | 126.5 | 122.5 | 0.86× | 0.84× |
| mandelbrot | strict-1to1-ieee754 | 9 | 460.5 | 446.6 | 447.2 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 150.6 | 190.5 | 151.1 | 1.26× | 1.00× |
| nbody | strict-1to1-soa | 10 | 160.0 | 111.4 | 95.7 | 0.70× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 40.4 | 29.5 | 33.3 | 36.6 | 30.4 | – | 0.73× | 0.82× | 0.91× | 0.75× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 118.1 | 160.5 | 133.6 | 164.7 | 133.6 | – | 1.36× | 1.13× | 1.40× | 1.13× | – |
| compile-time | nbody | idiomatic-safe | 10 | 168.8 | 111.4 | 98.6 | 150.5 | 143.4 | – | 0.66× † | 0.58× † | 0.89× † | 0.85× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 12.9 | 12.6 | 12.6 | 17.3 | 12.8 | – | 0.98× | 0.97× | 1.34× | 0.99× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 181.1 | 148.1 | – | – | 152.8 | – | 0.82× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 167.6 | 140.9 | – | – | 141.6 | – | 0.84× † | – | – | 0.85× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 270.4 | 132.6 | – | – | 135.0 | – | 0.49× † | – | – | 0.50× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 592.5 | 135.7 | – | – | 143.1 | – | 0.23× † | – | – | 0.24× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 162.9 | – | 119.8 | – | – | – | – | 0.74× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 233.4 | – | 169.0 | – | – | – | – | 0.72× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 309.4 | – | 217.1 | – | – | – | – | 0.70× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 272.6 | – | 196.9 | – | – | – | – | 0.72× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 412.4 | – | 290.8 | – | – | – | – | 0.71× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 77.8 | – | 69.3 | – | – | – | – | 0.89× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.6 | – | 5.8 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 93.5 | – | 52.1 | – | – | – | – | 0.56× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.0 | – | 4.9 | – | – | – | – | 0.82× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.1 | – | 6.9 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.8 | – | 2.2 | – | – | – | – | 0.77× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 15.2 | – | 9.6 | – | – | – | – | 0.64× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 12.2 | – | 7.7 | – | – | – | – | 0.63× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 57.8 | – | – | – | 20.8 | 28.2 | – | – | – | 0.36× † | 0.49× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 470.3 | 453.4 | – | – | 128.7 | – | 0.96× † | – | – | 0.27× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 96.4 | 129.7 | – | – | 60.7 | – | 1.35× † | – | – | 0.63× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.6 | – | 41.7 | 128.6 | – | – | – | 1.93× † | 5.96× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.7 | – | 21.2 | 87.4 | – | – | – | 1.55× † | 6.38× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 22.4 | – | 32.6 | 139.2 | – | – | – | 1.45× † | 6.21× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.7 | – | 23.9 | 72.6 | – | – | – | 1.89× † | 5.72× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.24× | – | AMD EPYC | 1.23× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.02× | – | AMD EPYC | 1.13× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.16× | – | AMD EPYC | 1.07× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.61× | – | AMD EPYC | 2.46× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 1.94× | – | AMD EPYC | 2.36× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.12× | – | AMD EPYC | 1.26× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.13× | – | AMD EPYC | 1.04× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 1.96× | – | AMD EPYC | 2.32× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 2.91× | – | AMD EPYC | 2.74× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.96× | – | AMD EPYC | 3.11× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64b | 3.67× | – | AMD EPYC | 3.59× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 256b | 4.78× | – | AMD EPYC | 5.34× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64mib | 4.49× | – | AMD EPYC | 5.06× | – | Apple M5 Max (Virtual) |
| csv | heavy_escapes | 2.32× | – | AMD EPYC | 1.23× | – | Apple M5 Max (Virtual) |
| csv | mixed_quotes | 1.77× | – | AMD EPYC | 1.23× | – | Apple M5 Max (Virtual) |
| csv | plain_ascii | 1.20× | – | AMD EPYC | 1.23× | – | Apple M5 Max (Virtual) |
| csv | unicode_utf8 | 1.56× | – | AMD EPYC | 1.19× | – | Apple M5 Max (Virtual) |
| csv | wide_50col | 1.19× | – | AMD EPYC | 1.20× | – | Apple M5 Max (Virtual) |
| bvr41 | bitset_and | 1.27× | – | AMD EPYC | 1.23× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.55× | – | AMD EPYC | 1.73× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.10× | – | AMD EPYC | 1.36× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.28× | – | AMD EPYC | 1.24× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 3.36× | – | AMD EPYC | 1.31× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.22× | – | AMD EPYC | 1.09× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 1.98× | – | AMD EPYC | 1.56× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.01× | – | AMD EPYC | 1.70× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.74× | – | AMD EPYC | 1.48× | – | Apple M5 Max (Virtual) |
| image | dec_photo_4k_png | 2.11× | – | AMD EPYC | 1.98× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 5.25× | – | AMD EPYC | 5.16× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.72× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.56× | – | AMD EPYC | 1.53× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.42× | – | AMD EPYC | 1.42× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.64× | – | AMD EPYC | 1.69× | – | Apple M5 Max (Virtual) |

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
