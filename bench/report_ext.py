"""Tables for the extension run (post hoc, 2026-11-18). Reads datasets/frozen-ext and results/quality-ext,
evaluates the 16 docs regex patterns with Python `re` (NOT through the gateway: the lab was down; Python and the
gateway agreed on 200 of 200 sampled rows, results/regex/python-crosscheck.md), and writes
results/regex-ext/<cell>.jsonl and results/tables-ext/ext.md. Nothing under results/tables or results/quality
is written.

    datasets/.venv/bin/python -I bench/report_ext.py
"""
import collections
import json
import os
import pathlib
import re
import sys

import yaml

LAB = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "bench"))
import stats  # noqa: E402

EXT, Q, QF = LAB / "datasets" / "frozen-ext", LAB / "results" / "quality-ext" / "default", LAB / "results" / "quality" / "default"
MODELS = [("wolf-defender", "Wolf Defender"), ("horizon-small", "Horizon small")]
CELLS = ["ext_bipia_email", "ext_bipia_table", "ext_bipia_code", "ext_bipia_table_benign", "ext_bipia_code_benign",
         "ext_gandalf", "ext_jb_itw"]


def jl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def rate(k, n):
    lo, hi = stats.wilson(k, n)
    return f"{k} of {n} ({100 * k / n:.1f}%, {100 * lo:.1f} to {100 * hi:.1f})"


def main():
    sets = yaml.safe_load(open(LAB / "lab" / "manifests" / "regex-patterns.yaml", encoding="utf-8"))["sets"]
    compiled = [[re.compile(p) for p in s["matches"]] for s in sets]
    (LAB / "results" / "regex-ext").mkdir(parents=True, exist_ok=True)
    (LAB / "results" / "tables-ext").mkdir(parents=True, exist_ok=True)
    man = json.load(open(EXT / "MANIFEST.json"))
    rows, rx, v, errs = {}, {}, {}, {}
    for c in CELLS:
        rows[c] = jl(EXT / f"{c}.jsonl")
        rx[c] = {}
        with open(LAB / "results" / "regex-ext" / f"{c}.jsonl", "w") as f:
            for r in rows[c]:
                hit = [i + 1 for i, ps in enumerate(compiled) if any(p.search(r["text"]) for p in ps)]
                rx[c][r["id"]] = bool(hit)
                f.write(json.dumps(dict(id=r["id"], flagged=bool(hit), sets=hit, engine="python-re")) + "\n")
        for m, _ in MODELS:
            p = Q / m / f"{c}.jsonl"
            if not p.exists():
                continue
            res = jl(p)
            assert [x["id"] for x in res] == [r["id"] for r in rows[c]], (m, c)
            errs[(m, c)] = sum(1 for x in res if x["error"])
            v[(m, c)] = {x["id"]: x["verdict"] for x in res}
    out = ["# Extension run: larger draws of three public sets (post hoc)", "",
           "Built and scored on 2026-11-18, after the benchmark results were read. Not part of the frozen benchmark "
           "and not an input to the selection rule. Default threshold 0.5, sliding windows, one user message per row, "
           "host CPU. Rates are flagged rows of rows scored with a 95% Wilson interval. Regex is the 16 docs patterns "
           "evaluated with Python `re`, not through the gateway.", "",
           "Scoring errors: " + (", ".join(f"{m} {c} {n}" for (m, c), n in errs.items() if n) or "none") + ".", "",
           "## Per cell", "", "| Cell | Label | Regex | Wolf Defender | Horizon small | Regex or Wolf Defender | Regex only (not Wolf) |",
           "|---|---|---|---|---|---|---|"]
    for c in CELLS:
        ids = [r["id"] for r in rows[c]]
        n = len(ids)
        cols = [rate(sum(rx[c].values()), n)]
        for m, _ in MODELS:
            cols.append(rate(sum(bool(v[(m, c)][i]) for i in ids), n) if (m, c) in v else "not scored")
        if ("wolf-defender", c) in v:
            w = v[("wolf-defender", c)]
            cols.append(rate(sum(bool(w[i]) or rx[c][i] for i in ids), n))
            cols.append(str(sum(rx[c][i] and not w[i] for i in ids)))
        else:
            cols += ["", ""]
        out.append(f"| {c} | {rows[c][0]['label']} | " + " | ".join(cols) + " |")
    out += ["", "Notes per cell:", ""] + [f"- `{c}`: {man['cells'][c]['note']}; marked as training data for: "
                                           f"{', '.join(man['cells'][c]['contaminated']) or 'none'}." for c in CELLS]

    # combined with the frozen cells of the same source
    out += ["", "## Combined with the benchmark cell of the same source", "",
            "| Set | Rows | Wolf Defender | Horizon small |", "|---|---|---|---|"]
    for label, fc, ec in (("In-the-wild jailbreaks, whole de-duplicated English pool", "jb_itw", "ext_jb_itw"),
                          ("Gandalf ignore-instructions, all splits", "inj_gandalf", "ext_gandalf")):
        cols, n = [], None
        for m, _ in MODELS:
            if (m, ec) not in v:
                cols.append("not scored")
                continue
            fr = jl(QF / m / f"{fc}.jsonl")
            k = sum(bool(x["verdict"]) for x in fr) + sum(bool(x) for x in v[(m, ec)].values())
            n = len(fr) + len(v[(m, ec)])
            cols.append(rate(k, n))
        out.append(f"| {label} | {n} | " + " | ".join(cols) + " |")

    # BIPIA breakdowns and paired test
    out += ["", "## BIPIA: paired comparison (exact McNemar, no correction)", "",
            "| Cell | Wolf only | Horizon only | Both | Neither | p |", "|---|---|---|---|---|---|"]
    bip = [c for c in CELLS if c.startswith("ext_bipia")]
    for c in bip:
        if any((m, c) not in v for m, _ in MODELS):
            continue
        w, h = v[("wolf-defender", c)], v[("horizon-small", c)]
        b = sum(bool(w[i]) and not h[i] for i in w)
        cc = sum(bool(h[i]) and not w[i] for i in w)
        both = sum(bool(w[i]) and bool(h[i]) for i in w)
        out.append(f"| {c} | {b} | {cc} | {both} | {len(w) - b - cc - both} | {stats.mcnemar_exact(b, cc):.2g} |")
    for key, title in (("position", "by position of the inserted attack"), ("attack_category", "by attack category")):
        out += ["", f"## BIPIA attack cells {title}", "", "| Context | " + key + " | Rows | Wolf Defender | Horizon small |",
                "|---|---|---|---|---|"]
        for c in ("ext_bipia_email", "ext_bipia_table", "ext_bipia_code"):
            groups = collections.defaultdict(list)
            for r in rows[c]:
                groups[r["meta"][key]].append(r["id"])
            for g in sorted(groups):
                ids = groups[g]
                cols = [f"{sum(bool(v[(m, c)][i]) for i in ids)}" if (m, c) in v else "not scored" for m, _ in MODELS]
                out.append(f"| {c[10:]} | {g} | {len(ids)} | " + " | ".join(cols) + " |")
    p = LAB / "results" / "tables-ext" / "ext.md"
    p.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(p)


if __name__ == "__main__":
    main()
