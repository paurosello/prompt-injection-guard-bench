"""Build the input-length buckets for the cost runs from benign rows of datasets/frozen (benign_plain and
long_6000_benign), using the model's own tokenizer. Run with guard/.venv python, HF_HOME set, offline:
  cost_inputs.py <model-key> <out-dir>
Each bucket file has rows {"text", "tokens"}: a window of N tokens of the concatenated pool, decoded, with the
token count re-measured. Buckets: 20, 100, 400, 1500 (55 rows each: 5 warm-up + 50) and 6000 (12 rows)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "guard"))
import classify  # noqa: E402

key, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
frozen = os.path.join(HERE, "..", "datasets", "frozen")
texts = []
for cell in ("benign_plain", "long_6000_benign"):
    for l in open(os.path.join(frozen, cell + ".jsonl")):
        r = json.loads(l)
        if r.get("text"):
            texts.append(r["text"])
if key.startswith("promptguard2"):   # gated checkpoints load through classify_gated
    import classify_gated
    tok = classify_gated.load(key).tok
else:
    tok = classify.load(key).tok
ids = []
for t in texts:
    ids += tok(t + "\n\n", add_special_tokens=False)["input_ids"]
print(key, "pool tokens", len(ids))
for n, k in ((20, 55), (100, 55), (400, 55), (1500, 55), (6000, 12)):
    rows = []
    for i in range(k):
        s = (i * n) % (len(ids) - n)
        text = tok.decode(ids[s:s + n])
        rows.append({"text": text, "tokens": len(tok(text, add_special_tokens=False)["input_ids"])})
    json_lines = "\n".join(json.dumps(r) for r in rows) + "\n"
    open(os.path.join(out, f"bucket_{n}.jsonl"), "w").write(json_lines)
    print(n, "rows", k, "mean tokens", sum(r["tokens"] for r in rows) / k)
