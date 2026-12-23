#!/usr/bin/env bash
# Print the newest waveform under build/<module>/ whose path contains $2 (optional).
# Usage: find_waves.sh <build/module dir> [filter]
set -euo pipefail
dir=$1; filter=${2:-}
[ -d "$dir" ] || { echo "no build output in $dir: run 'make test' first" >&2; exit 1; }
f=$(find "$dir" \( -name '*.fst' -o -name '*.vcd' \) -path "*${filter}*" -print0 2>/dev/null \
    | xargs -0 perl -MTime::HiRes=stat -e 'my %t = map { $_ => (stat $_)[9] } @ARGV; print((sort { $t{$b} <=> $t{$a} } @ARGV)[0] // "")')
[ -n "$f" ] || { echo "no waveform matching '${filter}' in $dir: run 'make test' first" >&2; exit 1; }
echo "$f"
