#!/usr/bin/env bash
set -euo pipefail
[[ $# = 2 && "$1" = /* && "$2" = /* && -f "$2/analyze.py" ]] || exit 2
export CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1
printf 'host=%s pid=%s started=%s device=CPU command=%s -B %s/analyze.py output=%s\n' "$(hostname)" "$$" "$(date --iso-8601=seconds)" "$1" "$2" "$2"
"$1" -B "$2/analyze.py"
"$1" -B "$2/analyze.py" --verify
printf 'completed=%s\n' "$(date --iso-8601=seconds)"
tar -czf "$2/results.tgz" -C "$2" CHECKS.json scenarios.tsv strata.tsv sensitivity.tsv paired.tsv destinations.tsv overlap.tsv contrasts.tsv
sha256sum "$2/results.tgz"
