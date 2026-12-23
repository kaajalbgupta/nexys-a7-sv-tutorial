#!/usr/bin/env bash
# One-time repo setup: tools (if missing), Python venv with cocotb, then a check.
# Works on Linux and on Apple silicon Macs. Safe to run again.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)

if [ "$(uname -s)" = Darwin ]; then
  "$ROOT/scripts/install_tools_mac.sh"
  export PATH="/opt/homebrew/bin:$PATH"
  # The Mac's copy may live in a synced folder (Google Drive, iCloud), so keep
  # generated files outside the repo and link to them.
  link_out() {  # link_out <name in repo> <real folder>
    [ -L "$ROOT/$1" ] && [ -d "$ROOT/$1" ] && return
    if [ -e "$ROOT/$1" ]; then echo "note: $ROOT/$1 already exists; leaving it as it is"; return; fi
    mkdir -p "$2"
    ln -sfn "$2" "$ROOT/$1"
  }
  link_out build "$HOME/.cache/nexys-a7-sv-tutorial/build"
  link_out .venv "$HOME/.venvs/nexys-a7-sv-tutorial"
  # uv supplies an arm64 Python, whichever python3 comes first on the PATH.
  [ -x "$ROOT/.venv/bin/python" ] || uv venv -q --allow-existing --managed-python -p 3.13 "$ROOT/.venv/"
  uv pip install -q -p "$ROOT/.venv/bin/python" -r "$ROOT/requirements.txt"
else
  "$ROOT/scripts/install_tools.sh"
  if [ ! -x "$ROOT/.venv/bin/python" ]; then
    python3 -m venv "$ROOT/.venv"
  fi
  "$ROOT/.venv/bin/pip" install -q --upgrade pip
  "$ROOT/.venv/bin/pip" install -q -r "$ROOT/requirements.txt"
fi
make -C "$ROOT" --no-print-directory doctor
