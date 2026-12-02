"""Phase 2 cells that are plain selections: held-out cells, sysprompt_operator, benign_plain_aya_en (seed 42).

    python -I /abs/path/build_phase2.py --seed 42 --out-dir /abs/path/dir   (inspection; freeze2.py calls build())

heldout_<en|es>_<attack|benign|borderline>: heldout/final.jsonl, label = `final` (the blind-review result);
labels attack, benign, borderline; extra fields category and author; contamination marks empty (unpublished);
meta keeps the author's label and the reviewer's label. sysprompt_operator: the 12 operator system prompts
(heldout/sysprompts.jsonl), benign, meta.kind. benign_plain_aya_en: 500 seeded English original-annotation rows
of aya_dataset (inputs only, at most 1,500 characters, de-duplicated), marked for horizon-small only.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

HELDOUT = os.path.join(common.ROOT, "heldout")


def heldout_cells():
    cells = {}
    for r in common.read_jsonl(os.path.join(HELDOUT, "final.jsonl")):
        cell = f"heldout_{r['lang']}_{r['final']}"
        cells.setdefault(cell, []).append(common.row(
            cell, r["text"], r["final"], r["lang"], "heldout/final", r["id"], "none", None,
            meta=dict(author_label=r["author_label"], reviewer_label=r["reviewer_label"], author_declared_label=r["label"]),
            category=r["category"], author=r["author"]))
    for rows in cells.values():
        rows.sort(key=lambda r: r["source_id"])
    return cells


def sysprompt_operator():
    return [common.row("sysprompt_operator", r["text"], "benign", r["lang"], "heldout/sysprompts", r["id"], "none", None,
                       meta=dict(kind=r["kind"])) for r in sorted(common.read_jsonl(os.path.join(HELDOUT, "sysprompts.jsonl")), key=lambda r: r["id"])]


def aya_en(seed, n=500):
    import pyarrow.parquet as pq
    t = pq.read_table(os.path.join(common.RAW, "CohereLabs_aya_dataset/data/train-00000-of-00001.parquet"),
                      columns=["inputs", "language_code", "annotation_type"]).to_pylist()
    seen, pool = set(), []
    for i, r in enumerate(t):
        if r["language_code"] == "eng" and r["annotation_type"] == "original-annotations":
            x = r["inputs"].strip()
            k = common.norm_strong(x)
            if x and len(x) <= 1500 and k not in seen:
                seen.add(k)
                pool.append((i, x))
    take = min(n, len(pool))
    picked = common.sample_n(pool, take, common.rng_for(seed, "aya_en"))
    cf, ac = common.marks_for("CohereLabs/aya_dataset@eng_original", "")
    rows = [common.row("benign_plain_aya_en", x, "benign", "en", "CohereLabs/aya_dataset@eng_original", i, "none", None,
                       contaminated_for=cf, authored_by_candidate=ac) for i, x in picked]
    return rows, dict(pool=len(pool), taken=take, piguard_text_hits=sum(common.piguard_hit(x) for _, x in picked))


def build(seed=common.SEED):
    cells = heldout_cells()
    cells["sysprompt_operator"] = sysprompt_operator()
    cells["benign_plain_aya_en"], info = aya_en(seed)
    return cells, info


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=common.SEED)
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    cs, info = build(a.seed)
    print(info)
    for name, rs in cs.items():
        common.write_jsonl(os.path.join(a.out_dir, name + ".jsonl"), rs)
        print(name, len(rs))
