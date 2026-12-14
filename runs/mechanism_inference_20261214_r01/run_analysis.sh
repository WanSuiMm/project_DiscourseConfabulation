#!/usr/bin/env bash
# Usage on the study server: bash run_analysis.sh /absolute/python /absolute/run-directory
set -euo pipefail
[[ $# = 2 && "$1" = /* && "$2" = /* && -f "$2/infer.py" ]] || exit 2
export CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1
printf 'host=%s pid=%s started=%s device=CPU script=%s output=%s python=%s\n' "$(hostname)" "$$" "$(date --iso-8601=seconds)" "$2/infer.py" "$2" "$1"
"$1" -B "$2/infer.py" --self-test
"$1" -B "$2/infer.py"
"$1" -B "$2/infer.py" --verify
printf 'completed=%s\n' "$(date --iso-8601=seconds)"
tar -czf "$2/results.tgz" -C "$2" CHECKS.json core.tsv by_scenario.tsv secondary.tsv models.tsv sensitivity.tsv supplements.tsv mcnemar.tsv cochran.tsv
sha256sum "$2/results.tgz"
