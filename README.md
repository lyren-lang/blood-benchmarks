# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52602022198) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/83df6dd6a24a71617fdab257b5ce1ed2ea60a745)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 71.4 | 158.0 | 181.7 | 2.21× † | 2.55× † |
| fannkuch-redux | strict-1to1 | 10 | 172.2 | 152.7 | 149.8 | 0.89× | 0.87× |
| mandelbrot | strict-1to1-ieee754 | 7 | 579.6 | 586.4 | 590.2 | 1.01× | 1.02× |
| spectral-norm | strict-1to1 | 10 | 189.2 | 203.3 | 187.2 | 1.07× | 0.99× |
| nbody | strict-1to1-soa | 10 | 251.5 | 117.2 | 126.2 | 0.47× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 33.8 | 38.3 | 38.9 | 44.7 | 39.1 | – | 1.13× | 1.15× | 1.32× | 1.16× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 162.3 | 161.1 | 160.6 | 172.5 | 161.1 | – | 0.99× | 0.99× | 1.06× | 0.99× | – |
| compile-time | nbody | idiomatic-safe | 10 | 275.2 | 143.5 | 146.4 | 267.0 | 137.0 | – | 0.52× † | 0.53× † | 0.97× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 9.8 | 9.5 | 9.4 | 13.2 | 9.4 | – | 0.97× | 0.97× | 1.36× | 0.96× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 155.9 | 137.4 | – | – | 142.6 | – | 0.88× † | – | – | 0.91× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 145.9 | 132.8 | – | – | 131.5 | – | 0.91× † | – | – | 0.90× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 290.6 | 136.0 | – | – | 135.1 | – | 0.47× † | – | – | 0.47× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 5 | 613.4 | 196.5 | – | – | 185.7 | – | 0.32× † | – | – | 0.30× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 143.6 | – | 110.1 | – | – | – | – | 0.77× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 212.1 | – | 154.1 | – | – | – | – | 0.73× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 288.9 | – | 162.9 | – | – | – | – | 0.56× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 247.7 | – | 171.4 | – | – | – | – | 0.69× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 410.1 | – | 342.4 | – | – | – | – | 0.83× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 83.5 | – | 80.8 | – | – | – | – | 0.97× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 12.8 | – | 8.8 | – | – | – | – | 0.69× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 119.1 | – | 91.0 | – | – | – | – | 0.76× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.4 | – | 5.7 | – | – | – | – | 0.90× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 7.8 | – | 6.1 | – | – | – | – | 0.78× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.5 | – | 1.3 | – | – | – | – | 0.85× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 10.4 | – | 7.8 | – | – | – | – | 0.76× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.2 | – | 8.8 | – | – | – | – | 0.78× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 59.2 | – | – | – | 21.8 | 30.1 | – | – | – | 0.37× † | 0.51× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 441.1 | 490.1 | – | – | 123.4 | – | 1.11× † | – | – | 0.28× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 100.7 | 324.1 | – | – | 53.6 | – | 3.22× † | – | – | 0.53× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 19.9 | – | 51.1 | 152.1 | – | – | – | 2.56× † | 7.63× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 12.5 | – | 25.2 | 104.7 | – | – | – | 2.01× † | 8.35× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 25.1 | – | 54.6 | 189.5 | – | – | – | 2.17× † | 7.54× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 11.8 | – | 28.7 | 86.6 | – | – | – | 2.43× † | 7.33× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url on Apple M5 Pro (Virtual); compile-time, bvr41, image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 89.8 | 139.5 | 185.1 | 1.55× † | 2.06× † |
| fannkuch-redux | strict-1to1 | 10 | 144.5 | 123.9 | 120.4 | 0.86× | 0.83× |
| mandelbrot | strict-1to1-ieee754 | 9 | 456.8 | 442.6 | 442.9 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 149.4 | 183.2 | 148.6 | 1.23× | 0.99× |
| nbody | strict-1to1-soa | 10 | 159.4 | 111.0 | 95.4 | 0.70× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 29.8 | 30.3 | 33.9 | 37.4 | 31.1 | – | 1.02× | 1.14× | 1.26× | 1.05× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 118.3 | 161.2 | 134.0 | 165.5 | 134.1 | – | 1.36× | 1.13× | 1.40× | 1.13× | – |
| compile-time | nbody | idiomatic-safe | 10 | 168.9 | 111.4 | 98.8 | 150.8 | 143.5 | – | 0.66× † | 0.59× † | 0.89× † | 0.85× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 13.1 | 12.6 | 12.7 | 17.6 | 13.0 | – | 0.96× | 0.97× | 1.35× | 0.99× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 181.4 | 147.6 | – | – | 152.1 | – | 0.81× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 171.7 | 141.1 | – | – | 141.2 | – | 0.82× † | – | – | 0.82× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 272.2 | 133.3 | – | – | 133.6 | – | 0.49× † | – | – | 0.49× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 611.1 | 136.8 | – | – | 136.3 | – | 0.22× † | – | – | 0.22× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 161.0 | – | 119.4 | – | – | – | – | 0.74× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 242.8 | – | 172.6 | – | – | – | – | 0.71× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 316.7 | – | 225.3 | – | – | – | – | 0.71× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 277.9 | – | 201.5 | – | – | – | – | 0.72× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 416.7 | – | 293.9 | – | – | – | – | 0.71× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 77.7 | – | 69.7 | – | – | – | – | 0.90× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.6 | – | 6.1 | – | – | – | – | 0.58× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 96.6 | – | 53.5 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.5 | – | 4.7 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.3 | – | 7.2 | – | – | – | – | 0.87× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.7 | – | 2.1 | – | – | – | – | 0.79× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 14.2 | – | 7.9 | – | – | – | – | 0.56× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.1 | – | 6.0 | – | – | – | – | 0.54× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 59.3 | – | – | – | 21.5 | 29.5 | – | – | – | 0.36× † | 0.50× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 465.6 | 445.7 | – | – | 126.9 | – | 0.96× † | – | – | 0.27× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 92.0 | 127.5 | – | – | 59.6 | – | 1.39× † | – | – | 0.65× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.7 | – | 42.2 | 127.3 | – | – | – | 1.94× † | 5.86× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.8 | – | 21.3 | 88.7 | – | – | – | 1.54× † | 6.42× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 23.3 | – | 34.0 | 140.6 | – | – | – | 1.46× † | 6.02× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.8 | – | 24.3 | 73.0 | – | – | – | 1.89× † | 5.68× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.25× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.03× | – | AMD EPYC | 1.13× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.15× | – | AMD EPYC | 1.07× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.60× | – | AMD EPYC | 2.47× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 1.95× | – | AMD EPYC | 2.36× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.64× | – | AMD EPYC | 1.74× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.14× | – | AMD EPYC | 1.04× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 1.96× | – | AMD EPYC | 2.32× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 2.96× | – | AMD EPYC | 2.74× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.97× | – | AMD EPYC | 3.15× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.64× | – | AMD EPYC | 3.55× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 4.74× | – | AMD EPYC | 5.40× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 4.42× | – | AMD EPYC | 4.98× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 2.28× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 1.72× | – | AMD EPYC | 1.23× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 1.19× | – | AMD EPYC | 1.24× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 1.56× | – | AMD EPYC | 1.19× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 1.19× | – | AMD EPYC | 1.20× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 1.28× | – | AMD EPYC | 1.24× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.46× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.11× | – | AMD EPYC | 1.34× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.26× | – | AMD EPYC | 1.26× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 3.46× | – | AMD EPYC | 1.28× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.21× | – | AMD EPYC | 1.10× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.01× | – | AMD EPYC | 1.34× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.08× | – | AMD EPYC | 1.62× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.74× | – | AMD EPYC | 1.47× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 2.12× | – | AMD EPYC | 1.98× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 5.12× | – | AMD EPYC | 5.37× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.71× | – | AMD EPYC | 1.75× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.56× | – | AMD EPYC | 1.52× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.40× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.61× | – | AMD EPYC | 1.69× | – | Apple M5 Max (Virtual) |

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
