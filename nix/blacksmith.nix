{
  lib,
  stdenvNoCC,
  fetchurl,
  writeShellScriptBin,
  coreutils,
  openssh,
  rsync,
}:

let
  version = "0.7.54";
  sources = {
    aarch64-darwin = {
      path = "darwin/arm64";
      hash = "sha256-xdcXAwRFvr3z6Ysrnal/llv/1Nng44K+DRJdbbmsDko=";
    };
    x86_64-linux = {
      path = "linux/amd64";
      hash = "sha256-0iZblFS2ScA7d1dkm8C/DYOhWK+BMtVBHJOoG+ncGJs=";
    };
  };
  source = sources.${stdenvNoCC.hostPlatform.system};
  cli = fetchurl {
    url = "https://clireleases.blacksmith.sh/cli/v${version}/${source.path}/blacksmith";
    inherit (source) hash;
    executable = true;
  };

  # Testbox asks Git which files to sync. Keep the user's global excludes in force.
  syncGit = writeShellScriptBin "git" ''
    export HOME="$LYREN_GIT_HOME" PATH="$LYREN_GIT_PATH"
    unset LYREN_GIT_HOME LYREN_GIT_PATH
    exec git "$@"
  '';
in
writeShellScriptBin "blacksmith" ''
  set -eu
  state="''${XDG_STATE_HOME:-}"
  if [[ $state != /* ]]; then state="''${HOME:?}/.local/state"; fi
  profile="$state/ubugeeei-prod"
  [[ $state == /* ]] || exit 1
  umask 077
  for dir in "$profile" "$profile/.blacksmith"; do
    if [[ ! -d $dir ]]; then ${coreutils}/bin/mkdir -p -m 700 "$dir"; fi
    if [[ -L $dir || ! -O $dir ]]; then
      echo "Expected a private Blacksmith directory owned by you" >&2
      exit 1
    fi
    ${coreutils}/bin/chmod 700 "$dir"
  done
  export LYREN_GIT_HOME="$HOME" LYREN_GIT_PATH="$PATH"
  export HOME="$profile" PATH="${syncGit}/bin:${
    lib.makeBinPath [
      openssh
      rsync
    ]
  }:$PATH"
  export BLACKSMITH_ORG=ubugeeei-prod BLACKSMITH_DISABLE_AUTO_UPDATE=1
  exec ${cli} "$@"
''
