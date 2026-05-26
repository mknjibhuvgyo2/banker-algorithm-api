import argparse
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


DEMO = {
    "max": [[5, 3, 2], [3, 2, 2], [6, 1, 3], [2, 2, 2]],
    "allocation": [[1, 0, 1], [1, 1, 0], [2, 0, 1], [1, 1, 1]],
    "available": [2, 2, 2],
}


def leq(a, b):
    return all(x <= y for x, y in zip(a, b))


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def need(maximum, allocation):
    return [[maximum[i][j] - allocation[i][j] for j in range(len(maximum[0]))] for i in range(len(maximum))]


def check(data):
    n = need(data["max"], data["allocation"])
    work = data["available"][:]
    finish = [False] * len(n)
    sequence = []
    trace = []
    while True:
        picked = -1
        for i, row in enumerate(n):
            if not finish[i] and leq(row, work):
                picked = i
                break
        if picked < 0:
            break
        trace.append({"process": f"P{picked}", "work_before": work[:], "need": n[picked]})
        work = add(work, data["allocation"][picked])
        finish[picked] = True
        sequence.append(f"P{picked}")
    blocked = [f"P{i}" for i, done in enumerate(finish) if not done]
    return {
        "safe": all(finish),
        "sequence": sequence,
        "blocked": blocked,
        "need": n,
        "trace": trace,
        "ai_summary": "Use trace to ask the model to explain why each selected process can run.",
    }


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body):
        payload = json.dumps(body, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        if self.path == "/demo":
            self._send(200, check(DEMO))
        else:
            self._send(404, {"error": "use GET /demo or POST /check"})

    def do_POST(self):
        if self.path != "/check":
            self._send(404, {"error": "use POST /check"})
            return
        length = int(self.headers.get("Content-Length", "0"))
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            self._send(200, check(data))
        except Exception as exc:
            self._send(400, {"error": str(exc)})


def main():
    parser = argparse.ArgumentParser(description="Banker algorithm HTTP demo")
    parser.add_argument("--demo", action="store_true", help="print demo result and exit")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    if args.demo:
        print(json.dumps(check(DEMO), ensure_ascii=False, indent=2))
        return
    server = HTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Serving at http://127.0.0.1:{args.port}")
    print("Try: http://127.0.0.1:%d/demo" % args.port)
    server.serve_forever()


if __name__ == "__main__":
    main()
