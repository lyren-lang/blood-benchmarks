{
  description = "Lyren against Blood, C, Rust and Go on the ported benchmarks";

  inputs.lyren.url =
    "tarball+https://github.com/ubugeeei-prod/lyren/archive/1938ba34274feaa114abb156bb280e2132249ecd07cdba2985ecc9d9425908d1.tar.gz";

  outputs =
    { lyren, ... }:
    let
      inherit (lyren.inputs.nixpkgs) lib;
      systems = [ "aarch64-darwin" "x86_64-linux" ];
    in
    {
      packages = lib.genAttrs systems (
        system:
        let
          pkgs = lyren.inputs.nixpkgs.legacyPackages.${system};
          darwin = pkgs.stdenv.hostPlatform.isDarwin;
          platform = if darwin then "macos-arm64" else "linux-x86_64";
          compiler = lyren.packages.${system}.lyren;
          # The latest release, which lyren.yml writes into this file.
          release = builtins.fromJSON
            (builtins.readFile ./benches/clbg-kernels/lyren/blood.json);
          blood =
            let
              inherit (release) version;
              archive = pkgs.fetchurl {
                url = "https://github.com/anomalyco/blood/releases/download/v${version}/blood-${version}-${platform}.tar.gz";
                sha256 = release.sha256.${platform};
              };
            in
            pkgs.runCommand "blood-${version}" {
              nativeBuildInputs = lib.optionals (!darwin) [ pkgs.autoPatchelfHook ];
              buildInputs = lib.optionals (!darwin) [ pkgs.stdenv.cc.cc.lib ];
              dontStrip = true;
            } ''
              mkdir -p "$out"
              tar -xzf ${archive} -C "$out"
              test -x "$out/blood"
            '';
          # Blood asks clang for `-fuse-ld=lld-18` on Linux, the name on Debian.
          linker = pkgs.runCommand "ld.lld-18" { } ''
            mkdir -p "$out/bin"
            ln -s ${pkgs.lld}/bin/ld.lld "$out/bin/ld.lld-18"
          '';
          # The header of float-url, pinned by the digest of its BUILD.md.
          fastFloat = pkgs.fetchurl {
            url = "https://github.com/fastfloat/fast_float/releases/download/v9.0.1/fast_float.h";
            sha256 = "2ddd7c80bd601c65a55d4dff9a82791f030df877311af2c56d12fe21603ba97e";
          };
          # What the C driver of benches/image links, and the source of pkg/image for its
          # Blood driver. The release archive of Blood has no packages.
          imageLibs = lib.concatMapStringsSep " "
            (p: "-I${lib.getDev p}/include -L${lib.getLib p}/lib "
              + "-Wl,-rpath,${lib.getLib p}/lib")
            [ pkgs.libpng pkgs.libjpeg pkgs.libwebp pkgs.zlib ];
          bloodSource = pkgs.fetchFromGitHub {
            owner = "anomalyco";
            repo = "blood";
            rev = "427981f4d5a53da52eaa1f70b75170bd23c2de46"; # v0.0.25
            hash = "sha256-2u4qny62ikTgKrgdQzO0ZXVj7nXwHL4GJCtEB6c1bFE=";
          };
          # The conformance cases of benches/toml, pinned by the digest of its bench.toml.
          tomlTest = pkgs.fetchurl {
            url = "https://github.com/toml-lang/toml-test/archive/refs/tags/v1.6.0.tar.gz";
            sha256 = "79ee1f9edef786e28cc54504179672071dbc7bad24d73348e8e7d7e766068abc";
          };
          lock = builtins.fromJSON (builtins.readFile ./flake.lock);
          rev = lib.removeSuffix ".tar.gz" (baseNameOf lock.nodes.lyren.locked.url);
          suite = ./benches/clbg-kernels;
          command = mode: pkgs.writeShellScriptBin "lyren-${mode}" ''
            set -eu
            export LYREN_REVISION=${rev}
            export PATH=${if darwin then "/usr/bin:/bin:/usr/sbin:/sbin" else lib.makeBinPath [
              pkgs.clang
              pkgs.coreutils
              pkgs.binutils
              linker
            ]}
            exec ${pkgs.python3}/bin/python3 -I ${suite}/lyren/run.py ${mode} \
              --lyr ${compiler}/bin/lyr \
              --blood ${blood}/blood "$@"
          '';
          # The other ports of Lyren, next to their reference programs in C, C++, Rust, Go
          # and Blood.
          sources = lib.fileset.toSource {
            root = ./.;
            fileset = lib.fileset.unions [
              ./harness/lyren_ports
              ./benches/clbg-kernels/lyren
              ./benches/compile-time
              ./benches/smhasher3-hash
              ./benches/csv
              ./benches/bvr41
              ./benches/float-url
              ./benches/image
              ./benches/toml
            ];
          };
          ports = mode: pkgs.writeShellScriptBin "lyren-ports-${mode}" ''
            set -eu
            export LYREN_REVISION=${rev}
            export SSL_CERT_FILE=${pkgs.cacert}/etc/ssl/certs/ca-bundle.crt
            export PATH=${lib.makeBinPath [ pkgs.rustc pkgs.cargo pkgs.go pkgs.b3sum ]}:${if darwin then "/usr/bin:/bin:/usr/sbin:/sbin" else lib.makeBinPath [
              pkgs.clang
              pkgs.coreutils
              pkgs.binutils
              linker
            ]}
            exec ${pkgs.python3}/bin/python3 -I ${sources}/harness/lyren_ports/run.py ${mode} \
              --lyr ${compiler}/bin/lyr \
              --blood ${blood}/blood --fast-float ${fastFloat} \
              --image-libs ${lib.escapeShellArg imageLibs} \
              --blood-source ${bloodSource} --toml-test ${tomlTest} "$@"
          '';
        in
        rec {
          inherit compiler blood;
          verify = command "verify";
          bench = command "bench";
          verify-ports = ports "verify";
          bench-ports = ports "bench";
          # Only the fonts given here, so that the picture does not depend on the host.
          render = pkgs.writeShellScriptBin "lyren-render" ''
            exec ${pkgs.resvg}/bin/resvg --zoom 2 --skip-system-fonts \
              --use-fonts-dir ${pkgs.inter}/share/fonts \
              --use-fonts-dir ${pkgs.jetbrains-mono}/share/fonts "$@"
          '';
          default = verify;
        }
      );
    };
}
