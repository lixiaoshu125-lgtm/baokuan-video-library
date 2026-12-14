"""打开看板：在本仓库根目录起一个只给本机看的网页服务，浏览器开 http://127.0.0.1:8772/site/index.html
用法：python -I -X utf8 tools/serve.py          （加 --no-open 不自动开浏览器）
本机看板在挑片墙 / 找相似里点「选这条」→「记下」，会 POST 到 /api/pick，追加一行到 picks/挑选记录.jsonl（不进 git、不上网站）。
"""
import functools, http.server, importlib.util, json, sys, webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PORT = 8772
spec = importlib.util.spec_from_file_location("similar", ROOT / "tools" / "similar.py")
sim = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sim)


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/api/pick":
            return self.send_error(404)
        try:
            n = int(self.headers.get("Content-Length") or 0)
            body = json.loads(self.rfile.read(min(n, 200_000)).decode("utf-8"))
            row = sim.record_pick(body.get("project", "").strip(), body.get("candidates"), body.get("chosen"),
                                  user_words=body.get("user_words", ""), rejected=body.get("rejected"),
                                  direction=body.get("direction", ""), note=body.get("note", ""), by=body.get("by", "看板"))
            data, code = json.dumps({"ok": True, "row": row}, ensure_ascii=False).encode("utf-8"), 200
        except Exception as e:
            data, code = json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False).encode("utf-8"), 400
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


handler = functools.partial(Handler, directory=str(ROOT))
print(f"看板：http://127.0.0.1:{PORT}/site/index.html  （Ctrl+C 停）")
if "--no-open" not in sys.argv:
    try:
        webbrowser.open(f"http://127.0.0.1:{PORT}/site/index.html")
    except Exception:
        pass
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler).serve_forever()
