"""品牌官方 YouTube 频道里播放最高的短片 → raw/yt-official/items.json
用法：python -I -X utf8 tools/adapters/youtube_channels.py                     （全部频道重取，会整份重写 items.json）
      python -I -X utf8 tools/adapters/youtube_channels.py --only ElevenLabs,SlackHQ  （只取这几个频道，并进现有 items.json，别的频道不动；NOTE.md 末尾追加一段）
用 yt-dlp 只取列表元数据（标题、播放、时长、大概日期、封面），不下载视频。频道清单在 youtube_channels.json。
片种是按标题关键词猜的（Introducing / Meet → 产品发布片 等），看点是机器写的，why_auto=true。
"""
import json, re, subprocess, datetime, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "raw" / "yt-official"
cfg = json.loads((Path(__file__).parent / "youtube_channels.json").read_text(encoding="utf-8"))
TODAY = datetime.date.today().isoformat()
SOFT = {"AI与软件", "金融", "教育", "电商零售"}


def kind_of(title, industry):
    t = title.lower()
    if re.search(r"introducing|meet |announc|launch|reveal|unveil|the new |say hello|is here|发布", t):
        return "产品发布片"
    if re.search(r"how to|tutorial|demo|walkthrough|tips|guide|in action|with .* in", t):
        return "功能演示"
    if re.search(r"commercial|\bad\b|tvc|super bowl|big game|campaign", t):
        return "电视广告"
    return "功能演示" if industry in SOFT and re.search(r"feature|update|new in|what'?s new", t) else "品牌片"


ONLY = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
items, notes = [], []
for handle, brand, industry in cfg["channels"]:
    if ONLY and handle not in ONLY:
        continue
    url = f"https://www.youtube.com/@{handle}/videos"
    try:
        r = subprocess.run(["yt-dlp", "--flat-playlist", "--playlist-end", "600", "--extractor-args",
                            "youtubetab:approximate_date", "-J", url], capture_output=True, timeout=600)
        d = json.loads(r.stdout.decode("utf-8", "replace"))
        if not isinstance(d, dict):
            raise ValueError("空结果")
    except Exception as e:
        notes.append(f"- @{handle}（{brand}）：没取到（{type(e).__name__}），多半是频道名写错了")
        print("x", handle)
        continue
    es = [e for e in d.get("entries") or [] if e and e.get("view_count") and 10 <= (e.get("duration") or 0) <= 300]
    es.sort(key=lambda e: -e["view_count"])
    for rank, e in enumerate(es[:cfg["top"]], 1):
        ts = e.get("timestamp")
        items.append({
            "title": e["title"], "url": f"https://www.youtube.com/watch?v={e['id']}", "page_url": url,
            "brand": brand, "industry": industry, "kind": kind_of(e["title"], industry), "ai_made": "不确定",
            "duration_s": e.get("duration"),
            "published": datetime.datetime.fromtimestamp(ts, datetime.UTC).strftime("%Y-%m-%d") if ts else None,
            "published_approx": True,
            "stats": {"views": e["view_count"], "collected_at": TODAY},
            "cover": f"https://i.ytimg.com/vi/{e['id']}/hqdefault.jpg", "tags": ["官方频道"],
            "why_cn": f"（机器写的）{brand} 官方 YouTube 频道近 600 条里播放第 {rank} 高的短片（{e['view_count']:,} 次）。播放高可能含广告投放，不等于自然爆款。",
            "why_auto": True, "region": "海外", "lang": "en", "ext_id": e["id"],
        })
    notes.append(f"- @{handle}（{brand}）：频道近 {len(d.get('entries') or [])} 条，10 秒–5 分钟的 {len(es)} 条，收前 {min(len(es), cfg['top'])} 条")
    print(handle, len(es))

OUT.mkdir(parents=True, exist_ok=True)
if ONLY:
    old = json.loads((OUT / "items.json").read_text(encoding="utf-8"))
    have = {x["url"] for x in old}
    new = [x for x in items if x["url"] not in have]
    (OUT / "items.json").write_text(json.dumps(old + new, ensure_ascii=False, indent=0), encoding="utf-8")
    with (OUT / "NOTE.md").open("a", encoding="utf-8") as f:
        f.write(f"\n## {TODAY} 只补这几个频道（--only）\n" + "\n".join(notes) + f"\n新增 {len(new)} 条，共 {len(old) + len(new)} 条。\n")
    print("新增", len(new), "共", len(old) + len(new))
    sys.exit()
(OUT / "items.json").write_text(json.dumps(items, ensure_ascii=False, indent=0), encoding="utf-8")
(OUT / "NOTE.md").write_text(
    f"# 品牌官方 YouTube 频道\n\n- 来源：各品牌官方 YouTube 频道的「视频」页（清单在 tools/adapters/youtube_channels.json）\n"
    f"- 采集日期：{TODAY}，共 {len(items)} 条\n- 怎么采的：yt-dlp 只取列表元数据（--flat-playlist），每个频道最近 600 条里挑 10 秒–5 分钟、播放最高的 {cfg['top']} 条\n"
    f"- 注意：发布日期是 yt-dlp 的近似值；播放量含广告投放带来的；片种按标题关键词猜；没有点赞数（列表里不给）\n\n## 逐个频道\n\n" + "\n".join(notes) + "\n",
    encoding="utf-8")
print("共", len(items))
