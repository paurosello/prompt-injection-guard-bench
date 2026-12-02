"""In-cluster latency client for the cost runs (stdlib only; runs in a stock python pod).

  cost_bench.py run   --target shim|gw --inputs FILE --n N --warm W --conc C --out FILE
  cost_bench.py first --inputs FILE

Inputs: JSONL, each row {"text": ...} (one user message) or {"messages": [...]}. Requests cycle through the rows.
  shim: POST /request of the classifier shim directly (body {"body": {"messages": [...]}}), no gateway.
  gw:   POST /v1/chat/completions of the echo route through the gateway cluster listener.
Output JSONL per measured request: {"i", "ms", "status"}; the summary (p50, p95, mean, throughput) goes to stdout.
The first W requests are warm-up and are not written.
"""
import argparse
import http.client
import json
import queue
import threading
import time

SHIM = ("classifier-guard.agentgateway-system.svc.cluster.local", 8000, "/request", {})
GW = ("lab-gateway.agentgateway-system.svc.cluster.local", 80, "/v1/chat/completions",
      {"Host": "echo.jbguard.127.0.0.1.nip.io"})


def body_for(target, row):
    msgs = row["messages"] if row.get("messages") else [{"role": "user", "content": row["text"]}]
    if target == "shim":
        return json.dumps({"body": {"messages": msgs}}).encode()
    return json.dumps({"model": "echo", "messages": msgs}).encode()


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(p / 100 * (len(xs) - 1))))]


def one(conn, path, hdr, body, rid):
    h = {"content-type": "application/json", "x-jbg-id": rid}
    h.update(hdr)
    t0 = time.time()
    conn.request("POST", path, body=body, headers=h)
    r = conn.getresponse()
    r.read()
    return (time.time() - t0) * 1000, r.status


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["run", "first"])
    ap.add_argument("--target", default="shim")
    ap.add_argument("--inputs", required=True)
    ap.add_argument("--n", type=int, default=50)
    ap.add_argument("--warm", type=int, default=5)
    ap.add_argument("--conc", type=int, default=1)
    ap.add_argument("--out")
    a = ap.parse_args()
    rows = [json.loads(l) for l in open(a.inputs) if l.strip()]
    host, port, path, hdr = SHIM if a.target == "shim" else GW
    if a.mode == "first":
        conn = http.client.HTTPConnection(host, port, timeout=300)
        ms, st = one(conn, path, hdr, body_for(a.target, rows[0]), "first")
        print(json.dumps({"first_ms": round(ms, 1), "status": st}))
        return
    bodies = [body_for(a.target, r) for r in rows]
    total = a.warm + a.n
    q = queue.Queue()
    for i in range(total):
        q.put(i)
    results = []
    lock = threading.Lock()
    t_meas = [None]

    def worker():
        conn = http.client.HTTPConnection(host, port, timeout=300)
        while True:
            try:
                i = q.get_nowait()
            except queue.Empty:
                return
            if i == a.warm:   # first measured request of any worker marks the start of the measured window
                with lock:
                    if t_meas[0] is None:
                        t_meas[0] = time.time()
            try:
                ms, st = one(conn, path, hdr, bodies[i % len(bodies)], f"cost-{i}")
            except Exception as e:
                conn = http.client.HTTPConnection(host, port, timeout=300)
                ms, st = None, type(e).__name__
            if i >= a.warm:
                with lock:
                    results.append({"i": i - a.warm, "ms": ms, "status": st})

    threads = [threading.Thread(target=worker) for _ in range(a.conc)]
    t_all = time.time()
    if a.warm == 0:
        t_meas[0] = t_all
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    wall = time.time() - (t_meas[0] or t_all)
    results.sort(key=lambda r: r["i"])
    with open(a.out, "w") as f:
        for r in results:
            f.write(json.dumps(r) + "\n")
    ok = [r["ms"] for r in results if r["status"] == 200 and r["ms"] is not None]
    s = {"n": len(results), "ok": len(ok), "failed": len(results) - len(ok), "conc": a.conc,
         "throughput_rps": round(len(results) / wall, 3) if wall > 0 else None}
    if ok:
        s.update(p50=round(pct(ok, 50), 1), p95=round(pct(ok, 95), 1), mean=round(sum(ok) / len(ok), 1))
    print(json.dumps(s))


if __name__ == "__main__":
    main()
