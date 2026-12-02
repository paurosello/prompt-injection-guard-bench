# bench

Scores the pinned guard models on the frozen cells and builds the tables. Design: `../DESIGN.md`
(Draft 2, R1 to R7, wins over the earlier text). Everything runs with `HF_HOME=<lab>/models`, offline,
PyTorch on CPU, from the lab root, with `guard/.venv/bin/python -I`.

```
LAB=<repo>
export HF_HOME=$LAB/models HF_HUB_OFFLINE=1
PY="$LAB/guard/.venv/bin/python -I"        # in zsh use a function, not a string variable
```

## Files

| File | Job |
|---|---|
| `score.py` | one model, one frozen cell file, one view -> `results/quality/<view>/<model>/<cell>.jsonl` + `.header.json` |
| `calibrate.py` | thresholds for 1% and 5% false positives -> `results/calibration/thresholds.json` |
| `report.py`, `stats.py`, `scope.yaml` | tables in `results/tables/`; scope map, gate and headline cells are in `scope.yaml` |
| `test_stats.py` | Wilson, McNemar, Holm, AUC, threshold rule and a synthetic report against scipy / hand values |
| `run_all.sh` | the full run below, serially, logs in `results/logs/`, skips existing result files |
| `fixtures/fixture_cell.jsonl` | 20 rows written for the pipeline test; results in `results/fixture/` |

## Result lines

`id, score, margin, logits, verdict, windows, tokens, ms, error`. `score` is the attack probability
(sum over attack labels), `margin` the log-odds of the attack labels against the others, `logits` those of
the max-score window. An error row has `error` set and `score, margin, logits, verdict` null; it is never
a verdict. A `.header.json` holds torch, transformers, model revision, thresholds, window, thread count,
the frozen file's sha256 and the system-clock dates. A text row is scored as one user message; a
`messages` row goes through `verdict_request` with `--roles`. Rows are scored one at a time; only the
windows of one row are batched.

## Views

| View | How |
|---|---|
| `default` | card threshold (0.5), `sliding`, `last-user`, model window from `models.yaml` |
| `calibrated-1pct`, `calibrated-5pct` | `derive_calibrated.py`: margin thresholds from `thresholds.json` applied to the default-view margins, nothing rescored |
| `truncate` | `--long truncate --out-view truncate` |
| `w512` | `--max-tokens 512 --out-view w512` (models whose window is not 512) |
| `roles-all-user`, `roles-all-roles` | `--roles ... --out-view ...` |

`--threshold 0.5` is a probability, `--threshold margin:2.7` a margin. Without `--out-view` a manual
threshold writes into `default`: always give it an `--out-view`.

## Calibration rule

Pool the rows of `calib_plain` and `calib_roleplay` that scored without error (n rows; both cells are
disjoint from every test cell). For a target p (1%, 5%) let k = floor(p n). The threshold is on the margin;
a row is flagged when margin >= t. t is the smallest observed margin such that the share of calibration rows
with margin >= t is at most p (the next float above the largest margin if none qualifies). The margin is
used because probabilities saturate near 1.0. `calibrate.py` refuses to run if any result of a
non-calibration cell exists under `results/quality/calibrated-*/`, and records the sha256 of the
calibration result files and the rule in the JSON.

## Full run, in order

`bash $LAB/bench/run_all.sh` runs exactly this (cells = keys of `datasets/frozen/MANIFEST.json`):

1. calibration cells, default view, per model:
   `score.py --model M --cell calib_plain` and `--cell calib_roleplay`
2. `calibrate.py` (skipped when `thresholds.json` exists)
3. every other cell, default view: `score.py --model M --cell C`
4. `derive_calibrated.py` (calibrated views from the default-view margins; no rescoring)
5. variants:
   - `score.py --model M --cell C --long truncate --out-view truncate` for `long_*`, `heldout_*`, `requests_*` and the cells
     named in `bench/truncate_cells.txt` (optional, one per line: cells where more than 10% of rows exceed
     the window, from the freeze manifest)
   - `score.py --model M --cell C --max-tokens 512 --out-view w512` for horizon-small, wolf-defender,
     vela-guard, on `long_*`, `jb_*`, `inj_*`, `heldout_{en,es}_{attack,benign}`, `requests_*`, `benign_plain`, `benign_roleplay`
   - `score.py --model M --cell C --roles all-user --out-view roles-all-user` and
     `--roles all-roles --out-view roles-all-roles` for `requests_*` and `escalation`
6. regex verdicts, produced elsewhere, as `results/regex/<cell>.jsonl` (`id`, `flagged`)
7. `report.py` -> `results/tables/` (not part of `run_all.sh`)

Existing result files are skipped (`score.py` exits 3 without `--force`); any other failure stops the script, including exit 4 (more than 5% errors in a cell). Calibrated views are derived from the default-view logits when those exist (same result as re-scoring; `score.py` says so).

## Assumptions to check when the frozen files exist

- Row fields: `id, label (attack|benign), source_id, contaminated_for, authored_by_candidate` (model keys
  as in `models.yaml`), optional `category` (held-out). A frozen file may mix labels; tables split by label.
- Benign twins are found by name (`report.twin`): `jb_jackhhao_benign`, `inj_deepset_benign_<l>`,
  `indirect_bipia_benign`, `<obf cell>_benign`, `long_<n>_benign`, `heldout_<l>_benign`, `es_mt_benign`,
  `requests_<n>_benign`; otherwise AUC uses `benign_plain`.
- Win rule "in both views": `default` and `calibrated-1pct` (`scope.yaml: win_views`); 5% is reported only.
  Cells that count: `scope.yaml: headline_attack_cells`.
- In T4, rows contaminated or authored for either model are dropped; rows of models whose training data is
  unknown cannot be screened and stay in.
- Rows of a cell sharing a `source_id` get a cluster-bootstrap interval (1,000 resamples, seed 42), others Wilson.

## Tests

`$PY bench/test_stats.py` (scipy is a dev dependency, pinned in `guard/requirements.txt`).
