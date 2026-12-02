"""Summarise results/cost/<model>/*.jsonl into results/cost/summary.md, one table per measurement and one row
per model and CPU limit.
  python3.12 -I cost_summary.py <repo dir>
Every latency figure is milliseconds at the client (an in-cluster bench pod): arm64 Linux VM on Apple silicon,
with the CPU limit of the guard pod named in the row."""
import json
import os
import re
import sys
from datetime import datetime

root = sys.argv[1]
cost = os.path.join(root, "results", "cost")
out = []
LAB = "arm64 Linux VM on Apple silicon"


def jl(path):
    return [json.loads(l) for l in open(path)] if os.path.exists(path) else []


def secs(a, b):
    f = "%Y-%m-%dT%H:%M:%SZ"
    return (datetime.strptime(b, f) - datetime.strptime(a, f)).total_seconds()


def fmt(s):
    if not (isinstance(s, dict) and "p50" in s):
        return "n/a"
    d = 1 if s["p50"] < 10 else 0
    return f"{s['p50']:.{d}f}/{s['p95']:.{d}f}"


def memparse(raw):
    d = {}
    for part in raw.split(";"):
        m = re.match(r"\s*(\w+):?\s+(\d+)", part)
        if m:
            d[m.group(1)] = int(m.group(2))
    return d


models = [m for m in ("horizon-small", "wolf-defender", "promptguard2-86m")
          if os.path.isdir(os.path.join(cost, m))]
combos = [(m, c) for m in models for c in (2, 1) if os.path.exists(f"{cost}/{m}/direct_cpu{c}.jsonl")]

out.append("# Cost runs in the pod\n")
out.append(f"Every latency figure: {LAB}, guard pod CPU limit as stated in the row, milliseconds measured at an in-cluster "
           "client, concurrency 1 unless stated. Cells show p50/p95. Memory limit 3Gi in every run. The models are the "
           "candidates under test; the tables rank nothing. wolf-defender at CPU limit 1 was measured with the longer plan "
           "(50 requests after 5 warm-up, 3 repeats at every bucket; 3 cold starts from an empty volume); the other rows "
           "use the trimmed plan (30 requests after 3 warm-up).\n")

out.append("## 1. Cold start\n")
out.append("| model | CPU limit | volume | trial | init container s (log) | main start to Ready s | model load ms | first scored request ms (100 tokens) |")
out.append("|---|---|---|---|---|---|---|---|")
for m, c in combos:
    for r in jl(f"{cost}/{m}/cold_cpu{c}.jsonl"):
        p = r["pod"]
        lg = re.sub(r"gated model \S+: snapshot present at \S+", "gated snapshot present in the volume;", r.get("init_log", "")).strip()
        ml = r.get("model_loaded") or {}
        out.append(f"| {m} | {c} | {r.get('volume', 'empty')} | {r['trial']} | {secs(p['init_start'], p['init_end']):.0f} ({lg}) "
                   f"| {secs(p['main_start'], p['ready']):.0f} | {ml.get('load_ms', 'n/a') if isinstance(ml, dict) else 'n/a'} "
                   f"| {r['first'].get('first_ms') if isinstance(r['first'], dict) else 'n/a'} |")

out.append("\n## 2. Latency direct to the shim by input length (p50/p95 ms; repeats separated by ` ; `)\n")
out.append("| model | CPU limit | 20 tokens | 100 | 400 | 1500 | 6000 | requests per cell (after warm-up) | failed |")
out.append("|---|---|---|---|---|---|---|---|---|")
for m, c in combos:
    rows = jl(f"{cost}/{m}/direct_cpu{c}.jsonl")
    cells, fails, ns = [], 0, []
    for b in (20, 100, 400, 1500, 6000):
        rs = sorted([r for r in rows if r["bucket"] == b], key=lambda r: r["rep"])
        cells.append(" ; ".join(fmt(r["summary"]) for r in rs) or "not run")
        fails += sum(r["summary"].get("failed", 0) for r in rs if isinstance(r["summary"], dict))
        if rs:
            ns.append(f"{b}: {rs[0]['n']}")
    out.append(f"| {m} | {c} | {' | '.join(cells)} | {', '.join(ns)} | {fails} |")

out.append("\n## 3. Memory of the guard container (MB)\n")
out.append("| model | CPU limit | point | memory.current | memory.peak | working set (current minus inactive file) | process VmHWM | oom_kill |")
out.append("|---|---|---|---|---|---|---|---|")
for m, c in combos:
    cold = jl(f"{cost}/{m}/cold_cpu{c}.jsonl")
    pts = [("idle after load, before any request", memparse(cold[-1].get("mem_idle_raw", "")))] if cold else []
    for r in jl(f"{cost}/{m}/mem_cpu{c}.jsonl"):
        if "after_bucket" in r:
            pts.append((f"after the {r['after_bucket']}-token bucket", memparse(r["mem_raw"])))
    for name, d in pts:
        out.append(f"| {m} | {c} | {name} | {d.get('cur', 0) / 1e6:.0f} | {d.get('peak', 0) / 1e6:.0f} | "
                   f"{(d.get('cur', 0) - d.get('inactive_file', 0)) / 1e6:.0f} | {d.get('VmHWM', 0) / 1e3:.0f} | {d.get('oom_kill', 'n/a')} |")

out.append("\n## 4. Conversation turns (direct to the shim, benign `requests_*` cells; the frozen cells hold 1, 4 and 18 turns)\n")
out.append("| model | CPU limit | last-user 1 turn | last-user 4 | last-user 18 | all-roles 1 | all-roles 4 | all-roles 18 | requests per cell |")
out.append("|---|---|---|---|---|---|---|---|---|")
for m, c in combos:
    rows = jl(f"{cost}/{m}/turns_cpu{c}.jsonl")
    def cell(ro, t):
        rs = [r for r in rows if r["roles"] == ro and r["turns"] == t]
        return fmt(rs[0]["summary"]) if rs else "not run"
    n = rows[0]["n"] if rows else "n/a"
    out.append(f"| {m} | {c} | {cell('last-user', 1)} | {cell('last-user', 4)} | {cell('last-user', 18)} | {cell('all-roles', 1)} | {cell('all-roles', 4)} | {cell('all-roles', 18)} | {n} |")

out.append("\n## 5. Added latency through the gateway with the echo backend, regex + webhook (p50/p95 ms; repeats separated by ` ; `)\n")
out.append("Regex only and no guards add 0.2 to 0.4 ms at p50 (measured with wolf-defender at CPU limit 1, 3 repeats): raw runs in results/cost/wolf-defender/gateway_cpu1.jsonl; they do not depend on the model.\n")
out.append("| model | CPU limit | 20 tokens | 100 | 400 | 1500 |")
out.append("|---|---|---|---|---|---|")
for m, c in combos:
    rows = [r for r in jl(f"{cost}/{m}/gateway_cpu{c}.jsonl") if r["policy"] == "full"]
    cells = []
    for b in (20, 100, 400, 1500):
        rs = sorted([r for r in rows if r["bucket"] == b], key=lambda r: r["rep"])
        cells.append(" ; ".join(fmt(r["summary"]) for r in rs) or "not run")
    out.append(f"| {m} | {c} | {' | '.join(cells)} |")

out.append("\n## 6. Concurrency 4, 400-token bucket\n")
out.append("| model | CPU limit | p50/p95 ms | throughput requests/s | requests | failed |")
out.append("|---|---|---|---|---|---|")
for m, c in combos:
    for r in jl(f"{cost}/{m}/conc_cpu{c}.jsonl"):
        s = r["summary"]
        out.append(f"| {m} | {c} | {fmt(s)} | {s.get('throughput_rps') if isinstance(s, dict) else 'n/a'} | {s.get('n') if isinstance(s, dict) else 'n/a'} | {s.get('failed') if isinstance(s, dict) else 'n/a'} |")

out.append("\n## 7. The gateway's 10 s webhook deadline: 1,500 and 6,000 tokens through the gateway (3 requests each)\n")
out.append("| model | CPU limit | 1500 tokens: status and ms per request | 6000 tokens: status and ms per request | direct 1500 p50 ms | direct 6000 p50 ms |")
out.append("|---|---|---|---|---|---|")
for m, c in combos:
    pr = {r["bucket"]: r for r in jl(f"{cost}/{m}/probe_cpu{c}.jsonl")}
    dr = {r["bucket"]: r for r in jl(f"{cost}/{m}/direct_cpu{c}.jsonl") if r["rep"] == 1}
    def pc(b):
        r = pr.get(b)
        return ", ".join(f"{x['status']} {x['ms']}" for x in r["requests"]) if r else "not run (see section 2: direct p50)"
    def dc(b):
        r = dr.get(b)
        return f"{r['summary']['p50']:.0f}" if r and isinstance(r["summary"], dict) and "p50" in r["summary"] else "n/a"
    out.append(f"| {m} | {c} | {pc(1500)} | {pc(6000)} | {dc(1500)} | {dc(6000)} |")

out.append("\n## 8. Parity of the shim in the pod against the host harness (50 held-out rows, tolerance 1e-3)\n")
out.append("| model | max abs score difference | verdict flips |")
out.append("|---|---|---|")
for m in models:
    rows = jl(f"{cost}/{m}/parity.jsonl")
    if rows:
        out.append(f"| {m} | {max(r['diff'] for r in rows):.2e} | {sum(r['host_flag'] != r['shim_flag'] for r in rows)} |")
if "horizon-small" in models and not jl(f"{cost}/horizon-small/parity.jsonl"):
    out.append("| horizon-small | 1.07e-06 (phase B, lab/captures/phase-b/parity.jsonl) | 0 |")

out.append("\n## 9. Block durations and host load (load averages over 1, 5 and 15 minutes)\n")
for lg in ("run-log.txt", "run-log2.txt"):
    p = os.path.join(cost, lg)
    if os.path.exists(p):
        for l in open(p):
            if "BLOCK START" in l or "BLOCK END" in l or "host scoring job" in l:
                out.append("- " + l.strip())
open(os.path.join(cost, "summary.md"), "w").write("\n".join(out) + "\n")
print("written", len(out), "lines")
