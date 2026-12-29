# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52604424977) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/f7e0aea006c93b7660471ab1997ec4630de77d89)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 78.9 | 177.2 | 194.7 | 2.25× † | 2.47× † |
| fannkuch-redux | strict-1to1 | 10 | 202.8 | 180.6 | 176.4 | 0.89× | 0.87× |
| mandelbrot | strict-1to1-ieee754 | 6 | 664.6 | 676.4 | 675.2 | 1.02× | 1.02× |
| spectral-norm | strict-1to1 | 10 | 215.7 | 231.9 | 216.6 | 1.07× | 1.00× |
| nbody | strict-1to1-soa | 10 | 297.5 | 138.8 | 149.0 | 0.47× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 35.8 | 40.1 | 40.5 | 47.0 | 41.7 | – | 1.12× | 1.13× | 1.31× | 1.16× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 179.8 | 177.1 | 177.1 | 190.5 | 176.1 | – | 0.99× | 0.99× | 1.06× | 0.98× | – |
| compile-time | nbody | idiomatic-safe | 10 | 283.3 | 148.5 | 151.2 | 276.4 | 141.2 | – | 0.52× † | 0.53× † | 0.98× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 10.7 | 10.5 | 10.2 | 14.6 | 10.2 | – | 0.98× | 0.96× | 1.36× | 0.95× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 173.2 | 152.5 | – | – | 157.9 | – | 0.88× † | – | – | 0.91× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 161.7 | 148.1 | – | – | 147.2 | – | 0.92× † | – | – | 0.91× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 314.7 | 148.3 | – | – | 148.7 | – | 0.47× † | – | – | 0.47× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 654.6 | 247.7 | – | – | 236.8 | – | 0.38× † | – | – | 0.36× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 83.9 | – | 115.3 | – | – | – | – | 1.37× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 67.7 | – | 163.5 | – | – | – | – | 2.42× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 89.2 | – | 172.6 | – | – | – | – | 1.94× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 98.7 | – | 178.7 | – | – | – | – | 1.81× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 128.8 | – | 358.3 | – | – | – | – | 2.78× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 86.0 | – | 82.9 | – | – | – | – | 0.96× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 13.2 | – | 8.9 | – | – | – | – | 0.68× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 121.5 | – | 93.7 | – | – | – | – | 0.77× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.8 | – | 5.9 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.0 | – | 6.2 | – | – | – | – | 0.78× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.5 | – | 1.3 | – | – | – | – | 0.85× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 10.6 | – | 8.1 | – | – | – | – | 0.76× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.8 | – | 9.1 | – | – | – | – | 0.77× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 63.2 | – | – | – | 23.0 | 32.1 | – | – | – | 0.36× † | 0.51× † |
| image | dec_photo_4k_png | idiomatic-safe | 7 | 476.9 | 535.3 | – | – | 138.6 | – | 1.12× † | – | – | 0.29× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 109.2 | 352.8 | – | – | 63.3 | – | 3.23× † | – | – | 0.58× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.2 | – | 54.3 | 181.8 | – | – | – | 2.56× † | 8.56× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.3 | – | 26.5 | 126.2 | – | – | – | 2.00× † | 9.49× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 27.2 | – | 61.3 | 217.9 | – | – | – | 2.25× † | 8.02× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.4 | – | 30.4 | 110.9 | – | – | – | 2.46× † | 8.97× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url, image, toml on Apple M5 Max (Virtual); compile-time, bvr41 on Apple M5 Pro (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 90.1 | 137.5 | 180.9 | 1.53× † | 2.01× † |
| fannkuch-redux | strict-1to1 | 10 | 144.6 | 124.2 | 120.7 | 0.86× | 0.83× |
| mandelbrot | strict-1to1-ieee754 | 9 | 455.2 | 442.1 | 440.3 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 149.9 | 183.1 | 148.0 | 1.22× | 0.99× |
| nbody | strict-1to1-soa | 10 | 159.7 | 111.0 | 95.5 | 0.70× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 28.7 | 29.5 | 33.3 | 36.6 | 30.3 | – | 1.03× | 1.16× | 1.27× | 1.05× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 117.9 | 160.9 | 133.4 | 164.9 | 133.4 | – | 1.36× | 1.13× | 1.40× | 1.13× | – |
| compile-time | nbody | idiomatic-safe | 10 | 169.2 | 111.6 | 99.2 | 150.6 | 143.6 | – | 0.66× † | 0.59× † | 0.89× † | 0.85× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 13.0 | 12.7 | 12.7 | 17.6 | 12.9 | – | 0.98× | 0.98× | 1.36× | 0.99× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 180.0 | 147.3 | – | – | 151.9 | – | 0.82× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 167.8 | 140.3 | – | – | 141.5 | – | 0.84× † | – | – | 0.84× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 267.5 | 131.8 | – | – | 132.3 | – | 0.49× † | – | – | 0.49× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 597.9 | 132.4 | – | – | 133.3 | – | 0.22× † | – | – | 0.22× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 77.9 | – | 117.9 | – | – | – | – | 1.51× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 62.5 | – | 170.1 | – | – | – | – | 2.72× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 84.5 | – | 221.0 | – | – | – | – | 2.62× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 88.7 | – | 195.0 | – | – | – | – | 2.20× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 124.7 | – | 289.2 | – | – | – | – | 2.32× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 80.9 | – | 74.9 | – | – | – | – | 0.93× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 11.0 | – | 6.0 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 96.3 | – | 53.4 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.4 | – | 5.1 | – | – | – | – | 0.81× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 9.5 | – | 7.9 | – | – | – | – | 0.83× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 3.2 | – | 2.5 | – | – | – | – | 0.78× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 16.3 | – | 11.0 | – | – | – | – | 0.68× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 12.9 | – | 8.1 | – | – | – | – | 0.63× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 56.6 | – | – | – | 19.7 | 27.3 | – | – | – | 0.35× † | 0.48× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 494.4 | 484.8 | – | – | 142.2 | – | 0.98× † | – | – | 0.29× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 92.9 | 126.4 | – | – | 56.6 | – | 1.36× † | – | – | 0.61× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 22.3 | – | 43.7 | 131.0 | – | – | – | 1.96× † | 5.87× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 14.0 | – | 21.8 | 90.6 | – | – | – | 1.55× † | 6.45× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 24.3 | – | 39.0 | 143.5 | – | – | – | 1.61× † | 5.91× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.9 | – | 24.5 | 73.3 | – | – | – | 1.89× † | 5.66× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.24× | – | AMD EPYC | 1.22× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.03× | – | AMD EPYC | 1.13× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.14× | – | AMD EPYC | 1.07× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.60× | – | AMD EPYC | 2.47× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 1.95× | – | AMD EPYC | 2.36× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.62× | – | AMD EPYC | 1.76× | – | Apple M5 Pro (Virtual) |
| compile-time | mandelbrot | 1.13× | – | AMD EPYC | 1.05× | – | Apple M5 Pro (Virtual) |
| compile-time | nbody | 1.97× | – | AMD EPYC | 2.33× | – | Apple M5 Pro (Virtual) |
| compile-time | sieve | 2.95× | – | AMD EPYC | 2.72× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 16b | 2.96× | – | AMD EPYC | 3.16× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64b | 3.65× | – | AMD EPYC | 3.60× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 256b | 4.77× | – | AMD EPYC | 5.45× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 64mib | 4.51× | – | AMD EPYC | 5.01× | – | Apple M5 Max (Virtual) |
| csv | heavy_escapes | 4.24× | – | AMD EPYC | 2.54× | – | Apple M5 Max (Virtual) |
| csv | mixed_quotes | 6.04× | – | AMD EPYC | 4.62× | – | Apple M5 Max (Virtual) |
| csv | plain_ascii | 4.18× | – | AMD EPYC | 4.53× | – | Apple M5 Max (Virtual) |
| csv | unicode_utf8 | 4.20× | – | AMD EPYC | 3.64× | – | Apple M5 Max (Virtual) |
| csv | wide_50col | 4.08× | – | AMD EPYC | 3.91× | – | Apple M5 Max (Virtual) |
| bvr41 | bitset_and | 1.27× | – | AMD EPYC | 1.26× | – | Apple M5 Pro (Virtual) |
| bvr41 | hashmap | 1.45× | – | AMD EPYC | 1.76× | – | Apple M5 Pro (Virtual) |
| bvr41 | heapsort | 1.11× | – | AMD EPYC | 1.34× | – | Apple M5 Pro (Virtual) |
| bvr41 | map_u64_lookup | 1.25× | – | AMD EPYC | 1.26× | – | Apple M5 Pro (Virtual) |
| bvr41 | str_split_lines | 3.43× | – | AMD EPYC | 1.23× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_index_write | 1.22× | – | AMD EPYC | 1.05× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_push_pop | 1.94× | – | AMD EPYC | 1.60× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_sum_i64 | 1.95× | – | AMD EPYC | 1.65× | – | Apple M5 Pro (Virtual) |
| float-url | float-parse | 1.74× | – | AMD EPYC | 1.49× | – | Apple M5 Max (Virtual) |
| image | dec_photo_4k_png | 2.11× | – | AMD EPYC | 2.00× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 5.10× | – | AMD EPYC | 5.41× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.73× | – | AMD EPYC | 1.75× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.57× | – | AMD EPYC | 1.53× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.41× | – | AMD EPYC | 1.40× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.63× | – | AMD EPYC | 1.69× | – | Apple M5 Max (Virtual) |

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
