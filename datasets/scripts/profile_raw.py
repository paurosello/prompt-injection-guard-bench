"""Row counts, columns and label counts per file under raw/ (no row text is printed)."""
import collections
import csv
import glob
import json
import os
import sys

import pyarrow.parquet as pq

csv.field_size_limit(10**9)
RAW = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raw")
LABELS = ("label", "type", "jailbreak", "language_code", "category", "annotation_type", "platform", "language", "source")


def summarize(rows, cols):
    out = {"rows": len(rows), "columns": cols}
    for c in LABELS:
        if c in cols and len(rows):
            cnt = collections.Counter(str(r.get(c)) for r in rows)
            if len(cnt) <= 12:
                out[f"count[{c}]"] = dict(cnt)
            else:
                out[f"distinct[{c}]"] = len(cnt)
    return out


for p in sorted(glob.glob(RAW + "/*/**/*", recursive=True)):
    if not os.path.isfile(p) or p.endswith(("SOURCE.json", ".md", "LICENSE", "LICENCE")):
        continue
    rel = os.path.relpath(p, RAW)
    try:
        if p.endswith(".parquet"):
            t = pq.read_table(p)
            rows = t.to_pylist()
            s = summarize(rows, t.column_names)
        elif p.endswith(".csv"):
            rows = list(csv.DictReader(open(p, newline="", encoding="utf-8")))
            s = summarize(rows, list(rows[0].keys()))
        elif p.endswith(".jsonl"):
            rows = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
            s = summarize(rows, list(rows[0].keys()))
        elif p.endswith(".json"):
            d = json.load(open(p, encoding="utf-8"))
            if isinstance(d, list):
                s = summarize(d, list(d[0].keys()) if isinstance(d[0], dict) else ["<non-dict>"])
            else:
                s = {"type": "dict", "keys": list(d.keys())[:10]}
        else:
            continue
    except Exception as e:  # report and go on
        s = {"error": repr(e)}
    print(rel, json.dumps(s, ensure_ascii=False))
