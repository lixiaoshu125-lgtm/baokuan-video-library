"""老板做的「Opus 5.5 客户视频库」https://opus55-video-lab.vercel.app/ → raw/opus55lab/items.json
用法：python -I -X utf8 tools/adapters/opus55lab.py           （本机有旧数据就用旧的）
      python -I -X utf8 tools/adapters/opus55lab.py --fetch   （重新从站上取 data/list.json）
站里是全网用 Claude 做的宣传片、动效片、解说片、故事片、MV、游戏和教程（X 帖为主，少量抖音），
每条有中文标题、中文概述、风格、做法路线（纯代码 / 生成模型+代码 / 应用录屏）、用的模型和工具、复刻难度 1–3。
中文标题和概述是原站写的，照搬；本库不改写。站上的团队评审（公司自己片子的打分）不收。
"""
import json, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "raw" / "opus55lab"
SITE = "https://opus55-video-lab.vercel.app/"
p = D / "list.json"
if "--fetch" in sys.argv or not p.exists():
    D.mkdir(parents=True, exist_ok=True)
    p.write_bytes(urllib.request.urlopen(urllib.request.Request(SITE + "data/list.json", headers={"User-Agent": "baokuan-video-library/1.0"}), timeout=180).read())
d = json.loads(p.read_text(encoding="utf-8"))
collected = d["generatedAt"][:10]
PROMO = {"产品发布片": "产品发布片", "广告片": "信息流广告", "品牌故事片": "品牌片", "个人/工作室宣传": "品牌片"}
VT = {"动效片": "动效片", "解说片": "科普解说", "故事片": "AI制作短片", "音乐MV": "MV与创意短片", "游戏": "游戏交互", "教程": "教程"}
out = []
for x in d["items"]:
    vt = x.get("videoType")
    kind = PROMO.get(x.get("promoKind"), "产品发布片") if vt == "宣传片" else VT.get(vt, "其他")
    dy = x.get("platform") == "douyin"
    tags = [t for t in [x.get("style"), x.get("route")] if t]
    tags += [t for t in (x.get("tags") or []) if t not in ("中文案例", "抖音", "品牌宣传")][:3]
    tags += (x.get("modelTags") or [])[:1] + (x.get("toolTags") or [])[:2]
    if x.get("prompt"):
        tags.append("公开提示词")
    why = x.get("summaryZh") or ""
    if x.get("processWhy"):
        why += f"（作者公开了做法：{x['processWhy']}）"
    if x.get("boost"):
        why += f"（{'、'.join(x['boost'])} 转发过）"
    it = {
        "title": x.get("titleZh") or x["text"][:60], "url": (f"https://www.douyin.com/video/{x['id'].replace('dy-', '')}" if dy
                                                           else f"https://x.com/{x['author']}/status/{x['id']}"),
        "page_url": f"{SITE}#/v/{x['id']}", "brand": x.get("authorName") or x.get("author"), "maker": x.get("authorName"),
        "industry": "AI与软件" if vt == "宣传片" else "其他", "sub_industry": x.get("category"), "kind": kind,
        "ai_made": "部分AI" if x.get("route") == "应用录屏" else "全AI",
        "duration_s": x.get("dur"), "published": x.get("date"),
        "stats": {"views": x.get("views") or None, "likes": x.get("likes"), "saves": x.get("bookmarks"), "collected_at": collected},
        "cover": x.get("poster"), "tags": list(dict.fromkeys(tags))[:8], "why_cn": why,
        "region": "国内" if (dy or x.get("lang") == "zh") else "海外", "lang": x.get("lang"), "text": (x.get("text") or "")[:400],
        "ext_id": x["id"].replace("dy-", "dy"), "handle": x.get("author"),
        "models": x.get("models"), "stack": x.get("stack"), "remake_level": x.get("difficulty"),
        "vertical": bool(x.get("h") and x.get("w") and x["h"] > x["w"]),
    }
    if x.get("remake") or x.get("boost") or x.get("demos"):
        it["picked"] = True
    out.append(it)
(D / "items.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
(D / "NOTE.md").write_text(
    f"# Opus 5.5 客户视频库（老板做的内部站）\n\n- 来源：{SITE}（数据 data/list.json，站上生成于 {d['generatedAt']}）\n"
    f"- 条数：{len(out)}（站上全部）；采集日期见 git 记录，数据截至 {collected}\n"
    "- 怎么采的：直接取 data/list.json，用 tools/adapters/opus55lab.py 转格式；中文标题和概述是原站写的\n"
    "- 没收的：每条的详情（data/v/<id>.json：提示词原文、作者方法论、三档复刻路线）没有批量取，要看去 page_url；"
    "站上的 #/team 团队评审（公司自己片子的打分和意见，含同事姓名）、#/trends、#/articles、36 条我们自己的复刻 demo 没收\n"
    "- 注意：「复刻难度」remake_level 1–3 是原站打的；ai_made 按做法路线记（纯代码 / 生成模型+代码 = 全AI，应用录屏 = 部分AI）\n",
    encoding="utf-8")
print(f"opus55lab：{len(out)} 条，数据截至 {collected}")
