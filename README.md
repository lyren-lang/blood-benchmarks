# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52592948003) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/9da818f43ff5069d4bac73d116ef29e7e79be9ef)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 77.3 | 171.8 | 189.3 | 2.22× † | 2.45× † |
| fannkuch-redux | strict-1to1 | 10 | 189.5 | 168.4 | 164.4 | 0.89× | 0.87× |
| mandelbrot | strict-1to1-ieee754 | 6 | 637.1 | 648.7 | 648.0 | 1.02× | 1.02× |
| spectral-norm | strict-1to1 | 10 | 205.5 | 221.8 | 205.8 | 1.08× | 1.00× |
| nbody | strict-1to1-soa | 10 | 274.2 | 128.0 | 137.5 | 0.47× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 43.0 | 33.5 | 33.5 | 38.8 | 34.1 | – | 0.78× | 0.78× | 0.90× | 0.79× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 147.1 | 145.7 | 145.5 | 156.2 | 146.3 | – | 0.99× | 0.99× | 1.06× | 0.99× | – |
| compile-time | nbody | idiomatic-safe | 10 | 248.8 | 130.6 | 133.3 | 240.5 | 124.0 | – | 0.52× † | 0.54× † | 0.97× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 31.3 | 9.1 | 9.0 | 12.3 | 8.8 | – | 0.29× | 0.29× | 0.39× | 0.28× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 168.0 | 148.3 | – | – | 153.9 | – | 0.88× † | – | – | 0.92× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 156.4 | 143.2 | – | – | 142.0 | – | 0.92× † | – | – | 0.91× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 308.6 | 146.3 | – | – | 144.7 | – | 0.47× † | – | – | 0.47× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 644.4 | 242.8 | – | – | 234.0 | – | 0.38× † | – | – | 0.36× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 152.6 | – | 113.9 | – | – | – | – | 0.75× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 227.4 | – | 158.9 | – | – | – | – | 0.70× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 300.1 | – | 169.9 | – | – | – | – | 0.57× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 266.5 | – | 176.7 | – | – | – | – | 0.66× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 436.0 | – | 358.3 | – | – | – | – | 0.82× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 75.3 | – | 72.1 | – | – | – | – | 0.96× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.6 | – | 8.2 | – | – | – | – | 0.77× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 107.0 | – | 80.1 | – | – | – | – | 0.75× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.0 | – | 5.2 | – | – | – | – | 0.87× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 7.4 | – | 5.8 | – | – | – | – | 0.79× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.4 | – | 1.2 | – | – | – | – | 0.84× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 9.5 | – | 7.9 | – | – | – | – | 0.84× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 10.8 | – | 8.1 | – | – | – | – | 0.75× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 62.9 | – | – | – | 23.1 | 32.4 | – | – | – | 0.37× † | 0.52× † |
| image | dec_photo_4k_png | idiomatic-safe | 7 | 583.7 | 529.9 | – | – | 136.4 | – | 0.91× † | – | – | 0.23× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 371.3 | 350.5 | – | – | 61.2 | – | 0.94× † | – | – | 0.16× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 22.2 | – | 56.7 | 187.0 | – | – | – | 2.55× † | 8.41× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.8 | – | 27.3 | 124.2 | – | – | – | 1.97× † | 8.97× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 27.6 | – | 64.9 | 222.8 | – | – | – | 2.35× † | 8.07× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 13.1 | – | 32.2 | 113.6 | – | – | – | 2.46× † | 8.69× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, bvr41, image, toml on Apple M5 Max (Virtual); smhasher3-hash, csv, float-url on Apple M5 Pro (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 88.1 | 137.6 | 182.2 | 1.56× † | 2.07× † |
| fannkuch-redux | strict-1to1 | 10 | 141.2 | 120.3 | 116.6 | 0.85× | 0.83× |
| mandelbrot | strict-1to1-ieee754 | 9 | 443.1 | 426.4 | 426.9 | 0.96× | 0.96× |
| spectral-norm | strict-1to1 | 10 | 147.8 | 180.9 | 145.6 | 1.22× | 0.99× |
| nbody | strict-1to1-soa | 10 | 158.5 | 109.4 | 94.8 | 0.69× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 40.0 | 29.5 | 33.1 | 36.1 | 30.2 | – | 0.74× | 0.83× | 0.90× | 0.75× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 114.9 | 156.8 | 130.5 | 160.8 | 130.0 | – | 1.36× | 1.14× | 1.40× | 1.13× | – |
| compile-time | nbody | idiomatic-safe | 10 | 167.7 | 109.6 | 98.0 | 148.7 | 141.8 | – | 0.65× † | 0.58× † | 0.89× † | 0.85× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 30.2 | 12.4 | 12.6 | 17.5 | 12.8 | – | 0.41× | 0.42× | 0.58× | 0.42× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 191.3 | 156.8 | – | – | 161.6 | – | 0.82× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 177.6 | 148.8 | – | – | 149.4 | – | 0.84× † | – | – | 0.84× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 275.4 | 140.5 | – | – | 140.9 | – | 0.51× † | – | – | 0.51× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 616.2 | 139.1 | – | – | 139.1 | – | 0.23× † | – | – | 0.23× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 165.1 | – | 121.9 | – | – | – | – | 0.74× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 243.9 | – | 177.0 | – | – | – | – | 0.73× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 322.2 | – | 225.5 | – | – | – | – | 0.70× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 284.9 | – | 203.2 | – | – | – | – | 0.71× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 426.8 | – | 303.1 | – | – | – | – | 0.71× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 76.0 | – | 68.9 | – | – | – | – | 0.91× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 9.9 | – | 5.4 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 94.0 | – | 52.0 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.0 | – | 4.9 | – | – | – | – | 0.81× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.1 | – | 6.9 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.8 | – | 2.3 | – | – | – | – | 0.79× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 15.0 | – | 9.0 | – | – | – | – | 0.60× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 12.0 | – | 7.5 | – | – | – | – | 0.62× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 61.0 | – | – | – | 22.3 | 30.8 | – | – | – | 0.37× † | 0.51× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 548.1 | 450.0 | – | – | 125.9 | – | 0.82× † | – | – | 0.23× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 214.1 | 125.1 | – | – | 58.1 | – | 0.58× † | – | – | 0.27× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.3 | – | 41.6 | 128.5 | – | – | – | 1.96× † | 6.04× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.4 | – | 20.6 | 86.9 | – | – | – | 1.54× † | 6.50× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 22.6 | – | 33.2 | 134.6 | – | – | – | 1.47× † | 5.96× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.8 | – | 23.8 | 72.6 | – | – | – | 1.86× † | 5.68× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.25× | – | AMD EPYC | 1.22× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.02× | – | AMD EPYC | 1.13× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.15× | – | AMD EPYC | 1.08× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.61× | – | AMD EPYC | 2.51× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 1.94× | – | AMD EPYC | 2.36× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.12× | – | AMD EPYC | 1.24× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.14× | – | AMD EPYC | 1.06× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 1.97× | – | AMD EPYC | 2.32× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 0.85× | – | AMD EPYC | 1.14× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.96× | – | AMD EPYC | 3.04× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.65× | – | AMD EPYC | 3.47× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 4.78× | – | AMD EPYC | 5.38× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 4.51× | – | AMD EPYC | 4.94× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 2.30× | – | AMD EPYC | 1.20× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 1.75× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 1.22× | – | AMD EPYC | 1.23× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 1.54× | – | AMD EPYC | 1.18× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 1.19× | – | AMD EPYC | 1.19× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 1.28× | – | AMD EPYC | 1.24× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.49× | – | AMD EPYC | 1.77× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.10× | – | AMD EPYC | 1.32× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.29× | – | AMD EPYC | 1.25× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 3.33× | – | AMD EPYC | 1.29× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.21× | – | AMD EPYC | 1.07× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.06× | – | AMD EPYC | 1.50× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 1.91× | – | AMD EPYC | 1.72× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.75× | – | AMD EPYC | 1.46× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 1.71× | – | AMD EPYC | 1.69× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 1.50× | – | AMD EPYC | 2.29× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.72× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.56× | – | AMD EPYC | 1.54× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.41× | – | AMD EPYC | 1.41× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.65× | – | AMD EPYC | 1.67× | – | Apple M5 Max (Virtual) |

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
