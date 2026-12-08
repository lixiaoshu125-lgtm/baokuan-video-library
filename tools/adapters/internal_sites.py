"""把公司内部两个站的现成数据转成本库的条目格式。
用法：python -I -X utf8 tools/adapters/internal_sites.py           （本机 raw/ 里有旧数据就用旧的）
      python -I -X utf8 tools/adapters/internal_sites.py --fetch   （重新从站上取）

- launchlab：「AIwatch launch 视频库」https://launchvideo-clone.vercel.app/ 的 data/launches-index.json
  （X 上的 AI 产品 launch 视频），只收 visibility_status=main 的，加上有人工打分的和工作室作品。
  团队标记 /api/team-marks 只按人数汇总，不存人名。
- mcpads：「Vivago MCP 广告拆解站」https://vivago-mcp-scripts.vercel.app/ 的 data.json（Meta 广告库里的竞品 MCP 广告，逐条拆解）。
  图片广告（static）不收。

原始数据（raw/launchlab/launches-index.json 等）是公司内部资料，.gitignore 里排除了；这里生成的 items.json 进仓库。
"""
import json, re, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "raw"
UA = {"User-Agent": "baokuan-video-library/1.0"}
LAB = "https://launchvideo-clone.vercel.app/"
MCP = "https://vivago-mcp-scripts.vercel.app/"
FETCH = "--fetch" in sys.argv


def get(url, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if FETCH or not path.exists():
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
            path.write_bytes(r.read())
    return json.loads(path.read_text(encoding="utf-8"))


STYLE = {"ui": "界面录屏", "mixed": "混剪", "founder": "创始人出镜"}
AUDIO = {"speech": "有人声", "bgm_only": "纯配乐", "silent": "无声"}
KIND = {"launch_film": "产品发布片", "product_demo": "功能演示", "other_product_video": "其他"}
MARK = {"favorite": "整体好", "replicate": "值得复刻", "hook": "开头好", "bgm": "配乐好", "animation": "动效好",
        "pacing": "节奏好", "narrative": "叙事好", "caption": "字幕好", "effects": "特效好", "story_sense": "故事感好"}


def launchlab():
    d = get(LAB + "data/launches-index.json", RAW / "launchlab" / "launches-index.json")
    marks = get(LAB + "api/team-marks", RAW / "launchlab" / "team-marks.json").get("items", {})
    gen = (d.get("meta") or {}).get("generated_at") or ""
    collected = gen[:10] or "2026-11-19"
    out = []
    for x in d["launches"]:
        curated = bool(x.get("atomik_rating") or x.get("studio_names"))
        if x.get("visibility_status") != "main" and not curated:
            continue
        det = {}
        dp = RAW / "launchlab" / "details" / x["detail_path"].replace("/", "_")
        if curated:
            try:
                det = get(LAB + "data/launch-details/" + x["detail_path"], dp)
            except Exception:
                det = {}
        is_studio = bool(x.get("studio_names"))
        text = (det.get("tweet_text") or x.get("tweet_text_preview") or "").strip()
        first = re.split(r"(?<=[.!?。！？])\s|\n", text)[0].strip()[:90]
        if is_studio:
            title = (x.get("studio_work_titles") or [x["company_name"]])[0]
            url = det.get("launch_url") or LAB + "#/launch/" + x["slug"]
        else:
            title = f"{x['company_name']}：{first}" if first else x["company_name"]
            url = det.get("launch_url") or f"https://x.com/{x['handle']}/status/{x['id']}"
        tags = []
        for v in (STYLE.get(x.get("video_style")), AUDIO.get(x.get("audio_status")),
                  "真人出镜" if x.get("cover_people") == "people" else None,
                  x.get("editing_level_title"), x.get("launch_type_label")):
            if v and v not in tags:
                tags.append(v)
        cpm = x.get("cuts_per_minute")
        if cpm and cpm >= 40 and "快剪" not in "".join(tags):
            tags.append("快剪")
        tm = (marks.get(x["id"]) or {}).get("tags") or {}
        team = {MARK[k]: len(v.get("users") or {}) for k, v in tm.items() if k in MARK and v.get("users")}
        dislike = len((tm.get("dislike") or {}).get("users") or {})
        why = []
        if det.get("atomik_note"):
            why.append(f"launchvideo.com 策展人打 {x['atomik_rating']} 分（满分 5）：{det['atomik_note'].strip()}")
        elif x.get("atomik_rating"):
            why.append(f"launchvideo.com 策展人打 {x['atomik_rating']} 分（满分 5）")
        if is_studio:
            why.append(f"工作室 {'、'.join(x['studio_names'])} 给 {x['company_name']} 做的片" +
                       (f"：{det['about_long'].strip()[:120]}" if det.get("about_long") else ""))
        if team:
            why.append("公司团队标记：" + "、".join(f"{k}×{n}" for k, n in sorted(team.items(), key=lambda kv: -kv[1])))
        auto = not why
        if auto:  # 没有人写过评语：只列机器标签，不冒充判断
            bits = [f"X 上 {x['views']:,} 次观看"]
            if x.get("editing_level_title"):
                bits.append(f"剪辑难度 Lv{x.get('editing_level')}「{x['editing_level_title']}」")
            if cpm:
                bits.append(f"每分钟 {cpm:g} 切")
            if x.get("launch_type_label"):
                bits.append(x["launch_type_label"])
            why.append("（机器标签，没人写过评语）" + "，".join(bits))
        it = {
            "title": title, "url": url, "page_url": LAB + "#/launch/" + x["slug"],
            "brand": x["company_name"], "industry": "AI与软件", "sub_industry": x.get("track"),
            "kind": "品牌片" if is_studio else KIND.get(x.get("release_video_type"), "其他"),
            "kind_conf": "高" if is_studio else {"high": "高", "medium": "中", "low": "低"}.get(x.get("release_video_type_confidence"), "低"),
            "ai_made": "不确定", "duration_s": x.get("duration_s"), "published": x.get("launched_at"),
            "stats": {"views": x["views"], "likes": x["likes"], "comments": x["comments"], "shares": x["reposts"],
                      "saves": x["saves"], "collected_at": collected},
            "cover": x.get("thumbnail_url"), "tags": tags, "why_cn": "；".join(why), "why_auto": auto,
            "region": "海外", "lang": (x.get("tweet_lang") or "en")[:2], "text": text[:400],
            "ext_id": x["id"], "handle": x.get("handle"),
        }
        if is_studio:
            it["maker"] = "、".join(x["studio_names"])
            it["stats"] = {}  # 工作室作品不是 X 帖，索引里的数是 0
        if x.get("atomik_rating"):
            it["rating"] = x["atomik_rating"]
        if team:
            it["team_marks"] = team
        if dislike:
            it["team_dislike"] = dislike
        if cpm:
            it["cuts_per_minute"] = cpm
        if x.get("editing_level"):
            it["editing_level"] = x["editing_level"]
        if curated or sum(team.values()) >= 2:
            it["picked"] = True
        out.append(it)
    (RAW / "launchlab" / "items.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"launchlab：{len(out)} 条（索引共 {len(d['launches'])} 条，数据截至 {collected}）")


TYPE = {"creator-news": ("口播广告", "创作者口播：现在能在 AI 助手里直接出片"),
        "creator-usecase": ("口播广告", "创作者口播：某一类视频的具体做法"),
        "official-product-ad": ("信息流广告", "官方宣告：一张产品图出整条广告片"),
        "official-other": ("信息流广告", "官方宣告 / 品牌自制：其他用例成片")}


def mcpads():
    d = get(MCP + "data.json", RAW / "mcpads" / "data.json")
    checked = (d.get("meta") or {}).get("checkedAt") or "2026-11-14"
    out = []
    for a in d["ads"]:
        if a.get("type") not in TYPE:
            continue  # static：图片广告
        kind, tname = TYPE[a["type"]]
        bd = a.get("bd") or {}
        body = (a.get("body") or "").strip()
        first = re.split(r"\n|(?<=[.!?。！？])\s", body)[0][:80]
        tags = ["竖屏", tname.split("：")[0]]
        if "口播" in kind or "真人" in (bd.get("person") or "")[:12]:
            tags += ["口播", "真人出镜"]
        if bd.get("screenAt"):
            tags.append("界面录屏")
        tags.append("AI成片展示")
        why = (f"{a['brand']} {a.get('fpTotal')} 条在投广告里排第 {a.get('fpRank')}（{tname}）。"
               if a.get("fpRank") else f"{a['brand']} 的 MCP 广告（{tname}）。")
        if bd.get("shoot"):
            why += "拍法：" + bd["shoot"]
        out.append({
            "title": f"{a['brand']}：{first}", "url": a["url"], "page_url": MCP + "#/samples",
            "brand": a["brand"], "industry": "AI与软件", "sub_industry": "视频生成", "kind": kind, "kind_conf": "高",
            "ai_made": "部分AI", "duration_s": float(a["dur"]) if a.get("dur") else None, "published": a.get("start"),
            "stats": {**{k: int(float(a[f])) for k, f in (("ad_rank", "fpRank"), ("ad_total", "fpTotal"),
                                                           ("days_running", "days")) if a.get(f) not in (None, "")},
                      "collected_at": checked},
            "cover": a.get("poster"), "tags": list(dict.fromkeys(tags)), "why_cn": why[:300],
            "region": "海外", "text": body[:400], "ext_id": a["id"], "picked": True,
            "breakdown": {"开头3秒": bd.get("hook3s"), "卖点": bd.get("selling"), "录屏出现": bd.get("screenAt"),
                          "成片出现": bd.get("outputAt"), "结尾": bd.get("ending"), "出镜": bd.get("person")},
        })
    (RAW / "mcpads" / "items.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"mcpads：{len(out)} 条视频广告（站上共 {len(d['ads'])} 条，含图片广告；数据核对于 {checked}）")


if __name__ == "__main__":
    launchlab()
    mcpads()
