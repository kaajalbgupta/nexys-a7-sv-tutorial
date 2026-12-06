#!/usr/bin/env bash
# Open a waveform in Surfer (preferred) or GTKWave. Works on Linux and macOS.
# Set WAVE_VIEWER=gtkwave (or any command) to override.
set -euo pipefail
f=${1:?usage: open_waves.sh <file.fst|file.vcd>}
[ -f "$f" ] || { echo "no such file: $f" >&2; exit 1; }
echo "waves: $f"

if [ "$(uname)" = Linux ] && [ -z "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]; then
  echo "No display here (SSH session?). From the Mac run:  make remote-waves M=<module>"
  exit 0
fi

viewer=${WAVE_VIEWER:-}
if [ -z "$viewer" ]; then
  if command -v surfer >/dev/null; then viewer=surfer
  elif command -v gtkwave >/dev/null; then viewer=gtkwave
  elif [ "$(uname)" = Darwin ] && [ -d /Applications/surfer.app ]; then viewer="open -a surfer"
  else echo "no waveform viewer found (install Surfer or GTKWave)" >&2; exit 1; fi
fi

if [ "$viewer" = surfer ]; then
  # Pre-load the top-level signals so you don't start with an empty view.
  cmds=$(mktemp "${TMPDIR:-/tmp}/surfer-cmds.XXXXXX")
  top=""
  if command -v fst2vcd >/dev/null && [ "${f##*.}" = fst ]; then
    top=$(fst2vcd "$f" 2>/dev/null | sed -n 's/^\$scope module \([^ ]*\) \$end/\1/p' | grep -v '^\$rootio$' | head -1 || true)
  fi
  { [ -n "$top" ] && echo "scope_add $top"; echo "zoom_fit"; } >"$cmds"
  nohup surfer -c "$cmds" "$f" >/dev/null 2>&1 &
else
  nohup $viewer "$f" >/dev/null 2>&1 &
fi
