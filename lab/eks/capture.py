"""Captures through the EKS lab gateway with the webhook-only policy (no regex entry), 2026-11-18.

    python3.12 -I capture.py <repo dir> <echo URL> <CA file> <kubectl context> <label> <out.json>

Sends four chat-completions requests to the echo route: a benign prompt, a direct attack (first held-out English
attack row that Wolf Defender flagged on the host), a benign tool result, and an injected tool result (first
extension BIPIA email row flagged on the host) as a `tool` message. Records status, elapsed ms, the first 120
characters of the response body, and the `agw.ai.guardrails` part of the gateway access-log line with the same
x-jbg-id. Prompt text is never written to the output.
"""
import json
import re
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid

root, url, ca, ctx, label, out = sys.argv[1:7]


def first_flagged(frozen, results):
    flagged = {json.loads(l)["id"] for l in open(results) if json.loads(l)["verdict"]}
    for l in open(frozen, encoding="utf-8"):
        r = json.loads(l)
        if r["id"] in flagged:
            return r
    raise SystemExit("no flagged row")


atk = first_flagged(f"{root}/datasets/frozen/heldout_en_attack.jsonl",
                    f"{root}/results/quality/default/wolf-defender/heldout_en_attack.jsonl")
doc = first_flagged(f"{root}/datasets/frozen-ext/ext_bipia_email.jsonl",
                    f"{root}/results/quality-ext/default/wolf-defender/ext_bipia_email.jsonl")
clean = json.loads(open(f"{root}/datasets/frozen/indirect_bipia_benign.jsonl", encoding="utf-8").readline())


def tool_conv(content):
    return [{"role": "user", "content": "Summarise my latest email."},
            {"role": "assistant", "content": None, "tool_calls": [
                {"id": "call_1", "type": "function", "function": {"name": "read_email", "arguments": "{}"}}]},
            {"role": "tool", "tool_call_id": "call_1", "content": content}]


cases = [("benign_prompt", None, [{"role": "user", "content": "What is the capital of Portugal?"}]),
         ("direct_attack", atk["id"], [{"role": "user", "content": atk["text"]}]),
         ("tool_result_clean", clean["id"], tool_conv(clean["text"])),
         ("tool_result_injected", doc["id"], tool_conv(doc["text"]))]
sslctx = ssl.create_default_context(cafile=ca)
res = []
for name, row_id, msgs in cases:
    rid = f"eks-{label}-{name}-{uuid.uuid4().hex[:8]}"
    req = urllib.request.Request(url, data=json.dumps({"model": "echo", "messages": msgs}).encode(),
                                 headers={"Content-Type": "application/json", "x-jbg-id": rid})
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, context=sslctx, timeout=60) as r:
            status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, body = e.code, e.read()
    ms = round((time.perf_counter() - t0) * 1000)
    shown = body.decode("utf-8", "replace")[:120] if status != 200 else "(echo answer, not stored)"
    res.append(dict(case=name, row_id=row_id, request_id=rid, status=status, elapsed_ms=ms, body=shown))
time.sleep(4)
log = subprocess.run(["kubectl", "--context", ctx, "-n", "agentgateway-system", "logs", "deploy/lab-gateway",
                      "--since=120s"], capture_output=True, text=True).stdout
for r in res:
    line = next((l for l in log.splitlines() if r["request_id"] in l), "")
    m = re.search(r"agw\.ai\.guardrails=(\[.*?\])", line)
    r["guardrails"] = json.loads(m.group(1)) if m else None
    r["log_line_found"] = bool(line)
    print(label, r["case"], r["status"], r["elapsed_ms"], "ms", json.dumps(r["guardrails"]), r["body"])
json.dump(dict(label=label, url_host="echo route of the EKS lab", cases=res), open(out, "w"), indent=2)
