{
  description = "Lyren against Blood, C, Rust and Go on the ported benchmarks";

  inputs.lyren.url =
    "tarball+https://github.com/ubugeeei-prod/lyren/archive/aa6578974f38c16eb33e626af3cc40175402faa7c7a0a94368b4337517b2cf31.tar.gz";

  # The revision that every run measures next to the pinned one, in the same job, so that
  # progress shows on one processor. It is fixed; this form of the address also keeps
  # apply_pins.sh and the pins job away from it.
  inputs.lyren-baseline.url =
    "tarball+https://codeload.github.com/ubugeeei-prod/lyren/tar.gz/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d";

  # The ports that the baseline builds: those of this repository when all of them stood, in
  # the words that its language had.
  inputs.baseline-ports = {
    url = "tarball+https://codeload.github.com/ryoppippi/blood-benchmarks/tar.gz/7faf27d9226192fd6b98f8a013b1890c09088374";
    flake = false;
  };

  outputs =
    { lyren, lyren-baseline, baseline-ports, ... }:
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
          baseline = lyren-baseline.packages.${system}.lyren;
          baselineRev = baseNameOf lock.nodes.lyren-baseline.locked.url;
          baselineFlags = "--baseline-lyr ${baseline}/bin/lyr --baseline-revision ${baselineRev} "
            + "--baseline-sources ${baseline-ports} --baseline-ports "
            + baseNameOf lock.nodes.baseline-ports.locked.url;
          perf = lib.optionals (!darwin) [ pkgs.perf ];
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
          corpora = import ./harness/lyren_ports/corpora.nix { inherit pkgs; };
          lock = builtins.fromJSON (builtins.readFile ./flake.lock);
          rev = lib.removeSuffix ".tar.gz" (baseNameOf lock.nodes.lyren.locked.url);
          suite = ./benches/clbg-kernels;
          command = mode: pkgs.writeShellScriptBin "lyren-${mode}" ''
            set -eu
            export LYREN_REVISION=${rev}
            export PATH=${if darwin then "/usr/bin:/bin:/usr/sbin:/sbin" else lib.makeBinPath ([
              pkgs.clang
              pkgs.coreutils
              pkgs.binutils
              linker
            ] ++ perf)}
            exec ${pkgs.python3}/bin/python3 -I ${suite}/lyren/run.py ${mode} \
              --lyr ${compiler}/bin/lyr ${baselineFlags} \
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
            export PATH=${lib.makeBinPath [ pkgs.rustc pkgs.cargo pkgs.go pkgs.b3sum ]}:${if darwin then "/usr/bin:/bin:/usr/sbin:/sbin" else lib.makeBinPath ([
              pkgs.clang
              pkgs.coreutils
              pkgs.binutils
              linker
            ] ++ perf)}
            exec ${pkgs.python3}/bin/python3 -I ${sources}/harness/lyren_ports/run.py ${mode} \
              --lyr ${compiler}/bin/lyr ${baselineFlags} \
              --blood ${blood}/blood --fast-float ${corpora.fastFloat} \
              --image-libs ${lib.escapeShellArg imageLibs} \
              --blood-source ${bloodSource} --toml-test ${corpora.tomlTest} \
              --toml-files ${corpora.tomlFiles} --toml-crates ${corpora.tomlCrates} \
              --toml-modules ${corpora.tomlModules} "$@"
          '';
        in
        rec {
          inherit compiler blood;
          corpora-ports = corpora.all;
          # What lyren.yml keeps between runs.
          kept = pkgs.linkFarm "lyren-kept" [
            { name = "corpora"; path = corpora.all; }
            { name = "baseline"; path = baseline; }
          ];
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
