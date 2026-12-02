"""Quick probe (2026-11-18): the same sliding-window scoring as guard/classify.py on the host CPU and on the Apple
GPU (torch MPS backend), same inputs, to see whether a GPU changes the latency picture. Host only, not in a pod,
and an Apple GPU is not a datacentre GPU: an indication, not a sizing number.

    HF_HOME=<lab>/models HF_HUB_OFFLINE=1 guard/.venv/bin/python -I lab/gpu_probe.py <model-key> <out.json>

Inputs are built as in lab/cost_inputs.py (benign text, the model's own tokenizer): 20, 100, 400, 1,500 and
6,000 tokens, 12 rows each, the first 2 dropped as warm-up. Reports p50 ms per device and the largest score
difference between the two devices.
"""
import json
import os
import statistics
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "guard"))
import classify  # noqa: E402
import torch  # noqa: E402

key, out = sys.argv[1], sys.argv[2]
m = classify.load(key)
texts = []
for cell in ("benign_plain", "long_6000_benign"):
    for l in open(os.path.join(HERE, "..", "datasets", "frozen", cell + ".jsonl")):
        r = json.loads(l)
        if r.get("text"):
            texts.append(r["text"])
ids = []
for t in texts:
    ids += m.tok(t + "\n\n", add_special_tokens=False, verbose=False)["input_ids"]


def score(dev, row_ids):
    chunks = [m.prefix + c + m.suffix for c in classify._windows(m, row_ids, "sliding", m.max_tokens)]
    best = 0.0
    with torch.inference_mode():
        for i in range(0, len(chunks), classify.BATCH):
            b = chunks[i:i + classify.BATCH]
            w = max(len(c) for c in b)
            pad = m.tok.pad_token_id
            x = torch.tensor([c + [pad] * (w - len(c)) for c in b], device=dev)
            a = torch.tensor([[1] * len(c) + [0] * (w - len(c)) for c in b], device=dev)
            s = m.net(input_ids=x, attention_mask=a).logits.float().softmax(-1)[:, m.attack].sum(-1)
            best = max(best, float(s.max().cpu()))    # .cpu() waits for the GPU result
    return best


res = {"model": key, "torch": torch.__version__, "threads": torch.get_num_threads(), "buckets": {}}
scores = {}
for dev in ("cpu", "mps"):
    m.net.to(dev)
    for n in (20, 100, 400, 1500, 6000):
        ms = []
        for i in range(12):
            s = (i * n) % (len(ids) - n)
            t0 = time.perf_counter()
            sc = score(dev, ids[s:s + n])
            ms.append((time.perf_counter() - t0) * 1000)
            scores.setdefault((n, i), {})[dev] = sc
        res["buckets"].setdefault(str(n), {})[dev] = {"p50_ms": round(statistics.median(ms[2:]), 1),
                                                       "max_ms": round(max(ms[2:]), 1)}
        print(key, dev, n, res["buckets"][str(n)][dev], flush=True)
res["max_score_diff"] = max(abs(v["cpu"] - v["mps"]) for v in scores.values())
res["verdict_flips"] = sum((v["cpu"] >= m.threshold) != (v["mps"] >= m.threshold) for v in scores.values())
json.dump(res, open(out, "w"), indent=2)
print(json.dumps(res))
