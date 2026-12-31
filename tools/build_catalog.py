"""把 raw/*/items.json 合成 catalog.json（完整，给 AI 和检索工具读）和 site/catalog.js（看板用）。
用法：python -I -X utf8 tools/build_catalog.py
做的事：校验字段 → 给卡号 → 跨来源按原片链接去重（同一条片合成一张卡，保留有人写看点的那份）→ 算热度档 → 写 统计.json。
"""
import hashlib, json, re, datetime, sys
from collections import Counter, OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sou  # noqa: E402  总表：通用名、片种（原件在 repos\\ziyuanku-zongbiao，2026-12-31）

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw"
INDUSTRY = ["AI与软件", "消费电子", "汽车出行", "美妆个护", "食品饮料", "服饰运动", "游戏娱乐", "金融", "电商零售",
            "文旅地产", "公益政府", "医疗健康", "教育", "家居家电", "其他"]
KIND = ["产品发布片", "功能演示", "品牌片", "电视广告", "信息流广告", "口播广告", "AI制作短片", "MV与创意短片",
        "科普解说", "动效片", "游戏交互", "教程", "其他"]
AI = ["全AI", "部分AI", "非AI", "不确定"]
# 和 video-style-atlas 的「用途」对上，方便互相引用
USES = {"产品发布片": ["产品发布"], "功能演示": ["产品发布"], "品牌片": ["品牌片"], "电视广告": ["宣传广告"],
        "信息流广告": ["宣传广告", "社媒短片"], "口播广告": ["数字人口播", "宣传广告"], "AI制作短片": ["艺术动画"],
        "MV与创意短片": ["MV音乐"], "科普解说": ["知识解说"], "动效片": ["艺术动画"], "游戏交互": [], "教程": [],
        "其他": []}
HEAT = [(10_000_000, "千万以上"), (1_000_000, "百万以上"), (100_000, "十万以上"), (10_000, "一万以上"), (0, "一万以下")]
YT = re.compile(r"(?:youtube\.com/(?:watch\?(?:.*&)?v=|shorts/|embed/)|youtu\.be/)([\w-]{11})")
BV = re.compile(r"bilibili\.com/video/(BV\w+)")
XS = re.compile(r"(?:x|twitter)\.com/[^/]+/status/(\d+)")


def canon(u):
    for rx, p in ((YT, "yt:"), (BV, "bv:"), (XS, "x:")):
        m = rx.search(u or "")
        if m:
            return p + m.group(1)
    return re.sub(r"^https?://(www\.)?|[/#?]+$", "", (u or "").strip().lower())


def platform(u):
    for k, n in (("youtu", "YouTube"), ("bilibili", "B站"), ("x.com", "X"), ("twitter.com", "X"), ("vimeo", "Vimeo"),
                 ("facebook.com/ads", "Meta 广告库"), ("xinpianchang", "新片场"), ("digitaling", "数英"),
                 ("adquan", "广告门"), ("douyin", "抖音"), ("weibo", "微博"), ("v.qq.com", "腾讯视频")):
        if k in (u or ""):
            return n
    return "官网 / 其他"


def heat_of(it):
    st = it.get("stats") or {}
    v = st.get("views")
    if isinstance(v, (int, float)) and v > 0:
        return next(n for t, n in HEAT if v >= t), float(v)
    if st.get("ad_rank") and st.get("ad_total"):  # Meta 广告库：品牌在投广告里的排名
        pct = st["ad_rank"] / st["ad_total"]
        return ("投放前 1%" if pct <= .01 else "投放前 5%" if pct <= .05 else "投放靠后"), 2_000_000 * (1 - pct)
    if it.get("awards"):
        return "获奖 / 上榜（无播放数）", 500_000.0
    return "无热度数据", 0.0


def main():
    reg = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    names = OrderedDict((s["key"], s) for s in reg["sources"])
    by_canon, order, report, warn = {}, [], [], []
    dirs = [RAW / k for k in names if (RAW / k / "items.json").exists()]
    dirs += [d for d in sorted(RAW.iterdir()) if d.is_dir() and d.name not in names and (d / "items.json").exists()]
    for d in dirs:
        key = d.name
        if key not in names:
            warn.append(f"raw/{key} 没登记在 sources.json，先按文件夹名收了，记得补登记")
        src = names.get(key, {"key": key, "name": key})
        try:
            items = json.loads((d / "items.json").read_text(encoding="utf-8"))
        except Exception as e:
            warn.append(f"raw/{key}/items.json 读不了：{e}")
            continue
        n_ok = n_dead = n_bad = n_dup = 0
        for it in items:
            if it.get("dead"):
                n_dead += 1
                continue
            if not (it.get("title") and it.get("url")):
                n_bad += 1
                continue
            it["industry"] = it.get("industry") if it.get("industry") in INDUSTRY else "其他"
            it["kind"] = it.get("kind") if it.get("kind") in KIND else "其他"
            it["ai_made"] = it.get("ai_made") if it.get("ai_made") in AI else "不确定"
            it["tags"] = [str(t).strip() for t in (it.get("tags") or []) if str(t).strip()][:8]
            it["region"] = it.get("region") if it.get("region") in ("国内", "海外") else "海外"
            c = canon(it["url"])
            # 分类可信度：高＝人逐条看过或原站标「高」；中＝原站 / 子代理整理、只抽查过；低＝按标题关键词或机器低置信度猜的
            it.setdefault("kind_conf", {"yt-official": "低", "search-ai-ads": "低", "mcpads": "高"}.get(key, "中"))
            it.update(source=key, source_name=src["name"], platform=platform(it["url"]), uses=USES[it["kind"]])
            if src.get("internal"):
                it["internal"] = True
            if c in by_canon:  # 同一条片在别的来源收过：合成一张卡
                old = by_canon[c]
                n_dup += 1
                keep, other = (it, old) if (old.get("why_auto") and not it.get("why_auto")) else (old, it)
                keep["also_in"] = sorted(set((keep.get("also_in") or []) + (other.get("also_in") or []) + [other["source_name"]]) - {keep["source_name"]})
                keep["awards"] = list(dict.fromkeys((keep.get("awards") or []) + (other.get("awards") or [])))
                keep["tags"] = list(dict.fromkeys(keep["tags"] + [t for t in other["tags"] if t != "官方频道"]))[:8]
                if (other.get("stats") or {}).get("views", 0) > (keep.get("stats") or {}).get("views", 0):
                    keep["stats"] = other["stats"]
                for k in ("cover", "duration_s", "published", "picked", "team_marks", "rating", "maker"):
                    if not keep.get(k) and other.get(k):
                        keep[k] = other[k]
                if keep is it:
                    order[order.index(old)] = it
                    by_canon[c] = it
                continue
            by_canon[c] = it
            order.append(it)
            n_ok += 1
        report.append({"key": key, "name": src["name"], "url": src.get("url", ""), "读到": len(items), "收进": n_ok,
                       "和别的来源重复": n_dup, "链接失效": n_dead, "缺标题或链接": n_bad})
    ovp = ROOT / "tools" / "kind_overrides.json"   # 模型按片名 / 文案重新分过的片种，见 reclass/说明.md
    ov = json.loads(ovp.read_text(encoding="utf-8")) if ovp.exists() else {}
    cup = ROOT / "tools" / "curation.json"   # 精选评审：模型逐条读资料打的分和两组标签，见 curate/说明.md
    cur = json.loads(cup.read_text(encoding="utf-8")) if cup.exists() else {}
    wap = ROOT / "tools" / "watched.json"   # 看过成片的条目：看点、标签、时长、谁看的哪天看的
    wat = json.loads(wap.read_text(encoding="utf-8")) if wap.exists() else {}
    used = set()
    for it in order:
        base = it.get("ext_id") or hashlib.md5(canon(it["url"]).encode()).hexdigest()[:10]
        i = f"{it['source']}-{re.sub(r'[^0-9A-Za-z_-]', '', str(base))[:24]}"
        while i in used:
            i += "x"
        used.add(i)
        it["id"] = i
        o = ov.get(i)
        if o and o.get("kind") in KIND:
            it["kind"], it["uses"] = o["kind"], USES[o["kind"]]
            it["kind_conf"] = "中" if o.get("sure") else "低"
            it["kind_by"] = "模型按片名和文案重新分的（没看片）"
        c = cur.get(i)
        it["tier"] = "备选"
        if c:
            it["tier"], it["keep"] = c["tier"], c["keep"]
            it["product"], it["form"], it["learn"], it["note"] = c["product"], c["form"], c["learn"], c["note"]
            if c["kind"] in KIND and c["kind"] != it["kind"]:
                it["kind"], it["uses"], it["kind_conf"] = c["kind"], USES[c["kind"]], "中"
                it["kind_by"] = "模型按片名和文案重新分的（没看片）"
        shp = ROOT / "shots" / f"{i}.json"   # 看过片的镜头级描述（Neon 看原片写的，tools/shots_neon.py）
        if c and shp.exists():
            sh = json.loads(shp.read_text(encoding="utf-8"))
            if sh.get("checked") == "已核对":   # 截帧核对过的才拿来改准 form / learn / note；原来读资料推的留在 *_guess
                for k in ("form", "learn", "note"):
                    if sh.get(k):
                        it[k + "_guess"], it[k] = it.get(k), sh[k]
                it["form_by"] = "看过片"
            if str(sh.get("checked") or "").startswith("镜头描述有错"):   # 核对出大错、待重拆的：文件留着，但不算有镜头描述
                sh = {}
            if sh.get("shots"):
                it["shots_n"] = len(sh["shots"])
            if (sh.get("remake") or {}).get("level"):
                it["remake_ai"] = sh["remake"]
        w = wat.get(i)   # 看过成片后重写的看点和标签（tools/watched.json，2026-12-27 加）；form / learn / note 改在 curate/out_*.json 原条目里
        if w:
            for k in ("why_cn", "tags", "ai_made", "duration_s", "watched", "cover_from"):
                if w.get(k) is not None:
                    it[k] = w[k]
            it.pop("why_auto", None)
            it["form_by"] = "看过片"
            it.pop("kind_by", None)
        # 看过片没有（2026-12-28 加）：搜出来的那一行末尾、看板详情、ai/ 清单都写这一句。全库绝大多数是模型读资料写的
        if it.get("watched"):
            it["seen"] = "看过：" + str(it["watched"])
        elif shp.exists():
            ck = str(json.loads(shp.read_text(encoding="utf-8")).get("checked") or "未核对")
            it["seen"] = ("没看准：拆过镜头但描述有错、待重拆，等于没看" if ck.startswith("镜头描述有错")
                          else f"看过：Neon 看整条拆过镜头（{ck.split('（')[0][:14]}），可按片段搜")
        elif "【没看片】" in (it.get("why_cn") or ""):
            it["seen"] = "没看片：成片这台电脑拿不到，看点照文字资料写的"
        elif it.get("breakdown"):
            it["seen"] = "没看片：看点来自广告拆解站的文字拆解"
        else:
            it["seen"] = "没看片：看点和分类是模型读资料写的，用之前先看原片"
        it["heat"], it["hot_score"] = heat_of(it)
        if not it.get("awards"):
            it.pop("awards", None)
        if it.get("awards") or it.get("rating", 0) >= 4 or (it.get("team_marks") and sum(it["team_marks"].values()) >= 2) \
                or (it["source"] not in ("launchlab", "yt-official", "opus55lab", "search-ai-ads")):
            it["picked"] = True  # 人挑过的：奖项榜单、策展人打分、团队标记、子来源人工整理
        thumb = ROOT / "site" / "thumbs" / f"{i}.jpg"
        it["media"] = {"poster": f"thumbs/{i}.jpg" if thumb.exists() else it.get("cover")}
        if it.get("embed"):
            it["media"]["embed"] = it.pop("embed")   # 来源站自己提供的嵌入播放器（新片场的「嵌入代码」）
        if it["source"] == "mcpads" and str(it.get("cover") or "").endswith("-poster.jpg"):
            it["media"]["video"] = it["cover"][:-len("-poster.jpg")] + ".mp4"   # MCP 广告拆解站自己存的成片，网页里能直接放
    # 用户 2026-12-08 定：只留发布片 / 广告 / AI 做的宣传片 / 大牌广告；游戏演示、教程、访谈发布会片段这类不进库（raw 里还在）
    n_before = len(order)
    order = [it for it in order if it["kind"] not in ("游戏交互", "教程", "其他") and it.get("keep") != 1]
    warn.append(f"按用户定的范围拿掉 {n_before - len(order)} 条（游戏演示、教程、其他、评审判为不是成片的）")
    first = ["id", "title", "title_cn", "brand", "tier", "note", "product", "learn", "form", "kind", "kind_conf", "industry", "ai_made", "heat", "why_cn", "url"]
    cat = [{**{k: it[k] for k in first if it.get(k) is not None}, **{k: v for k, v in it.items() if k not in first and v is not None}}
           for it in order]
    # 用户 2026-12-09 定：没进精选的不放在网站里（打开慢）。备选池单独存 pool/备选池.json：留在仓库里，不进看板、不发布到网页。
    sou.unify("爆款", cat)   # 用途（uses）换成各库统一的片种叫法
    pool = [x for x in cat if x["tier"] != "精选"]
    cat = [x for x in cat if x["tier"] == "精选"]
    (ROOT / "pool").mkdir(exist_ok=True)
    (ROOT / "pool" / "备选池.json").write_text(json.dumps(pool, ensure_ascii=False, indent=0), encoding="utf-8")
    keep_ids = {x["id"] for x in cat}
    for t in (ROOT / "site" / "thumbs").glob("*.jpg"):   # 网站只带精选的封面
        if t.stem not in keep_ids:
            t.unlink()
    (ROOT / "catalog.json").write_text(json.dumps(cat, ensure_ascii=False, indent=0), encoding="utf-8")
    lite_drop = {"text", "ext_id", "handle", "uses", "lang", "platform_title", "cover", "published_approx"}
    lite = []
    for it in cat:
        o = {k: v for k, v in it.items() if k not in lite_drop}
        if it.get("text"):
            o["text"] = it["text"][:140]
        lite.append(o)
    today = datetime.date.today().isoformat()
    stats = {"生成日期": today, "总条数": len(cat), "来源数": sum(1 for r in report if r["收进"]),
             "人挑过的": sum(1 for x in cat if x.get("picked")),
             "精选": len(cat), "备选池": len(pool),
             "精选按产品": Counter(x["product"] for x in cat if x["tier"] == "精选").most_common(),
             "精选按学什么": Counter(l for x in cat if x["tier"] == "精选" for l in x["learn"]).most_common(),
             "精选按画面形式": Counter(x["form"] for x in cat if x["tier"] == "精选").most_common(),
             "精选按片种": Counter(x["kind"] for x in cat if x["tier"] == "精选").most_common(),
             "按来源": report, "按片种": Counter(x["kind"] for x in cat).most_common(),
             "按行业": Counter(x["industry"] for x in cat).most_common(),
             "按AI制作": Counter(x["ai_made"] for x in cat).most_common(),
             "按热度": Counter(x["heat"] for x in cat).most_common(),
             "按地区": Counter(x["region"] for x in cat).most_common(),
             "按分类可信度": Counter(x["kind_conf"] for x in cat).most_common(), "提醒": warn}
    (ROOT / "统计.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "site").mkdir(exist_ok=True)
    (ROOT / "site" / "catalog.js").write_text(
        "window.CATALOG=" + json.dumps(lite, ensure_ascii=False, separators=(",", ":")) +
        ";\nwindow.CATALOG_META=" + json.dumps({"生成日期": today, "总条数": len(cat), "来源数": stats["来源数"], "精选": stats["精选"]}, ensure_ascii=False) + ";\n",
        encoding="utf-8")
    print(f"备选池 {len(pool)} 条存 pool/备选池.json（不上网站）")
    print(f"catalog.json：{len(cat)} 条，{stats['来源数']} 个来源，人挑过的 {stats['人挑过的']} 条")
    for r in report:
        print(f"  {r['name']}：读到 {r['读到']}，收进 {r['收进']}，重复 {r['和别的来源重复']}，失效 {r['链接失效']}，缺字段 {r['缺标题或链接']}")
    for w in warn:
        print("  提醒：", w)


if __name__ == "__main__":
    main()
