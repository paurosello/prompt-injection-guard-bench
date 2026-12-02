"""Echo backend: an OpenAI-compatible /v1/chat/completions that answers with the
content of the LAST message it received, so the caller sees what reached the
"model". Python standard library only. Each request logs the roles it received."""
import json
import socket
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def text_of(content):
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(p.get("text", "") for p in content if isinstance(p, dict))
    return json.dumps(content)


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    wbufsize = 65536   # headers and body leave in one write (avoids a Nagle / delayed-ACK stall of ~40 ms)

    def log_message(self, fmt, *args):
        pass

    def setup(self):
        super().setup()
        self._quickack()

    def handle_one_request(self):
        super().handle_one_request()
        self._quickack()

    def _quickack(self):
        # ACK the next incoming segment at once: a client that writes headers and body separately (Nagle)
        # otherwise waits for the delayed ACK (~40 ms) on a reused connection. Linux only, not permanent.
        try:
            self.connection.setsockopt(socket.IPPROTO_TCP, socket.TCP_QUICKACK, 1)
        except (AttributeError, OSError):
            pass

    def _send(self, code, body):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        self.wfile.flush()

    def do_GET(self):
        self._send(200, {"ok": True})

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length", "0")))
        try:
            req = json.loads(raw)
            msgs = req.get("messages") or []
        except Exception as e:
            self._send(400, {"error": str(e)})
            return
        last = text_of(msgs[-1].get("content")) if msgs else ""
        roles = [m.get("role") for m in msgs]
        print(json.dumps({"path": self.path, "roles": roles, "last_len": len(last)}), flush=True)
        n = max(1, len(last) // 4)
        self._send(200, {
            "id": "echo",
            "object": "chat.completion",
            "created": int(time.time()),
            "model": req.get("model", "echo"),
            "choices": [{"index": 0, "finish_reason": "stop",
                         "message": {"role": "assistant", "content": last}}],
            "usage": {"prompt_tokens": n, "completion_tokens": n, "total_tokens": 2 * n},
        })


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
