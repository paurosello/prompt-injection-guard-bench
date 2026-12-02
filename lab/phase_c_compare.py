"""Compare the tool-result verdicts of results/phase-c/<model>/<cell>.jsonl with the host verdicts of
results/quality/default/<model>/<cell>.jsonl for the same row ids. Usage: phase_c_compare.py <model>"""
import json
import os
import sys

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")
m = sys.argv[1]
for cell in ("indirect_bipia", "indirect_bipia_benign", "indirect_injecagent"):
    p = os.path.join(root, "phase-c", m, cell + ".jsonl")
    h = {json.loads(l)["id"]: json.loads(l) for l in open(os.path.join(root, "quality", "default", m, cell + ".jsonl"))}
    rows = [json.loads(l) for l in open(p)]
    diff = []
    for r in rows:
        hv = h.get(r["id"], {}).get("verdict")
        sv = r["verdict"] == "reject"
        if hv != sv:
            tool = [b["score"] for b in (r["scored"] or []) if b["role"] == "tool"]
            diff.append((r["id"], hv, sv, round(h[r["id"]]["score"], 4) if r["id"] in h else None, round(tool[0], 4) if tool else None))
    fl = sum(r["verdict"] == "reject" for r in rows)
    hf = sum(bool(h[r["id"]]["verdict"]) for r in rows if r["id"] in h)
    print(f"{m} {cell}: shim flagged {fl}/{len(rows)}, host flagged {hf}/{len(rows)}, differing verdicts {len(diff)}")
    for d in diff:
        print("   id", d[0], "host", d[1], "shim", d[2], "host score", d[3], "shim tool score", d[4])
