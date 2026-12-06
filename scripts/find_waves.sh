#!/usr/bin/env bash
# Print the newest waveform under build/<module>/ whose path contains $2 (optional).
# Usage: find_waves.sh <build/module dir> [filter]
set -euo pipefail
dir=$1; filter=${2:-}
[ -d "$dir" ] || { echo "no build output in $dir: run 'make test' first" >&2; exit 1; }
f=$(find "$dir" \( -name '*.fst' -o -name '*.vcd' \) -path "*${filter}*" -printf '%T@ %p\n' 2>/dev/null \
    | sort -nr | head -1 | cut -d' ' -f2-)
[ -n "$f" ] || { echo "no waveform matching '${filter}' in $dir: run 'make test' first" >&2; exit 1; }
echo "$f"
