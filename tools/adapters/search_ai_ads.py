"""按关键词在 YouTube 和 B站 搜「AI 做的广告 / 宣传片」，留播放高的 → raw/search-ai-ads/items.json
用法：python -I -X utf8 tools/adapters/search_ai_ads.py
用 yt-dlp 的 ytsearch / bilisearch 取搜索结果元数据（不下载视频），B站 的数据再用公开接口补。
筛法（都是按标题机器筛的，没人看过片）：标题里要同时有「AI 类词」和「广告 / 宣传片类词」，且不能有教程类词；
YouTube 播放 ≥ 2 万、B站 ≥ 3 万；时长 8 秒–6 分钟。ai_made 一律记「部分AI」＝标题自称用了 AI，没人核过。
加关键词改下面的 QUERIES 重跑。
"""
import json, re, subprocess, datetime, urllib.request, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "raw" / "search-ai-ads"
TODAY = datetime.date.today().isoformat()
YT_Q = ["AI commercial made with Veo 3", "AI generated commercial", "AI spec ad", "AI commercial Sora", "Kling AI commercial",
        "Runway Gen-4 commercial", "Seedance AI commercial", "AI brand film", "AI generated ad campaign", "AI fashion film",
        "AI car commercial", "AI perfume commercial", "AI product commercial", "AI beer commercial spec", "AI Nike spec ad",
        "AI luxury commercial", "AI food commercial", "Higgsfield AI commercial", "Midjourney Runway commercial", "AI ad Veo 3 brand",
        "AI trailer brand film made with AI", "AI watch commercial", "AI sneaker commercial", "AI cosmetics commercial", "AI tourism promo film"]
BL_Q = ["AI广告片", "AIGC广告", "AI宣传片", "AIGC宣传片", "AI品牌片", "可灵 广告片", "即梦 广告片", "Seedance 广告", "AI 产品广告 TVC",
        "AIGC 文旅宣传片", "AI 汽车广告", "AI 概念广告", "Sora 广告片", "Veo3 广告", "AI 美妆广告", "AI 城市宣传片", "AIGC 品牌短片", "AI 制作 TVC"]
AIW = re.compile(r"\bai\b|a\.i\.|aigc|sora|veo|kling|可灵|即梦|seedance|runway|midjourney|higgsfield|hailuo|海螺|luma|pika|vidu|生成式|人工智能", re.I)
ADW = re.compile(r"commercial|spec ad|\bads?\b|brand film|campaign|promo|tvc|广告|宣传片|品牌片|品牌短片|概念片|形象片", re.I)
BAD = re.compile(r"how to|tutorial|guide|course|step[- ]by[- ]step|prompt|tips|review|explained|reaction|make money|\$\d|workflow|"
                 r"教程|教学|怎么做|如何|保姆|课程|提示词|变现|赚钱|工作流|测评|解析|拆解|复盘|干货|手把手|接单|报价", re.I)
INDW = [("汽车出行", r"car|bmw|audi|porsche|tesla|mercedes|汽车|车"), ("服饰运动", r"nike|adidas|sneaker|fashion|shoe|服饰|运动|鞋"),
        ("美妆个护", r"perfume|cosmetic|beauty|skincare|香水|美妆|护肤"), ("食品饮料", r"beer|coke|coca|food|drink|coffee|burger|饮料|食品|啤酒|咖啡|茶|酒"),
        ("消费电子", r"iphone|phone|watch|headphone|手机|耳机|手表"), ("文旅地产", r"tourism|travel|city|文旅|城市|旅游"),
        ("游戏娱乐", r"game|trailer|游戏"), ("家居家电", r"ikea|家居|家电")]


def industry(t):
    return next((n for n, rx in INDW if re.search(rx, t, re.I)), "其他")


def ok(title, dur):
    return bool(title and AIW.search(title) and ADW.search(title) and not BAD.search(title) and 8 <= (dur or 0) <= 360)


def run(q):
    r = subprocess.run(["yt-dlp", q, "--flat-playlist", "-J"], capture_output=True, timeout=300)
    try:
        return [e for e in json.loads(r.stdout.decode("utf-8", "replace")).get("entries") or [] if e and e.get("id")]
    except Exception:
        return []


def bili_view(aid):
    req = urllib.request.Request(f"https://api.bilibili.com/x/web-interface/view?aid={aid}",
                                 headers={"User-Agent": "baokuan-video-library/1.0"})
    try:
        j = json.loads(urllib.request.urlopen(req, timeout=30).read())
        return j["data"] if j.get("code") == 0 else None
    except Exception:
        return None


items, seen, notes = [], set(), []
for q in YT_Q:
    es = run(f"ytsearch40:{q}")
    n = 0
    for e in es:
        if e["id"] in seen or not ok(e.get("title"), e.get("duration")) or (e.get("view_count") or 0) < 20_000:
            continue
        seen.add(e["id"])
        n += 1
        items.append({"title": e["title"], "url": f"https://www.youtube.com/watch?v={e['id']}", "brand": e.get("channel") or "",
                      "maker": e.get("channel"), "industry": industry(e["title"]), "kind": "AI制作短片", "ai_made": "部分AI",
                      "duration_s": e.get("duration"), "stats": {"views": e["view_count"], "collected_at": TODAY},
                      "cover": f"https://i.ytimg.com/vi/{e['id']}/hqdefault.jpg", "tags": ["标题自称AI制作", "概念广告"],
                      "why_cn": f"（机器写的）YouTube 搜「{q}」搜到，{e['view_count']:,} 次播放；标题自称 AI 制作，多为创作者自己做的概念广告，没人核过。",
                      "why_auto": True, "region": "海外", "lang": "en", "ext_id": e["id"]})
    notes.append(f"- YouTube「{q}」：搜到 {len(es)} 条，留 {n} 条")
    print("yt", q, len(es), n)
for q in BL_Q:
    es = run(f"bilisearch30:{q}")
    n = 0
    for e in es:
        m = re.search(r"/video/av(\d+)", e.get("url") or "")
        if not m or ("bl" + m.group(1)) in seen:
            continue
        seen.add("bl" + m.group(1))
        d = bili_view(m.group(1))
        time.sleep(0.4)
        if not d or not ok(d["title"], d["duration"]) or d["stat"]["view"] < 30_000:
            continue
        n += 1
        s = d["stat"]
        items.append({"title": d["title"], "url": f"https://www.bilibili.com/video/{d['bvid']}", "brand": d["owner"]["name"],
                      "maker": d["owner"]["name"], "industry": industry(d["title"]), "kind": "AI制作短片", "ai_made": "部分AI",
                      "duration_s": d["duration"], "published": datetime.datetime.fromtimestamp(d["pubdate"]).strftime("%Y-%m-%d"),
                      "stats": {"views": s["view"], "likes": s["like"], "comments": s["reply"], "shares": s["share"],
                                "saves": s["favorite"], "collected_at": TODAY},
                      "cover": d["pic"].replace("http://", "https://"), "tags": ["标题自称AI制作"],
                      "why_cn": f"（机器写的）B站搜「{q}」搜到，{s['view']:,} 次播放、{s['like']:,} 赞；标题自称 AI 制作，没人核过。",
                      "why_auto": True, "region": "国内", "lang": "zh", "ext_id": d["bvid"], "text": (d.get("desc") or "")[:300]})
    notes.append(f"- B站「{q}」：搜到 {len(es)} 条，留 {n} 条")
    print("bl", q, len(es), n)
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "items.json").write_text(json.dumps(items, ensure_ascii=False, indent=0), encoding="utf-8")
(OUT / "NOTE.md").write_text(
    f"# 关键词搜到的 AI 广告 / 宣传片（YouTube + B站）\n\n- 采集日期：{TODAY}，共 {len(items)} 条\n"
    "- 怎么采的：yt-dlp 的 ytsearch40 / bilisearch30 取搜索结果元数据，B站数据用公开接口 x/web-interface/view 补；不下载视频\n"
    "- 筛法：标题同时含 AI 类词和广告 / 宣传片类词、不含教程类词；YouTube 播放 ≥ 2 万、B站 ≥ 3 万；8 秒–6 分钟\n"
    "- 注意：全是按标题机器筛的，没人看过片；「部分AI」只表示标题自称用了 AI；YouTube 的没有发布日期和点赞（搜索结果不给），跑 tools/enrich.py search-ai-ads 可以补\n\n"
    "## 逐个关键词\n\n" + "\n".join(notes) + "\n", encoding="utf-8")
print("共", len(items))
