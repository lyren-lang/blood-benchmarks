# The Lyren ports against C, Rust, Go and Blood

[Interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) · [Workflow run](https://github.com/ubugeeei-prod/blood-benchmarks/actions/runs/52595619858) · [Compiler pins](pins.json) · [Receipts and samples](results/lyren/) · [Source](https://github.com/ubugeeei-prod/blood-benchmarks/tree/dcb30e0ec154b38e5406c00c10b2e295c375ca2e)

Directional measurements on shared runners without a lock. Lyren [`5057c9996`](https://github.com/ubugeeei-prod/lyren/commit/5057c9996b354c496292e4824cc69b191b5778eae291e532fcc2dab58e4d0aab). Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. Each program works on one thread. The Go runtime may collect garbage on others. A dash marks a missing implementation or an unsupported build. See the [runner guide](https://github.com/ubugeeei-prod/blood-benchmarks/blob/main/harness/lyren_ports/README.md).

![The Lyren ports against C, Rust, Go and Blood](site/charts/00-lyren-rivals.png)

#### Linux x86-64

clang version 23.1.7 · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, compile-time, smhasher3-hash, csv, bvr41, float-url, image, toml on AMD EPYC.

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 80.9 | 180.3 | 196.4 | 2.23× † | 2.43× † |
| fannkuch-redux | strict-1to1 | 10 | 197.8 | 176.2 | 171.2 | 0.89× | 0.87× |
| mandelbrot | strict-1to1-ieee754 | 6 | 644.4 | 656.3 | 653.9 | 1.02× | 1.01× |
| spectral-norm | strict-1to1 | 10 | 210.8 | 227.8 | 210.4 | 1.08× | 1.00× |
| nbody | strict-1to1-soa | 10 | 287.5 | 133.1 | 143.0 | 0.46× | 0.50× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 48.0 | 36.6 | 37.4 | 44.0 | 38.5 | – | 0.76× | 0.78× | 0.92× | 0.80× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 164.0 | 162.3 | 161.8 | 173.5 | 162.3 | – | 0.99× | 0.99× | 1.06× | 0.99× | – |
| compile-time | nbody | idiomatic-safe | 10 | 276.0 | 144.4 | 147.1 | 268.3 | 137.7 | – | 0.52× † | 0.53× † | 0.97× † | 0.50× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 9.9 | 9.7 | 9.6 | 13.5 | 9.6 | – | 0.98× | 0.97× | 1.36× | 0.96× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 167.9 | 147.9 | – | – | 153.7 | – | 0.88× † | – | – | 0.92× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 155.9 | 142.9 | – | – | 142.1 | – | 0.92× † | – | – | 0.91× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 308.4 | 145.3 | – | – | 144.3 | – | 0.47× † | – | – | 0.47× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 642.5 | 246.5 | – | – | 232.7 | – | 0.38× † | – | – | 0.36× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 153.0 | – | 113.8 | – | – | – | – | 0.74× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 226.9 | – | 159.4 | – | – | – | – | 0.70× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 298.0 | – | 168.7 | – | – | – | – | 0.57× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 266.4 | – | 176.1 | – | – | – | – | 0.66× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 435.6 | – | 353.8 | – | – | – | – | 0.81× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 84.6 | – | 81.4 | – | – | – | – | 0.96× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 13.2 | – | 8.7 | – | – | – | – | 0.66× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 119.8 | – | 91.9 | – | – | – | – | 0.77× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 6.5 | – | 5.8 | – | – | – | – | 0.89× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 7.9 | – | 6.2 | – | – | – | – | 0.78× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 1.5 | – | 1.3 | – | – | – | – | 0.86× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 10.6 | – | 8.3 | – | – | – | – | 0.78× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.6 | – | 8.8 | – | – | – | – | 0.76× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 62.9 | – | – | – | 22.9 | 32.2 | – | – | – | 0.36× † | 0.51× † |
| image | dec_photo_4k_png | idiomatic-safe | 7 | 595.2 | 547.3 | – | – | 138.0 | – | 0.92× † | – | – | 0.23× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 378.7 | 359.3 | – | – | 63.2 | – | 0.95× † | – | – | 0.17× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 21.5 | – | 55.1 | 180.2 | – | – | – | 2.56× † | 8.38× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.4 | – | 26.7 | 126.9 | – | – | – | 2.00× † | 9.49× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 26.7 | – | 62.1 | 215.9 | – | – | – | 2.33× † | 8.10× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.3 | – | 30.9 | 109.0 | – | – | – | 2.51× † | 8.86× † | – | – |

#### macOS arm64

Apple clang version 17.0.0 (clang-1700.0.13.5) · rustc 1.100.1 · go 1.27.5

Processors: clbg-kernels, smhasher3-hash, csv, float-url on Apple M5 Pro (Virtual); compile-time, bvr41, image, toml on Apple M5 Max (Virtual).

| Kernel | Tier | Rounds | Lyren (ms) | C (ms) | Blood 0.0.26 (ms) | C ÷ Lyren | Blood 0.0.26 ÷ Lyren |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| binary-trees | strict-1to1-per-node-alloc | 10 | 89.9 | 140.3 | 185.2 | 1.56× † | 2.06× † |
| fannkuch-redux | strict-1to1 | 10 | 149.4 | 128.8 | 124.3 | 0.86× | 0.83× |
| mandelbrot | strict-1to1-ieee754 | 9 | 454.5 | 440.5 | 439.9 | 0.97× | 0.97× |
| spectral-norm | strict-1to1 | 10 | 149.1 | 180.9 | 146.7 | 1.21× | 0.98× |
| nbody | strict-1to1-soa | 10 | 159.3 | 110.8 | 95.3 | 0.70× | 0.60× |

| Suite | Program | Tier | Rounds | Lyren (ms) | C (ms) | Rust (ms) | Go (ms) | Blood 0.0.26 (ms) | C++ (ms) | C ÷ Lyren | Rust ÷ Lyren | Go ÷ Lyren | Blood 0.0.26 ÷ Lyren | C++ ÷ Lyren |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| compile-time | heapsort | idiomatic-safe | 10 | 40.1 | 29.6 | 33.3 | 36.9 | 30.7 | – | 0.74× | 0.83× | 0.92× | 0.77× | – |
| compile-time | mandelbrot | idiomatic-safe | 10 | 116.3 | 158.5 | 132.3 | 163.6 | 132.3 | – | 1.36× | 1.14× | 1.41× | 1.14× | – |
| compile-time | nbody | idiomatic-safe | 10 | 168.9 | 110.5 | 98.4 | 149.1 | 142.1 | – | 0.65× † | 0.58× † | 0.88× † | 0.84× † | – |
| compile-time | sieve | idiomatic-safe | 10 | 13.0 | 12.6 | 12.7 | 17.9 | 13.0 | – | 0.97× | 0.98× | 1.37× | 0.99× | – |
| smhasher3-hash | 16b | idiomatic-safe | 10 | 191.2 | 156.8 | – | – | 161.3 | – | 0.82× † | – | – | 0.84× † | – |
| smhasher3-hash | 64b | idiomatic-safe | 10 | 177.3 | 149.3 | – | – | 149.9 | – | 0.84× † | – | – | 0.85× † | – |
| smhasher3-hash | 256b | idiomatic-safe | 8 | 275.1 | 139.7 | – | – | 140.4 | – | 0.51× † | – | – | 0.51× † | – |
| smhasher3-hash | 64mib | idiomatic-safe | 4 | 628.4 | 148.7 | – | – | 148.6 | – | 0.24× † | – | – | 0.24× † | – |
| csv | heavy_escapes | safe-tuned | 10 | 172.0 | – | 125.7 | – | – | – | – | 0.73× † | – | – | – |
| csv | mixed_quotes | safe-tuned | 10 | 256.5 | – | 187.9 | – | – | – | – | 0.73× † | – | – | – |
| csv | plain_ascii | safe-tuned | 10 | 333.8 | – | 236.5 | – | – | – | – | 0.71× † | – | – | – |
| csv | unicode_utf8 | safe-tuned | 10 | 287.2 | – | 208.7 | – | – | – | – | 0.73× † | – | – | – |
| csv | wide_50col | safe-tuned | 10 | 428.1 | – | 305.7 | – | – | – | – | 0.71× † | – | – | – |
| bvr41 | bitset_and | strict-1to1 | 10 | 76.7 | – | 69.1 | – | – | – | – | 0.90× | – | – | – |
| bvr41 | hashmap | strict-1to1 | 10 | 10.5 | – | 5.8 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | heapsort | strict-1to1 | 10 | 96.7 | – | 52.7 | – | – | – | – | 0.55× | – | – | – |
| bvr41 | map_u64_lookup | strict-1to1 | 10 | 5.4 | – | 4.7 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | str_split_lines | strict-1to1 | 10 | 8.1 | – | 7.0 | – | – | – | – | 0.86× † | – | – | – |
| bvr41 | vec_index_write | strict-1to1 | 10 | 2.9 | – | 2.4 | – | – | – | – | 0.82× | – | – | – |
| bvr41 | vec_push_pop | strict-1to1 | 10 | 15.2 | – | 9.3 | – | – | – | – | 0.61× † | – | – | – |
| bvr41 | vec_sum_i64 | strict-1to1 | 10 | 11.0 | – | 6.0 | – | – | – | – | 0.54× | – | – | – |
| float-url | float-parse | idiomatic-safe-vs-cpp-library | 10 | 64.1 | – | – | – | 26.3 | 33.7 | – | – | – | 0.41× † | 0.53× † |
| image | dec_photo_4k_png | idiomatic-safe | 8 | 551.4 | 446.4 | – | – | 128.1 | – | 0.81× † | – | – | 0.23× † | – |
| image | dec_ui_4k_png | idiomatic-safe | 10 | 216.8 | 126.0 | – | – | 57.1 | – | 0.58× † | – | – | 0.26× † | – |
| toml | parse_locks_batch_5x | idiomatic-safe | 10 | 22.5 | – | 43.4 | 129.7 | – | – | – | 1.93× † | 5.78× † | – | – |
| toml | parse_manifests_batch_20x | idiomatic-safe | 10 | 13.5 | – | 20.9 | 88.6 | – | – | – | 1.55× † | 6.58× † | – | – |
| toml | parse_rich_config_1x | idiomatic-safe | 10 | 22.9 | – | 33.3 | 135.0 | – | – | – | 1.45× † | 5.88× † | – | – |
| toml | parse_zed_lock_10x | idiomatic-safe | 10 | 12.7 | – | 24.2 | 72.0 | – | – | – | 1.90× † | 5.67× † | – | – |

#### Lyren now against the baseline

Before ÷ now of Lyren, both measured in the same job and so on the same processor. Before is the compiler [`8cdedab86`](https://github.com/ubugeeei-prod/lyren/commit/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d) with the ports of `45c6d148e` of this repository; now is the pinned compiler with the ports as they are, so a gain is that of both. Above 1.00×, now takes less time or retires fewer instructions. ≈ marks medians no further apart than their median absolute deviations together. – means not measured: the baseline does not build that port, or the runner counts no instructions.

| Suite | Program | Linux x86-64: time | Linux x86-64: instructions | Linux x86-64: processor | macOS arm64: time | macOS arm64: instructions | macOS arm64: processor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| clbg-kernels | binary-trees | 1.25× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | fannkuch-redux | ≈ 1.02× | – | AMD EPYC | 1.13× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | mandelbrot | 1.16× | – | AMD EPYC | 1.07× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | spectral-norm | 2.61× | – | AMD EPYC | 2.48× | – | Apple M5 Pro (Virtual) |
| clbg-kernels | nbody | 1.95× | – | AMD EPYC | 2.36× | – | Apple M5 Pro (Virtual) |
| compile-time | heapsort | 1.11× | – | AMD EPYC | 1.27× | – | Apple M5 Max (Virtual) |
| compile-time | mandelbrot | 1.13× | – | AMD EPYC | 1.05× | – | Apple M5 Max (Virtual) |
| compile-time | nbody | 1.98× | – | AMD EPYC | 2.31× | – | Apple M5 Max (Virtual) |
| compile-time | sieve | 2.92× | – | AMD EPYC | 2.71× | – | Apple M5 Max (Virtual) |
| smhasher3-hash | 16b | 2.96× | – | AMD EPYC | 3.04× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64b | 3.65× | – | AMD EPYC | 3.46× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 256b | 4.78× | – | AMD EPYC | 5.37× | – | Apple M5 Pro (Virtual) |
| smhasher3-hash | 64mib | 4.51× | – | AMD EPYC | 4.88× | – | Apple M5 Pro (Virtual) |
| csv | heavy_escapes | 2.29× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| csv | mixed_quotes | 1.75× | – | AMD EPYC | 1.23× | – | Apple M5 Pro (Virtual) |
| csv | plain_ascii | 1.23× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| csv | unicode_utf8 | 1.54× | – | AMD EPYC | 1.22× | – | Apple M5 Pro (Virtual) |
| csv | wide_50col | 1.19× | – | AMD EPYC | 1.21× | – | Apple M5 Pro (Virtual) |
| bvr41 | bitset_and | 1.27× | – | AMD EPYC | 1.23× | – | Apple M5 Max (Virtual) |
| bvr41 | hashmap | 1.40× | – | AMD EPYC | 1.73× | – | Apple M5 Max (Virtual) |
| bvr41 | heapsort | 1.11× | – | AMD EPYC | 1.30× | – | Apple M5 Max (Virtual) |
| bvr41 | map_u64_lookup | 1.27× | – | AMD EPYC | 1.27× | – | Apple M5 Max (Virtual) |
| bvr41 | str_split_lines | 3.41× | – | AMD EPYC | 1.30× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_index_write | 1.22× | – | AMD EPYC | 1.08× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_push_pop | 1.91× | – | AMD EPYC | 1.52× | – | Apple M5 Max (Virtual) |
| bvr41 | vec_sum_i64 | 2.00× | – | AMD EPYC | 1.60× | – | Apple M5 Max (Virtual) |
| float-url | float-parse | 1.74× | – | AMD EPYC | 1.43× | – | Apple M5 Pro (Virtual) |
| image | dec_photo_4k_png | 1.70× | – | AMD EPYC | 1.73× | – | Apple M5 Max (Virtual) |
| image | dec_ui_4k_png | 1.49× | – | AMD EPYC | 2.30× | – | Apple M5 Max (Virtual) |
| toml | parse_locks_batch_5x | 1.72× | – | AMD EPYC | 1.72× | – | Apple M5 Max (Virtual) |
| toml | parse_manifests_batch_20x | 1.56× | – | AMD EPYC | 1.54× | – | Apple M5 Max (Virtual) |
| toml | parse_rich_config_1x | 1.42× | – | AMD EPYC | 1.41× | – | Apple M5 Max (Virtual) |
| toml | parse_zed_lock_10x | 1.64× | – | AMD EPYC | 1.70× | – | Apple M5 Max (Virtual) |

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
