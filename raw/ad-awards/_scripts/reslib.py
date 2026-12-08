import json, subprocess, sys, urllib.request, urllib.parse, concurrent.futures as cf, re, os

INDUSTRY = "AI与软件 消费电子 汽车出行 美妆个护 食品饮料 服饰运动 游戏娱乐 金融 电商零售 文旅地产 公益政府 医疗健康 教育 家居家电 其他".split()
KIND = "产品发布片 功能演示 品牌片 电视广告 信息流广告 口播广告 AI制作短片 MV与创意短片 其他".split()
AI = ["全AI", "部分AI", "非AI", "不确定"]

def search(q, n=6):
    r = subprocess.run(["yt-dlp", f"ytsearch{n}:{q}", "--flat-playlist", "-J"], capture_output=True, text=True, encoding="utf-8")
    try:
        d = json.loads(r.stdout)
    except Exception:
        return []
    return d.get("entries", [])

def oembed(url):
    u = "https://www.youtube.com/oembed?url=" + urllib.parse.quote(url, safe="") + "&format=json"
    try:
        with urllib.request.urlopen(u, timeout=20) as resp:
            if resp.status == 200:
                return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None

def norm(s): return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", s.lower())

def resolve(c):
    q = c["q"]; must = [norm(m) for m in c.get("must", [])]; chan = [norm(x) for x in c.get("chan", [])]
    ents = search(q)
    cands = []
    for e in ents:
        t = norm(e.get("title") or "")
        if all(m.strip() in t for m in must):
            cands.append(e)
    pick = None
    for e in cands:
        ch = norm((e.get("channel") or e.get("uploader") or ""))
        if chan and any(x.strip() in ch for x in chan):
            pick = e; break
    if not pick and cands: pick = cands[0]
    if not pick: return c, None, None
    url = "https://www.youtube.com/watch?v=" + pick["id"]
    o = oembed(url)
    return c, (pick, url), o

def run(cands, out_dir, workers=6):
    ok, bad, log = [], [], []
    with cf.ThreadPoolExecutor(workers) as ex:
        for c, pick, o in ex.map(resolve, cands):
            if not pick or not o:
                bad.append(c["title"]); log.append(f"FAIL | {c['title']} | q={c['q']}"); continue
            pk, url = pick
            item = {k: c[k] for k in c if k not in ("q", "must", "chan")}
            item["url"] = url
            item["duration_s"]=int(pk["duration"]) if pk.get("duration") else None
            item["_views"]=pk.get("view_count")
            item["cover"]="https://i.ytimg.com/vi/"+pk["id"]+"/hqdefault.jpg"
            item["_yt_title"] = o["title"]; item["_yt_channel"] = o["author_name"]
            ok.append(item)
            log.append(f"OK   | {c['title']} -> {o['title']} [{o['author_name']}] {url}")
    open(os.path.join(out_dir, "resolve_log.txt"), "w", encoding="utf-8").write("\n".join(log))
    return ok, bad

def finalize(items, path):
    seen = set(); out = []
    for it in items:
        if it["url"] in seen: continue
        seen.add(it["url"])
        it = {k: v for k, v in it.items() if not k.startswith("_")}
        for f in ["title","url","brand","industry","kind","ai_made","tags","why_cn","region"]:
            assert f in it and it[f], (f, it.get("title"))
        assert it["industry"] in INDUSTRY and it["kind"] in KIND and it["ai_made"] in AI, it["title"]
        assert 2 <= len(it["tags"]) <= 6, it["title"]
        assert 20 <= len(it["why_cn"]) <= 80, (len(it["why_cn"]), it["title"])
        out.append(it)
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return out

def c(q, must, title, brand, maker, ind, kind, tags, awards, why, page=None, region="海外", lang="en", ai="非AI", cn=None, chan=None):
    d = dict(q=q, must=must, title=title, brand=brand, industry=ind, kind=kind, ai_made=ai, tags=tags, why_cn=why, region=region, lang=lang)
    if maker: d["maker"] = maker
    if awards: d["awards"] = awards if isinstance(awards, list) else [awards]
    if page: d["page_url"] = page
    if cn: d["title_cn"] = cn
    if chan: d["chan"] = chan
    return d
