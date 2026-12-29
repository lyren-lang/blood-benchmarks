{
  description = "Lyren against Blood, C, Rust and Go on the ported benchmarks";

  inputs.lyren.url = "tarball+https://github.com/ubugeeei-prod/lyren/archive/46be5d931c4b33a869d92d677e6249579195c52dbd06a452257b306f845e3133.tar.gz";

  # The revision that every run measures next to the pinned one, in the same job, so that
  # progress shows on one processor. It is fixed; this form of the address also keeps
  # apply_pins.sh and the pins job away from it.
  inputs.lyren-baseline.url = "tarball+https://codeload.github.com/ubugeeei-prod/lyren/tar.gz/8cdedab86c07403fdaad1c46fcb8751d06404d9e6a34662f2e179aae6dc74b4d";

  # The ports that the baseline builds: those of this repository when all of them stood, in
  # the words that its language had.
  inputs.baseline-ports = {
    url = "tarball+https://codeload.github.com/ubugeeei-prod/blood-benchmarks/tar.gz/45c6d148ec107ebdd9b960652b2db3476541c5be";
    flake = false;
  };

  outputs =
    {
      lyren,
      lyren-baseline,
      baseline-ports,
      ...
    }:
    let
      inherit (lyren.inputs.nixpkgs) lib;
      systems = [
        "aarch64-darwin"
        "x86_64-linux"
      ];
    in
    {
      packages = lib.genAttrs systems (
        system:
        let
          pkgs = lyren.inputs.nixpkgs.legacyPackages.${system};
          verify = pkgs.callPackage ./package.nix {
            pinned = {
              compiler = lyren.packages.${system}.lyren;
              baseline = lyren-baseline.packages.${system}.lyren;
              ports = baseline-ports;
            };
          };
        in
        {
          inherit verify;
          inherit (verify)
            compiler
            blood
            blacksmith
            corpora-ports
            kept
            bench
            verify-ports
            bench-ports
            render
            ;
          default = verify;
        }
      );
    };
}
