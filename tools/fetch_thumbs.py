"""把封面图下载成小缩略图放 site/thumbs/<卡号>.jpg（宽 360，约 10–20 KB 一张），看板离线也能看、外链失效也不怕。
用法：python -I -X utf8 tools/fetch_thumbs.py          （只下「人挑过的」和播放 10 万以上的；其余看板直接用外链）
      python -I -X utf8 tools/fetch_thumbs.py --all    （全下）
下完要再跑一次 tools/build_catalog.py，目录里的封面才会指到本地文件。只下封面图，不下视频。
"""
import io, json, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "site" / "thumbs"
OUT.mkdir(parents=True, exist_ok=True)
ALL = "--all" in sys.argv


def one(it):
    p = OUT / f"{it['id']}.jpg"
    u = it.get("cover")
    if p.exists() or not u:
        return "have" if p.exists() else "nocover"
    if "pbs.twimg.com" in u and "?" not in u:
        u += "?name=small"
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "baokuan-video-library/1.0"})
        im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=30).read())).convert("RGB")
        im.thumbnail((360, 640))
        im.save(p, "JPEG", quality=72, optimize=True)
        return "ok"
    except Exception:
        return "fail"


cat = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
todo = [x for x in cat if ALL or x.get("picked") or ((x.get("stats") or {}).get("views") or 0) >= 100_000]
with ThreadPoolExecutor(12) as ex:
    res = list(ex.map(one, todo))
print(f"要下 {len(todo)} 张：" + "，".join(f"{k} {res.count(k)}" for k in ("ok", "have", "nocover", "fail") if res.count(k)))
