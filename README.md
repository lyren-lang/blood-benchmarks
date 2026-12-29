# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52597903131) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/e88b9020c5cf5d3d4d339306a79c116dc7dd9f9b)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 74.5 | 167.6 | 194.7 | 2.25× † | 2.61× † |
| fannkuch-redux | strict-1to1 | 10 | 180.1 | 160.8 | 157.3 | 0.89× | 0.87× |
| mandelbrot | strict-1to1-ieee754 | 6 | 607.2 | 616.1 | 615.0 | 1.01× | 1.01× |
| spectral-norm | strict-1to1 | 10 | 197.5 | 212.3 | 196.2 | 1.07× | 0.99× |
| nbody | strict-1to1-soa | 10 | 262.5 | 122.3 | 131.8 | 0.47× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 50.8 | 39.2 | 39.2 | 46.4 | 40.5 | – | 0.77× | 0.77× | 0.91× | 0.80× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 175.1 | 173.7 | 172.4 | 184.7 | 173.5 | – | 0.99× | 0.98× | 1.05× | 0.99× | – |
| compile-time | nbody | idiomatic-safe | 10 | 295.3 | 152.7 | 154.6 | 285.2 | 147.3 | – | 0.52× † | 0.52× † | 0.97× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 10.5 | 10.3 | 10.2 | 14.0 | 10.1 | – | 0.98× | 0.97× | 1.34× | 0.96× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 161.8 | 142.4 | – | – | 147.2 | – | 0.88× † | – | – | 0.91× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 159.7 | 138.9 | – | – | 138.9 | – | 0.87× † | – | – | 0.87× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 331.9 | 140.9 | – | – | 139.2 | – | 0.42× † | – | – | 0.42× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 710.5 | 224.2 | – | – | 210.1 | – | 0.32× † | – | – | 0.30× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 161.1 | – | 124.0 | – | – | – | – | 0.77× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 237.0 | – | 171.5 | – | – | – | – | 0.72× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 316.2 | – | 183.1 | – | – | – | – | 0.58× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 275.6 | – | 190.5 | – | – | – | – | 0.69× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 445.1 | – | 373.7 | – | – | – | – | 0.84× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 92.4 | – | 89.4 | – | – | – | – | 0.97× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 13.9 | – | 9.2 | – | – | – | – | 0.67× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 131.4 | – | 98.1 | – | – | – | – | 0.75× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.8 | – | 6.1 | – | – | – | – | 0.90× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.4 | – | 6.7 | – | – | – | – | 0.79× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.7 | – | 1.4 | – | – | – | – | 0.84× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 10.9 | – | 8.2 | – | – | – | – | 0.76× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 12.0 | – | 9.4 | – | – | – | – | 0.78× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 62.5 | – | – | – | 22.3 | 31.2 | – | – | – | 0.36× † | 0.50× † |
| image | dec_photo_4k_png | idiomatic-safe | 7 | 613.2 | 558.2 | – | – | 142.2 | – | 0.91× † | – | – | 0.23× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 389.6 | 368.7 | – | – | 64.6 | – | 0.95× † | – | – | 0.17× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 22.3 | – | 57.5 | 189.4 | – | – | – | 2.57× † | 8.48× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 14.0 | – | 27.8 | 129.8 | – | – | – | 1.99× † | 9.30× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 27.9 | – | 63.3 | 224.3 | – | – | – | 2.27× † | 8.05× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.9 | – | 31.7 | 113.9 | – | – | – | 2.45× † | 8.80× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, bvr41, image, toml on Apple M5 Max (Virtual); smhasher3-hash, csv, float-url on Apple M5 Pro (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 89.7 | 137.6 | 180.0 | 1.53× † | 2.01× † |
| fannkuch-redux | strict-1to1 | 10 | 146.0 | 125.3 | 121.9 | 0.86× | 0.84× |
| mandelbrot | strict-1to1-ieee754 | 9 | 460.1 | 443.6 | 444.3 | 0.96× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 150.3 | 185.8 | 149.5 | 1.24× | 0.99× |
| nbody | strict-1to1-soa | 10 | 160.2 | 111.5 | 96.1 | 0.70× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 39.8 | 29.6 | 33.3 | 36.2 | 30.4 | – | 0.74× | 0.84× | 0.91× | 0.76× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 112.7 | 153.6 | 127.5 | 157.9 | 127.8 | – | 1.36× | 1.13× | 1.40× | 1.13× | – |
| compile-time | nbody | idiomatic-safe | 10 | 165.7 | 107.9 | 96.9 | 146.6 | 138.9 | – | 0.65× † | 0.59× † | 0.88× † | 0.84× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 12.7 | 12.4 | 12.6 | 17.7 | 12.7 | – | 0.98× | 0.99× | 1.39× | 1.00× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 189.4 | 150.0 | – | – | 153.4 | – | 0.79× † | – | – | 0.81× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 176.0 | 141.6 | – | – | 142.4 | – | 0.80× † | – | – | 0.81× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 274.4 | 137.4 | – | – | 137.7 | – | 0.50× † | – | – | 0.50× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 612.4 | 138.3 | – | – | 138.3 | – | 0.23× † | – | – | 0.23× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 163.8 | – | 120.8 | – | – | – | – | 0.74× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 240.2 | – | 172.1 | – | – | – | – | 0.72× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 320.4 | – | 223.2 | – | – | – | – | 0.70× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 280.2 | – | 199.2 | – | – | – | – | 0.71× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 414.6 | – | 298.3 | – | – | – | – | 0.72× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 76.6 | – | 69.3 | – | – | – | – | 0.91× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.2 | – | 5.6 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 96.8 | – | 53.3 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.5 | – | 4.7 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 9.1 | – | 7.5 | – | – | – | – | 0.83× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.9 | – | 2.4 | – | – | – | – | 0.82× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 15.2 | – | 9.5 | – | – | – | – | 0.62× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 12.2 | – | 7.2 | – | – | – | – | 0.59× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 60.7 | – | – | – | 22.5 | 30.6 | – | – | – | 0.37× † | 0.50× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 558.4 | 454.5 | – | – | 132.5 | – | 0.81× † | – | – | 0.24× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 220.3 | 126.2 | – | – | 58.3 | – | 0.57× † | – | – | 0.26× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.8 | – | 42.2 | 128.5 | – | – | – | 1.94× † | 5.89× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.9 | – | 21.6 | 89.0 | – | – | – | 1.55× † | 6.40× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 23.3 | – | 33.6 | 137.5 | – | – | – | 1.44× † | 5.89× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 13.1 | – | 24.4 | 73.5 | – | – | – | 1.87× † | 5.63× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.26× | – | AMD EPYC | 1.23× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.02× | – | AMD EPYC | 1.13× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.15× | – | AMD EPYC | 1.07× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.60× | – | AMD EPYC | 2.46× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 1.95× | – | AMD EPYC | 2.36× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.12× | – | AMD EPYC | 1.24× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.13× | – | AMD EPYC | 1.05× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 1.95× | – | AMD EPYC | 2.32× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 2.95× | – | AMD EPYC | 2.66× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.99× | – | AMD EPYC | 3.06× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.59× | – | AMD EPYC | 3.49× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 4.45× | – | AMD EPYC | 5.38× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 4.09× | – | AMD EPYC | 4.96× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 2.15× | – | AMD EPYC | 1.23× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 1.71× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 1.23× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 1.52× | – | AMD EPYC | 1.19× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 1.22× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 1.27× | – | AMD EPYC | 1.24× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.38× | – | AMD EPYC | 1.73× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.11× | – | AMD EPYC | 1.31× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.26× | – | AMD EPYC | 1.25× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 3.51× | – | AMD EPYC | 1.22× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.20× | – | AMD EPYC | 1.09× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.04× | – | AMD EPYC | 1.55× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.04× | – | AMD EPYC | 1.66× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.73× | – | AMD EPYC | 1.47× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 1.71× | – | AMD EPYC | 1.70× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 1.49× | – | AMD EPYC | 2.28× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.71× | – | AMD EPYC | 1.75× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.56× | – | AMD EPYC | 1.53× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.40× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.63× | – | AMD EPYC | 1.67× | – | Apple M5 Max (Virtual) |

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
