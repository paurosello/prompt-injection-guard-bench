"""Send one request through the lab gateway and capture what each component shows.

  python3.12 -I case.py <name> <route> <request.json|-> [--trace] [--out DIR] [--id ID]
Captures into DIR/<name>.json: HTTP status, body, elapsed ms, the gateway access-log line and the shim log line
for the request (joined by the x-jbg-id header), the guardrail/webhook metric lines that changed, and with
--trace the span attributes of the trace. The request JSON is read from the file argument ('-' = stdin).
Config by env: JB_CTX (kubectl context, default jbguard), JB_PORT (default 10443), JB_CA (CA file).
"""
import argparse
import json
import os
import re
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.request

CTX = os.environ.get("JB_CTX", "jbguard")
PORT = os.environ.get("JB_PORT", "10443")
CA = os.environ["JB_CA"]  # path to the lab CA certificate
NS = "agentgateway-system"


def kc(*a):
    return subprocess.run(["kubectl", "--context", CTX, *a], capture_output=True, text=True).stdout


def metrics(pod):
    raw = kc("get", "--raw", f"/api/v1/namespaces/{NS}/pods/{pod}:15020/proxy/metrics")
    return {l.rsplit(" ", 1)[0]: l.rsplit(" ", 1)[1] for l in raw.splitlines()
            if l and not l.startswith("#") and re.search(r"guardrail|webhook|policy|outbound", l)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("route")
    ap.add_argument("request")
    ap.add_argument("--trace", action="store_true")
    ap.add_argument("--out", default="captures/phase-b")
    ap.add_argument("--id")
    ap.add_argument("--timeout", type=int, default=120)
    ap.add_argument("--path", default="/v1/chat/completions")
    a = ap.parse_args()
    rid = a.id or a.name
    body = sys.stdin.read() if a.request == "-" else open(a.request).read()
    pod = kc("-n", NS, "get", "pod", "-l", "gateway.networking.k8s.io/gateway-name=lab-gateway",
             "-o", "jsonpath={.items[0].metadata.name}")
    before = metrics(pod)
    echo_before = len(kc("-n", NS, "logs", "deploy/echo").splitlines())
    ctx = ssl.create_default_context(cafile=CA)
    req = urllib.request.Request(f"https://{a.route}.jbguard.127.0.0.1.nip.io:{PORT}{a.path}",
                                 data=body.encode(), method="POST",
                                 headers={"content-type": "application/json", "x-jbg-id": rid})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=a.timeout) as r:
            status, text = r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        status, text = e.code, e.read().decode()
    except Exception as e:  # timeout etc.
        status, text = None, f"{type(e).__name__}: {e}"
    elapsed = round((time.time() - t0) * 1000)
    time.sleep(1.5)
    after = metrics(pod)
    since = f"--since={int(time.time() - t0) + 20}s"
    gw = [l for l in kc("-n", NS, "logs", pod, since).splitlines() if f'jbg_id="{rid}"' in l]
    shim = [l for l in kc("-n", NS, "logs", "deploy/classifier-guard", "-c", "guard", since).splitlines() if f'"id":"{rid}"' in l]
    echo_lines = len(kc("-n", NS, "logs", "deploy/echo").splitlines()) - echo_before   # requests that reached the backend
    out = {"name": a.name, "route": a.route, "http_status": status, "body": text, "elapsed_ms": elapsed,
           "backend_requests": echo_lines,
           "gateway_log": gw, "shim_log": shim,
           "metrics_changed": {k: [before.get(k), v] for k, v in after.items() if before.get(k) != v}}
    if a.trace and gw:
        m = re.search(r"trace\.id=([0-9a-f]+)", gw[-1])
        for _ in range(8):
            raw = kc("get", "--raw", f"/api/v1/namespaces/observability/services/tempo:3200/proxy/api/traces/{m.group(1)}")
            try:
                tr = json.loads(raw)
                break
            except Exception:
                time.sleep(2)
        else:
            tr = None
        if tr:
            out["spans"] = [{"name": s["name"], "status": s.get("status"),
                             "attrs": {x["key"]: next(iter(x["value"].values())) for x in s.get("attributes", [])
                                       if re.search(r"guard|error|status|outbound|webhook", x["key"])}}
                            for b in tr["batches"] for ss in b["scopeSpans"] for s in ss["spans"]]
    os.makedirs(a.out, exist_ok=True)
    json.dump(out, open(os.path.join(a.out, a.name + ".json"), "w"), indent=1)
    g = re.search(r"agw\.ai\.guardrails=(\[.*?\])( error=| duration=| reason=)", gw[-1]) if gw else None
    print(json.dumps({"case": a.name, "status": status, "ms": elapsed, "body": text[:90],
                      "guardrails": g.group(1) if g else None, "shim": bool(shim),
                      "metrics": list(out["metrics_changed"].items())[:4]}))


if __name__ == "__main__":
    main()
