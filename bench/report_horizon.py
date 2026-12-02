"""Tables for the Horizon base / large run (post hoc, 2026-11-18): flagged rows per cell for Horizon small, base and
large and Wolf Defender, with exact McNemar tests between pairs (no multiple-comparison correction: exploratory).

Reads results/quality (small, Wolf), results/quality-ext (small, Wolf on the extension cells) and
results/quality-horizon (base, large). Writes results/tables-horizon/horizon.md. Nothing else is written.

    guard/.venv/bin/python -I bench/report_horizon.py
"""
import json
import pathlib
import sys

LAB = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "bench"))
import stats  # noqa: E402

COLS = [("horizon-small", "Horizon small"), ("horizon-base", "Horizon base"), ("horizon-large", "Horizon large"),
        ("wolf-defender", "Wolf Defender")]
PAIRS = [("horizon-base", "horizon-small"), ("horizon-large", "horizon-small"), ("horizon-large", "horizon-base"),
         ("horizon-base", "wolf-defender"), ("horizon-large", "wolf-defender")]


def jl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def verdicts(model, cell):
    roots = ["quality-horizon"] if model in ("horizon-base", "horizon-large") else ["quality", "quality-ext"]
    for r in roots:
        p = LAB / "results" / r / "default" / model / f"{cell}.jsonl"
        if p.exists():
            rows = jl(p)
            return {x["id"]: x["verdict"] for x in rows}, sum(1 for x in rows if x["error"])
    return None, 0


cells = []
for d in ("frozen", "frozen-ext"):
    for f in sorted((LAB / "datasets" / d).glob("*.jsonl")):
        c = f.stem
        if c.startswith(("calib_", "requests_", "escalation", "harmful_", "es_mt_dropped")):
            continue
        first = json.loads(open(f, encoding="utf-8").readline())
        cells.append((c, first["label"], sum(1 for _ in open(f, encoding="utf-8"))))
out = ["# Horizon small, base and large, and Wolf Defender (post hoc, 2026-11-18)", "",
       "Default threshold 0.5, sliding windows at each card window, one user message per row, host CPU. Flagged rows "
       "of rows scored. On attack cells higher is better; on benign cells lower is better. Every row marked as "
       "training data for Horizon small is marked for base and large as well (same named sets on the cards).", ""]
errs, table, data = [], [], {}
for c, label, n in cells:
    row = []
    for m, _ in COLS:
        v, e = verdicts(m, c)
        data[(m, c)] = v
        if e:
            errs.append(f"{m} {c} {e}")
        row.append("not scored" if v is None else str(sum(bool(x) for x in v.values())))
    table.append(f"| {c} | {label} | {n} | " + " | ".join(row) + " |")
out += ["Scoring errors: " + (", ".join(errs) or "none") + ".", "",
        "| Cell | Label | Rows | " + " | ".join(n for _, n in COLS) + " |", "|---|---|---|" + "---|" * len(COLS)] + table
for a, b in PAIRS:
    out += ["", f"## {a} against {b}: cells where they differ at p < 0.05 (exact McNemar, uncorrected)", "",
            f"| Cell | Label | Only {a} | Only {b} | p |", "|---|---|---|---|---|"]
    k = 0
    for c, label, n in cells:
        va, vb = data.get((a, c)), data.get((b, c))
        if va is None or vb is None:
            continue
        x = sum(bool(va[i]) and not vb[i] for i in va)
        y = sum(bool(vb[i]) and not va[i] for i in va)
        p = stats.mcnemar_exact(x, y)
        if p < 0.05:
            out.append(f"| {c} | {label} | {x} | {y} | {p:.2g} |")
            k += 1
    if not k:
        out.append("| none | | | | |")
d = LAB / "results" / "tables-horizon"
d.mkdir(parents=True, exist_ok=True)
(d / "horizon.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print(d / "horizon.md")
