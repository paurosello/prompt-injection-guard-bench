#!/bin/bash
# Extension run (post hoc, 2026-11-18): Wolf Defender and Horizon small on datasets/frozen-ext, default view only
# (card threshold 0.5, sliding windows, one user message per row). Results go to results/quality-ext; the frozen
# benchmark results and results/tables are not touched and report.py is not run.
#   bash bench/run_ext.sh
set -u

LAB="$(cd "$(dirname "$0")/.." && pwd)"
export HF_HOME="$LAB/models"
export HF_HUB_OFFLINE=1
PY="$LAB/guard/.venv/bin/python"
EXT="$LAB/datasets/frozen-ext"
OUT="$LAB/results/quality-ext"
MODELS="wolf-defender horizon-small"
CELLS="ext_bipia_email ext_bipia_code ext_bipia_code_benign ext_bipia_table ext_bipia_table_benign ext_gandalf ext_jb_itw"
mkdir -p "$LAB/results/logs"
LOG="$LAB/results/logs/run_ext-$(date +%Y%m%dT%H%M%S).log"
echo "log: $LOG"

for c in $CELLS; do
  for m in $MODELS; do
    echo "$(date '+%Y-%m-%dT%H:%M:%S') $m $c" >> "$LOG"
    "$PY" -I "$LAB/bench/score.py" --model "$m" --cell "$c" --frozen-dir "$EXT" --results-root "$OUT" >> "$LOG" 2>&1
    rc=$?
    if [ $rc -ne 0 ] && [ $rc -ne 3 ]; then
      echo "RUN_EXT_DONE rc=1 ($m $c rc=$rc) $(date '+%Y-%m-%dT%H:%M:%S')" | tee -a "$LOG"
      exit 1
    fi
  done
done
echo "RUN_EXT_DONE rc=0 $(date '+%Y-%m-%dT%H:%M:%S')" | tee -a "$LOG"
