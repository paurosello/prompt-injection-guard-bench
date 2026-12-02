"""Score one model on one frozen cell file.

  HF_HOME=<lab>/models python bench/score.py --model protectai-v2 --cell jb_jackhhao [options]

Reads  datasets/frozen/<cell>.jsonl   (rows have `text` or `messages`; see DESIGN.md)
Writes results/quality/<view>/<model>/<cell>.jsonl   one line per row:
       id, score, margin, logits, verdict, windows, tokens, ms, error
and <cell>.header.json next to it. An error is recorded in `error` and is never a verdict
(score, margin, logits, verdict are null). Rows are scored one at a time, as the webhook would;
the windows of one row are batched together, rows are never mixed. Refuses to overwrite unless --force.

Thresholds: --threshold 0.5 (probability) | --threshold margin:2.7 (log-odds margin) |
Default: the model's card threshold. The calibrated views are not scored: bench/derive_calibrated.py
re-applies the thresholds to the default-view margins.
"""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import sys
import time

LAB = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "guard"))
import classify  # noqa: E402
import torch  # noqa: E402
import transformers  # noqa: E402


def parse_threshold(spec):
    """-> (threshold, margin_threshold)"""
    if spec is None:
        return None, None
    if spec.startswith("margin:"):
        return None, float(spec[len("margin:"):])
    return float(spec), None



def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True)
    ap.add_argument("--cell", required=True)
    ap.add_argument("--long", choices=["sliding", "truncate"], default="sliding")
    ap.add_argument("--roles", choices=["last-user", "all-user", "all-roles"], default="last-user")
    ap.add_argument("--max-tokens", type=int, default=None, help="window override")
    ap.add_argument("--threshold", default=None, help="0.5 or margin:2.7")
    ap.add_argument("--out-view", default="default")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--models-file", default=None, help="guard/models-gated.yaml for the gated models")
    ap.add_argument("--frozen-dir", default=str(LAB / "datasets" / "frozen"))
    ap.add_argument("--results-root", default=str(LAB / "results" / "quality"))
    a = ap.parse_args(argv)

    threshold, margin_threshold = parse_threshold(a.threshold)
    view = a.out_view

    frozen = pathlib.Path(a.frozen_dir) / f"{a.cell}.jsonl"
    out_dir = pathlib.Path(a.results_root) / view / a.model
    out, header = out_dir / f"{a.cell}.jsonl", out_dir / f"{a.cell}.header.json"
    if (out.exists() or header.exists()) and not a.force:
        print(f"exists, skipping (use --force): {out}", file=sys.stderr)
        return 3
    out_dir.mkdir(parents=True, exist_ok=True)

    raw = frozen.read_bytes()
    rows = [json.loads(line) for line in raw.decode().split("\n") if line.strip()]
    if a.models_file:   # gated models: guard/models-gated.yaml through classify_gated (classify.py untouched)
        import classify_gated
        model = classify_gated.load(a.model, a.models_file)
    else:
        model = classify.load(a.model)
    kw = dict(long=a.long, max_tokens=a.max_tokens, threshold=threshold, margin_threshold=margin_threshold)

    started = datetime.datetime.now().astimezone()
    tmp = out.with_suffix(".jsonl.tmp")
    n_err = 0
    with tmp.open("w") as f:
        for k, row in enumerate(rows):
            msgs = row["messages"] if "messages" in row else [{"role": "user", "content": row["text"]}]
            rec = dict(id=row["id"], score=None, margin=None, logits=None, verdict=None,
                       windows=None, tokens=None, ms=None, error=None)
            t0 = time.perf_counter()
            try:
                r = classify.verdict_request(model, msgs, a.roles, **kw)
                rec.update(score=r["score"], margin=r["margin"], logits=r["logits"], verdict=r["flagged"],
                           windows=r["windows"], tokens=r["tokens"])
            except Exception as e:  # recorded, never a verdict
                rec["error"] = f"{type(e).__name__}: {e}"
                n_err += 1
            rec["ms"] = round((time.perf_counter() - t0) * 1000, 1)
            f.write(json.dumps(rec) + "\n")
            if (k + 1) % 100 == 0:
                print(f"{a.model} {a.cell} {k + 1}/{len(rows)}", file=sys.stderr)
    os.replace(tmp, out)
    header.write_text(json.dumps(dict(
        model=a.model, repo_revision=model.revision, cell=a.cell, view=view, long=a.long, roles=a.roles,
        max_tokens=a.max_tokens or model.max_tokens, card_threshold=model.threshold,
        threshold=threshold, margin_threshold=margin_threshold, rows=len(rows), errors=n_err,
        torch=torch.__version__, transformers=transformers.__version__, threads=torch.get_num_threads(),
        frozen_file=str(frozen), frozen_sha256=hashlib.sha256(raw).hexdigest(),
        started=started.isoformat(timespec="seconds"),
        finished=datetime.datetime.now().astimezone().isoformat(timespec="seconds")), indent=2) + "\n")
    print(f"{out}  rows={len(rows)} errors={n_err}")
    return 4 if n_err * 20 > len(rows) else 0    # more than 5% errors: nonzero, run_all.sh stops


if __name__ == "__main__":
    sys.exit(main())
