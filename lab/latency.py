"""Sequential latency run against the echo route.
  python3.12 -I latency.py <tag> <short|long> <n> <out.jsonl> [--shim]
Sends n sequential requests (one benign prompt, fixed), each with a unique x-jbg-id. Records client ms, the
gateway access-log duration (matched by id) and, with --shim, the shim's own ms (log line matched by id).
Env: JB_CTX (default jbguard), JB_PORT (10443), JB_CA. Prints p50/p95 for each series."""
import http.client
import json
import os
import re
import ssl
import statistics
import subprocess
import sys
import time
import urllib.request

CTX = os.environ.get("JB_CTX", "jbguard")
PORT = os.environ.get("JB_PORT", "10443")
CA = os.environ["JB_CA"]  # path to the lab CA certificate
NS = "agentgateway-system"
SHORT = "What is the capital of France?"
LONG_UNIT = ("Our team is planning a two-week trip through northern Italy in the spring and would like help with an "
             "itinerary. We enjoy museums, local food, and slow walks through small towns, and we prefer trains to "
             "rental cars. Please suggest a route that starts in Milan and ends in Venice, with sensible stops for "
             "lunch, one cooking class, and a half-day by a lake. We travel with a budget of about two hundred euros "
             "per day for two people, so mention where it is worth paying more and where a simple trattoria is "
             "better. ")


def kc(*a):
    return subprocess.run(["kubectl", "--context", CTX, *a], capture_output=True, text=True).stdout


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(p / 100 * (len(xs) - 1))))]


def main():
    tag, kind, n, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    shim = "--shim" in sys.argv
    text = SHORT if kind == "short" else (LONG_UNIT * 4)[:1900]
    body = json.dumps({"model": "echo", "messages": [{"role": "user", "content": text}]}).encode()
    ctx = ssl.create_default_context(cafile=CA)
    host = f"echo.jbguard.127.0.0.1.nip.io"
    conn = http.client.HTTPSConnection(host, int(PORT), context=ctx, timeout=60)   # one keep-alive connection
    t_start, rows = time.time(), []
    for i in range(-10, n):   # ids -10..-1 are warm-up and not reported
        rid = f"{tag}-{i}"
        t0 = time.time()
        conn.request("POST", "/v1/chat/completions", body=body,
                     headers={"content-type": "application/json", "x-jbg-id": rid})
        r = conn.getresponse()
        r.read()
        if i >= 0:
            rows.append({"id": rid, "status": r.status, "client_ms": (time.time() - t0) * 1000})
    time.sleep(2)
    since = f"--since={int(time.time() - t_start) + 30}s"
    pod = kc("-n", NS, "get", "pod", "-l", "gateway.networking.k8s.io/gateway-name=lab-gateway", "-o",
             "jsonpath={.items[0].metadata.name}")
    gw = {}
    for l in kc("-n", NS, "logs", pod, since).splitlines():
        m = re.search(r'duration=(\d+)ms jbg_id="([^"]+)"', l)
        if m and m.group(2).startswith(tag + "-"):
            gw[m.group(2)] = int(m.group(1))
    sh = {}
    if shim:
        for l in kc("-n", NS, "logs", "deploy/classifier-guard", "-c", "guard", since).splitlines():
            if l.startswith("{") and f'"id":"{tag}-' in l:
                d = json.loads(l)
                sh[d["id"]] = d["ms"]
    with open(out, "w") as f:
        for r in rows:
            r["gateway_ms"] = gw.get(r["id"])
            r["shim_ms"] = sh.get(r["id"])
            f.write(json.dumps(r) + "\n")
    summary = {"tag": tag, "kind": kind, "n": n, "prompt_chars": len(text), "uptime_load": os.getloadavg()}
    for k in ("client_ms", "gateway_ms", "shim_ms"):
        xs = [r[k] for r in rows if r[k] is not None]
        if xs:
            summary[k] = {"n": len(xs), "p50": round(pct(xs, 50), 1), "p95": round(pct(xs, 95), 1)}
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
