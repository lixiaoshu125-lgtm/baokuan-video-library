"""爆款视频库 MCP 插件（不依赖第三方包，标准输入输出 JSON-RPC），也能当命令行检索脚本用。

给 Claude / Codex 等 AI 客户端用：按片种、行业、热度、关键词搜参考片，按卡号取一条的完整信息。
注册（Claude Code / Claude 桌面版 Code 页）：
  claude mcp add --scope user baokuan-video-library -- python -I -X utf8 <本仓库>/mcp/server.py
命令行（不装插件也能查，输出 JSON）：
  python -I -X utf8 mcp/server.py search "Runway 口播" --kind 口播广告 --limit 5
  python -I -X utf8 mcp/server.py get mcpads-2547591879060004
  python -I -X utf8 mcp/server.py facets
  python -I -X utf8 mcp/server.py wall 产品发布片 --n 12            （挑片墙：一个方向铺 12 条差别拉开的）
  python -I -X utf8 mcp/server.py similar <卡号> --limit 9          （找像这条的）
  python -I -X utf8 mcp/server.py pick --project 某某发布片 --candidates 卡号1,卡号2,卡号3 --chosen 卡号2 --words "用户原话"
  python -I -X utf8 mcp/server.py picks [--project 某某发布片]       （看以前的挑选记录）
"""
import importlib.util, io, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ONLINE = "https://lixiaoshu125-lgtm.github.io/baokuan-video-library/"  # 在线看板（不用开本机服务），#卡号 直接跳到那张卡
KINDS = ["产品发布片", "功能演示", "品牌片", "电视广告", "信息流广告", "口播广告", "AI制作短片", "MV与创意短片", "科普解说", "动效片", "游戏交互", "教程", "其他"]
INDUSTRIES = ["AI与软件", "消费电子", "汽车出行", "美妆个护", "食品饮料", "服饰运动", "游戏娱乐", "金融", "电商零售",
              "文旅地产", "公益政府", "医疗健康", "教育", "家居家电", "其他"]
_cat = None
_spec = importlib.util.spec_from_file_location("similar", ROOT / "tools" / "similar.py")  # 挑片墙 / 找相似 / 挑选记录，和看板共用
sim = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sim)
_sspec = importlib.util.spec_from_file_location("shots", ROOT / "mcp" / "shots.py")   # 按片段搜（看过片的镜头描述）
shots = importlib.util.module_from_spec(_sspec)
_sspec.loader.exec_module(shots)
_ix = {}
_souspec = importlib.util.spec_from_file_location("sou", ROOT / "tools" / "sou.py")   # 搜索词怎么配、搜不到怎么说（七个库共用的做法，2026-12-22）
sou = importlib.util.module_from_spec(_souspec)
_souspec.loader.exec_module(sou)
sou.LIB = "爆款"
_online_ids = None


def board(id):
    """在线看板链接；备选池的条目不在网站上。"""
    global _online_ids
    if _online_ids is None:
        _online_ids = {s["id"] for s in catalog()}
    return f"{ONLINE}#{id}" if id in _online_ids else "备选池的条目不在网站上，看「原片」链接"


def catalog():
    global _cat
    if _cat is None:
        _cat = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    return _cat


_pool = None


def pool():
    """备选池：没进精选的，只在本机仓库的 pool/备选池.json 里，不上网站。"""
    global _pool
    if _pool is None:
        p = ROOT / "pool" / "备选池.json"
        _pool = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    return _pool


def has_jy():
    return any(s.get("jiang") for s in catalog()[:50])


def brief(s):
    st = s.get("stats") or {}
    return {k: v for k, v in {
        "id": s["id"], "范围": s.get("tier"), "凭什么值得学": s.get("note"), "产品": s.get("product"), "值得学": s.get("learn"), "画面形式": s.get("form"), "讲什么": s.get("jiang"), "长什么样": s.get("yang"), "片名": s.get("title"), "中文说明": s.get("title_cn"), "品牌": s.get("brand"), "片种": s.get("kind"), "分类可信度": s.get("kind_conf"),
        "行业": s.get("industry"), "AI制作": s.get("ai_made"), "时长秒": s.get("duration_s"), "发布": s.get("published"),
        "热度": s.get("heat"), "播放": st.get("views"), "点赞": st.get("likes"), "数据采集日": st.get("collected_at"),
        "标签": s.get("tags"), "奖项": s.get("awards"),
        "看点": ("（机器标签）" if s.get("why_auto") and "机器" not in (s.get("why_cn") or "") else "") + (s.get("why_cn") or ""),
        "原片": s.get("url"), "来源": s.get("source_name"), "看板": board(s["id"]),
        "看过片没有": seen(s)}.items() if v not in (None, "", [])}


def seen(s):
    """搜出来的那一行末尾：这条片有没有人或模型真看过（2026-12-28 加）。全库绝大多数是模型读资料写的，没看片。"""
    if s.get("seen"):
        return s["seen"]
    if s.get("watched"):
        return "看过：" + str(s["watched"])
    d = shots.load().get(s["id"])
    if d:
        ck = str(d.get("checked") or "未核对")
        if ck.startswith(shots.BAD):
            return "没看准：拆过镜头但描述有错、待重拆，等于没看"
        return f"看过：{'Neon' if 'neon' in str(d.get('by') or '').lower() else '逐帧'}拆过镜头（{ck.split("（")[0][:14]}），可按片段搜"
    if "【没看片】" in (s.get("why_cn") or ""):
        return "没看片：成片这台电脑拿不到，看点照文字资料写的"
    if s.get("breakdown"):
        return "没看片：看点来自广告拆解站的文字拆解"
    return "没看片：看点和分类是模型读资料写的，用之前先看原片"


def short(s):  # 单个字只在这里找：片名、中文说明、品牌、标签
    return " ".join([str(s.get("title") or ""), str(s.get("title_cn") or ""), str(s.get("brand") or ""), *map(str, s.get("tags") or [])]).lower()


# 中文说法 → 卡上可能写的别的说法（很多卡的片名和文案是英文的）。2026-12-28 第 8 轮考试里考生搜 0 条的词补的。
# 英文按整词对（不然 trip 会中 stripe）；中文按包含对。卡上有右边任何一个，就当它也写了左边那个词。
ALIAS = {
    "老人": ["老年", "爷爷", "奶奶", "外婆", "姥姥", "外公", "银发", "elderly", "grandma", "grandpa", "grandmother", "grandfather", "granny", "seniors", "old man", "old woman", "retiree"],
    "旅行": ["旅游", "旅拍", "文旅", "出游", "travel", "trip", "tourism", "vacation", "journey"],
    "小店": ["门店", "餐馆", "小餐厅", "理发店", "健身房", "咖啡店", "便利店", "本地商家", "small business", "local business", "restaurant", "barber", "gym", "diner"],
    "投影仪": ["投影机", "projector", "home cinema", "家庭影院"],
    "口袋": ["便携", "随身", "pocket", "handheld", "portable", "wearable"],
    "植物": ["花盆", "绿植", "盆栽", "plant", "plants"],
    "家居": ["居家", "家居小物", "ikea", "宜家"],
    "小窗": ["画中画", "头像框", "圆框", "picture-in-picture", "pip", "facecam"],
    "分屏": ["上下分屏", "左右分屏", "split screen", "split-screen"],
    "一道光": ["光束", "光带", "追光", "light beam", "beam of light"],
    "翻转": ["转体", "旋转", "翻面", "rotate", "spin", "flip"],
    "轮椅": ["代步车", "代步", "wheelchair", "mobility scooter"],
    "工厂": ["产线", "车间", "制造", "factory", "manufacturing", "assembly line"],
    "打字": ["逐字输入", "输入框", "typing", "prompt box"],
    "匹配剪辑": ["match cut", "形状匹配", "相似形转场"],
    "变老": ["长大", "年龄变化", "aging", "growing up", "lifetime"],
    "按钮": ["按键", "实体按钮", "button"],
    "搞笑": ["幽默", "好笑", "段子", "funny", "humor", "comedy"],
    "零食": ["薯片", "饼干", "糖果", "snack", "chips", "candy"],
}
_alias_cache = {}


def _hay0(s):
    return " ".join(str(s.get(k) or "") for k in ("id", "title", "title_cn", "brand", "maker", "kind", "uses", "form", "product", "industry", "sub_industry",
                                                   "tags", "awards", "why_cn", "text", "source_name", "channel")).lower()


def alias_of(s):
    """这张卡的文字里出现了哪些别的说法 → 补上对应的中文词，写成「〔也算：老人←grandma〕」，搜到时看得出是凭哪个词中的。"""
    if s["id"] not in _alias_cache:
        t = _hay0(s) + " " + str(s.get("note") or "").lower()
        add = []
        for cn, others in ALIAS.items():
            if cn in t:
                continue
            for o in others:
                if (re.search(r"(?<![a-z])" + re.escape(o) + r"(?![a-z])", t) if o.isascii() else o in t):
                    add.append(f"{cn}←{o}")
                    break
        _alias_cache[s["id"]] = (" 〔也算：" + "、".join(add) + "〕") if add else ""
    return _alias_cache[s["id"]]


def hay(s):
    # 2026-12-28：评语（note）和看过片后写的「别人会搜的短语」（shots 的 search_text）也算进全文
    d = shots.load().get(s["id"]) or {}
    st = "" if str(d.get("checked") or "").startswith(shots.BAD) else str(d.get("search_text") or "")
    return _hay0(s) + " " + str(s.get("note") or "").lower() + " " + st.lower() + alias_of(s)


def search_videos(query="", product="", learn="", form="", jiang="", yang="", tier="精选", kind="", industry="", ai_made="", region="", source="", min_views=0, max_duration=0,
                  min_duration=0, since="", picked_only=False, award_only=False, sort="default", limit=15, include_low_conf=False):
    kind = sou.fit(kind, catalog(), lambda s: s.get("kind"))
    items = catalog() if tier == "精选" else pool() if tier == "备选" else catalog() + pool()   # 默认只在精选里找
    allx = catalog() + pool()
    F = [("product", product, "product"), ("learn", learn, "learn"), ("form", form, "form"), ("kind", kind, "kind"),
         ("industry", industry, "industry"), ("ai_made", ai_made if ai_made != "AI" else "", "ai_made"), ("region", region, "region")] + \
        ([("jiang", jiang, "jiang"), ("yang", yang, "yang")] if has_jy() else [])
    for name, v, key_ in F:   # 筛选词填错：列出能填的（不再静悄悄返回 0）
        if name == "industry" and v and any(v in (s.get("sub_industry") or "") for s in allx):
            continue
        bad = sou.check_filter(name, v, allx, lambda s, k=key_: s.get(k), "eq")
        if bad:
            return {"共找到": 0, "列出": [], **bad}
    if source and not any(s.get("source") == source or source in (s.get("source_name") or "") for s in allx):
        return {"共找到": 0, "列出": [], **sou.check_filter("source", source, allx, lambda s: s.get("source"), "eq")}
    words = sou.words(query)
    filt = {k: v for k, v in dict(product=product, learn=learn, form=form, jiang=jiang, yang=yang, kind=kind, industry=industry, ai_made=ai_made, region=region, source=source,
                                   min_views=min_views, max_duration=max_duration, min_duration=min_duration, since=since,
                                   picked_only=picked_only, award_only=award_only).items() if v}
    if not words and not filt:
        return sou.nothing(words, len(items))
    if product:
        items = [s for s in items if s.get("product") == product]
    if learn:
        items = [s for s in items if learn in (s.get("learn") or [])]
    if form:
        items = [s for s in items if s.get("form") == form]
    if jiang:
        items = [s for s in items if s.get("jiang") == jiang]
    if yang:
        items = [s for s in items if s.get("yang") == yang]
    if kind and not include_low_conf:  # 按片种筛时默认不要「低」可信度的（标题关键词猜的）
        items = [s for s in items if s.get("kind_conf") != "低"]
    if kind:
        items = [s for s in items if s.get("kind") == kind]
    if industry:
        items = [s for s in items if s.get("industry") == industry or industry in (s.get("sub_industry") or "")]
    if ai_made:
        want = {"AI": ("全AI", "部分AI")}.get(ai_made, (ai_made,))
        items = [s for s in items if s.get("ai_made") in want]
    if region:
        items = [s for s in items if s.get("region") == region]
    if source:
        items = [s for s in items if s.get("source") == source or source in (s.get("source_name") or "")]
    if min_views:
        items = [s for s in items if ((s.get("stats") or {}).get("views") or 0) >= min_views]
    if max_duration:
        items = [s for s in items if s.get("duration_s") and s["duration_s"] <= max_duration]
    if min_duration:
        items = [s for s in items if s.get("duration_s") and s["duration_s"] >= min_duration]
    if since:
        items = [s for s in items if str(s.get("published") or "") >= since]
    if picked_only:
        items = [s for s in items if s.get("picked")]
    if award_only:
        items = [s for s in items if s.get("awards")]
    note = ""
    info, got, wh = {}, {}, {}
    fdesc = "、".join(f"{k}={v}" for k, v in filt.items())
    if not items:
        info["没找到"] = f"筛选条件（{fdesc}）叠在一起，在{tier}里一条都没有。"
    elif words:
        scope = len(items)
        rows, per = sou.rank(items, words, hay, short)
        rows, all_hit = sou.pick(rows, words)
        items = [s for s, _ in rows]
        got = {s["id"]: g for s, g in rows}
        wh = {s["id"]: sou.snip(hay(s), g, [short(s), " ".join(str(s.get(k) or "") for k in ("note", "why_cn", "product", "learn", "form", "kind"))]) for s, g in rows}
        info.update(sou.notes(words, per, all_hit, len(rows), scope, f"{tier}里筛选（{fdesc}）留下的" if fdesc else f"{tier}"))
        if not rows:
            info["没找到"] = "没有命中：库里没有这类参考片，不要拿不相干的片子顶。"
    else:
        info["说明"] = f"没填搜索词，下面是筛选条件（{fdesc}）留下的全部，按默认排序（人挑过的在前再按热度），不是匹配排序。"
    key = {"views": lambda s: -(s.get("hot_score") or 0),
           "new": lambda s: "".join(chr(255 - ord(c)) for c in str(s.get("published") or "")),
           "likes": lambda s: -((s.get("stats") or {}).get("likes") or 0),
           "default": lambda s: (-(s.get("keep") or 0), 0 if s.get("picked") else 1, -(s.get("hot_score") or 0))}.get(sort) or (lambda s: 0)
    if got:   # 中的词多的在前；一样多时片名 / 标签里中的在前，再是「凭什么值得学」，最后按排序（默认人挑过的、热度）
        items = [s for s, _ in sou.order([(s, got[s["id"]]) for s in items],
                                         lambda s: [short(s), " ".join(str(s.get(k) or "") for k in ("note", "why_cn", "product", "learn", "form", "kind"))], key)]
    else:
        items = sorted(items, key=key)
    limit = max(1, min(int(limit or 15), 50))
    show = items[:limit]
    out = {"共找到": len(items), "总数说明": sou.total_line(len(items), len(show)) if items else "0 条", **info,
           "列出": [{**brief(s), **({"中了": got[s["id"]]} if info.get("注意") else {}), **({"在哪中的": wh[s["id"]]} if wh.get(s["id"]) else {})} for s in show]}
    if tier == "精选" and len(items) < 3:
        note += f" 精选里只有 {len(items)} 条符合，本机仓库里可以加 tier=全部 到备选池（pool/备选池.json，不在网站上）里再找，备选没经过评审或评分不高，自己把关。"
    if note:
        out["说明"] = note.strip()
    out["下一步"] = ("把候选的「看板」或「原片」链接给用户看，让用户拍板，不要只给文字描述。选定后 get_video(id) 取全部信息，"
                  "再去看原片（交给 neon 技能或便宜模型的子代理看）拆结构；只借结构和手法，不照搬画面、文案和别家品牌。"
                  "播放量是采集那天的数，可能含广告投放；带「机器标签」的看点不是人的评价。")
    return out


def get_video(id):
    s = next((x for x in catalog() + pool() if x["id"] == id), None)
    if not s:
        cands = [x["id"] for x in catalog() if id.lower() in x["id"].lower() or id.lower() in (x.get("title") or "").lower()]
        return {"错误": f"没有卡号 {id}", "可能是": cands[:10]}
    out = {k: v for k, v in s.items() if k not in ("media", "hot_score")}
    out["看板"] = board(s["id"])
    sh = shots.get_shots(s["id"])
    if sh:
        out["看过片的镜头描述"] = sh
    thumb = ROOT / "site" / "thumbs" / f"{s['id']}.jpg"
    if thumb.exists():
        out["本地封面"] = str(thumb)
    out["怎么用这条参考片"] = ("1) 库里只有链接和元数据，要先看原片：把原片链接交给 neon 技能或便宜模型的子代理看，拆镜头、节奏、文案结构；"
                          "2) 只借结构和手法，画面、文案、角色按用户的产品重新设计，成片里不出现别家品牌；"
                          "3) 要挑画面风格、运镜、脚本结构，去 video-style-atlas 插件（search_styles，用途和这里的 uses 字段对得上）；"
                          "4) 生成任何视频前先报哪几段、多少钱，等用户同意。")
    return out


def list_facets():
    c = catalog()
    sel = [s for s in c if s.get("tier") == "精选"]
    return {"精选条数": len(sel),
            "精选·给什么产品做的（product）": Counter(s.get("product") for s in sel).most_common(),
            "精选·值得学哪一点（learn）": Counter(l for s in sel for l in s.get("learn") or []).most_common(),
            "精选·画面形式（form）": Counter(s.get("form") for s in sel).most_common(),
            "精选·片种（kind）": Counter(s.get("kind") for s in sel).most_common(),
            **({"精选·这条片主要在讲什么（jiang）": Counter(s.get("jiang") for s in sel).most_common(),
                "精选·画面主要长什么样（yang）": Counter(s.get("yang") for s in sel).most_common()} if has_jy() else {}),
            "总数": len(c), "人挑过的": sum(1 for s in c if s.get("picked")),
            "按片种": Counter(s.get("kind") for s in c).most_common(),
            "按行业": Counter(s.get("industry") for s in c).most_common(),
            "按AI制作": Counter(s.get("ai_made") for s in c).most_common(),
            "按热度": Counter(s.get("heat") for s in c).most_common(),
            "按地区": Counter(s.get("region") for s in c).most_common(),
            "按来源（source 参数填括号里的短名）": [f"{n}（{k}）：{v}" for (k, n), v in
                                       Counter((s.get("source"), s.get("source_name")) for s in c).most_common()],
            "常见标签": Counter(t for s in c for t in s.get("tags") or []).most_common(60),
            "看板": ONLINE}


def _index(tier):
    if tier not in _ix:
        _ix[tier] = sim.Index(catalog() if tier == "精选" else catalog() + pool())
    return _ix[tier]


def _wall_link(key, batch=0):
    return f"{ONLINE}#wall:{key}" + (f":{batch}" if batch else "")


def pick_wall(direction="产品发布片", n=12, exclude=None, tier="精选"):
    ix, picks = _index(tier), sim.Picks()
    label, cands = sim.direction_pool(ix.items, direction)
    n = max(6, min(int(n or 12), 16))
    wall = ix.wall(cands, n, exclude=exclude or [], picks=picks)
    rows = []
    for i, s in enumerate(wall, 1):
        b = brief(s)
        row = {"编号": i, "id": s["id"], "片名": s.get("title"), "品牌": s.get("brand"), "差在哪": ix.facets_of(s),
               "凭什么值得学": s.get("note"), "原片": s.get("url"), "看板": b["看板"], "看过片没有": b["看过片没有"]}
        tb = picks.boost(s["id"])[1]
        if tb:
            row["团队记录"] = tb
        rows.append(row)
    key = next((f"{g}:{direction}" for g, names in (("片种", sim.KINDS), ("产品", sim.PRODUCTS)) if direction in names), "")
    out = {"方向": label, "这一类共": len(cands), "挑片墙": rows}
    if key:
        out["看板上的同一面墙"] = _wall_link(key) + "（看板上的墙不参考挑选记录，所以顺序可能和这里略有不同）"
    if picks.rows:
        out["参考了挑选记录"] = f"{len(picks.rows)} 次挑选：团队以前选过的往前提，端上来没选的往后放"
    out["下一步"] = ("把编号和看板链接一起给用户（一条消息里放全），让他点开看片挑；不要替他描述感觉。"
                  "他挑中某条后用 similar_videos(那条的 id) 往下收窄；要换一批，把这批的 id 放进 exclude 再调一次。"
                  "用户拍板后用 record_pick 记下项目名、候选、选了哪条、用户原话。")
    return out


def similar_videos(id, limit=9, tier="精选"):
    ix, picks = _index(tier), sim.Picks()
    if id not in ix.by_id:
        s = next((x for x in catalog() + pool() if x["id"] == id), None)
        if not s:
            return {"错误": f"没有卡号 {id}"}
        ix = _index("全部")
    rows = ix.similar(id, max(1, min(int(limit or 9), 30)), picks=picks)
    seed = ix.by_id[id]
    return {"这条": {"id": id, "片名": seed.get("title"), "差在哪": ix.facets_of(seed), "看板": f"{ONLINE}#{id}"},
            "像这条的": [{"编号": i, "id": o["id"], "相似分": sc, "为什么像": why, "片名": o.get("title"), "品牌": o.get("brand"),
                       "凭什么值得学": o.get("note"), "原片": o.get("url"), "看板": f"{ONLINE}#{o['id']}", "看过片没有": seen(o)}
                      for i, (sc, o, why) in enumerate(rows, 1)],
            "看板上一起看": f"{ONLINE}#like:{id}",
            "镜头描述": f"库里有镜头级描述的 {ix.n_shots} 条，" + ("两条都有时已算进相似分。" if ix.n_shots else "现在还没有，只按字段算。"),
            "下一步": "把「看板上一起看」链接发给用户（第一格是原来那条，方便对照），让他挑；拍板后 record_pick 记下。"}


def record_pick(project, chosen, candidates=None, user_words="", rejected=None, direction="", note=""):
    if isinstance(chosen, str):
        chosen = [x for x in re.split(r"[\s,，]+", chosen) if x]
    if isinstance(candidates, str):
        candidates = [x for x in re.split(r"[\s,，]+", candidates) if x]
    known = {s["id"] for s in catalog() + pool()}
    unknown = [x for x in (chosen or []) + (candidates or []) if x not in known]
    row = sim.record_pick(project, candidates or [], chosen, user_words=user_words, rejected=rejected,
                          direction=direction, note=note, by="AI")
    out = {"记下了": row, "存在": str(sim.PICKS)}
    if unknown:
        out["提醒"] = f"这些卡号库里没有，检查一下：{unknown}"
    return out


def pick_history(project="", limit=20):
    p = sim.Picks()
    rows = [r for r in p.rows if not project or project in (r.get("project") or "")]
    cat = {s["id"]: s for s in catalog()}
    t = lambda i: (cat.get(i) or {}).get("title") or i
    return {"共": len(rows), "最近的": [{**r, "选了": [t(i) for i in r.get("chosen") or []]} for r in rows[-int(limit or 20):][::-1]],
            "最常被选": [{"id": i, "片名": t(i), "次数": n} for i, n in p.chosen.most_common(10)]}


TOOLS = [
    {"name": "search_videos",
     "description": "在爆款视频库里搜参考片：产品发布片、功能演示、品牌片、电视广告、信息流广告、口播广告、AI 制作的宣传片和短片。每条有原片链接、品牌、行业、时长、发布时间、播放点赞（注明采集日期）、风格手法标签和一句话看点。做片前用它挑 3–5 条同类参考片给用户看，再去看原片拆结构。",
     "inputSchema": {"type": "object", "properties": {
         "query": {"type": "string", "description": "关键词，中英文都行，空格分开要同时命中：品牌、片名、标签、赛道，如『Runway 口播』『三维渲染 耳机』『视频生成 快剪』。单个字只在片名、品牌、标签里找；没有全中的会给部分命中的并标「中了」；什么都不填不返回结果"},
         "product": {"type": "string", "description": "给什么产品做的：视频与图像生成工具 / Agent与办公效率 / 开发者工具与编程 / 大模型与AI助手 / 语音与音乐AI / 其他软件与互联网服务 / 硬件与机器人 / 手机电脑等消费电子 / 汽车 / 食品饮料 / 服饰运动 / 美妆个护 / 游戏娱乐 / 金融与电商零售 / 公益文旅及其他品牌 / 非产品（个人作品或短片）"},
         "learn": {"type": "string", "description": "想学哪一点：开头钩子 / 节奏与剪辑 / 界面动效 / 文案与结构 / 画面与运镜 / 声音与配乐 / 故事与情感 / 幽默与创意 / AI制作手法 / 结尾引导"},
         "form": {"type": "string", "description": "画面形式：界面录屏与动效 / 真人口播 / 实拍 / 三维渲染 / 图形动画 / AI生成影像 / 混合"},
         "tier": {"type": "string", "enum": ["精选", "备选", "全部"], "description": "默认 精选（评审过、值得模仿学习的几百条）；精选里不够再填 全部。product / learn / form 只有评审过的条目才有"},
         "kind": {"type": "string", "enum": KINDS, "description": "片种"},
         "industry": {"type": "string", "description": "行业：" + " / ".join(INDUSTRIES) + "；AI与软件 下面还能填细分赛道词，如『视频生成』『开发者工具』"},
         "ai_made": {"type": "string", "enum": ["AI", "全AI", "部分AI", "非AI", "不确定"], "description": "是不是 AI 制作的；填 AI = 全AI 或 部分AI"},
         "region": {"type": "string", "enum": ["国内", "海外"]},
         "source": {"type": "string", "description": "来源短名，先用 list_facets 看有哪些"},
         "min_views": {"type": "integer", "description": "播放量下限，如 1000000"},
         "min_duration": {"type": "number", "description": "时长下限（秒）"},
         "max_duration": {"type": "number", "description": "时长上限（秒），如只要 30 秒内的填 30"},
         "since": {"type": "string", "description": "只要这天之后发布的，YYYY-MM-DD"},
         "picked_only": {"type": "boolean", "description": "只要人挑过的（奖项榜单、策展人打分、团队标记、人工整理的来源）"},
         "award_only": {"type": "boolean", "description": "只要获奖 / 上榜的"},
         "include_low_conf": {"type": "boolean", "description": "按片种筛时默认去掉分类可信度「低」的（片种是按标题关键词或机器低置信度猜的）；要把它们也算上填 true"},
         "sort": {"type": "string", "enum": ["default", "views", "new", "likes"], "description": "default＝人挑过的在前再按热度"},
         "limit": {"type": "integer", "default": 15}}}},
    {"name": "get_video",
     "description": "按卡号取一条参考片的全部信息：链接、数据、标签、看点、发布文案节选；MCP 广告还有逐条拆解（开头 3 秒、卖点、录屏和成片出现时间、结尾）。",
     "inputSchema": {"type": "object", "required": ["id"], "properties": {"id": {"type": "string", "description": "卡号，如 mcpads-2547591879060004"}}}},
    {"name": "search_shots",
     "description": "按片段找参考：在看过片的镜头级描述里搜（Neon 看原片写的：逐镜头起止秒、景别、运镜、画面、字卡、声音，和每条最值得学的几处）。用户说『想要开头 3 秒产品特写加大字卡』『结尾 logo 落版配音效』『鼓点卡点快切』这种具体某一段的样子时用它，返回带秒数的片段和能跳到那一秒的原片链接。只覆盖已经拆过镜头的精选（条数见返回的「有镜头描述的片」）；按整条找用 search_videos。单个字不参与（镜头描述是整段话，单字乱中），返回里会写明；多个词中一部分也给并标「中了」；「无旁白」这种否定写法不算命中；筛选词填错会列出能填的。",
     "inputSchema": {"type": "object", "properties": {
         "query": {"type": "string", "description": "这一段长什么样，中文短语，空格分开更准，如『开头 产品特写 大字卡』『界面录屏 光标点击 放大』『结尾 logo 音效』。含『开头』『结尾』会优先前 3 秒 / 最后几秒"},
         "tag": {"type": "string", "description": "只看某类值得学的片段：开头钩子 / 节奏与剪辑 / 界面动效 / 文案与结构 / 画面与运镜 / 声音与配乐 / 故事与情感 / 幽默与创意 / AI制作手法 / 结尾引导"},
         "scale": {"type": "string", "description": "只看某种景别的镜头：大远景 远景 全景 中景 近景 特写 大特写 界面全屏 界面局部 图形字卡"},
         "part": {"type": "string", "description": "只看某类段落，如 开头钩子 / 产品亮相 / 功能演示 / 行动号召"},
         "near": {"type": "string", "enum": ["开头", "结尾"], "description": "片段位置"},
         "kind": {"type": "string", "enum": KINDS, "description": "片种"},
         "product": {"type": "string", "description": "给什么产品做的，取值同 search_videos"},
         "limit": {"type": "integer", "default": 10}}}},
    {"name": "list_facets",
     "description": "列出库里有哪些片种、行业、热度档、来源、常见标签，各多少条，以及看板地址。",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "pick_wall",
     "description": "挑片墙：给一个大方向（片种或产品，也能填关键词），一次铺 9–12 条画面形式、节奏、时长、风格差得最开的参考片，带编号和看板链接（看板里点开直接播）。用户说不清想要什么时先用它让他看着挑，挑中一条再用 similar_videos 往下收窄，不要让用户描述感觉。会参考团队以前的挑选记录。",
     "inputSchema": {"type": "object", "properties": {
         "direction": {"type": "string", "description": "片种（" + " / ".join(sim.KINDS) + "）或产品（" + " / ".join(sim.PRODUCTS) + "），也能填关键词如『数字人』"},
         "n": {"type": "integer", "default": 12, "description": "铺几条，6–16"},
         "exclude": {"type": "array", "items": {"type": "string"}, "description": "换一批时把已经给用户看过的卡号放这里"},
         "tier": {"type": "string", "enum": ["精选", "全部"], "default": "精选"}}}},
    {"name": "similar_videos",
     "description": "找像这条的：给一个卡号，按片种、产品、画面形式、值得学、标签、节奏、时长的重合度（有镜头级描述时也比描述）排出最像的 6–9 条，每条说明为什么像。用户在挑片墙里挑中一条后用它收窄。",
     "inputSchema": {"type": "object", "required": ["id"], "properties": {
         "id": {"type": "string", "description": "卡号"}, "limit": {"type": "integer", "default": 9},
         "tier": {"type": "string", "enum": ["精选", "全部"], "default": "精选"}}}},
    {"name": "record_pick",
     "description": "记下一次挑选：在项目里给用户端上候选、用户拍板后调用。存本机 picks/挑选记录.jsonl（不进 git、不上网站），以后挑片墙和找相似会把团队选过的往前提。",
     "inputSchema": {"type": "object", "required": ["project", "chosen"], "properties": {
         "project": {"type": "string", "description": "项目名"},
         "chosen": {"type": "array", "items": {"type": "string"}, "description": "用户选了哪几条（卡号）"},
         "candidates": {"type": "array", "items": {"type": "string"}, "description": "这次端给用户的全部候选卡号"},
         "rejected": {"type": "array", "items": {"type": "string"}, "description": "明确不要的；不填 = 候选里没选的"},
         "user_words": {"type": "string", "description": "用户原话（为什么选、为什么不要），照抄不改写"},
         "direction": {"type": "string", "description": "这次是按什么方向挑的，如『片种:产品发布片』或『像 某卡号』"},
         "note": {"type": "string", "description": "补充"}}}},
    {"name": "pick_history",
     "description": "看以前的挑选记录：某个项目选过哪些、团队最常选哪些。",
     "inputSchema": {"type": "object", "properties": {"project": {"type": "string"}, "limit": {"type": "integer", "default": 20}}}},
]
FUNCS = {"search_videos": search_videos, "get_video": get_video, "list_facets": list_facets, "search_shots": shots.search_shots,
         "pick_wall": pick_wall, "similar_videos": similar_videos, "record_pick": record_pick, "pick_history": pick_history}


def reply(id_, result=None, error=None):
    msg = {"jsonrpc": "2.0", "id": id_}
    if error:
        msg["error"] = error
    else:
        msg["result"] = result
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def handle(req):
    m, id_ = req.get("method"), req.get("id")
    if id_ is None:
        return
    if m == "initialize":
        ver = (req.get("params") or {}).get("protocolVersion") or "2025-06-18"
        reply(id_, {"protocolVersion": ver, "capabilities": {"tools": {}},
                    "serverInfo": {"name": "baokuan-video-library", "version": "1.1.0"},
                    "instructions": "爆款视频库：做广告片、发布片、宣传片前给用户找参考片。用户说不清要什么时，先 pick_wall 铺一面差别拉开的墙让他看着挑，挑中一条用 similar_videos 往下收窄；知道要什么就 search_videos；要找某一段的样子（开头怎么开、某种镜头、结尾落版）用 search_shots 按片段搜，返回带秒数的片段。用户拍板后 record_pick 记下项目名、候选、选了哪条和原话。选定后 get_video 取全部信息，再看原片拆结构。只借结构和手法，不照搬。"})
    elif m == "ping":
        reply(id_, {})
    elif m == "tools/list":
        reply(id_, {"tools": TOOLS})
    elif m == "tools/call":
        p = req.get("params") or {}
        fn = FUNCS.get(p.get("name"))
        if not fn:
            reply(id_, error={"code": -32602, "message": f"没有这个工具：{p.get('name')}"})
            return
        try:
            a = p.get("arguments") or {}
            res = fn(**a)
            if p.get("name") in ("search_videos", "search_shots"):
                res = sou.finish(res, a.get("query", ""))
            reply(id_, {"content": [{"type": "text", "text": sou.dump(res)}]})
        except Exception as e:
            reply(id_, {"content": [{"type": "text", "text": f"出错：{e}"}], "isError": True})
    elif m in ("resources/list", "prompts/list"):
        reply(id_, {"resources": []} if m == "resources/list" else {"prompts": []})
    else:
        reply(id_, error={"code": -32601, "message": f"不支持 {m}"})


def cli(argv):
    import argparse
    ap = argparse.ArgumentParser(description="爆款视频库命令行检索")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("query", nargs="?", default="")
    for a in ("product", "learn", "form"):
        s.add_argument("--" + a, default="")
    if has_jy():
        s.add_argument("--jiang", default="", help="这条片主要在讲什么，取值看 facets")
        s.add_argument("--yang", default="", help="画面主要长什么样，取值看 facets")
    s.add_argument("--tier", default="精选")
    for a in ("kind", "industry", "ai_made", "region", "source", "since", "sort"):
        s.add_argument("--" + a, default="")
    for a in ("min_views", "limit"):
        s.add_argument("--" + a, type=int, default=0)
    for a in ("min_duration", "max_duration"):
        s.add_argument("--" + a, type=float, default=0)
    s.add_argument("--picked_only", action="store_true")
    s.add_argument("--award_only", action="store_true")
    s.add_argument("--include_low_conf", action="store_true")
    g = sub.add_parser("get")
    g.add_argument("id")
    sub.add_parser("facets")
    sp = sub.add_parser("shots", help="按片段搜（看过片的镜头描述）")
    sp.add_argument("query", nargs="?", default="")
    for a_ in ("tag", "scale", "part", "near", "kind", "product"):
        sp.add_argument("--" + a_, default="")
    sp.add_argument("--limit", type=int, default=10)
    w = sub.add_parser("wall")
    w.add_argument("direction", nargs="?", default="产品发布片")
    w.add_argument("--n", type=int, default=12)
    w.add_argument("--exclude", default="")
    w.add_argument("--tier", default="精选")
    m = sub.add_parser("similar")
    m.add_argument("id")
    m.add_argument("--limit", type=int, default=9)
    m.add_argument("--tier", default="精选")
    pk = sub.add_parser("pick")
    pk.add_argument("--project", required=True)
    pk.add_argument("--chosen", required=True, help="逗号分开")
    pk.add_argument("--candidates", default="", help="逗号分开")
    pk.add_argument("--rejected", default=None, help="逗号分开；不填 = 候选里没选的")
    pk.add_argument("--words", default="", help="用户原话")
    pk.add_argument("--direction", default="")
    pk.add_argument("--note", default="")
    ph = sub.add_parser("picks")
    ph.add_argument("--project", default="")
    ph.add_argument("--limit", type=int, default=20)
    a = vars(ap.parse_args(argv))
    cmd = a.pop("cmd")
    split = lambda x: [i for i in re.split(r"[\s,，]+", x or "") if i]
    if cmd == "wall":
        return print(json.dumps(pick_wall(a["direction"], a["n"], split(a["exclude"]), a["tier"]), ensure_ascii=False, indent=1))
    if cmd == "similar":
        return print(json.dumps(similar_videos(a["id"], a["limit"], a["tier"]), ensure_ascii=False, indent=1))
    if cmd == "pick":
        rj = split(a["rejected"]) if a["rejected"] is not None else None
        return print(json.dumps(record_pick(a["project"], split(a["chosen"]), split(a["candidates"]), a["words"], rj, a["direction"], a["note"]), ensure_ascii=False, indent=1))
    if cmd == "picks":
        return print(json.dumps(pick_history(a["project"], a["limit"]), ensure_ascii=False, indent=1))
    if cmd == "shots":
        return print(json.dumps(shots.search_shots(**a), ensure_ascii=False, indent=1))
    if cmd == "search":
        a["sort"] = a["sort"] or "default"
        a["limit"] = a["limit"] or 15
        res = search_videos(**a)
    else:
        res = get_video(a["id"]) if cmd == "get" else list_facets()
    print(json.dumps(res, ensure_ascii=False, indent=1))


def main():
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", newline="\n")
    if len(sys.argv) > 1:
        return cli(sys.argv[1:])
    sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding="utf-8")
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            reply(None, error={"code": -32700, "message": "不是 JSON"})
            continue
        handle(req)


if __name__ == "__main__":
    main()
