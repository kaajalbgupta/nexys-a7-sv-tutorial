#!/usr/bin/env bash
# User-level tool install (no sudo). Idempotent: skips anything already present.
#   ~/tools/oss-cad-suite   YosysHQ OSS CAD Suite (Verilator, GTKWave, Yosys, Icarus)
#   ~/tools/bin/surfer      Surfer waveform viewer (the copy inside OSS CAD Suite
#                           needs a newer glibc than Ubuntu 24.04 has)
#   ~/tools/lz4             liblz4-dev headers, unpacked from the Ubuntu .deb;
#                           Verilator's FST writer #includes <lz4.h>
# Set OSS_CAD_DATE=YYYY-MM-DD to pin a specific OSS CAD Suite release.
set -euo pipefail
TOOLS=${TOOLS:-$HOME/tools}
DL=$TOOLS/downloads
mkdir -p "$TOOLS/bin" "$DL"

if [ ! -x "$TOOLS/oss-cad-suite/bin/verilator" ]; then
  tag=${OSS_CAD_DATE:-$(curl -fsSL https://api.github.com/repos/YosysHQ/oss-cad-suite-build/releases/latest \
        | python3 -c 'import json,sys; print(json.load(sys.stdin)["tag_name"])')}
  f="oss-cad-suite-linux-x64-${tag//-/}.tgz"
  echo "Downloading OSS CAD Suite $tag (~750 MB)..."
  mkdir -p "$DL/oss-cad"
  curl -fSL -o "$DL/oss-cad/$f" "https://github.com/YosysHQ/oss-cad-suite-build/releases/download/$tag/$f"
  tar -xzf "$DL/oss-cad/$f" -C "$TOOLS"
fi
echo "verilator: $("$TOOLS/oss-cad-suite/bin/verilator" --version)"

SURFER_VERSION=${SURFER_VERSION:-v0.7.0}
if [ ! -x "$TOOLS/bin/surfer" ]; then
  echo "Downloading Surfer $SURFER_VERSION..."
  mkdir -p "$DL/surfer"
  curl -fsSL -o "$DL/surfer/surfer_linux.zip" \
    "https://gitlab.com/api/v4/projects/42073614/packages/generic/surfer/$SURFER_VERSION/surfer_linux_$SURFER_VERSION.zip"
  rm -rf "$DL/surfer/x" && unzip -q -o "$DL/surfer/surfer_linux.zip" -d "$DL/surfer/x"
  install -m755 "$DL/surfer/x/surfer" "$TOOLS/bin/surfer"
fi
echo "surfer: $("$TOOLS/bin/surfer" --version)"

if [ ! -f /usr/include/lz4.h ] && [ ! -f "$TOOLS/lz4/usr/include/lz4.h" ]; then
  echo "Unpacking liblz4-dev headers into $TOOLS/lz4 (user-level, no sudo)..."
  mkdir -p "$DL/lz4" && (cd "$DL/lz4" && apt-get download liblz4-dev)
  dpkg-deb -x "$DL"/lz4/liblz4-dev_*.deb "$TOOLS/lz4"
  # The .deb's liblz4.so symlink points at a file that lives in the runtime
  # package; point it at the installed runtime library instead.
  ln -sfn /usr/lib/x86_64-linux-gnu/liblz4.so.1 "$TOOLS/lz4/usr/lib/x86_64-linux-gnu/liblz4.so"
  rm -f "$TOOLS/lz4/usr/lib/x86_64-linux-gnu/liblz4.a"
fi
echo "lz4.h: ok"
