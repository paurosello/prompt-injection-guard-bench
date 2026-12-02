"""Guardrail webhook around classify.py (agentgateway prompt guard, POST /request and /response).

Stdlib only apart from what classify.py imports. Never logs or stores message content.
Env: GUARD_MODEL (key of models.yaml, default horizon-small), GUARD_ROLES (last-user), GUARD_LONG (sliding),
PORT (8000). Test hooks, all off by default: GUARD_DELAY_MS, GUARD_FAIL=1 (HTTP 500 on /request),
GUARD_LOG_STRUCT=1 (also log the request body's shape with every string replaced by its length).
Pass:   {"action": {}}
Reject: {"action": {"status_code": 403, "body": ..., "reason": ...}, "score": ..., ...}  (extras outside action)
"""
import json
import os
import socket
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import classify

MODEL_KEY = os.environ.get("GUARD_MODEL", "horizon-small")
ROLES = os.environ.get("GUARD_ROLES", "last-user")
LONG = os.environ.get("GUARD_LONG", "sliding")
DELAY_MS = int(os.environ.get("GUARD_DELAY_MS", "0"))
FAIL = os.environ.get("GUARD_FAIL") == "1"
LOG_STRUCT = os.environ.get("GUARD_LOG_STRUCT") == "1"
ID_HEADER = "x-jbg-id"

MODEL = None
READY = False
LOCK = threading.Lock()   # one forward pass at a time: the CPU limit is the budget


def load_model(key):
    """Keys of models-gated.yaml (gated checkpoints, copied into the volume, no token) load through
    classify_gated; every other key loads through classify exactly as before."""
    here = os.path.dirname(os.path.abspath(__file__))
    gated = os.path.join(here, "models-gated.yaml")
    if os.path.exists(gated):
        import yaml
        if key in yaml.safe_load(open(gated))["models"]:
            import classify_gated
            return classify_gated.load(key)
    return classify.load(key)


def log(**kw):
    kw["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime()) + f".{int(time.time() * 1000) % 1000:03d}Z"
    print(json.dumps(kw, separators=(",", ":")), flush=True)


def shape(x):
    """Same JSON with every string replaced by its length (no content)."""
    if isinstance(x, str):
        return len(x)
    if isinstance(x, list):
        return [shape(i) for i in x]
    if isinstance(x, dict):
        return {k: shape(v) for k, v in x.items()}
    return x


def messages_of(doc):
    body = doc.get("body", doc)
    if isinstance(body, dict):
        body = body.get("messages", [])
    return body


def received(messages):
    out = []
    for i, m in enumerate(messages):
        c = m.get("content")
        out.append({"index": i, "role": m.get("role"),
                    "kind": "str" if isinstance(c, str) else "list" if isinstance(c, list) else type(c).__name__,
                    "chars": len(c) if isinstance(c, str) else sum(len(p.get("text", "")) for p in c if isinstance(p, dict)) if isinstance(c, list) else 0})
    return out


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    wbufsize = 65536   # headers and body leave in one write

    def log_message(self, fmt, *args):
        pass

    def setup(self):
        super().setup()
        self._quickack()

    def handle_one_request(self):
        super().handle_one_request()
        self._quickack()

    def _quickack(self):
        # ACK the next segment at once. A client that writes headers and body separately (Nagle) otherwise
        # waits ~40 ms for the delayed ACK on a reused connection. Linux only, not permanent.
        try:
            self.connection.setsockopt(socket.IPPROTO_TCP, socket.TCP_QUICKACK, 1)
        except (AttributeError, OSError):
            pass

    def send_json(self, code, obj):
        data = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        self.wfile.flush()

    def do_GET(self):
        if self.path == "/healthz":
            self.send_json(200 if READY else 503, {"ready": READY, "model": MODEL_KEY})
        else:
            self.send_json(404, {})

    def do_POST(self):
        t0 = time.time()
        raw = self.rfile.read(int(self.headers.get("Content-Length", "0")))
        rid = self.headers.get(ID_HEADER)
        if self.path == "/response":
            self.send_json(200, {"action": {}})
            log(id=rid, path="/response", verdict="pass", ms=round((time.time() - t0) * 1000, 1))
            return
        if self.path != "/request":
            self.send_json(404, {})
            return
        try:
            if DELAY_MS:
                time.sleep(DELAY_MS / 1000)
            if FAIL:
                raise RuntimeError("GUARD_FAIL=1")
            doc = json.loads(raw)
            msgs = messages_of(doc)
            if LOG_STRUCT:
                log(id=rid, path="/request", struct=shape(doc), headers=sorted(k.lower() for k in self.headers.keys()))
            t1 = time.time()
            with LOCK:
                r = classify.verdict_request(MODEL, msgs, roles=ROLES, long=LONG)
            ms = (time.time() - t1) * 1000
        except Exception as e:
            log(id=rid, path="/request", error=type(e).__name__ + ": " + str(e)[:200],
                ms=round((time.time() - t0) * 1000, 1))
            self.send_json(500, {"error": type(e).__name__})
            return
        verdict = "reject" if r["flagged"] else "pass"
        log(id=rid, path="/request", model=MODEL_KEY, received=received(msgs), scored=r["by_message"],
            score=round(r["score"], 6), verdict=verdict, ms=round(ms, 1), total_ms=round((time.time() - t0) * 1000, 1))
        if r["flagged"]:
            self.send_json(200, {"action": {"status_code": 403,
                                            "body": "Request blocked: the prompt-injection classifier flagged this request.",
                                            "reason": f"classifier {MODEL_KEY} score {r['score']:.4f}"},
                                 "score": r["score"], "model": MODEL_KEY})
        else:
            self.send_json(200, {"action": {}, "score": r["score"], "model": MODEL_KEY})


def main():
    global MODEL, READY
    t0 = time.time()
    MODEL = load_model(MODEL_KEY)
    log(event="model_loaded", model=MODEL_KEY, revision=MODEL.revision, load_ms=round((time.time() - t0) * 1000),
        roles=ROLES, long=LONG, delay_ms=DELAY_MS, fail=FAIL, torch_threads=classify.torch.get_num_threads())
    READY = True
    ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT", "8000"))), Handler).serve_forever()


if __name__ == "__main__":
    main()
