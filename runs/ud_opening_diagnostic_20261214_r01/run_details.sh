#!/usr/bin/env bash
set -euo pipefail
[[ $# = 2 && "$1" = /* && "$2" = /* && -f "$2/plan_detail.py" ]] || exit 2
export CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1
printf 'host=%s pid=%s started=%s device=CPU command=%s -B %s/plan_detail.py output=%s\n' "$(hostname)" "$$" "$(date --iso-8601=seconds)" "$1" "$2" "$2"
"$1" -B "$2/plan_detail.py"
"$1" -B "$2/plan_detail.py" --verify
printf 'completed=%s\n' "$(date --iso-8601=seconds)"
tar -czf "$2/detail.tgz" -C "$2" PLAN_CHECKS.json exit_plans.tsv plan_counts.tsv cue_match.tsv
sha256sum "$2/detail.tgz"
