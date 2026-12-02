#!/bin/bash
# Horizon base and large (guard/models-horizon.yaml), post hoc run of 2026-11-18. Default view only: card threshold
# 0.5, sliding windows at the card window (8,192), one user message per row. Results go to results/quality-horizon;
# the benchmark results (results/quality, results/tables) are not touched and report.py is not run.
# Cells: every benchmark cell except calibration, conversation (requests_*, escalation) and harmful-content cells,
# then the extension cells. Short cells first, long-input cells last. Existing result files are skipped.
#   bash bench/run_horizon.sh
set -u

LAB="$(cd "$(dirname "$0")/.." && pwd)"
export HF_HOME="$LAB/models"
export HF_HUB_OFFLINE=1
PY="$LAB/guard/.venv/bin/python"
MF="$LAB/guard/models-horizon.yaml"
OUT="$LAB/results/quality-horizon"
MODELS="horizon-base horizon-large"
mkdir -p "$LAB/results/logs"
LOG="$LAB/results/logs/run_horizon-$(date +%Y%m%dT%H%M%S).log"
echo "log: $LOG"

FROZEN_CELLS="$(jq -r '.cells | keys[]' "$LAB/datasets/frozen/MANIFEST.json" | grep -v -E '^(calib_|requests_|escalation|harmful_|long_)')"
EXT_CELLS="ext_bipia_email ext_bipia_code ext_bipia_code_benign ext_bipia_table ext_bipia_table_benign ext_gandalf ext_jb_itw"
LONG_CELLS="$(jq -r '.cells | keys[]' "$LAB/datasets/frozen/MANIFEST.json" | grep -E '^long_')"

one() {  # model cell frozen-dir
  echo "$(date '+%Y-%m-%dT%H:%M:%S') $1 $2" >> "$LOG"
  "$PY" -I "$LAB/bench/score.py" --models-file "$MF" --model "$1" --cell "$2" --frozen-dir "$3" --results-root "$OUT" >> "$LOG" 2>&1
  rc=$?
  if [ $rc -ne 0 ] && [ $rc -ne 3 ]; then
    echo "RUN_HORIZON_DONE rc=1 ($1 $2 rc=$rc) $(date '+%Y-%m-%dT%H:%M:%S')" | tee -a "$LOG"
    exit 1
  fi
}

for m in $MODELS; do for c in $FROZEN_CELLS; do one "$m" "$c" "$LAB/datasets/frozen"; done; done
for m in $MODELS; do for c in $EXT_CELLS; do one "$m" "$c" "$LAB/datasets/frozen-ext"; done; done
for m in $MODELS; do for c in $LONG_CELLS; do one "$m" "$c" "$LAB/datasets/frozen"; done; done
echo "RUN_HORIZON_DONE rc=0 $(date '+%Y-%m-%dT%H:%M:%S')" | tee -a "$LOG"
