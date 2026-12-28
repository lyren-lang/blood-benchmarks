#!/usr/bin/env bash
# Move the pins of this checkout to those that the run measures:
#
#     apply_pins.sh BLOOD_FROM BLOOD_JSON LYREN_FROM LYREN_TO
#
# A pin that the checkout no longer has at FROM was moved by somebody else and stays.
set -euo pipefail

file=benches/clbg-kernels/lyren/blood.json
if [[ $(jq -r .version "$file") == "$1" ]]; then
  jq . <<< "$2" > "$file"
fi
if [[ $3 != "$4" ]] && grep -q "lyren/archive/$3\.tar\.gz" flake.nix; then
  sed -i.bak "s|lyren/archive/$3\.tar\.gz|lyren/archive/$4.tar.gz|" flake.nix
  rm flake.nix.bak
  nix flake lock
fi
