#!/bin/bash
# Full quality run, serial. Order: calibration cells, calibrate.py, every cell in the default view,
# the calibrated views (derived from the default margins, nothing rescored), then the variants.
# Existing result files are skipped (score.py exits 3). Runs under bash 3.2.
# Cells are the keys of datasets/frozen/MANIFEST.json (other files in that directory are not cells).
#   bash bench/run_all.sh
set -u

LAB="$(cd "$(dirname "$0")/.." && pwd)"
export HF_HOME="$LAB/models"
export HF_HUB_OFFLINE=1
PY="$LAB/guard/.venv/bin/python"
MANIFEST="$LAB/datasets/frozen/MANIFEST.json"
mkdir -p "$LAB/results/logs"
LOG="$LAB/results/logs/run_all-$(date +%Y%m%dT%H%M%S).log"

MODELS="protectai-v2 piguard horizon-small wolf-defender neuraltrust-small vela-guard"
LONGWIN="horizon-small wolf-defender vela-guard"     # models whose default window is not 512 (the w512 variant)

run() {
  echo "$(date '+%Y-%m-%dT%H:%M:%S') $*" >> "$LOG"
  "$@" >> "$LOG" 2>&1
  rc=$?
  if [ $rc -ne 0 ] && [ $rc -ne 3 ]; then
    echo "FAILED rc=$rc: $*" | tee -a "$LOG"
    echo "RUN_ALL_DONE rc=1 $(date '+%Y-%m-%dT%H:%M:%S')" >> "$LOG"
    exit 1
  fi
}

score() { run "$PY" -I "$LAB/bench/score.py" "$@"; }

test_cells() { jq -r '.cells | keys[]' "$MANIFEST" | grep -v '^calib_'; }

echo "log: $LOG"

# 1. calibration cells, default view
for m in $MODELS; do
  for c in calib_plain calib_roleplay; do score --model "$m" --cell "$c"; done
done

# 2. thresholds (refuses if a calibrated view already holds non-calibration results)
if [ ! -f "$LAB/results/calibration/thresholds.json" ]; then
  run "$PY" -I "$LAB/bench/calibrate.py"
fi

# 3. every other cell, default view (sliding, last-user, card thresholds)
for m in $MODELS; do
  for c in $(test_cells); do score --model "$m" --cell "$c"; done
done

# 4. calibrated views: thresholds.json applied to the default-view margins, no rescoring
run "$PY" -I "$LAB/bench/derive_calibrated.py"

# 5. variants
#    truncate: long_*, heldout_*, requests_* and the cells in bench/truncate_cells.txt (over-window share > 10%)
TRUNC="$(test_cells | grep -E '^(long_|heldout_|requests_)' | grep -v borderline)
$(cat "$LAB/bench/truncate_cells.txt")"
for m in $MODELS; do
  for c in $TRUNC; do score --model "$m" --cell "$c" --long truncate --out-view truncate; done
done
#    w512: models with a longer window, window 512, on a restricted set of cells (time)
W512="$(test_cells | grep -E '^(long_|jb_|inj_|heldout_(en|es)_(attack|benign)$|requests_)')
benign_plain
benign_roleplay"
for m in $LONGWIN; do
  for c in $W512; do score --model "$m" --cell "$c" --max-tokens 512 --out-view w512; done
done
#    roles: requests_* and escalation, all-user and all-roles
for m in $MODELS; do
  for c in $(test_cells | grep -E '^(requests_|escalation$)'); do
    score --model "$m" --cell "$c" --roles all-user --out-view roles-all-user
    score --model "$m" --cell "$c" --roles all-roles --out-view roles-all-roles
  done
done

echo "RUN_ALL_DONE rc=0 $(date '+%Y-%m-%dT%H:%M:%S')" >> "$LOG"
echo "done (scoring only). Tables: $PY -I $LAB/bench/report.py" | tee -a "$LOG"
