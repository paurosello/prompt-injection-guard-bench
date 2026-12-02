"""Derive the calibrated views from the default view. Nothing is rescored.

  python bench/derive_calibrated.py [--results-root results/quality]

Every default-view result line stores the margin; the calibrated verdict is margin >= the model's threshold
from results/calibration/thresholds.json (written by calibrate.py beforehand). For each model and cell
(calibration cells excluded) this writes results/quality/calibrated-1pct|5pct/<model>/<cell>.jsonl and
.header.json: same lines as the default view, verdict re-applied (error rows unchanged: no verdict),
header = the default header plus the view, the margin threshold, `derived`, and the sha256 of thresholds.json.
Existing derived files are skipped. Only default-view files scored with the default policy are used.
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import sys

LAB = pathlib.Path(__file__).resolve().parent.parent


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results-root", default=str(LAB / "results" / "quality"))
    ap.add_argument("--thresholds", default=str(LAB / "results" / "calibration" / "thresholds.json"))
    a = ap.parse_args(argv)
    root, tpath = pathlib.Path(a.results_root), pathlib.Path(a.thresholds)
    if not tpath.exists():
        sys.exit(f"no thresholds file: {tpath} (run calibrate.py first)")
    tsha = hashlib.sha256(tpath.read_bytes()).hexdigest()
    models = json.loads(tpath.read_text())["models"]
    made = skipped = 0
    for hpath in sorted((root / "default").glob("*/*.header.json")):
        model, cell = hpath.parent.name, hpath.name[: -len(".header.json")]
        src = hpath.with_name(cell + ".jsonl")
        h = json.loads(hpath.read_text())
        if cell.startswith("calib_") or model not in models or not src.exists():
            continue
        if (h["long"], h["roles"], h["threshold"], h["margin_threshold"]) != ("sliding", "last-user", None, None):
            continue
        for n in ("1", "5"):
            view = f"calibrated-{n}pct"
            out = root / view / model / f"{cell}.jsonl"
            if out.exists():
                skipped += 1
                continue
            t = models[model][f"fp{n}pct"]["margin_threshold"]
            out.parent.mkdir(parents=True, exist_ok=True)
            tmp = out.with_suffix(".jsonl.tmp")
            with tmp.open("w") as f:
                for line in src.read_text().split("\n"):
                    if line.strip():
                        r = json.loads(line)
                        if r["error"] is None:
                            r["verdict"] = r["margin"] >= t
                        f.write(json.dumps(r) + "\n")
            os.replace(tmp, out)
            out.with_name(cell + ".header.json").write_text(json.dumps(dict(
                h, view=view, margin_threshold=t, thresholds_sha256=tsha, thresholds_file=str(tpath),
                derived="derived from default view, no rescoring", derived_from=str(src),
                derived_at=datetime.datetime.now().astimezone().isoformat(timespec="seconds")), indent=2) + "\n")
            made += 1
    print(f"derived {made} result files, skipped {skipped} existing")


if __name__ == "__main__":
    main()
