#!/usr/bin/env bash
# Same as assignment1/run.sh, but also finds our clingo schedulers and executors.
#
#   assignment2/run.sh [--scheduler scheduler/NAME] [--executor executor/NAME] [lifelong options]
#
# The assignment 1 names (ex1/NAME, ex2/NAME) still work. Uses clingo from .venv.
set -euo pipefail

A2="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
for site in "$A2"/../.venv/lib/python3*/site-packages; do
  export PYTHONPATH="$site${PYTHONPATH:+:$PYTHONPATH}"
done

args=()
while [ $# -gt 0 ]; do
  if [[ "$1" == --scheduler || "$1" == --executor ]] && [ -f "$A2/${2%.py}.py" ]; then
    args+=("$1" "../assignment2/$2"); shift 2
  else
    args+=("$1"); shift
  fi
done

exec bash "$A2/../assignment1/run.sh" "${args[@]}"
