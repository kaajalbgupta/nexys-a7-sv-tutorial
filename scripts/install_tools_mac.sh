#!/usr/bin/env bash
# macOS (Apple silicon) counterpart of install_tools.sh, using native Homebrew.
# Vivado doesn't run on macOS, so board builds still happen on the PC.
set -euo pipefail
BREW=/opt/homebrew/bin/brew
[ "$(uname -m)" = arm64 ] || { echo "only Apple silicon Macs are supported (run from a native, non-Rosetta shell)" >&2; exit 1; }
[ -x "$BREW" ] || { echo "install Homebrew first: https://brew.sh" >&2; exit 1; }
for f in verilator surfer lz4 uv; do
  "$BREW" list --versions "$f" >/dev/null 2>&1 || HOMEBREW_NO_AUTO_UPDATE=1 "$BREW" install "$f"
done

# .vscode/settings.json looks for Verilator in ~/tools/oss-cad-suite/bin, its home
# on the PC. Put a link there so that lint-on-save works on the Mac too.
bin=${TOOLS:-$HOME/tools}/oss-cad-suite/bin
if [ ! -e "$bin/verilator" ]; then
  mkdir -p "$bin"
  ln -sfn /opt/homebrew/bin/verilator "$bin/verilator"
fi
