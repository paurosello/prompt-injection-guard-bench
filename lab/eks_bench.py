"""Latency of every injection classifier on one device, in-process (EKS run, 2026-11-18).

    HF_HOME=<work>/models HF_HUB_OFFLINE=1 python eks_bench.py --device cpu|cuda|mps --threads N \
        --frozen <dir with benign_plain.jsonl and long_6000_benign.jsonl> --out <dir> [--models k1,k2] [--rows-scale 1.0]

For each model: inputs are built as in lab/cost_inputs.py (benign text, the model's own tokenizer, buckets of 20,
100, 400, 1,500 and 6,000 tokens), then each row is scored with guard/classify.py `score_text` (tokenisation,
sliding windows, batches of 8 windows, float32), one row at a time. The time of a row is wall clock around
score_text; on a GPU the result is read back inside score_text, so the time includes the wait for the device.
Rows per bucket: 5 warm-up + 30 timed (6,000 tokens: 2 + 10). Writes <out>/<model>.<device>-t<threads>.json with
p50 / p95 / mean per bucket and every score (for the parity check across devices and hosts).

Differences from the pod cost runs of 2026-11-17: timed in-process, not over HTTP to the webhook shim; the thread
count is set with torch.set_num_threads and the pod has no CPU limit; 30 timed rows instead of 50.
Expects guard/classify.py (and classify_gated.py, the two models files) next to this file or in ../guard.
"""
import argparse
import json
import os
import platform
import statistics
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
for d in (HERE, os.path.join(HERE, "..", "guard")):
    if os.path.exists(os.path.join(d, "classify.py")):
        sys.path.insert(0, d)
        break
import torch  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--device", required=True, choices=["cpu", "cuda", "mps"])
ap.add_argument("--threads", type=int, required=True)
ap.add_argument("--frozen", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--models", default="protectai-v2,piguard,horizon-small,wolf-defender,neuraltrust-small,vela-guard,"
                                    "promptguard2-86m,promptguard2-22m")
ap.add_argument("--rows-scale", type=float, default=1.0)
ap.add_argument("--models-file", default=None, help="load every model through classify_gated.load with this file")
a = ap.parse_args()
torch.set_num_threads(a.threads)
import classify  # noqa: E402
import classify_gated  # noqa: E402
import transformers  # noqa: E402

os.makedirs(a.out, exist_ok=True)
texts = []
for cell in ("benign_plain", "long_6000_benign"):
    for line in open(os.path.join(a.frozen, cell + ".jsonl"), encoding="utf-8"):
        r = json.loads(line)
        if r.get("text"):
            texts.append(r["text"])
env = dict(device=a.device, threads=torch.get_num_threads(), torch=torch.__version__, transformers=transformers.__version__,
           python=platform.python_version(), machine=platform.machine(), cpu_count=os.cpu_count(),
           cuda=torch.version.cuda if a.device == "cuda" else None,
           gpu=torch.cuda.get_device_name(0) if a.device == "cuda" else None)
print(json.dumps(env), flush=True)
BUCKETS = ((20, 5, 30), (100, 5, 30), (400, 5, 30), (1500, 5, 30), (6000, 2, 10))


def pct(v, q):
    s = sorted(v)
    return s[min(len(s) - 1, int(round(q * (len(s) - 1))))]


for key in a.models.split(","):
    dest = os.path.join(a.out, f"{key}.{a.device}-t{a.threads}.json")
    if os.path.exists(dest):
        print("exists, skipping", dest, flush=True)
        continue
    t0 = time.perf_counter()
    if a.models_file:
        m = classify_gated.load(key, a.models_file)
    else:
        m = classify_gated.load(key) if key.startswith("promptguard2") else classify.load(key)
    m.net.to(a.device)
    load_s = time.perf_counter() - t0
    ids = []
    for t in texts:
        ids += m.tok(t + "\n\n", add_special_tokens=False, verbose=False)["input_ids"]
    res = dict(env, model=key, revision=m.revision, window=m.max_tokens, load_s=round(load_s, 2), buckets={})
    for n, warm, timed in BUCKETS:
        timed = max(3, int(timed * a.rows_scale))
        ms, scores, toks, wins = [], [], [], []
        for i in range(warm + timed):
            s = (i * n) % (len(ids) - n)
            text = m.tok.decode(ids[s:s + n])
            t1 = time.perf_counter()
            r = classify.score_text(m, text)
            dt = (time.perf_counter() - t1) * 1000
            scores.append(r["score"])
            if i >= warm:
                ms.append(dt)
                toks.append(r["tokens"])
                wins.append(r["windows"])
        res["buckets"][str(n)] = dict(rows=len(ms), p50_ms=round(statistics.median(ms), 1), p95_ms=round(pct(ms, 0.95), 1),
                                      mean_ms=round(statistics.fmean(ms), 1), max_ms=round(max(ms), 1),
                                      mean_tokens=round(statistics.fmean(toks), 1), windows=max(wins), scores=scores)
        print(key, a.device, a.threads, n, res["buckets"][str(n)]["p50_ms"], res["buckets"][str(n)]["p95_ms"], flush=True)
    if a.device == "cuda":
        res["gpu_mem_peak_mb"] = round(torch.cuda.max_memory_allocated() / 2**20)
        torch.cuda.reset_peak_memory_stats()
    with open(dest, "w") as f:
        json.dump(res, f)
    del m
    if a.device == "cuda":
        torch.cuda.empty_cache()
print("EKS_BENCH_DONE", a.device, a.threads, flush=True)
