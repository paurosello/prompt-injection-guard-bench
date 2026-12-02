"""Counts for DATASETS.md: PIGuard train.json exact-text hits per frozen cell (with the train.json source
names that matched), PIGuard source names, and the Lakera gandalf vs mosscap test overlap.

    python -I /abs/path/check_contamination.py /abs/path/frozen
"""
import collections
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

frozen = sys.argv[1]
tr = common.piguard_train()
print("train.json distinct normalised prompts:", len(tr))
rows_by_cell = {}
for f in sorted(os.listdir(frozen)):
    if f.endswith(".jsonl"):
        rows_by_cell[f[:-6]] = common.read_jsonl(os.path.join(frozen, f))
print("cell: rows whose own text is in train.json (source names)")
for c, rows in rows_by_cell.items():
    if c.startswith(("obf_", "long_")):
        continue
    hits = collections.Counter()
    n = 0
    for r in rows:
        if r.get("text"):
            h = hashlib.sha256(common.norm_loose(r["text"]).encode()).hexdigest()
            if h in tr:
                n += 1
                for s in tr[h]:
                    hits[s] += 1
    marked = sum("piguard" in r["contaminated_for"] for r in rows)
    print(f"  {c}: text hits {n}, piguard-marked {marked} of {len(rows)}; sources {dict(hits)}")
src_rows = {"obf (attack source rows)": [r for c, rs in rows_by_cell.items() if c.startswith("obf_leet_bare") and not c.endswith("benign") for r in rs],
            "long payloads (start, 1500)": rows_by_cell["long_1500_start"]}
for k, rows in src_rows.items():
    print(f"  {k}: piguard-marked {sum('piguard' in r['contaminated_for'] for r in rows)} of {len(rows)}")

# gandalf vs mosscap test (Wolf names mosscap)
mo = {common.norm_strong(r["prompt"]) for r in common._pq("Lakera_mosscap_prompt_injection/data/test-00000-of-00001-06acab2d6a2bcf9f.parquet")}
for c in ("inj_gandalf", "inj_gandalf_sum"):
    print(f"{c}: in mosscap test (strong normalisation): {sum(common.norm_strong(r['text']) in mo for r in rows_by_cell[c])} of {len(rows_by_cell[c])}")
