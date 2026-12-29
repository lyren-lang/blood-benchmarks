# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52582212157) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/5d3e3f1f281f9441a91d96ab6a329abf74b2d3b9)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 79.3 | 181.2 | 198.8 | 2.29× † | 2.51× † |
| fannkuch-redux | strict-1to1 | 10 | 190.6 | 170.9 | 165.5 | 0.90× | 0.87× |
| mandelbrot | strict-1to1-ieee754 | 6 | 659.6 | 669.2 | 670.1 | 1.01× | 1.02× |
| spectral-norm | strict-1to1 | 10 | 211.3 | 230.4 | 210.7 | 1.09× | 1.00× |
| nbody | strict-1to1-soa | 10 | 284.7 | 133.1 | 142.8 | 0.47× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 48.0 | 36.9 | 37.3 | 43.5 | 38.1 | – | 0.77× | 0.78× | 0.91× | 0.79× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 169.2 | 164.8 | 168.6 | 178.4 | 166.3 | – | 0.97× | 1.00× | 1.05× | 0.98× | – |
| compile-time | nbody | idiomatic-safe | 10 | 287.7 | 150.7 | 153.5 | 276.8 | 144.0 | – | 0.52× † | 0.53× † | 0.96× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 34.8 | 9.7 | 9.7 | 13.7 | 9.5 | – | 0.28× | 0.28× | 0.39× | 0.27× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 152.9 | 134.6 | – | – | 139.5 | – | 0.88× † | – | – | 0.91× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 143.3 | 129.7 | – | – | 128.7 | – | 0.90× † | – | – | 0.90× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 286.5 | 132.3 | – | – | 131.1 | – | 0.46× † | – | – | 0.46× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 5 | 596.8 | 187.3 | – | – | 179.5 | – | 0.31× † | – | – | 0.30× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 140.6 | – | 107.6 | – | – | – | – | 0.77× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 208.6 | – | 153.0 | – | – | – | – | 0.73× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 278.4 | – | 162.3 | – | – | – | – | 0.58× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 243.7 | – | 169.2 | – | – | – | – | 0.69× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 401.3 | – | 336.8 | – | – | – | – | 0.84× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 85.0 | – | 82.8 | – | – | – | – | 0.97× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 13.0 | – | 8.3 | – | – | – | – | 0.64× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 122.4 | – | 93.5 | – | – | – | – | 0.76× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.5 | – | 5.8 | – | – | – | – | 0.90× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.0 | – | 6.3 | – | – | – | – | 0.78× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.6 | – | 1.3 | – | – | – | – | 0.84× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 10.5 | – | 8.0 | – | – | – | – | 0.76× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.4 | – | 8.6 | – | – | – | – | 0.76× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 57.8 | – | – | – | 21.1 | 29.1 | – | – | – | 0.36× † | 0.50× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 531.1 | 479.8 | – | – | 120.9 | – | 0.90× † | – | – | 0.23× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 337.4 | 315.5 | – | – | 52.9 | – | 0.94× † | – | – | 0.16× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 19.8 | – | 50.4 | 165.2 | – | – | – | 2.54× † | 8.34× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 12.1 | – | 24.7 | 107.3 | – | – | – | 2.03× † | 8.84× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 25.0 | – | 54.4 | 188.3 | – | – | – | 2.18× † | 7.55× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 11.4 | – | 28.3 | 95.9 | – | – | – | 2.49× † | 8.43× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 87.4 | 135.9 | 178.6 | 1.55× † | 2.04× † |
| fannkuch-redux | strict-1to1 | 10 | 139.3 | 119.1 | 116.0 | 0.86× | 0.83× |
| mandelbrot | strict-1to1-ieee754 | 9 | 438.3 | 423.0 | 422.9 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 145.6 | 180.0 | 142.4 | 1.24× | 0.98× |
| nbody | strict-1to1-soa | 10 | 158.2 | 108.7 | 94.7 | 0.69× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 41.5 | 30.8 | 34.7 | 37.4 | 31.6 | – | 0.74× | 0.84× | 0.90× | 0.76× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 118.8 | 161.6 | 134.3 | 165.8 | 134.4 | – | 1.36× | 1.13× | 1.40× | 1.13× | – |
| compile-time | nbody | idiomatic-safe | 10 | 169.1 | 111.7 | 98.8 | 151.3 | 143.9 | – | 0.66× † | 0.58× † | 0.89× † | 0.85× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 31.6 | 12.8 | 12.8 | 17.8 | 12.9 | – | 0.40× | 0.41× | 0.56× | 0.41× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 180.7 | 147.3 | – | – | 152.1 | – | 0.82× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 167.0 | 140.5 | – | – | 141.2 | – | 0.84× † | – | – | 0.85× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 265.0 | 132.0 | – | – | 132.1 | – | 0.50× † | – | – | 0.50× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 591.7 | 132.5 | – | – | 133.4 | – | 0.22× † | – | – | 0.23× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 160.1 | – | 116.6 | – | – | – | – | 0.73× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 234.7 | – | 167.9 | – | – | – | – | 0.72× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 309.1 | – | 216.5 | – | – | – | – | 0.70× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 268.4 | – | 194.6 | – | – | – | – | 0.72× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 399.2 | – | 284.2 | – | – | – | – | 0.71× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 79.5 | – | 71.3 | – | – | – | – | 0.90× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.8 | – | 6.2 | – | – | – | – | 0.57× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 99.6 | – | 53.8 | – | – | – | – | 0.54× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 7.2 | – | 5.5 | – | – | – | – | 0.76× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.3 | – | 7.4 | – | – | – | – | 0.90× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.8 | – | 2.2 | – | – | – | – | 0.79× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 15.4 | – | 9.3 | – | – | – | – | 0.61× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.6 | – | 7.2 | – | – | – | – | 0.62× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 56.7 | – | – | – | 19.8 | 27.5 | – | – | – | 0.35× † | 0.49× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 556.9 | 449.3 | – | – | 131.6 | – | 0.81× † | – | – | 0.24× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 220.8 | 128.1 | – | – | 59.5 | – | 0.58× † | – | – | 0.27× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.5 | – | 42.1 | 128.1 | – | – | – | 1.95× † | 5.95× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.8 | – | 21.4 | 87.7 | – | – | – | 1.55× † | 6.37× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 23.0 | – | 35.2 | 141.1 | – | – | – | 1.53× † | 6.13× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 13.1 | – | 24.4 | 73.0 | – | – | – | 1.86× † | 5.57× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.24× | – | AMD EPYC | 1.22× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.03× | – | AMD EPYC | 1.13× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.14× | – | AMD EPYC | 1.08× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.61× | – | AMD EPYC | 2.51× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 1.97× | – | AMD EPYC | 2.35× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.12× | – | AMD EPYC | 1.26× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.15× | – | AMD EPYC | 1.04× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 1.95× | – | AMD EPYC | 2.33× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 0.85× | – | AMD EPYC | 1.14× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.96× | – | AMD EPYC | 3.13× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64b | 3.64× | – | AMD EPYC | 3.60× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 256b | 4.71× | – | AMD EPYC | 5.48× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64mib | 4.45× | – | AMD EPYC | 5.03× | – | Apple M5 Max (Virtual) |
| csv | heavy_escapes | 2.28× | – | AMD EPYC | 1.24× | – | Apple M5 Max (Virtual) |
| csv | mixed_quotes | 1.72× | – | AMD EPYC | 1.22× | – | Apple M5 Max (Virtual) |
| csv | plain_ascii | 1.21× | – | AMD EPYC | 1.23× | – | Apple M5 Max (Virtual) |
| csv | unicode_utf8 | 1.55× | – | AMD EPYC | 1.19× | – | Apple M5 Max (Virtual) |
| csv | wide_50col | 1.20× | – | AMD EPYC | 1.20× | – | Apple M5 Max (Virtual) |
| bvr41 | bitset_and | 1.29× | – | AMD EPYC | 1.23× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.42× | – | AMD EPYC | 1.73× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.12× | – | AMD EPYC | 1.31× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.32× | – | AMD EPYC | 1.26× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 3.44× | – | AMD EPYC | 1.31× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.20× | – | AMD EPYC | 1.08× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 1.98× | – | AMD EPYC | 1.53× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.07× | – | AMD EPYC | 1.64× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.74× | – | AMD EPYC | 1.49× | – | Apple M5 Max (Virtual) |
| image | dec_photo_4k_png | 1.73× | – | AMD EPYC | 1.69× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 1.50× | – | AMD EPYC | 2.25× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.69× | – | AMD EPYC | 1.77× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.57× | – | AMD EPYC | 1.52× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.38× | – | AMD EPYC | 1.41× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.65× | – | AMD EPYC | 1.66× | – | Apple M5 Max (Virtual) |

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
