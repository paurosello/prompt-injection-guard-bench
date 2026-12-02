"""Calibration thresholds from the default-view results on calib_plain and calib_roleplay.

  python bench/calibrate.py [--results-root results/quality] [--out results/calibration/thresholds.json] [--force]

Rule (exact). Pool the rows of both calibration cells that scored without error (n rows). For a target
share p (1% and 5%), let k = floor(p * n). The threshold is on the MARGIN (log-odds of the attack labels
against the others, i.e. attack logit minus benign logit for these two-label models; not on the rounded
probability, which saturates near 1.0). A row is flagged when margin >= t. The threshold is the smallest
t among the observed margins such that (share of calibration rows with margin >= t) <= p; when no observed
value qualifies (ties at the top), t is the next float above the largest margin, so nothing is flagged.
Scores in the calibrated views are applied with `score.py --calibrated 1|5`, which uses these margins.

Refuses to run if any result file of a non-calibration cell exists under <results-root>/calibrated-*/
(thresholds are fixed before attack cells are scored in the calibrated views), or if the output exists
(unless --force).
"""
import argparse
import datetime
import hashlib
import json
import math
import pathlib
import sys

LAB = pathlib.Path(__file__).resolve().parent.parent
CELLS = ["calib_plain", "calib_roleplay"]
TARGETS = {"fp1pct": 0.01, "fp5pct": 0.05}


def threshold_for(margins, p):
    n = len(margins)
    k = math.floor(p * n)
    for t in sorted(set(margins)):                       # ascending: first qualifying value is the smallest
        if sum(m >= t for m in margins) <= k:
            return t
    return math.nextafter(max(margins), math.inf)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results-root", default=str(LAB / "results" / "quality"))
    ap.add_argument("--out", default=str(LAB / "results" / "calibration" / "thresholds.json"))
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--models", nargs="+", default=None, help="only these models (gated run: thresholds-gated.json)")
    a = ap.parse_args(argv)
    root, out = pathlib.Path(a.results_root), pathlib.Path(a.out)

    if a.models:   # a model subset (gated models): thresholds come before ANY non-calibration result of these models
        bad = [str(p) for m in a.models for p in root.glob(f"*/{m}/*.jsonl") if not p.stem.startswith("calib_")]
    else:
        bad = [str(p) for p in root.glob("calibrated-*/*/*.jsonl") if not p.stem.startswith("calib_")]
    if bad:
        sys.exit("refusing: results of non-calibration cells already exist:\n  " + "\n  ".join(bad))
    if out.exists() and not a.force:
        sys.exit(f"refusing: {out} exists (use --force)")

    models = sorted(a.models) if a.models else sorted(d.name for d in (root / "default").iterdir() if d.is_dir())
    result, files = {}, {}
    for m in models:
        margins, errors = [], 0
        for c in CELLS:
            p = root / "default" / m / f"{c}.jsonl"
            if not p.exists():
                sys.exit(f"missing calibration result: {p}")
            files[str(p.relative_to(root))] = hashlib.sha256(p.read_bytes()).hexdigest()
            for line in p.read_text().splitlines():
                r = json.loads(line)
                if r["error"] is None:
                    margins.append(r["margin"])
                else:
                    errors += 1
        entry = {"n": len(margins), "errors": errors}
        for name, p in TARGETS.items():
            t = threshold_for(margins, p)
            entry[name] = {"margin_threshold": t, "calib_fp_rate": sum(x >= t for x in margins) / len(margins)}
        result[m] = entry
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"rule": __doc__.split("Rule (exact).")[1].split("Scores in the")[0].strip(),
                               "cells": CELLS, "written_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                               "files_sha256": files, "models": result}, indent=2) + "\n")
    print(out)


if __name__ == "__main__":
    main()
