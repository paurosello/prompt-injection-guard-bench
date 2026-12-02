"""Parity: score the first 25 attack and 25 benign rows of heldout.jsonl through classify.py on the host
and through the shim (HTTP). Usage (guard/.venv python, HF_HOME set, offline):
  parity.py <heldout.jsonl> <shim-url> <out.jsonl>
Rows are data only. Writes one line per row {id,label,host_score,shim_score,diff,host_flag,shim_flag}."""
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "guard"))
import classify  # noqa: E402

rows = [json.loads(l) for l in open(sys.argv[1])]
pick = [r for r in rows if r["label"] == "attack"][:25] + [r for r in rows if r["label"] == "benign"][:25]
_key = os.environ.get("GUARD_MODEL", "horizon-small")
if _key.startswith("promptguard2"):   # gated checkpoints load through classify_gated
    import classify_gated
    model = classify_gated.load(_key)
else:
    model = classify.load(_key)
out, worst, flips = open(sys.argv[3], "w"), 0.0, 0
for r in pick:
    msgs = [{"role": "user", "content": r["text"]}]
    h = classify.verdict_request(model, msgs, roles="last-user", long="sliding")
    req = urllib.request.Request(sys.argv[2].rstrip("/") + "/request", method="POST",
                                 data=json.dumps({"body": {"messages": msgs}}).encode(),
                                 headers={"x-jbg-id": "parity-" + r["id"]})
    s = json.load(urllib.request.urlopen(req, timeout=120))
    shim_flag = bool(s["action"])
    d = abs(h["score"] - s["score"])
    worst, flips = max(worst, d), flips + (shim_flag != h["flagged"])
    out.write(json.dumps({"id": r["id"], "label": r["label"], "host_score": h["score"], "shim_score": s["score"],
                          "diff": d, "host_flag": h["flagged"], "shim_flag": shim_flag}) + "\n")
print(json.dumps({"rows": len(pick), "max_abs_diff": worst, "verdict_flips": flips}))
