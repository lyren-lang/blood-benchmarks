# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52580161307) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/fa564d3923f949c2bb23ccf6adefcb647ee4ddbd)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 81.3 | 179.3 | 197.5 | 2.20× † | 2.43× † |
| fannkuch-redux | strict-1to1 | 10 | 192.1 | 168.3 | 165.9 | 0.88× | 0.86× |
| mandelbrot | strict-1to1-ieee754 | 6 | 644.1 | 655.6 | 657.1 | 1.02× | 1.02× |
| spectral-norm | strict-1to1 | 10 | 212.0 | 230.4 | 211.0 | 1.09× | 1.00× |
| nbody | strict-1to1-soa | 10 | 281.7 | 131.3 | 140.9 | 0.47× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 52.4 | 40.6 | 41.1 | 48.4 | 42.3 | – | 0.78× | 0.79× | 0.92× | 0.81× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 175.1 | 173.5 | 173.5 | 185.6 | 172.2 | – | 0.99× | 0.99× | 1.06× | 0.98× | – |
| compile-time | nbody | idiomatic-safe | 10 | 288.1 | 150.8 | 154.1 | 282.6 | 144.2 | – | 0.52× † | 0.54× † | 0.98× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 36.7 | 10.2 | 10.0 | 14.5 | 10.0 | – | 0.28× | 0.27× | 0.39× | 0.27× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 152.9 | 134.4 | – | – | 139.4 | – | 0.88× † | – | – | 0.91× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 143.3 | 129.2 | – | – | 128.6 | – | 0.90× † | – | – | 0.90× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 286.4 | 132.2 | – | – | 131.2 | – | 0.46× † | – | – | 0.46× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 5 | 606.5 | 213.3 | – | – | 201.9 | – | 0.35× † | – | – | 0.33× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 142.5 | – | 108.9 | – | – | – | – | 0.76× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 211.0 | – | 155.2 | – | – | – | – | 0.74× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 281.9 | – | 163.9 | – | – | – | – | 0.58× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 245.3 | – | 171.5 | – | – | – | – | 0.70× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 404.9 | – | 342.0 | – | – | – | – | 0.84× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 94.3 | – | 91.3 | – | – | – | – | 0.97× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 13.1 | – | 8.9 | – | – | – | – | 0.68× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 127.9 | – | 96.4 | – | – | – | – | 0.75× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 7.0 | – | 6.1 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.5 | – | 6.6 | – | – | – | – | 0.78× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.7 | – | 1.4 | – | – | – | – | 0.85× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 11.0 | – | 8.6 | – | – | – | – | 0.78× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 12.2 | – | 9.2 | – | – | – | – | 0.75× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 58.0 | – | – | – | 21.2 | 29.5 | – | – | – | 0.37× † | 0.51× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 545.6 | 493.9 | – | – | 125.1 | – | 0.91× † | – | – | 0.23× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 346.1 | 324.1 | – | – | 54.6 | – | 0.94× † | – | – | 0.16× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 20.2 | – | 51.7 | 152.6 | – | – | – | 2.55× † | 7.54× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 12.6 | – | 25.6 | 105.8 | – | – | – | 2.03× † | 8.37× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 25.4 | – | 56.9 | 195.1 | – | – | – | 2.23× † | 7.67× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 11.6 | – | 29.0 | 86.1 | – | – | – | 2.49× † | 7.41× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, image, toml on Apple M5 Max (Virtual); compile-time, smhasher3-hash, csv, bvr41, float-url on Apple M5 Pro (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 87.5 | 134.2 | 176.7 | 1.53× † | 2.02× † |
| fannkuch-redux | strict-1to1 | 10 | 139.4 | 119.1 | 115.6 | 0.85× | 0.83× |
| mandelbrot | strict-1to1-ieee754 | 9 | 437.6 | 422.8 | 422.6 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 146.2 | 179.2 | 142.1 | 1.23× | 0.97× |
| nbody | strict-1to1-soa | 10 | 157.7 | 108.8 | 94.3 | 0.69× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 41.8 | 31.1 | 35.1 | 37.3 | 31.9 | – | 0.74× | 0.84× | 0.89× | 0.76× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 119.3 | 162.2 | 135.0 | 166.3 | 134.9 | – | 1.36× | 1.13× | 1.39× | 1.13× | – |
| compile-time | nbody | idiomatic-safe | 10 | 169.9 | 112.0 | 99.3 | 151.7 | 144.3 | – | 0.66× † | 0.58× † | 0.89× † | 0.85× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 31.9 | 13.3 | 13.1 | 18.2 | 13.3 | – | 0.42× | 0.41× | 0.57× | 0.42× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 182.2 | 147.7 | – | – | 152.2 | – | 0.81× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 169.9 | 141.7 | – | – | 141.6 | – | 0.83× † | – | – | 0.83× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 272.2 | 133.5 | – | – | 133.5 | – | 0.49× † | – | – | 0.49× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 599.5 | 133.5 | – | – | 133.8 | – | 0.22× † | – | – | 0.22× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 160.2 | – | 118.6 | – | – | – | – | 0.74× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 240.9 | – | 170.5 | – | – | – | – | 0.71× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 315.5 | – | 222.5 | – | – | – | – | 0.71× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 278.3 | – | 198.8 | – | – | – | – | 0.71× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 417.7 | – | 299.2 | – | – | – | – | 0.72× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 81.7 | – | 74.1 | – | – | – | – | 0.91× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 15.2 | – | 9.7 | – | – | – | – | 0.64× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 101.4 | – | 56.4 | – | – | – | – | 0.56× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 8.0 | – | 5.8 | – | – | – | – | 0.73× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 9.8 | – | 8.4 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.9 | – | 2.4 | – | – | – | – | 0.80× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 14.1 | – | 8.5 | – | – | – | – | 0.60× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.1 | – | 6.9 | – | – | – | – | 0.62× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 59.0 | – | – | – | 21.3 | 28.8 | – | – | – | 0.36× † | 0.49× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 556.4 | 451.4 | – | – | 130.7 | – | 0.81× † | – | – | 0.23× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 222.2 | 129.7 | – | – | 60.8 | – | 0.58× † | – | – | 0.27× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.8 | – | 42.6 | 129.2 | – | – | – | 1.95× † | 5.92× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.8 | – | 21.5 | 87.6 | – | – | – | 1.56× † | 6.36× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 22.3 | – | 30.9 | 137.6 | – | – | – | 1.38× † | 6.17× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.7 | – | 24.1 | 73.0 | – | – | – | 1.90× † | 5.76× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.23× | – | AMD EPYC | 1.21× | – | Apple M5 Max (Virtual) |
| clbg-kernels | fannkuch-redux | 1.03× | – | AMD EPYC | 1.13× | – | Apple M5 Max (Virtual) |
| clbg-kernels | mandelbrot | 1.16× | – | AMD EPYC | 1.08× | – | Apple M5 Max (Virtual) |
| clbg-kernels | spectral-norm | 2.61× | – | AMD EPYC | 2.50× | – | Apple M5 Max (Virtual) |
| clbg-kernels | nbody | 1.94× | – | AMD EPYC | 2.36× | – | Apple M5 Max (Virtual) |
| compile-time | heapsort | 1.12× | – | AMD EPYC | 1.25× | – | Apple M5 Pro (Virtual) |
| compile-time | mandelbrot | 1.13× | – | AMD EPYC | 1.04× | – | Apple M5 Pro (Virtual) |
| compile-time | nbody | 1.97× | – | AMD EPYC | 2.32× | – | Apple M5 Pro (Virtual) |
| compile-time | sieve | 0.83× | – | AMD EPYC | 1.12× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 16b | 2.96× | – | AMD EPYC | 3.13× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.64× | – | AMD EPYC | 3.57× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 4.71× | – | AMD EPYC | 5.41× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 4.39× | – | AMD EPYC | 5.01× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 2.28× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 1.75× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 1.21× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 1.56× | – | AMD EPYC | 1.20× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 1.20× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 1.27× | – | AMD EPYC | 1.23× | – | Apple M5 Pro (Virtual) |
| bvr41 | hashmap | 1.39× | – | AMD EPYC | 1.58× | – | Apple M5 Pro (Virtual) |
| bvr41 | heapsort | 1.11× | – | AMD EPYC | 1.31× | – | Apple M5 Pro (Virtual) |
| bvr41 | map_u64_lookup | 1.25× | – | AMD EPYC | 1.30× | – | Apple M5 Pro (Virtual) |
| bvr41 | str_split_lines | 3.48× | – | AMD EPYC | 1.24× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_index_write | 1.21× | – | AMD EPYC | 1.09× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_push_pop | 2.05× | – | AMD EPYC | 1.53× | – | Apple M5 Pro (Virtual) |
| bvr41 | vec_sum_i64 | 2.00× | – | AMD EPYC | 1.69× | – | Apple M5 Pro (Virtual) |
| float-url | float-parse | 1.75× | – | AMD EPYC | 1.48× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 1.72× | – | AMD EPYC | 1.71× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 1.50× | – | AMD EPYC | 2.28× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.71× | – | AMD EPYC | 1.76× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.56× | – | AMD EPYC | 1.53× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.40× | – | AMD EPYC | 1.42× | – | Apple M5 Max (Virtual) |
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
