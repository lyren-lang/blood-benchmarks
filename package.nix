{
  pkgs,
  lib,
  pinned ? { },
}:

let
  # A call from nixpkgs without flake inputs still builds the same three revisions.
  source =
    name:
    let
      inherit (lock.nodes.${name}.locked) url narHash;
    in
    builtins.fetchTarball {
      inherit url;
      sha256 = narHash;
    };
  lyren = name: pkgs.callPackage (source name + "/package.nix") { };
  darwin = pkgs.stdenv.hostPlatform.isDarwin;
  platform = if darwin then "macos-arm64" else "linux-x86_64";
  compiler = pinned.compiler or (lyren "lyren");
  baseline = pinned.baseline or (lyren "lyren-baseline");
  baseline-ports = pinned.ports or (source "baseline-ports");
  baselineRev = baseNameOf lock.nodes.lyren-baseline.locked.url;
  baselineFlags =
    "--baseline-lyr ${baseline}/bin/lyr --baseline-revision ${baselineRev} "
    + "--baseline-sources ${baseline-ports} --baseline-ports "
    + baseNameOf lock.nodes.baseline-ports.locked.url;
  perf = lib.optionals (!darwin) [ pkgs.perf ];
  # The latest release, which lyren.yml writes into this file.
  release = builtins.fromJSON (builtins.readFile ./benches/clbg-kernels/lyren/blood.json);
  blood =
    let
      inherit (release) version;
      archive = pkgs.fetchurl {
        url = "https://github.com/anomalyco/blood/releases/download/v${version}/blood-${version}-${platform}.tar.gz";
        sha256 = release.sha256.${platform};
      };
    in
    pkgs.runCommand "blood-${version}"
      {
        nativeBuildInputs = lib.optionals (!darwin) [ pkgs.autoPatchelfHook ];
        buildInputs = lib.optionals (!darwin) [ pkgs.stdenv.cc.cc.lib ];
        dontStrip = true;
      }
      ''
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
  imageLibs =
    lib.concatMapStringsSep " "
      (p: "-I${lib.getDev p}/include -L${lib.getLib p}/lib " + "-Wl,-rpath,${lib.getLib p}/lib")
      [
        pkgs.libpng
        pkgs.libjpeg
        pkgs.libwebp
        pkgs.zlib
      ];
  bloodSource = pkgs.fetchFromGitHub {
    owner = "anomalyco";
    repo = "blood";
    inherit (release.source) rev hash;
  };
  corpora = import ./harness/lyren_ports/corpora.nix { inherit pkgs; };
  lock = builtins.fromJSON (builtins.readFile ./flake.lock);
  rev = lib.removeSuffix ".tar.gz" (baseNameOf lock.nodes.lyren.locked.url);
  # A local callPackage sees the build directories which a Git flake leaves out.
  clean =
    src:
    lib.cleanSourceWith {
      inherit src;
      name = baseNameOf src;
      filter =
        path: type:
        lib.cleanSourceFilter path type
        && !(builtins.elem (baseNameOf path) [
          ".work"
          ".blood"
          "__pycache__"
          "target"
          "build"
          "out"
        ]);
    };
  suite = clean ./benches/clbg-kernels;
  command =
    mode:
    pkgs.writeShellScriptBin "lyren-${mode}" ''
      set -eu
      export LYREN_REVISION=${rev}
      export PATH=${
        if darwin then
          "/usr/bin:/bin:/usr/sbin:/sbin"
        else
          lib.makeBinPath (
            [
              pkgs.clang
              pkgs.coreutils
              pkgs.binutils
              linker
            ]
            ++ perf
          )
      }
      exec ${pkgs.python3}/bin/python3 -I ${suite}/lyren/run.py ${mode} \
        --lyr ${compiler}/bin/lyr ${baselineFlags} \
        --blood ${blood}/blood "$@"
    '';
  # The other ports of Lyren, next to their reference programs in C, C++, Rust, Go
  # and Blood.
  sources = lib.fileset.toSource {
    root = ./.;
    fileset = lib.fileset.unions (
      map (path: lib.fileset.fromSource (clean path)) [
        ./harness/lyren_ports
        ./benches/clbg-kernels/lyren
        ./benches/compile-time
        ./benches/smhasher3-hash
        ./benches/csv
        ./benches/bvr41
        ./benches/float-url
        ./benches/image
        ./benches/toml
      ]
    );
  };
  ports =
    mode:
    pkgs.writeShellScriptBin "lyren-ports-${mode}" ''
      set -eu
      export LYREN_REVISION=${rev}
      export PATH=${
        lib.makeBinPath [
          pkgs.rustc
          pkgs.cargo
          pkgs.go
          pkgs.b3sum
        ]
      }:${
        if darwin then
          "/usr/bin:/bin:/usr/sbin:/sbin"
        else
          lib.makeBinPath (
            [
              pkgs.clang
              pkgs.coreutils
              pkgs.binutils
              linker
            ]
            ++ perf
          )
      }
      exec ${pkgs.python3}/bin/python3 -I ${sources}/harness/lyren_ports/run.py ${mode} \
        --lyr ${compiler}/bin/lyr ${baselineFlags} \
        --blood ${blood}/blood --fast-float ${corpora.fastFloat} \
        --image-libs ${lib.escapeShellArg imageLibs} \
        --blood-source ${bloodSource} --blood-source-revision ${release.source.rev} \
        --toml-test ${corpora.tomlTest} \
        --toml-files ${corpora.tomlFiles} --toml-crates ${corpora.tomlCrates} \
        --toml-modules ${corpora.tomlModules} "$@"
    '';
in
(command "verify").overrideAttrs (previous: {
  passthru = (previous.passthru or { }) // {
    inherit compiler blood;
    blacksmith = pkgs.callPackage ./nix/blacksmith.nix { };
    corpora-ports = corpora.all;
    # What lyren.yml keeps between runs.
    kept = pkgs.linkFarm "lyren-kept" [
      {
        name = "corpora";
        path = corpora.all;
      }
      {
        name = "baseline";
        path = baseline;
      }
    ];
    bench = command "bench";
    verify-ports = ports "verify";
    bench-ports = ports "bench";
    # Only the fonts given here, so that the picture does not depend on the host.
    render = pkgs.writeShellScriptBin "lyren-render" ''
      exec ${pkgs.resvg}/bin/resvg --zoom 2 --skip-system-fonts \
        --use-fonts-dir ${pkgs.inter}/share/fonts \
        --use-fonts-dir ${pkgs.jetbrains-mono}/share/fonts "$@"
    '';
  };
})
