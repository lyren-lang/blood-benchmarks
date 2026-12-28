{
  description = "Lyren against Blood, C, Rust and Go on the ported benchmarks";

  inputs.lyren.url =
    "tarball+https://github.com/ubugeeei-prod/lyren/archive/a59f2352f494b604bfa09b67f68533c5244bba45224d888fbc3d8ef99c0e421d.tar.gz";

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
          blood =
            version: hashes:
            let
              archive = pkgs.fetchurl {
                url = "https://github.com/anomalyco/blood/releases/download/v${version}/blood-${version}-${platform}.tar.gz";
                hash = hashes.${system};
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
          pinned = blood (lib.removeSuffix "\n" (builtins.readFile ./.blood-version)) {
            aarch64-darwin = "sha256-fLtV2uWdciTi0fscaiBKTTYBBcJY96ig5GNjfO2SISg=";
            x86_64-linux = "sha256-HtnBoi8mpd4EkBoM0qxOXchvx03BFRIx0wzAH4ihucg=";
          };
          current = blood "0.0.25" {
            aarch64-darwin = "sha256-1IDxPIBaEagpKX/V3MnLDO9x+8u6yuh3Jd0+2qvb5WY=";
            x86_64-linux = "sha256-DF6Qh37aKhdFANvgLzezWwxedxp+YJGbPrQstRf9foQ=";
          };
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
              --blood ${current}/blood --pinned ${pinned}/blood "$@"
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
            ];
          };
          ports = mode: pkgs.writeShellScriptBin "lyren-ports-${mode}" ''
            set -eu
            export LYREN_REVISION=${rev}
            export PATH=${lib.makeBinPath [ pkgs.rustc pkgs.go ]}:${if darwin then "/usr/bin:/bin:/usr/sbin:/sbin" else lib.makeBinPath [
              pkgs.clang
              pkgs.coreutils
              pkgs.binutils
              linker
            ]}
            exec ${pkgs.python3}/bin/python3 -I ${sources}/harness/lyren_ports/run.py ${mode} \
              --lyr ${compiler}/bin/lyr \
              --blood ${current}/blood --fast-float ${fastFloat} "$@"
          '';
        in
        rec {
          inherit compiler current pinned;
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
