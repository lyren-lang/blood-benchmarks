// One row of benches/bvr41/std in one process, to compare whole processes with the Lyren
// port, which runs one kernel per process. The reference times its rows inside of one
// process, which is another timer. The rows and their generators are the reference file
// itself, included unchanged; only the choice of the row and its input is here, as its
// `main` sets them up.
//
//     bvr_std_one NAME [SIZE]
//
// SIZE replaces the reference size of the rows that the Lyren port has a size for.
#![allow(dead_code)]

mod suite {
    include!("../../benches/bvr41/std/src/main.rs");

    pub fn one(name: &str, size: Option<u64>) -> Option<u64> {
        let sized = |full: u64| size.unwrap_or(full);
        let checksum = match name {
            "vec_sum_i64" => {
                let n = sized(N_VEC);
                row_vec_sum(&gen_words(n), n)
            }
            "bytes_eq" => row_bytes_eq(&gen_bytes(N_EQ), &gen_bytes(N_EQ)),
            "str_split_lines" => row_lines(&gen_text(sized(N_TEXT as u64) as usize)),
            "u64_to_str" => row_u64_to_str(&gen_words(N_VEC)),
            "str_to_u64" => row_str_to_u64(&gen_decimals(N_NUM)),
            "hex_encode" => row_hex_encode(&gen_bytes(N_HEX)),
            "hex_decode" => {
                let raw = gen_bytes(N_HEX);
                let mut hexs = String::with_capacity(raw.len() * 2);
                for &b in &raw {
                    hexs.push(HEX[(b >> 4) as usize] as char);
                    hexs.push(HEX[(b & 15) as usize] as char);
                }
                row_hex_decode(&hexs)
            }
            "json_parse" => row_json(&gen_json(N_JSON)),
            "blake3_16mb" => row_blake3(&gen_bytes(N_HASH)),
            "arena_alloc_20k" => row_arena(N_ARENA),
            "interner_100k" => row_interner(&gen_keys(N_INTERN)),
            "bitset_and" => {
                let bits = sized(N_BITS as u64);
                let nwords = (bits as usize + 63) / 64;
                let mut ba = vec![0u64; nwords];
                let mut bb = vec![0u64; nwords];
                for i in 0..bits {
                    if mix(i) & 1 == 0 {
                        ba[(i / 64) as usize] |= 1u64 << (i % 64);
                    }
                    if mix(i + 999) & 1 == 0 {
                        bb[(i / 64) as usize] |= 1u64 << (i % 64);
                    }
                }
                row_bitset_and(&ba, &bb)
            }
            "map_u64_lookup" => {
                let n = sized(N_MAP);
                let mut m: HashMap<u64, u64> = HashMap::with_capacity(n as usize);
                for i in 0..n {
                    m.insert(i, mix(i));
                }
                row_map_u64(&m, n)
            }
            "map_str_insert" => row_map_str(&gen_keys(N_STR)),
            "diff_10k" => {
                let (before, after) = gen_diff(N_DIFF);
                row_diff(&before, &after)
            }
            "str_push" => row_std_str_push(N_STD_STR_PUSH),
            "map_count_words" => row_std_map_count_words(N_STD_MAP_COUNT_WORDS),
            "vec_sort_str" => row_std_vec_sort_str(N_STD_VEC_SORT_STR),
            "str_join" => row_std_str_join(N_STD_STR_JOIN),
            "vec_sort_u64" => row_std_vec_sort_u64(N_STD_VEC_SORT_U64),
            "bytes_push" => row_std_bytes_push(N_STD_BYTES_PUSH),
            "map_insert_u64" => row_std_map_insert_u64(N_STD_MAP_INSERT_U64),
            "vec_index_write" => row_std_vec_index_write(sized(N_STD_VEC_INDEX_WRITE)),
            "vec_push_pop" => row_std_vec_push_pop(sized(N_STD_VEC_PUSH_POP)),
            "vec_push" => row_std_vec_push(N_STD_VEC_PUSH),
            "heapsort" => row_heapsort(sized(N_HEAPSORT)),
            "nbody" => row_nbody(N_NBODY),
            "particles" => row_particles(N_PARTICLES, STEPS_PARTICLES),
            "hashmap" => row_hashmap(sized(N_HASHMAP)),
            "ast_enum_fold" => {
                let (nodes, roots) = gen_ast_forest(N_AST_TREES, N_AST_TREE_SIZE);
                row_ast_enum_fold(&nodes, &roots, N_AST_ROUNDS)
            }
            "closure_hof_chain" => row_closure_hof_chain(&gen_hof_data(N_HOF)),
            "fails_propagate" => row_fails_propagate(N_FAILS),
            "service_dispatch" => row_service_dispatch(N_SERVICE),
            "alloc_churn_mixed" => row_alloc_churn_mixed(N_CHURN),
            "nested_map_vec_mut" => {
                row_nested_map_vec_mut(&gen_symbol_keys(N_NMAP_KEYS), N_NMAP_OPS)
            }
            "bytes_find_any" => row_bytes_find_any(&gen_blood_source(N_FIND_BUF)),
            "utf8_validate_16mb" => {
                row_utf8_validate_16mb(&gen_utf8_16mb(N_UTF8_BUF), &gen_utf8_bad_probes())
            }
            "f64_parse_and_fmt" => row_f64_parse_and_fmt(&gen_f64_values(N_F64)),
            "wire_varint_codec" => {
                let (records, payload) = gen_wire_batch(N_WIRE);
                row_wire_varint_codec(&records, &payload)
            }
            "sha256_16mb" => row_sha256_16mb(&gen_bytes(N_HASH)),
            // The reference has no zstd decoder, so it has no row to compare.
            _ => return None,
        };
        Some(checksum)
    }
}

fn main() {
    let mut args = std::env::args().skip(1);
    let name = args.next().unwrap_or_default();
    let size = args.next().and_then(|a| a.parse().ok());
    match suite::one(std::hint::black_box(&name), size) {
        Some(checksum) => println!("{}", std::hint::black_box(checksum)),
        None => {
            eprintln!("usage: bvr_std_one NAME [SIZE]");
            std::process::exit(2);
        }
    }
}
