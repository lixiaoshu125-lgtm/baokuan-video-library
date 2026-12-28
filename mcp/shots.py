"""按片段找参考：在看过片的镜头级描述（shots/<卡号>.json，Neon 看原片写的）里搜，返回带秒数的片段。

server.py 的 search_shots 工具调这里；也能单独当命令行用：
  python -I -X utf8 mcp/shots.py "开头 产品特写 大字卡"
  python -I -X utf8 mcp/shots.py "鼓点卡点 快切" --tag 节奏与剪辑 --limit 8
  python -I -X utf8 mcp/shots.py --id <卡号>        # 一条片的完整镜头表
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "shots"
ONLINE = "https://lixiaoshu125-lgtm.github.io/baokuan-video-library/"
HEAD_WORDS = ("开头", "开场", "片头", "前3秒", "前三秒", "头3秒", "第一镜", "钩子")
TAIL_WORDS = ("结尾", "收尾", "片尾", "最后", "落版", "结束")
_cache = None
BAD = "镜头描述有错"   # shots 文件的 checked 以这几个字开头：核对出大错、还没重拆的。按片段搜不返回，get 时带一句提醒，原文留着


def load():
    """读全部镜头描述，按卡号；没有 shots 文件夹时是空的。"""
    global _cache
    if _cache is None:
        _cache = {}
        cat = {}
        cp = ROOT / "catalog.json"
        if cp.exists():
            cat = {s["id"]: s for s in json.loads(cp.read_text(encoding="utf-8"))}
        for p in sorted(SHOTS.glob("*.json")) if SHOTS.exists() else []:
            if p.name.startswith("_"):
                continue
            try:
                d = json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                continue
            d["_item"] = cat.get(d.get("id") or p.stem, {})
            _cache[d.get("id") or p.stem] = d
    return _cache


def segments(d):
    """一条片拆成可搜的片段：每个镜头、每处值得学、每个段落。"""
    out = []
    for i, s in enumerate(d.get("shots") or [], 1):
        out.append({"类型": "镜头", "no": i, "start": s.get("start"), "end": s.get("end"), "w": 1.0,
                    "txt": " ".join(str(s.get(k) or "") for k in ("scale", "camera", "visual", "text", "audio", "transition")), "src": s})
    for lp in d.get("learn_points") or []:
        out.append({"类型": "值得学", "start": lp.get("start"), "end": lp.get("end"), "w": 1.3,
                    "txt": " ".join(str(lp.get(k) or "") for k in ("tag", "what", "how")), "src": lp})
    for st in d.get("structure") or []:
        out.append({"类型": "段落", "start": st.get("start"), "end": st.get("end"), "w": 0.8,
                    "txt": f"{st.get('part') or ''} {st.get('what') or ''}", "src": st})
    return out


def _words(q, dropped=None):
    """拆词。单个字不参与（镜头描述是一整段话，单字在里面到处乱中），放进 dropped 里，返回时明说。"""
    ws = [w for w in re.split(r"[\s,，、;；/+＋。]+", (q or "").lower()) if w]
    # 连在一起的中文长句（如「开头3秒产品特写加大字卡」）按常见连接字再拆一次
    out = []
    for w in ws:
        for h in HEAD_WORDS + TAIL_WORDS:  # 位置词单独处理（search_shots 里加减分），不参与字面匹配
            w = w.replace(h, " ")
        w = re.sub(r"[前头第]?\d+(\.\d+)?\s*秒(内|以内)?", " ", w)
        for x in re.split(r"[\s加和与及配带跟]|再|然后|的", w):
            if len(x) >= 2:
                out.append(x)
            elif x and dropped is not None:
                dropped.append(x)
    return out


def _bigrams(w):
    return {w[i:i + 2] for i in range(len(w) - 1)} or {w}


NEG = ("不需要", "无需", "没有", "不要", "不加", "不用", "不带", "禁止", "去掉", "无", "没", "别", "零")


def _in(w, t):
    """整词出现，且至少一处前面不是否定词（「无旁白」不算旁白）。"""
    i = t.find(w)
    while i >= 0:
        if not any(t[max(0, i - len(n)):i] == n for n in NEG):
            return True
        i = t.find(w, i + 1)
    return False


def _fuzzy(w, t):
    """近似中：四个字以上的词，拆成两字片段有六成以上在（「产品特写」→ 产品、特写都在）。
    三个字的词不算近似（以前「慢动作」只要有「动作」、「数字人」只要有「数字」就算中，乱中，2026-12-22 改）。"""
    if len(w) < 4:
        return 0.0
    bg = _bigrams(w)
    hit = sum(1 for b in bg if b in t) / len(bg)
    return hit if hit >= 0.6 else 0.0


def _score(words, txt):
    if not words:
        return 0.0
    t = txt.lower()
    tot = 0.0
    for w in words:
        if _in(w, t):
            tot += 1
        else:
            tot += 0.7 * _fuzzy(w, t)
    return tot / len(words)


def _got(words, txt):
    """这一段中了哪几个词（整词出现，或两字片段过半）。"""
    t = txt.lower()
    out = []
    for w in words:
        if _in(w, t) or _fuzzy(w, t):
            out.append(w)
    return out


def _vals(db, fn):
    from collections import Counter
    c = Counter()
    for d in db.values():
        for v in fn(d):
            if v:
                c[str(v)] += 1
    return [f"{k}（{n}）" for k, n in c.most_common(40)]


def _t(x):
    try:
        return f"{float(x):.1f}"
    except Exception:
        return "?"


def _link(item, start):
    u = item.get("url") or ""
    try:
        sec = int(float(start))
    except Exception:
        sec = 0
    if "youtube.com/watch" in u or "youtu.be/" in u:
        return u + ("&" if "?" in u else "?") + f"t={sec}"
    if "bilibili.com/video" in u:
        return u + ("&" if "?" in u else "?") + f"t={sec}"
    return u


def search_shots(query="", tag="", scale="", part="", near="", kind="", product="", limit=10, per_video=2):
    db = load()
    if not db:
        return {"共找到": 0, "说明": "还没有镜头级描述（shots/ 是空的）。"}
    dropped = []
    words = _words(query, dropped)
    qn = query or ""
    want_head = near == "开头" or any(w in qn for w in HEAD_WORDS)
    want_tail = near == "结尾" or any(w in qn for w in TAIL_WORDS)
    # 筛选词填错：列出能填的（2026-12-22）
    checks = {"tag": (tag, lambda d: [lp.get("tag") for lp in d.get("learn_points") or []], "eq"),
              "scale": (scale, lambda d: [x.get("scale") for x in d.get("shots") or []], "in"),
              "part": (part, lambda d: [x.get("part") for x in d.get("structure") or []], "in"),
              "kind": (kind, lambda d: [d["_item"].get("kind")], "eq"),
              "product": (product, lambda d: [d["_item"].get("product")], "eq")}
    for name, (v, fn, mode) in checks.items():
        if v and not any((v == str(x)) if mode == "eq" else (v in str(x or "")) for d in db.values() for x in fn(d)):
            return {"共找到片段": 0, "列出": [], "筛选词不认": f"{name}={v}：有镜头描述的 {len(db)} 条片里一条都对不上（可能是词填错了）。",
                    f"{name} 能填": _vals(db, fn)}
    filt = {k: v for k, v in dict(tag=tag, scale=scale, part=part, near=near, kind=kind, product=product).items() if v}
    if not words and not filt and not want_head and not want_tail:
        out = {"共找到片段": 0, "列出": [], "有镜头描述的片": len(db)}
        if dropped:
            out["没参与搜索的词"] = f"「{'」「'.join(dropped)}」是单个字，镜头描述是整段话，单字到处乱中，没参与搜索。换成两个字以上的词，如「光线」「光效」「猫咪」。"
            out["说明"] = "能搜的词一个都没有，所以不返回结果（不拿全部片段凑）。"
        else:
            out["说明"] = "没填搜索词也没填筛选条件，不返回结果（不拿全部片段凑）。"
        return out
    hits = []
    for sid, d in db.items():
        if str(d.get("checked") or "").startswith(BAD):
            continue
        it = d["_item"]
        if kind and it.get("kind") != kind:
            continue
        if product and it.get("product") != product:
            continue
        dur = d.get("video_duration") or it.get("duration_s") or 0
        whole = f"{d.get('search_text') or ''} {d.get('note') or ''} {d.get('rhythm') or ''}"
        bonus_whole = 0.15 * _score(words, whole) if words else 0
        for sg in segments(d):
            if tag and not (sg["类型"] == "值得学" and sg["src"].get("tag") == tag):
                continue
            if scale and not (sg["类型"] == "镜头" and scale in (sg["src"].get("scale") or "")):
                continue
            if part and not (sg["类型"] == "段落" and part in (sg["src"].get("part") or "")):
                continue
            got = _got(words, sg["txt"]) if words else []
            if words and not got:   # 2026-12-22 改：中了至少一个词就算（以前 0.34 门槛把三个词中一个的卡成 0），每条标「中了」
                continue
            sc = _score(words, sg["txt"]) if words else 0.5
            st, en = float(sg["start"] or 0), float(sg["end"] or 0)
            if not words and want_head and st > 3.0:   # 只说了「开头」「结尾」没别的词：只留那个位置的片段，不拿全部凑
                continue
            if not words and want_tail and not (dur and en >= dur - 4):
                continue
            if want_head:
                sc += 0.35 if st <= 3.0 else -0.2
            if want_tail:
                sc += 0.35 if dur and en >= dur - 4 else -0.2
            sg = {**sg, "got": got}
            hits.append((len(got) * 10 + sc * sg["w"] + bonus_whole, sid, sg))
    hits.sort(key=lambda x: -x[0])
    seen, rows = {}, []
    for sc, sid, sg in hits:
        if seen.get(sid, 0) >= per_video:
            continue
        seen[sid] = seen.get(sid, 0) + 1
        d, it, src = db[sid], db[sid]["_item"], sg["src"]
        row = {"卡号": sid, "片名": it.get("title"), "品牌": it.get("brand"), "片种": it.get("kind"),
               "片段": f"{_t(sg['start'])}–{_t(sg['end'])} 秒", "类型": sg["类型"] + (f" 第{sg['no']}镜" if sg.get("no") else ""),
               **({"匹配分": round(sc % 10, 2)} if words else {}), **({"中了": sg["got"]} if words and len(sg["got"]) < len(words) else {})}
        if sg["类型"] == "镜头":
            row.update({"景别": src.get("scale"), "运镜": src.get("camera"), "画面": src.get("visual"),
                        "画面上的字": src.get("text"), "声音": src.get("audio")})
        elif sg["类型"] == "值得学":
            row.update({"学什么": src.get("tag"), "好在哪": src.get("what"), "怎么照做": src.get("how")})
        else:
            row.update({"段落": src.get("part"), "内容": src.get("what")})
        row.update({"复刻难度": (d.get("remake") or {}).get("level"), "原片（跳到这一秒）": _link(it, sg["start"]),
                    "看板": f"{ONLINE}#{sid}", "核对": d.get("checked")})
        rows.append({k: v for k, v in row.items() if v not in (None, "", [])})
        if len(rows) >= max(1, min(int(limit or 10), 30)):
            break
    full = sum(1 for h in hits if len(h[2]["got"]) == len(words)) if words else len(hits)
    out = {"有镜头描述的片": len(db), "共找到片段": len(hits),
           "总数说明": (f"共 {len(hits)} 段，这里给 {len(rows)} 段（每条片最多 {per_video} 段）" if len(hits) > len(rows) else f"共 {len(hits)} 段，全部列出") if hits else "0 段"}
    if dropped:
        out["没参与搜索的词"] = f"「{'」「'.join(dropped)}」是单个字，镜头描述是整段话，单字到处乱中，没参与搜索。"
    if words:
        miss = [w for w in words if not any(w in h[2]["got"] for h in hits)]
        if miss:
            out["没中的词"] = f"「{'」「'.join(miss)}」在有镜头描述的 {len(db)} 条片里一条都没中。"
        if hits and full == 0 and len(words) > 1:
            out["注意"] = "没有一段同时中全部词，下面是只中了一部分的，每条看「中了」。"
    if not words:
        out["说明"] = "除了开头 / 结尾这类位置词没有别的搜索词，下面是按筛选条件和位置（开头＝前 3 秒，结尾＝最后 4 秒）列出的，没有匹配分。"
    out["列出"] = rows
    if not rows:
        out["说明"] = f"没有匹配的片段（只有 {len(db)} 条片拆过镜头，没拆过的片里可能有）：换个说法（景别、字卡、运镜、音乐这类词），或用 search_videos 按整条找。"
    out["下一步"] = "把「原片（跳到这一秒）」或看板链接给用户看那一段，让用户拍板；描述是 Neon 看片写的，「核对」为未核对的可能有小错。"
    return out


def get_shots(id):
    d = load().get(id)
    if not d:
        return None
    out = {k: v for k, v in d.items() if not k.startswith("_")}
    if str(d.get("checked") or "").startswith(BAD):
        out = {"提醒": "这份镜头描述核对出大错、还没重拆，别照着用；哪里错看 check_note", **out}
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--id"]:
        print(json.dumps(get_shots(a[1]) or {"错误": "这条没有镜头描述"}, ensure_ascii=False, indent=1)); sys.exit()
    kw = {}
    for k in ("tag", "scale", "part", "near", "kind", "product", "limit"):
        if f"--{k}" in a:
            i = a.index(f"--{k}"); kw[k] = a[i + 1]; del a[i:i + 2]
    print(json.dumps(search_shots(" ".join(a), **kw), ensure_ascii=False, indent=1))
