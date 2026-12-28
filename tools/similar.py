"""挑片墙、找相似、挑选记录的共用算法（看板和 MCP 检索都用这一份）。

- 挑片墙 wall()：给一个大方向（片种或产品），从这类里先按质量取一批，再一条条挑「和已选的差得最远」的，
  铺 9–12 条画面形式、节奏、时长、风格各不同的片子。
- 找相似 similar()：按片种、产品、画面形式、值得学、标签、节奏、时长的重合度打分；
  库里有镜头级描述（shots/<卡号>.json / .md / .txt，或条目里的 shots 字段）时，把描述的字面重合也算进去。
- 挑选记录：picks/挑选记录.jsonl（不进 git、不上网站），一行一次挑选。MCP 检索排序时参考团队以前选过 / 没选过的。

看板是静态网页，不跑 Python：tools/build_similar.py 把每条的相似结果和每个方向的挑片墙预先算好，写进 site/similar.js。
这里改了打分，要重跑 build_similar.py（rebuild.py 和 pack_site.py 都会跑）。
"""
import json, math, re, datetime
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PICKS = ROOT / "picks" / "挑选记录.jsonl"
SHOTS = ROOT / "shots"

KINDS = ["产品发布片", "功能演示", "品牌片", "电视广告", "信息流广告", "口播广告", "AI制作短片", "MV与创意短片", "科普解说", "动效片"]
PRODUCTS = ["视频与图像生成工具", "Agent与办公效率", "开发者工具与编程", "大模型与AI助手", "语音与音乐AI", "其他软件与互联网服务", "硬件与机器人",
            "手机电脑等消费电子", "汽车", "食品饮料", "服饰运动", "美妆个护", "游戏娱乐", "金融与电商零售", "公益文旅及其他品牌", "非产品（个人作品或短片）"]
FAST = {"快剪", "高密度剪辑", "快节奏混剪", "字卡快剪", "卡点音乐", "多素材混剪", "混剪", "音乐同步"}
SLOW = {"无剪/单镜头", "极简", "纪录感", "极简排版", "无对白"}
DUR_LABEL = ["15 秒内", "15–35 秒", "35–75 秒", "75 秒–3 分", "3 分以上"]
# 标签里这些只说明「哪家模型 / 哪个平台」，不说明片子长什么样，算相似和差别时不用
# 镜头描述文件（tools/shots_neon.py 写的 shots/<卡号>.json，格式见 tools/shots_spec.md）里这些键不是画面内容，不比
SKIP_KEYS = {"problems", "errors", "error", "model", "secs", "id", "url", "path", "source", "raw", "by", "date", "checked", "video_duration"}
NOISE_TAGS = re.compile(r"^(Opus|Fable|Sonnet|Haiku|Claude|GPT|Veo|Runway|Kling|Sora|Pika|Seedance|Higgsfield|未注明型号)", re.I)


# ---------- 特征 ----------
def tempo(s):
    """剪辑节奏：快 / 中 / 慢 / 不详。先看每分钟切数，再看剪辑密度分，最后看标签。"""
    c = s.get("cuts_per_minute")
    if isinstance(c, (int, float)) and c > 0:
        return "快" if c >= 20 else "中" if c >= 8 else "慢"
    e = s.get("editing_level")
    if isinstance(e, (int, float)):
        return "快" if e >= 7 else "中" if e >= 4 else "慢"
    t = set(s.get("tags") or [])
    if t & FAST:
        return "快"
    if t & SLOW:
        return "慢"
    return "不详"


def dur_bucket(s):
    d = s.get("duration_s")
    if not d:
        return None
    return 0 if d <= 15 else 1 if d <= 35 else 2 if d <= 75 else 3 if d <= 180 else 4


def style_tags(s):
    return {t for t in (s.get("tags") or []) if not NOISE_TAGS.match(t)}


def _shot_text(s):
    """镜头级描述：条目里的 shots 字段，或 shots/<卡号>.json|.md|.txt。取出所有文字。"""
    parts = []

    def walk(x):
        if isinstance(x, str):
            parts.append(x)
        elif isinstance(x, dict):
            for k, v in x.items():
                if not str(k).startswith("_") and k not in SKIP_KEYS:
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    if s.get("shots"):
        walk(s["shots"])
    if SHOTS.is_dir():
        for ext in (".json", ".md", ".txt"):
            p = SHOTS / f"{s['id']}{ext}"
            if p.exists():
                raw = p.read_text(encoding="utf-8", errors="ignore")
                if ext == ".json":
                    try:
                        dj = json.loads(raw)
                        if isinstance(dj, dict) and str(dj.get("checked") or "").startswith("镜头描述有错"):
                            continue   # 核对出大错、待重拆的，不拿来算相似
                        walk(dj)
                    except ValueError:
                        parts.append(raw)
                else:
                    parts.append(raw)
    return " ".join(parts)


def _terms(text):
    """中文取相邻两个字，英文取整词；够粗，但不用装分词包。"""
    text = text.lower()
    out = Counter(w for w in re.findall(r"[a-z][a-z0-9\-]{2,}", text))
    for run in re.findall(r"[一-鿿]+", text):
        out.update(run[i:i + 2] for i in range(len(run) - 1))
    return out


class Index:
    def __init__(self, items):
        self.items = items
        self.by_id = {s["id"]: s for s in items}
        n = len(items)
        tag_df = Counter(t for s in items for t in style_tags(s))
        self.tag_w = {t: math.log((n + 1) / (c + 0.5)) for t, c in tag_df.items()}
        self.f = {}
        shot_tf = {}
        for s in items:
            self.f[s["id"]] = {"tempo": tempo(s), "dur": dur_bucket(s), "tags": style_tags(s), "learn": set(s.get("learn") or [])}
            txt = _shot_text(s)
            if txt.strip():
                shot_tf[s["id"]] = _terms(txt)
        df = Counter(t for tf in shot_tf.values() for t in tf)
        m = len(shot_tf) or 1
        self.shot_vec = {}
        for i, tf in shot_tf.items():
            v = {t: (1 + math.log(c)) * math.log((m + 1) / (df[t] + 0.5)) for t, c in tf.items()}
            norm = math.sqrt(sum(x * x for x in v.values())) or 1
            self.shot_vec[i] = {t: x / norm for t, x in v.items()}
        self.n_shots = len(self.shot_vec)

    def wjac(self, a, b):
        if not a or not b:
            return 0.0
        inter = sum(self.tag_w.get(t, 1) for t in a & b)
        union = sum(self.tag_w.get(t, 1) for t in a | b)
        return inter / union if union else 0.0

    def shot_sim(self, a, b):
        va, vb = self.shot_vec.get(a), self.shot_vec.get(b)
        if not va or not vb:
            return None
        if len(va) > len(vb):
            va, vb = vb, va
        return sum(x * vb.get(t, 0) for t, x in va.items())

    # ---------- 找相似 ----------
    def pair(self, s, o):
        """两条片的相似分和理由。"""
        fs, fo = self.f[s["id"]], self.f[o["id"]]
        score, why = 0.0, []
        if s.get("kind") == o.get("kind"):
            score += 3; why.append("同片种·" + s["kind"])
        if s.get("product") == o.get("product"):
            score += 3; why.append("同产品·" + s["product"])
        if s.get("form") == o.get("form") and s.get("form") != "看不出":
            score += 2; why.append("同画面·" + s["form"])
        both = fs["learn"] & fo["learn"]
        if both:
            score += 3 * len(both) / len(fs["learn"] | fo["learn"]); why.append("都值得学·" + "、".join(sorted(both)))
        j = self.wjac(fs["tags"], fo["tags"])
        if j:
            score += 4 * j
            shared = sorted(fs["tags"] & fo["tags"], key=lambda t: -self.tag_w.get(t, 1))[:3]
            why.append("共同标签·" + "、".join(shared))
        if fs["tempo"] != "不详" and fs["tempo"] == fo["tempo"]:
            score += 1; why.append("节奏都" + fs["tempo"])
        if fs["dur"] is not None and fs["dur"] == fo["dur"]:
            score += 1; why.append("时长都在" + DUR_LABEL[fs["dur"]])
        if s.get("ai_made") == o.get("ai_made") and s.get("ai_made") in ("全AI", "部分AI", "非AI"):
            score += 0.8
        if s.get("industry") == o.get("industry"):
            score += 0.4
        sh = self.shot_sim(s["id"], o["id"])
        if sh is not None:
            score += 5 * sh
            if sh >= 0.15:
                why.append(f"镜头描述相近（{sh:.2f}）")
        return score, why

    def similar(self, id, limit=9, picks=None, pool=None):
        s = self.by_id.get(id)
        if not s:
            return None
        cands = []
        for o in (pool or self.items):
            if o["id"] == s["id"]:
                continue
            sc, why = self.pair(s, o)
            sc += 0.15 * (o.get("keep") or 3)  # 同分时精选里评分高的在前
            if picks:
                b, label = picks.boost(o["id"])
                sc += b
                if label:
                    why.append(label)
            cands.append((sc, o, why))
        cands.sort(key=lambda x: -x[0])
        out, brands = [], Counter()
        for sc, o, why in cands:  # 同一品牌最多 2 条，免得一屏都是同一家的
            b = (o.get("brand") or "").strip().lower()
            if b and brands[b] >= 2:
                continue
            brands[b] += 1
            out.append((round(sc, 2), o, why))
            if len(out) >= limit:
                break
        return out

    # ---------- 挑片墙 ----------
    def dist(self, a, b):
        fa, fb = self.f[a["id"]], self.f[b["id"]]
        d = 3.0 * (a.get("form") != b.get("form"))
        d += 2.0 * (fa["tempo"] != fb["tempo"]) if "不详" not in (fa["tempo"], fb["tempo"]) else 1.0
        if fa["dur"] is not None and fb["dur"] is not None:
            d += 0.8 * min(abs(fa["dur"] - fb["dur"]), 2)
        d += 1.0 * (a.get("ai_made") != b.get("ai_made"))
        d += 2.0 * (1 - self.wjac(fa["tags"], fb["tags"]))
        d += 0.5 * (a.get("region") != b.get("region"))
        d += 1.0 * (a.get("kind") != b.get("kind")) + 1.0 * (a.get("product") != b.get("product"))
        d += 1.0 * (len(fa["learn"] & fb["learn"]) == 0)
        if (a.get("brand") or "").strip().lower() == (b.get("brand") or "").strip().lower():
            d -= 4  # 同一品牌几乎不该同时上墙
        return d

    def quality(self, s, picks=None):
        q = (s.get("keep") or 3) * 1.0 + (0.5 if s.get("picked") else 0) + 0.25 * math.log10(1 + (s.get("hot_score") or 0)) / 7 * 4
        if picks:
            q += picks.boost(s["id"])[0]
        return q

    def wall(self, pool, n=12, exclude=(), picks=None):
        """从 pool 里挑 n 条差别拉开的；exclude 是已经上过墙的卡号（换一批用）。"""
        ex = set(exclude)
        cands = sorted((s for s in pool if s["id"] not in ex), key=lambda s: -self.quality(s, picks))
        cands = cands[:max(60, n * 5)]  # 先保证质量，再在好的里面拉开差别
        if not cands:
            return []
        qmax = max(self.quality(s, picks) for s in cands) or 1
        chosen = [cands[0]]
        rest = cands[1:]
        while rest and len(chosen) < n:
            best = max(rest, key=lambda c: min(self.dist(c, p) for p in chosen) + 1.5 * self.quality(c, picks) / qmax)
            chosen.append(best)
            rest.remove(best)
        return chosen

    def facets_of(self, s):
        f = self.f[s["id"]]
        return {"画面": s.get("form"), "节奏": f["tempo"], "时长": DUR_LABEL[f["dur"]] if f["dur"] is not None else "不详",
                "片种": s.get("kind"), "产品": s.get("product"), "AI": s.get("ai_made"),
                "风格": "、".join(sorted(f["tags"], key=lambda t: -self.tag_w.get(t, 1))[:2])}


def direction_pool(items, direction):
    """方向 = 片种名 或 产品名；都不是就当关键词（空格分开要同时命中）。返回 (说明, 候选)。"""
    d = (direction or "").strip()
    if d in KINDS:
        return f"片种：{d}", [s for s in items if s.get("kind") == d]
    if d in PRODUCTS:
        return f"产品：{d}", [s for s in items if s.get("product") == d]
    hit = [p for p in PRODUCTS if d and d in p] + [k for k in KINDS if d and d in k]
    if len(hit) == 1:
        return direction_pool(items, hit[0])
    words = [w for w in re.split(r"[\s,，、]+", d.lower()) if w]
    if not words:
        return "全部精选", list(items)
    hay = lambda s: " ".join(str(s.get(k) or "") for k in ("title", "title_cn", "brand", "kind", "product", "form", "tags", "note", "why_cn", "industry", "sub_industry")).lower()
    return f"关键词：{d}", [s for s in items if all(w in hay(s) for w in words)]


# ---------- 挑选记录 ----------
class Picks:
    """picks/挑选记录.jsonl 里的历史：某条被选过几次、端上来没被选几次。"""

    def __init__(self, path=PICKS):
        self.rows = []
        if path.exists():
            for line in path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line:
                    try:
                        self.rows.append(json.loads(line))
                    except ValueError:
                        pass
        self.chosen = Counter(i for r in self.rows for i in r.get("chosen") or [])
        self.rejected = Counter(i for r in self.rows for i in r.get("rejected") or [])

    def boost(self, id):
        c, r = self.chosen.get(id, 0), self.rejected.get(id, 0)
        if not c and not r:
            return 0.0, ""
        b = min(1.5, 0.6 * c) - min(0.8, 0.2 * r)
        label = "团队以前" + "，".join(x for x in (f"选过 {c} 次" if c else "", f"端上来没选 {r} 次" if r else "") if x)
        return b, label


def record_pick(project, candidates, chosen, user_words="", rejected=None, direction="", note="", by="AI", path=PICKS):
    candidates = [c for c in (candidates or []) if c]
    chosen = [c for c in (chosen or []) if c]
    if not project or not chosen:
        raise ValueError("project（项目名）和 chosen（用户选了哪条）必须填")
    if rejected is None:
        rejected = [c for c in candidates if c not in chosen]
    row = {"time": datetime.datetime.now().isoformat(timespec="seconds"), "project": project, "direction": direction,
           "candidates": candidates or chosen + list(rejected), "chosen": chosen, "rejected": list(rejected),
           "user_words": user_words, "note": note, "by": by}
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    return row
