# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52613850137) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/afb1ce580842b550c2798b8ff20d039cfed4bea9)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 76.6 | 168.6 | 185.9 | 2.20× † | 2.43× † |
| fannkuch-redux | strict-1to1 | 10 | 188.3 | 168.7 | 162.6 | 0.90× | 0.86× |
| mandelbrot | strict-1to1-ieee754 | 6 | 632.4 | 643.0 | 643.9 | 1.02× | 1.02× |
| spectral-norm | strict-1to1 | 10 | 203.9 | 218.7 | 204.0 | 1.07× | 1.00× |
| nbody | strict-1to1-soa | 10 | 272.0 | 127.1 | 136.5 | 0.47× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 29.1 | 33.4 | 33.3 | 40.2 | 33.9 | – | 1.15× | 1.15× | 1.38× | 1.17× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 145.9 | 144.7 | 144.4 | 155.3 | 145.0 | – | 0.99× | 0.99× | 1.06× | 0.99× | – |
| compile-time | nbody | idiomatic-safe | 10 | 247.9 | 129.7 | 132.6 | 239.3 | 123.5 | – | 0.52× † | 0.54× † | 0.97× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 9.3 | 9.2 | 9.1 | 12.7 | 8.9 | – | 0.99× | 0.97× | 1.37× | 0.96× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 167.4 | 147.6 | – | – | 153.3 | – | 0.88× † | – | – | 0.92× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 155.3 | 142.6 | – | – | 141.5 | – | 0.92× † | – | – | 0.91× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 307.8 | 144.7 | – | – | 144.0 | – | 0.47× † | – | – | 0.47× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 640.7 | 254.4 | – | – | 252.1 | – | 0.40× † | – | – | 0.39× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 82.5 | – | 112.5 | – | – | – | – | 1.36× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 65.1 | – | 158.6 | – | – | – | – | 2.44× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 86.1 | – | 167.7 | – | – | – | – | 1.95× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 97.1 | – | 175.4 | – | – | – | – | 1.81× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 127.0 | – | 352.3 | – | – | – | – | 2.77× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 75.2 | – | 71.9 | – | – | – | – | 0.96× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.6 | – | 7.9 | – | – | – | – | 0.75× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 105.9 | – | 80.2 | – | – | – | – | 0.76× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.0 | – | 5.3 | – | – | – | – | 0.89× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 7.3 | – | 5.8 | – | – | – | – | 0.80× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.4 | – | 1.2 | – | – | – | – | 0.84× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 9.7 | – | 7.8 | – | – | – | – | 0.81× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 10.8 | – | 8.6 | – | – | – | – | 0.79× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 58.6 | – | – | – | 23.1 | 32.3 | – | – | – | 0.39× † | 0.55× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 444.8 | 534.2 | – | – | 136.3 | – | 1.20× † | – | – | 0.31× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 100.5 | 352.3 | – | – | 62.4 | – | 3.51× † | – | – | 0.62× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.3 | – | 54.4 | 178.8 | – | – | – | 2.56× † | 8.41× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.3 | – | 26.4 | 125.2 | – | – | – | 1.99× † | 9.43× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 26.9 | – | 62.5 | 219.7 | – | – | – | 2.32× † | 8.16× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.4 | – | 30.2 | 106.7 | – | – | – | 2.44× † | 8.61× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url on Apple M5 Max (Virtual); image, toml on Apple M5 Pro (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 88.4 | 137.1 | 177.9 | 1.55× † | 2.01× † |
| fannkuch-redux | strict-1to1 | 10 | 143.6 | 122.7 | 119.3 | 0.85× | 0.83× |
| mandelbrot | strict-1to1-ieee754 | 9 | 447.8 | 432.7 | 432.4 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 148.4 | 180.2 | 144.6 | 1.21× | 0.97× |
| nbody | strict-1to1-soa | 10 | 159.6 | 111.0 | 95.4 | 0.70× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 28.6 | 29.5 | 33.2 | 36.2 | 30.3 | – | 1.03× | 1.16× | 1.26× | 1.06× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 115.1 | 156.0 | 129.8 | 160.9 | 130.2 | – | 1.36× | 1.13× | 1.40× | 1.13× | – |
| compile-time | nbody | idiomatic-safe | 10 | 172.3 | 112.1 | 99.7 | 151.9 | 145.8 | – | 0.65× † | 0.58× † | 0.88× † | 0.85× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 12.9 | 13.0 | 12.7 | 17.5 | 12.7 | – | 1.00× | 0.98× | 1.35× | 0.98× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 181.4 | 148.4 | – | – | 152.7 | – | 0.82× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 170.6 | 141.0 | – | – | 141.5 | – | 0.83× † | – | – | 0.83× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 272.0 | 133.2 | – | – | 133.5 | – | 0.49× † | – | – | 0.49× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 610.1 | 136.9 | – | – | 137.4 | – | 0.22× † | – | – | 0.23× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 76.3 | – | 119.2 | – | – | – | – | 1.56× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 63.8 | – | 173.2 | – | – | – | – | 2.72× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 82.1 | – | 218.4 | – | – | – | – | 2.66× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 91.4 | – | 200.1 | – | – | – | – | 2.19× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 127.1 | – | 294.6 | – | – | – | – | 2.32× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 76.9 | – | 69.5 | – | – | – | – | 0.90× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 9.9 | – | 5.5 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 95.0 | – | 51.7 | – | – | – | – | 0.54× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.5 | – | 4.7 | – | – | – | – | 0.85× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.5 | – | 7.3 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.8 | – | 2.2 | – | – | – | – | 0.79× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 13.9 | – | 7.9 | – | – | – | – | 0.57× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.6 | – | 7.5 | – | – | – | – | 0.65× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 59.1 | – | – | – | 23.2 | 31.3 | – | – | – | 0.39× † | 0.53× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 423.3 | 474.5 | – | – | 136.6 | – | 1.12× † | – | – | 0.32× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 92.1 | 133.6 | – | – | 61.7 | – | 1.45× † | – | – | 0.67× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 22.2 | – | 43.6 | 129.9 | – | – | – | 1.97× † | 5.86× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 14.1 | – | 21.6 | 89.0 | – | – | – | 1.53× † | 6.31× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 23.9 | – | 34.5 | 144.9 | – | – | – | 1.45× † | 6.07× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 13.6 | – | 25.4 | 74.5 | – | – | – | 1.88× † | 5.49× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.24× | – | AMD EPYC | 1.22× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.02× | – | AMD EPYC | 1.13× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.15× | – | AMD EPYC | 1.08× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.61× | – | AMD EPYC | 2.48× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 1.95× | – | AMD EPYC | 2.36× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.65× | – | AMD EPYC | 1.74× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.14× | – | AMD EPYC | 1.05× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 1.97× | – | AMD EPYC | 2.30× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 2.86× | – | AMD EPYC | 2.70× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.96× | – | AMD EPYC | 3.16× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64b | 3.66× | – | AMD EPYC | 3.58× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 256b | 4.77× | – | AMD EPYC | 5.43× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64mib | 4.51× | – | AMD EPYC | 4.94× | – | Apple M5 Max (Virtual) |
| csv | heavy_escapes | 4.24× | – | AMD EPYC | 2.56× | – | Apple M5 Max (Virtual) |
| csv | mixed_quotes | 6.10× | – | AMD EPYC | 4.61× | – | Apple M5 Max (Virtual) |
| csv | plain_ascii | 4.23× | – | AMD EPYC | 4.68× | – | Apple M5 Max (Virtual) |
| csv | unicode_utf8 | 4.24× | – | AMD EPYC | 3.62× | – | Apple M5 Max (Virtual) |
| csv | wide_50col | 4.08× | – | AMD EPYC | 3.93× | – | Apple M5 Max (Virtual) |
| bvr41 | bitset_and | 1.27× | – | AMD EPYC | 1.23× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.51× | – | AMD EPYC | 1.75× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.11× | – | AMD EPYC | 1.30× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.29× | – | AMD EPYC | 1.26× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 3.35× | – | AMD EPYC | 1.29× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.23× | – | AMD EPYC | 1.08× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 1.96× | – | AMD EPYC | 1.48× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 1.92× | – | AMD EPYC | 1.71× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.86× | – | AMD EPYC | 1.51× | – | Apple M5 Max (Virtual) |
| image | dec_photo_4k_png | 2.28× | – | AMD EPYC | 2.30× | – | Apple M5 Pro (Virtual) |
| image | dec_ui_4k_png | 5.59× | – | AMD EPYC | 5.57× | – | Apple M5 Pro (Virtual) |
| toml | parse_locks_batch_5x | 1.73× | – | AMD EPYC | 1.76× | – | Apple M5 Pro (Virtual) |
| toml | parse_manifests_batch_20x | 1.57× | – | AMD EPYC | 1.51× | – | Apple M5 Pro (Virtual) |
| toml | parse_rich_config_1x | 1.39× | – | AMD EPYC | 1.40× | – | Apple M5 Pro (Virtual) |
| toml | parse_zed_lock_10x | 1.64× | – | AMD EPYC | 1.65× | – | Apple M5 Pro (Virtual) |

† The design differs from that of the Lyren port:

| Suite | Program | Language | Difference from the Lyren port |
| --- | --- | --- | --- |
| clbg-kernels | binary-trees | C | takes each node from malloc; the port has the allocator of Lyren |
| clbg-kernels | binary-trees | Blood | takes each node from the allocator of Blood |
| compile-time | nbody | C, Rust, Go, Blood | keeps an array of five bodies; the port keeps one array for each field |
| smhasher3-hash | all | C, Blood | reads whole words from a buffer that is allocated once; the port puts each word together from bytes and grows its buffer |
| csv | all | Rust | allocates and frees a String for each field; the port slices unescaped fields zero-copy, reuses one scratch buffer for escaped quotes and folds fields inline |
| bvr41 | map_u64_lookup | Rust | std HashMap with SipHash; the port has env.std.hash_map with hash.mix |
| bvr41 | vec_push_pop | Rust | its Vec reallocates; the arena of the port keeps the buffers it outgrew |
| bvr41 | str_split_lines | Rust | reserves the input text at once; the port grows it in an arena |
| float-url | float-parse | Blood, C++ | parses bytes with Eisel-Lemire; the port checks that the file is UTF-8 first and takes the parser of the standard library of its revision |
| image | all | C, Blood | decodes every kind of PNG with a library; the port has its own inflate and reads the 8-bit RGBA of the corpus |
| toml | all | Rust | builds the borrowed toml::de::DeTable of toml 1.2 in BTreeMaps, not the owned toml::Table; the port copies the text once, keeps the order of the entries and hashes only large tables |
| toml | all | Go | BurntSushi/toml decodes into a map[string]any; the port keeps the entries in the order of the text in nodes of its own |
