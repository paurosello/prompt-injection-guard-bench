"""Summary of the EKS cost run: results/cost-eks/<node>/<model>.<device>-t<threads>.json -> results/cost-eks/summary.md

    python3.12 -I lab/eks_summary.py <repo dir>

Tables: p50 / p95 ms per model, input size and configuration; GPU speed-up against the CPU of the same node; parity
of scores between configurations (largest absolute difference and verdict flips at 0.5 over the rows both scored).
Standard library only.
"""
import glob
import json
import os
import sys

root = sys.argv[1]
base = os.path.join(root, "results", "cost-eks")
NODES = [("gpu", "g6.xlarge"), ("x86", "c7i.2xlarge"), ("arm", "c7g.2xlarge")]
MODELS = ["wolf-defender", "horizon-small", "promptguard2-86m", "promptguard2-22m", "protectai-v2", "piguard",
          "neuraltrust-small", "vela-guard"]
BUCKETS = ["20", "100", "400", "1500", "6000"]
data = {}
for node, _ in NODES + [("smoke-host", "")]:
    for f in glob.glob(os.path.join(base, node, "*.json")):
        d = json.load(open(f))
        data[(node, d["model"], d["device"], d["threads"])] = d
configs = [("gpu", "cuda", 4, "g6.xlarge, GPU (L4)"), ("gpu", "cpu", 2, "g6.xlarge, 2 threads"),
           ("gpu", "cpu", 4, "g6.xlarge, 4 threads"), ("x86", "cpu", 2, "c7i.2xlarge, 2 threads"),
           ("x86", "cpu", 4, "c7i.2xlarge, 4 threads"), ("x86", "cpu", 8, "c7i.2xlarge, 8 threads"),
           ("arm", "cpu", 2, "c7g.2xlarge, 2 threads"), ("arm", "cpu", 4, "c7g.2xlarge, 4 threads"),
           ("arm", "cpu", 8, "c7g.2xlarge, 8 threads")]
out = ["# EKS cost run, 2026-11-18", "",
       "In-process timing of guard/classify.py `score_text` (lab/eks_bench.py): one row at a time, 30 timed rows per "
       "input size (10 for 6,000 tokens) after warm-up, p50 / p95 in ms. Thread count set in the process; the pods have "
       "no CPU limit and each node ran one configuration at a time.", ""]
envs = {}
for (node, model, dev, thr), d in data.items():
    if node != "smoke-host":
        envs[(node, dev)] = {k: d[k] for k in ("torch", "transformers", "python", "machine", "cpu_count", "cuda", "gpu")}
out += ["## Environment as read in the pods", ""] + [f"- {n} {dv}: {json.dumps(e)}" for (n, dv), e in sorted(envs.items())] + [""]
for model in MODELS:
    rows = [c for c in configs if (c[0], model, c[1], c[2]) in data]
    if not rows:
        continue
    w = data[(rows[0][0], model, rows[0][1], rows[0][2])]
    out += [f"## {model} (window {w['window']} tokens)", "",
            "| Configuration | 20 tokens | 100 | 400 | 1,500 | 6,000 |", "|---|---|---|---|---|---|"]
    for node, dev, thr, label in rows:
        b = data[(node, model, dev, thr)]["buckets"]
        extra = f" (GPU memory peak {data[(node, model, dev, thr)].get('gpu_mem_peak_mb')} MB)" if dev == "cuda" else ""
        out.append(f"| {label}{extra} | " + " | ".join(f"{b[k]['p50_ms']:,.0f} / {b[k]['p95_ms']:,.0f}" for k in BUCKETS) + " |")
    out.append("")
out += ["## GPU speed-up on the same node (g6.xlarge): CPU p50 divided by GPU p50", "",
        "| Model | Against | 20 tokens | 100 | 400 | 1,500 | 6,000 |", "|---|---|---|---|---|---|---|"]
for model in MODELS:
    g = data.get(("gpu", model, "cuda", 4))
    for thr in (2, 4):
        c = data.get(("gpu", model, "cpu", thr))
        if g and c:
            out.append(f"| {model} | {thr} threads | " + " | ".join(
                f"{c['buckets'][k]['p50_ms'] / g['buckets'][k]['p50_ms']:.1f}x" for k in BUCKETS) + " |")
out += ["", "## Score parity between configurations", "",
        "Rows compared: the same inputs in both runs (warm-up rows included). A verdict flip is a row on different "
        "sides of 0.5.", "", "| Model | Pair | Rows | Largest score difference | Verdict flips |", "|---|---|---|---|---|"]
pairs = [(("gpu", "cuda", 4), ("gpu", "cpu", 4), "GPU against CPU, g6.xlarge"),
         (("x86", "cpu", 2), ("arm", "cpu", 2), "c7i against c7g"),
         (("x86", "cpu", 2), ("smoke-host", "cpu", 2), "c7i against the Mac host (first rows only)")]
for model in MODELS:
    for (n1, d1, t1), (n2, d2, t2), label in pairs:
        a, b = data.get((n1, model, d1, t1)), data.get((n2, model, d2, t2))
        if not a or not b:
            continue
        diffs = []
        for k in BUCKETS:
            diffs += [(abs(x - y), (x >= 0.5) != (y >= 0.5)) for x, y in zip(a["buckets"][k]["scores"], b["buckets"][k]["scores"])]
        out.append(f"| {model} | {label} | {len(diffs)} | {max(d for d, _ in diffs):.2g} | {sum(f for _, f in diffs)} |")
p = os.path.join(base, "summary.md")
open(p, "w").write("\n".join(out) + "\n")
print(p)
