#!/usr/bin/env bash
# Server only. Provide the absolute path of the registered Python interpreter.
set -euo pipefail
cd -- "$(dirname -- "$0")"
python_path="${1:?Provide the absolute path of the Python interpreter}"
[[ "$python_path" = /* && -x "$python_path" ]]
mkdir -p private
{
    date -u '+%FT%TZ'
    printf 'host=%s pid=%d gpu=none mode=offline output=. command=%s %s\n' "$(hostname)" "$$" "$0" "$python_path"
} >>private/analysis_host.log
"$python_path" -B build.py
"$python_path" -B analyze.py
"$python_path" -B contrast.py
"$python_path" -B audit.py
