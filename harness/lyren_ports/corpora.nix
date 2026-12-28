# Everything that the ports take from a third party to make their inputs and to build
# their rivals, each fetched by its digest. lyren.yml keeps the outputs between runs, so
# that no measurement depends on the source of a file being up.
{ pkgs }:
let
  inherit (pkgs) lib;
  toml = ../../benches/toml;
  lines = file: lib.splitString "\n" (builtins.readFile file);
  matches = regex: file:
    lib.filter (found: found != null) (map (builtins.match regex) (lines file));

  # The files that run.sh fetches, at its commits, with the digests of corpus.sha256.
  digests = lib.listToAttrs (map
    (found: lib.nameValuePair (builtins.elemAt found 1) (builtins.head found))
    (matches "([0-9a-f]{64})  (.+)" (toml + "/corpus.sha256")));
  file = found:
    let
      repository = builtins.elemAt found 0;
      commit = builtins.elemAt found 1;
      path = builtins.elemAt found 2;
      target = builtins.elemAt found 3;
    in
    {
      name = target;
      path = pkgs.fetchurl {
        name = baseNameOf target;
        # The second address is a mirror of GitHub. The digest is the same check for both.
        urls = [
          "https://raw.githubusercontent.com/${repository}/${commit}/${path}"
          "https://cdn.jsdelivr.net/gh/${repository}@${commit}/${path}"
        ];
        sha256 = digests.${target};
      };
    };
in
rec {
  tomlFiles = pkgs.linkFarm "toml-corpus" (map file (matches
    "fetch \"([^\"]+)\" +\"([^\"]+)\" +\"([^\"]+)\" +\"([^\"]+)\"" (toml + "/run.sh")));
  # The conformance cases of benches/toml, pinned by the digest of its bench.toml.
  tomlTest = pkgs.fetchurl {
    url = "https://github.com/toml-lang/toml-test/archive/refs/tags/v1.6.0.tar.gz";
    sha256 = "79ee1f9edef786e28cc54504179672071dbc7bad24d73348e8e7d7e766068abc";
  };
  tomlCrates = pkgs.rustPlatform.importCargoLock { lockFile = toml + "/rust/Cargo.lock"; };
  tomlModules = (pkgs.buildGoModule {
    pname = "tomlbench-go";
    version = "0";
    # A folder that unpacks as "go" would be the GOPATH of the builder.
    src = builtins.path { path = toml + "/go"; name = "tomlbench-go-source"; };
    vendorHash = "sha256-pbA/AlBz3cQYRTMnQ/qBPcinYOKokrBLNhkbRTq54gE=";
  }).goModules;
  # The header of float-url, pinned by the digest of its BUILD.md.
  fastFloat = pkgs.fetchurl {
    url = "https://github.com/fastfloat/fast_float/releases/download/v9.0.1/fast_float.h";
    sha256 = "2ddd7c80bd601c65a55d4dff9a82791f030df877311af2c56d12fe21603ba97e";
  };
  all = pkgs.linkFarm "lyren-corpora" [
    { name = "toml"; path = tomlFiles; }
    { name = "toml-test.tar.gz"; path = tomlTest; }
    { name = "toml-crates"; path = tomlCrates; }
    { name = "toml-go-modules"; path = tomlModules; }
    { name = "fast_float.h"; path = fastFloat; }
  ];
}
