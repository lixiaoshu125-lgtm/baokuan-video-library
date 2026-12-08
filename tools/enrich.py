"""给 raw/*/items.json 里的 YouTube / B站 链接补播放、点赞、时长、发布日期、封面，并验证链接还在。
用法：python -I -X utf8 tools/enrich.py            （只补缺的）
      python -I -X utf8 tools/enrich.py --refresh  （全部重取，更新热度数据）
结果缓存在 raw/_cache/（不进仓库），同时直接写回各 items.json：
  YouTube 连续取几百条详情后会要求登录验证（防机器人）：不绕，这时结果里是 fail，过几小时重跑就行，已取到的有缓存。
  链接打不开的条目标 "dead": true（build_catalog.py 会跳过并报数）。
launchlab、mcpads、yt-official 自带数据，不处理。只取元数据，不下载视频。
"""
import json, re, subprocess, sys, datetime, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw"
CACHE = RAW / "_cache"
SKIP = {"launchlab", "mcpads", "yt-official", "_cache", "_x"}
TODAY = datetime.date.today().isoformat()
REFRESH = "--refresh" in sys.argv
YT = re.compile(r"(?:youtube\.com/(?:watch\?(?:.*&)?v=|shorts/|embed/)|youtu\.be/)([\w-]{11})")
BV = re.compile(r"bilibili\.com/video/(BV[\w]+)")


def cached(kind, key, fn):
    p = CACHE / kind / f"{key}.json"
    if p.exists() and not REFRESH:
        return json.loads(p.read_text(encoding="utf-8"))
    d = fn()
    if not d.get("ok") and not d.get("gone"):
        return d  # 临时失败（限流、要登录验证）不进缓存，下次重跑再试
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    return d


def yt(vid):
    def fn():
        r = subprocess.run(["yt-dlp", "-J", "--skip-download", "--no-playlist", f"https://www.youtube.com/watch?v={vid}"],
                           capture_output=True, timeout=180)
        try:
            j = json.loads(r.stdout.decode("utf-8", "replace"))
            if not isinstance(j, dict):
                raise ValueError
        except Exception:
            err = r.stderr.decode("utf-8", "replace")[-300:]
            gone = bool(re.search(r"unavailable|private|removed|terminated|not available|does not exist", err, re.I))
            return {"ok": False, "gone": gone, "err": err, "at": TODAY}
        ud = j.get("upload_date") or ""
        return {"ok": True, "title": j.get("title"), "channel": j.get("channel"), "views": j.get("view_count"),
                "likes": j.get("like_count"), "comments": j.get("comment_count"), "duration": j.get("duration"),
                "date": f"{ud[:4]}-{ud[4:6]}-{ud[6:]}" if len(ud) == 8 else None,
                "cover": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", "at": TODAY}
    return cached("yt", vid, fn)


def bili(bv):
    def fn():
        req = urllib.request.Request(f"https://api.bilibili.com/x/web-interface/view?bvid={bv}",
                                     headers={"User-Agent": "baokuan-video-library/1.0"})
        try:
            j = json.loads(urllib.request.urlopen(req, timeout=30).read())
        except Exception as e:
            return {"ok": False, "gone": False, "err": str(e), "at": TODAY}
        if j.get("code") != 0:
            return {"ok": False, "gone": j.get("code") in (-404, 62002, 62004), "err": str(j.get("message")), "at": TODAY}
        d, s = j["data"], j["data"]["stat"]
        return {"ok": True, "title": d["title"], "channel": d["owner"]["name"], "views": s["view"], "likes": s["like"],
                "comments": s["reply"], "shares": s["share"], "saves": s["favorite"], "duration": d["duration"],
                "date": datetime.datetime.fromtimestamp(d["pubdate"]).strftime("%Y-%m-%d"),
                "cover": d["pic"].replace("http://", "https://"), "at": TODAY}
    return cached("bili", bv, fn)


def one(it):
    u = it.get("url") or ""
    m, b = YT.search(u), BV.search(u)
    if not (m or b):
        return "skip"
    if not REFRESH and (it.get("stats") or {}).get("views") and it.get("cover") and it.get("duration_s") and it.get("published"):
        return "have"
    if m and not it.get("cover"):
        it["cover"] = f"https://i.ytimg.com/vi/{m.group(1)}/hqdefault.jpg"
    d = yt(m.group(1)) if m else bili(b.group(1))
    if not d.get("ok"):
        if d.get("gone"):
            it["dead"] = True
            return "dead"
        return "fail"
    it.pop("dead", None)
    st = it.setdefault("stats", {})
    for k in ("views", "likes", "comments", "shares", "saves"):
        if d.get(k) is not None:
            st[k] = d[k]
    st["collected_at"] = d["at"]
    it["duration_s"] = d.get("duration") or it.get("duration_s")
    it["published"] = d.get("date") or it.get("published")
    it["cover"] = d.get("cover") or it.get("cover")
    it["platform_title"] = d.get("title")
    it["channel"] = d.get("channel")
    return "ok"


if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    for f in sorted(RAW.glob("*/items.json")):
        key = f.parent.name
        if key in SKIP or (only and key not in only):
            continue
        try:
            items = json.loads(f.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"{key}: items.json 读不了（{e}）")
            continue
        def safe(it):
            try:
                return one(it)
            except Exception:
                return "fail"
        with ThreadPoolExecutor(4) as ex:
            res = list(ex.map(safe, items))
        f.write_text(json.dumps(items, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{key}: " + "，".join(f"{k} {res.count(k)}" for k in ("ok", "have", "skip", "dead", "fail") if res.count(k)))
