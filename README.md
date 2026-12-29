# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52621315283) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/b748560b0a38c273e4da3bfd7e4dcfef7465d8bb)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 86.4 | 191.9 | 209.7 | 2.22× † | 2.43× † |
| fannkuch-redux | strict-1to1 | 10 | 216.8 | 192.1 | 187.2 | 0.89× | 0.86× |
| mandelbrot | strict-1to1-ieee754 | 6 | 715.7 | 726.9 | 724.7 | 1.02× | 1.01× |
| spectral-norm | strict-1to1 | 10 | 235.0 | 250.1 | 233.3 | 1.06× | 0.99× |
| nbody | strict-1to1-soa | 10 | 311.8 | 146.0 | 156.3 | 0.47× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 36.1 | 40.5 | 40.9 | 47.9 | 42.0 | – | 1.12× | 1.13× | 1.33× | 1.16× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 118.2 | 180.5 | 179.8 | 193.1 | 180.5 | – | 1.53× | 1.52× | 1.63× | 1.53× | – |
| compile-time | nbody | idiomatic-safe | 10 | 149.9 | 161.9 | 166.6 | 305.9 | 156.2 | – | 1.08× † | 1.11× † | 2.04× † | 1.04× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 9.8 | 10.6 | 10.6 | 14.7 | 10.3 | – | 1.08× | 1.08× | 1.50× | 1.05× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 175.0 | 155.0 | – | – | 159.9 | – | 0.89× † | – | – | 0.91× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 162.9 | 149.0 | – | – | 148.5 | – | 0.91× † | – | – | 0.91× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 314.1 | 146.4 | – | – | 146.3 | – | 0.47× † | – | – | 0.47× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 691.1 | 263.1 | – | – | 261.4 | – | 0.38× † | – | – | 0.38× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 84.8 | – | 115.6 | – | – | – | – | 1.36× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 66.5 | – | 160.6 | – | – | – | – | 2.41× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 90.5 | – | 173.5 | – | – | – | – | 1.92× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 98.3 | – | 176.9 | – | – | – | – | 1.80× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 130.2 | – | 366.3 | – | – | – | – | 2.81× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 21.4 | – | 91.4 | – | – | – | – | 4.27× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.1 | – | 9.2 | – | – | – | – | 0.92× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 131.2 | – | 104.6 | – | – | – | – | 0.80× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 7.0 | – | 6.4 | – | – | – | – | 0.92× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 7.0 | – | 6.9 | – | – | – | – | 0.99× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.5 | – | 1.5 | – | – | – | – | 0.98× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 11.0 | – | 8.8 | – | – | – | – | 0.80× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.1 | – | 9.5 | – | – | – | – | 0.86× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 59.1 | – | – | – | 23.6 | 32.9 | – | – | – | 0.40× † | 0.56× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 400.7 | 484.0 | – | – | 122.4 | – | 1.21× † | – | – | 0.31× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 94.7 | 318.3 | – | – | 54.0 | – | 3.36× † | – | – | 0.57× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 19.7 | – | 50.7 | 149.5 | – | – | – | 2.57× † | 7.60× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 12.4 | – | 25.1 | 104.2 | – | – | – | 2.02× † | 8.40× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 25.3 | – | 56.9 | 193.3 | – | – | – | 2.25× † | 7.64× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 11.6 | – | 28.5 | 83.9 | – | – | – | 2.46× † | 7.25× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url on Apple M5 Pro (Virtual); compile-time, bvr41, image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 90.5 | 138.1 | 181.5 | 1.53× † | 2.01× † |
| fannkuch-redux | strict-1to1 | 10 | 145.4 | 124.9 | 121.4 | 0.86× | 0.83× |
| mandelbrot | strict-1to1-ieee754 | 9 | 464.3 | 445.8 | 448.9 | 0.96× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 150.7 | 187.6 | 150.3 | 1.24× | 1.00× |
| nbody | strict-1to1-soa | 10 | 160.5 | 111.3 | 95.8 | 0.69× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 28.9 | 29.6 | 33.4 | 37.0 | 30.3 | – | 1.02× | 1.15× | 1.28× | 1.05× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 88.4 | 158.2 | 131.3 | 162.9 | 131.5 | – | 1.79× | 1.49× | 1.84× | 1.49× | – |
| compile-time | nbody | idiomatic-safe | 10 | 95.6 | 110.3 | 98.4 | 149.2 | 142.1 | – | 1.15× † | 1.03× † | 1.56× † | 1.49× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 12.2 | 12.6 | 12.7 | 17.5 | 12.9 | – | 1.03× | 1.04× | 1.43× | 1.05× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 191.7 | 157.0 | – | – | 161.4 | – | 0.82× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 177.5 | 149.4 | – | – | 150.1 | – | 0.84× † | – | – | 0.85× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 276.0 | 140.2 | – | – | 140.4 | – | 0.51× † | – | – | 0.51× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 617.3 | 139.3 | – | – | 139.8 | – | 0.23× † | – | – | 0.23× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 78.7 | – | 122.1 | – | – | – | – | 1.55× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 67.6 | – | 176.8 | – | – | – | – | 2.61× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 87.9 | – | 225.5 | – | – | – | – | 2.56× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 94.1 | – | 202.1 | – | – | – | – | 2.15× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 128.9 | – | 301.4 | – | – | – | – | 2.34× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 13.9 | – | 69.0 | – | – | – | – | 4.97× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.5 | – | 8.3 | – | – | – | – | 0.79× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 100.3 | – | 52.2 | – | – | – | – | 0.52× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.4 | – | 4.8 | – | – | – | – | 0.90× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 7.2 | – | 6.8 | – | – | – | – | 0.95× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.1 | – | 2.2 | – | – | – | – | 1.05× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 12.4 | – | 6.7 | – | – | – | – | 0.54× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 9.5 | – | 8.0 | – | – | – | – | 0.84× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 58.3 | – | – | – | 21.7 | 29.7 | – | – | – | 0.37× † | 0.51× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 417.5 | 451.5 | – | – | 133.0 | – | 1.08× † | – | – | 0.32× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 87.8 | 126.8 | – | – | 57.6 | – | 1.44× † | – | – | 0.66× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 22.2 | – | 43.2 | 130.1 | – | – | – | 1.95× † | 5.87× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.8 | – | 21.4 | 89.2 | – | – | – | 1.55× † | 6.48× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 23.0 | – | 32.5 | 139.0 | – | – | – | 1.42× † | 6.05× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 13.1 | – | 24.5 | 73.3 | – | – | – | 1.87× † | 5.59× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.24× | – | AMD EPYC | 1.23× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | 1.02× | – | AMD EPYC | 1.13× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.15× | – | AMD EPYC | 1.06× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.58× | – | AMD EPYC | 2.46× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 1.94× | – | AMD EPYC | 2.35× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.61× | – | AMD EPYC | 1.75× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.74× | – | AMD EPYC | 1.39× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 4.09× | – | AMD EPYC | 4.09× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 3.25× | – | AMD EPYC | 2.91× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.97× | – | AMD EPYC | 3.03× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.65× | – | AMD EPYC | 3.46× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 4.73× | – | AMD EPYC | 5.36× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 4.46× | – | AMD EPYC | 4.96× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 4.20× | – | AMD EPYC | 2.54× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 6.05× | – | AMD EPYC | 4.42× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 4.21× | – | AMD EPYC | 4.54× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 4.21× | – | AMD EPYC | 3.56× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 4.08× | – | AMD EPYC | 3.96× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 5.64× | – | AMD EPYC | 6.80× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.94× | – | AMD EPYC | 2.21× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.15× | – | AMD EPYC | 1.25× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.29× | – | AMD EPYC | 1.34× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 4.36× | – | AMD EPYC | 1.44× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.43× | – | AMD EPYC | 1.40× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 2.05× | – | AMD EPYC | 1.53× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.25× | – | AMD EPYC | 2.17× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.87× | – | AMD EPYC | 1.51× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 2.31× | – | AMD EPYC | 2.29× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 5.39× | – | AMD EPYC | 5.71× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.72× | – | AMD EPYC | 1.75× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.56× | – | AMD EPYC | 1.53× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.40× | – | AMD EPYC | 1.41× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.63× | – | AMD EPYC | 1.67× | – | Apple M5 Max (Virtual) |

† The design differs from that of the Lyren port:

| Suite | Program | Language | Difference from the Lyren port |
| --- | --- | --- | --- |
| clbg-kernels | binary-trees | C | takes each node from malloc; the port has the allocator of Lyren |
| clbg-kernels | binary-trees | Blood | takes each node from the allocator of Blood |
| compile-time | nbody | C, Rust, Go, Blood | keeps an array of five bodies in scalar loops; the port packs body pairs into 128-bit SIMD registers in encounter order |
| smhasher3-hash | all | C, Blood | reads whole words from a buffer that is allocated once; the port puts each word together from bytes and grows its buffer |
| csv | all | Rust | allocates and frees a String for each field; the port slices unescaped fields zero-copy, reuses one scratch buffer for escaped quotes and folds fields inline |
| bvr41 | map_u64_lookup | Rust | std HashMap with SipHash; the port has env.std.hash_map with hash.mix |
| bvr41 | vec_push_pop | Rust | its Vec reallocates; the arena of the port keeps the buffers it outgrew |
| bvr41 | str_split_lines | Rust | reserves the input text at once; the port grows it in an arena |
| float-url | float-parse | Blood, C++ | parses bytes with Eisel-Lemire; the port checks that the file is UTF-8 first and takes the parser of the standard library of its revision |
| image | all | C, Blood | decodes every kind of PNG with a library; the port has its own inflate and reads the 8-bit RGBA of the corpus |
| toml | all | Rust | builds the borrowed toml::de::DeTable of toml 1.2 in BTreeMaps, not the owned toml::Table; the port copies the text once, keeps the order of the entries and hashes only large tables |
| toml | all | Go | BurntSushi/toml decodes into a map[string]any; the port keeps the entries in the order of the text in nodes of its own |
