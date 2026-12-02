#!/bin/bash
# Full quality run for the two gated models (Llama Prompt Guard 2 86M and 22M), serial, same steps as run_all.sh.
# Do not run it while a latency measurement is in progress: host scoring distorts the timings in the pod.
#   bash bench/run_gated.sh
# Order: keep the six-model tables, calibration cells, thresholds (thresholds-gated.json, BEFORE any other cell of
# these models), every cell in the default view, derived calibrated views, truncate and roles variants (no w512: the
# window is already 512), then report.py over all eight models. Existing result files are skipped. bash 3.2.
set -u

LAB="$(cd "$(dirname "$0")/.." && pwd)"
export HF_HOME="$LAB/models"
export HF_HUB_OFFLINE=1
PY="$LAB/guard/.venv/bin/python"
MANIFEST="$LAB/datasets/frozen/MANIFEST.json"
GATED="$LAB/guard/models-gated.yaml"
THRESH="$LAB/results/calibration/thresholds-gated.json"
MODELS="promptguard2-86m promptguard2-22m"
mkdir -p "$LAB/results/logs"
LOG="$LAB/results/logs/run_gated-$(date +%Y%m%dT%H%M%S).log"

run() {
  echo "$(date '+%Y-%m-%dT%H:%M:%S') $*" >> "$LOG"
  "$@" >> "$LOG" 2>&1
  rc=$?
  if [ $rc -ne 0 ] && [ $rc -ne 3 ]; then
    echo "FAILED rc=$rc: $*" | tee -a "$LOG"
    echo "RUN_GATED_DONE rc=1 $(date '+%Y-%m-%dT%H:%M:%S')" >> "$LOG"
    exit 1
  fi
}

score() { run "$PY" -I "$LAB/bench/score.py" --models-file "$GATED" "$@"; }
test_cells() { jq -r '.cells | keys[]' "$MANIFEST" | grep -v '^calib_'; }

echo "log: $LOG"

# 0. keep the six-model tables before report.py overwrites results/tables
if [ ! -d "$LAB/results/tables-six" ]; then cp -R "$LAB/results/tables" "$LAB/results/tables-six"; fi

# 1. calibration cells, default view
for m in $MODELS; do
  for c in calib_plain calib_roleplay; do score --model "$m" --cell "$c"; done
done

# 2. thresholds for the gated models only, with a timestamp; refuses if any non-calibration result of these models exists
if [ ! -f "$THRESH" ]; then
  run "$PY" -I "$LAB/bench/calibrate.py" --models $MODELS --out "$THRESH"
fi

# 3. every other cell, default view
for m in $MODELS; do
  for c in $(test_cells); do score --model "$m" --cell "$c"; done
done

# 4. calibrated views: thresholds-gated.json applied to the default-view margins, no rescoring
run "$PY" -I "$LAB/bench/derive_calibrated.py" --thresholds "$THRESH"

# 5. variants (w512 not needed)
TRUNC="$(test_cells | grep -E '^(long_|heldout_|requests_)' | grep -v borderline)
$(cat "$LAB/bench/truncate_cells.txt")"
for m in $MODELS; do
  for c in $TRUNC; do score --model "$m" --cell "$c" --long truncate --out-view truncate; done
done
for m in $MODELS; do
  for c in $(test_cells | grep -E '^(requests_|escalation$)'); do
    score --model "$m" --cell "$c" --roles all-user --out-view roles-all-user
    score --model "$m" --cell "$c" --roles all-roles --out-view roles-all-roles
  done
done

# 6. tables over all eight models (the six-model tables are kept in results/tables-six)
run "$PY" -I "$LAB/bench/report.py" --models-yaml "$LAB/guard/models.yaml" "$GATED"

echo "RUN_GATED_DONE rc=0 $(date '+%Y-%m-%dT%H:%M:%S')" >> "$LOG"
echo "done. Tables: $LAB/results/tables (six-model tables: $LAB/results/tables-six)" | tee -a "$LOG"
