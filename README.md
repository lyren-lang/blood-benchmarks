# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52612333775) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/9e1680c22f09316d7c177447b43439aaa53cc9e7)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 77.7 | 172.7 | 191.7 | 2.22× † | 2.47× † |
| fannkuch-redux | strict-1to1 | 10 | 192.2 | 170.8 | 166.7 | 0.89× | 0.87× |
| mandelbrot | strict-1to1-ieee754 | 6 | 640.9 | 653.4 | 649.4 | 1.02× | 1.01× |
| spectral-norm | strict-1to1 | 10 | 208.9 | 224.4 | 206.6 | 1.07× | 0.99× |
| nbody | strict-1to1-soa | 10 | 279.0 | 130.1 | 139.9 | 0.47× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 33.1 | 37.5 | 37.9 | 44.3 | 38.4 | – | 1.13× | 1.15× | 1.34× | 1.16× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 165.8 | 165.3 | 164.9 | 177.0 | 164.1 | – | 1.00× | 0.99× | 1.07× | 0.99× | – |
| compile-time | nbody | idiomatic-safe | 10 | 277.5 | 144.8 | 147.5 | 274.4 | 137.7 | – | 0.52× † | 0.53× † | 0.99× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 10.0 | 9.8 | 9.6 | 13.6 | 9.6 | – | 0.98× | 0.96× | 1.37× | 0.96× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 189.3 | 167.0 | – | – | 173.2 | – | 0.88× † | – | – | 0.91× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 174.5 | 161.7 | – | – | 159.4 | – | 0.93× † | – | – | 0.91× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 7 | 356.7 | 164.6 | – | – | 164.6 | – | 0.46× † | – | – | 0.46× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 730.3 | 247.4 | – | – | 238.4 | – | 0.34× † | – | – | 0.33× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 93.3 | – | 126.0 | – | – | – | – | 1.35× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 75.1 | – | 175.0 | – | – | – | – | 2.33× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 98.7 | – | 193.8 | – | – | – | – | 1.96× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 111.3 | – | 199.7 | – | – | – | – | 1.79× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 143.5 | – | 399.9 | – | – | – | – | 2.79× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 84.1 | – | 81.6 | – | – | – | – | 0.97× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 12.8 | – | 8.7 | – | – | – | – | 0.68× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 120.6 | – | 92.0 | – | – | – | – | 0.76× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.7 | – | 5.9 | – | – | – | – | 0.88× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.1 | – | 6.2 | – | – | – | – | 0.77× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.6 | – | 1.3 | – | – | – | – | 0.85× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 10.6 | – | 8.2 | – | – | – | – | 0.78× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.7 | – | 9.0 | – | – | – | – | 0.76× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 69.0 | – | – | – | 25.1 | 35.7 | – | – | – | 0.36× † | 0.52× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 447.2 | 543.7 | – | – | 137.3 | – | 1.22× † | – | – | 0.31× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 100.9 | 355.9 | – | – | 62.4 | – | 3.53× † | – | – | 0.62× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.4 | – | 54.3 | 181.2 | – | – | – | 2.53× † | 8.46× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 14.7 | – | 26.5 | 124.1 | – | – | – | 1.80× † | 8.44× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 28.0 | – | 62.2 | 219.5 | – | – | – | 2.22× † | 7.84× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.3 | – | 30.2 | 108.4 | – | – | – | 2.46× † | 8.83× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, bvr41, image, toml on Apple M5 Max (Virtual); smhasher3-hash, csv, float-url on Apple M5 Pro (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 85.8 | 133.5 | 174.2 | 1.56× † | 2.03× † |
| fannkuch-redux | strict-1to1 | 10 | 138.4 | 119.3 | 115.9 | 0.86× | 0.84× |
| mandelbrot | strict-1to1-ieee754 | 9 | 435.6 | 422.1 | 422.7 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 143.3 | 180.0 | 142.6 | 1.26× | 1.00× |
| nbody | strict-1to1-soa | 10 | 154.4 | 105.8 | 92.4 | 0.69× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 29.5 | 29.9 | 33.9 | 37.2 | 31.0 | – | 1.01× | 1.15× | 1.26× | 1.05× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 118.5 | 161.5 | 134.2 | 165.6 | 134.6 | – | 1.36× | 1.13× | 1.40× | 1.14× | – |
| compile-time | nbody | idiomatic-safe | 10 | 174.1 | 112.2 | 100.0 | 152.2 | 144.9 | – | 0.64× † | 0.57× † | 0.87× † | 0.83× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 13.1 | 12.5 | 12.6 | 17.7 | 13.1 | – | 0.95× | 0.96× | 1.35× | 1.00× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 182.2 | 147.5 | – | – | 152.2 | – | 0.81× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 172.9 | 141.1 | – | – | 141.5 | – | 0.82× † | – | – | 0.82× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 273.1 | 134.8 | – | – | 134.4 | – | 0.49× † | – | – | 0.49× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 616.3 | 142.5 | – | – | 143.1 | – | 0.23× † | – | – | 0.23× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 82.7 | – | 123.6 | – | – | – | – | 1.49× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 66.6 | – | 173.9 | – | – | – | – | 2.61× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 86.4 | – | 226.6 | – | – | – | – | 2.62× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 94.1 | – | 199.8 | – | – | – | – | 2.12× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 129.9 | – | 297.8 | – | – | – | – | 2.29× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 78.9 | – | 70.7 | – | – | – | – | 0.90× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.5 | – | 5.7 | – | – | – | – | 0.54× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 97.5 | – | 53.8 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.7 | – | 4.8 | – | – | – | – | 0.85× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 9.2 | – | 8.0 | – | – | – | – | 0.87× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 3.0 | – | 2.4 | – | – | – | – | 0.80× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 14.0 | – | 6.9 | – | – | – | – | 0.49× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 12.0 | – | 7.9 | – | – | – | – | 0.65× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 59.4 | – | – | – | 21.3 | 29.2 | – | – | – | 0.36× † | 0.49× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 417.1 | 450.2 | – | – | 132.7 | – | 1.08× † | – | – | 0.32× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 86.2 | 125.9 | – | – | 57.8 | – | 1.46× † | – | – | 0.67× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 22.0 | – | 43.0 | 127.8 | – | – | – | 1.96× † | 5.82× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 14.0 | – | 21.6 | 90.1 | – | – | – | 1.54× † | 6.44× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 22.7 | – | 33.7 | 140.2 | – | – | – | 1.49× † | 6.19× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 13.1 | – | 24.2 | 73.1 | – | – | – | 1.84× † | 5.58× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.25× | – | AMD EPYC | 1.22× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | ≈ 1.02× | – | AMD EPYC | 1.13× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.15× | – | AMD EPYC | 1.07× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.60× | – | AMD EPYC | 2.52× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 1.94× | – | AMD EPYC | 2.38× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.63× | – | AMD EPYC | 1.75× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.13× | – | AMD EPYC | 1.05× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 1.96× | – | AMD EPYC | 2.28× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 2.96× | – | AMD EPYC | 2.72× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.97× | – | AMD EPYC | 3.14× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.61× | – | AMD EPYC | 3.53× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 4.71× | – | AMD EPYC | 5.40× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 4.46× | – | AMD EPYC | 4.94× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 4.21× | – | AMD EPYC | 2.48× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 5.92× | – | AMD EPYC | 4.54× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 4.23× | – | AMD EPYC | 4.55× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.22× | – | AMD EPYC | 3.56× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.10× | – | AMD EPYC | 3.91× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 1.29× | – | AMD EPYC | 1.24× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.43× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.10× | – | AMD EPYC | 1.34× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.26× | – | AMD EPYC | 1.25× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 3.40× | – | AMD EPYC | 1.29× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.21× | – | AMD EPYC | 1.08× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 1.94× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.00× | – | AMD EPYC | 1.74× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.78× | – | AMD EPYC | 1.48× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 2.28× | – | AMD EPYC | 2.29× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 5.56× | – | AMD EPYC | 5.81× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.72× | – | AMD EPYC | 1.75× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.43× | – | AMD EPYC | 1.52× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.37× | – | AMD EPYC | 1.43× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.65× | – | AMD EPYC | 1.66× | – | Apple M5 Max (Virtual) |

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
