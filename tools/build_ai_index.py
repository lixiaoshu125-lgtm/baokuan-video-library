"""给 AI 读的小索引：catalog.json 有十几兆，AI 不该整份读。这里生成 ai/ 下的几份小文件，新会话先读它们就能挑片。
用法：python -I -X utf8 tools/build_ai_index.py      （build_catalog.py 之后跑）
- ai/速查.md：库里有什么、精选各分类多少条、怎么查（一屏读完）
- ai/产品-<给什么产品做的>.md、ai/学-<想学哪一点>.md、ai/片种-<片种>.md：精选里对应的条目，一条一行（评分高的在前）
- ai/精选.jsonl：全部精选，每条一行
- ai/全部.jsonl：全库（精选 + 备选池）每条一行的精简版，方便 grep / 按行过滤
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AI = ROOT / "ai"
AI.mkdir(exist_ok=True)
for old in AI.glob("*.md"):
    old.unlink()
cat = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
st = json.loads((ROOT / "统计.json").read_text(encoding="utf-8"))
sel = sorted((s for s in cat if s["tier"] == "精选"), key=lambda s: (-(s.get("keep") or 0), -(s.get("hot_score") or 0)))


def n(v):
    return "" if v is None else f"{v/1e8:.1f}亿" if v >= 1e8 else f"{v/1e4:.0f}万" if v >= 1e4 else str(v)


def line(s):
    stt = s.get("stats") or {}
    heat = f"{n(stt['views'])}播放" if stt.get("views") else s["heat"]
    return (f"- `{s['id']}`｜{s['title'][:60]}｜{s.get('brand','')}｜{round(s['duration_s']) if s.get('duration_s') else '?'}秒｜"
            f"{s.get('published') or '?'}｜{heat}｜{s['kind']}｜{s['form']}｜学：{'、'.join(s['learn'])}｜{s['note']}｜{s['url']}｜{(s.get('seen') or '没看片').split('：')[0]}")


def row(s):
    stt = s.get("stats") or {}
    return json.dumps({k: v for k, v in {
        "id": s["id"], "tier": s["tier"], "keep": s.get("keep"), "t": s["title"][:80], "b": s.get("brand"), "k": s["kind"], "kc": s.get("kind_conf"),
        "product": s.get("product"), "learn": s.get("learn"), "form": s.get("form"), "note": s.get("note"),
        "ind": s["industry"], "sub": s.get("sub_industry"), "ai": s["ai_made"], "d": s.get("duration_s"), "date": s.get("published"),
        "v": stt.get("views"), "l": stt.get("likes"), "heat": s["heat"], "pick": bool(s.get("picked")),
        "tags": s.get("tags"), "why": (s.get("why_cn") or "")[:160], "auto": bool(s.get("why_auto")),
        "src": s["source"], "url": s["url"], "seen": (s.get("seen") or "").split("，")[0]}.items() if v not in (None, [], "")}, ensure_ascii=False, separators=(",", ":")) + "\n"


(AI / "全部.jsonl").unlink(missing_ok=True)   # 备选池不上网站了，见 pool/备选池.json
with (AI / "精选.jsonl").open("w", encoding="utf-8") as f:
    f.writelines(row(s) for s in sel)

HEAD = ("每行：卡号｜片名｜品牌｜时长｜发布｜热度｜片种｜画面形式｜值得学哪一点｜凭什么值得学｜原片链接｜看过片没有（「没看片」的看点是模型读资料写的）。评分高的在前。"
        "「凭什么值得学」是模型读资料（片名、文案、数据、团队标记、奖项）写的，没看片；用之前先看原片。播放量是采集时的数，可能含广告投放。\n\n")
files = []


def dump(prefix, name, items, title):
    if not items:
        return
    fn = f"{prefix}-{name.replace('（', '-').replace('）', '').replace(' ', '')}.md"
    (AI / fn).write_text(f"# {title}（精选 {len(items)} 条，{st['生成日期']} 生成）\n\n" + HEAD + "\n".join(map(line, items)) + "\n", encoding="utf-8")
    files.append((fn, len(items)))


for p, _ in st["精选按产品"]:
    dump("产品", p, [s for s in sel if s["product"] == p], f"给「{p}」做的片")
for l, _ in st["精选按学什么"]:
    dump("学", l, [s for s in sel if l in s["learn"]], f"想学「{l}」看这些")
for k, _ in st["精选按片种"]:
    dump("片种", k, [s for s in sel if s["kind"] == k], f"片种：{k}")


def tbl(rows):
    return "\n".join(f"| {a} | {b} |" for a, b in rows)


flist = "\n".join(f"- `{fn}`（{c} 条）" for fn, c in files)
(AI / "速查.md").write_text(f"""# 爆款视频库 · 速查（{st['生成日期']} 生成）

**精选 {st['精选']} 条**（值得模仿和学习的，评审过），{st['来源数']} 个来源。没进精选的 {st['备选池']} 条不在网站上，只在本机仓库的 `pool/备选池.json`。
这是参考片库：只有链接、数据、标签、看点，没有原片。用法和规矩看仓库根目录的 `给AI用.md`。

**默认只在精选里挑。** 精选按两条线分类：给什么产品做的（product）、值得学哪一点（learn）；另有画面形式（form）和片种（kind）。
对应的清单文件（一条一行，含原片链接）就在本目录：`产品-*.md`、`学-*.md`、`片种-*.md`；全部精选在 `精选.jsonl`。
`catalog.json` 是精选的完整字段（约 2 MB）。在本机仓库（C:/Users/langh/repos/baokuan-video-library）可以用命令行搜：

```
python -I -X utf8 mcp/server.py search --product 视频与图像生成工具 --learn 开头钩子 --limit 8
python -I -X utf8 mcp/server.py search "口播" --form 真人口播
python -I -X utf8 mcp/server.py search "关键词" --tier 全部 --kind 产品发布片 --min_views 100000     （精选里不够时，到本机的备选池里找）
python -I -X utf8 mcp/server.py get <卡号>
```

## 精选 · 给什么产品做的（product）
| 产品 | 条数 |
|---|---|
{tbl(st['精选按产品'])}

## 精选 · 值得学哪一点（learn，一条可以有 1–3 个）
| 学什么 | 条数 |
|---|---|
{tbl(st['精选按学什么'])}

和别的库的对应：画面与运镜 → 运镜库（camera-move-library）；声音与配乐 → 声音库（sound-library）；界面动效、节奏与剪辑、AI制作手法 → 视频风格图鉴（video-style-atlas）；开头钩子、文案与结构、结尾引导 → 爆款拆解库。

## 精选 · 画面形式（form）
| 画面形式 | 条数 |
|---|---|
{tbl(st['精选按画面形式'])}

## 精选 · 片种（kind）
| 片种 | 条数 |
|---|---|
{tbl(st['精选按片种'])}

## 清单文件
{flist}

## 精选是怎么定的（别当成人的评价）
1. 先按硬信号从全库圈出约 1,500 条候选：公司团队标记过的、策展人打过分的、获奖上榜的、投放排名靠前的、播放和点赞率确实好的。
2. 模型逐条读资料（片名、发布文案、数据、团队标记、奖项、已有看点）打 1–5 分，并标产品、画面形式、值得学哪一点，写一句「凭什么值得学」。**模型没看片。**
3. 4 分以上进精选；冷门类别（汽车、硬件、美妆、服饰、游戏、语音、口播、信息流广告）3 分的也补进来，保证每类有得比。
4. 游戏演示、教程、访谈和发布会片段不在库里（用户定的范围：AI 产品的发布片和广告、用 AI 做的宣传片、传统大牌广告）。
`keep` 字段是分数；`note` 是那句话。

## 来源
| 来源（search 的 --source 填短名） | 收进 |
|---|---|
{tbl((f"{r['name']}（{r['key']}）", r['收进']) for r in st['按来源'])}

片种分类可信度（kind_conf）：高＝人逐条看过或原站标「高」；中＝原站 / 模型整理、只抽查过；低＝按标题猜的，按片种检索默认不含。
{tbl(st['按分类可信度'])}
""", encoding="utf-8")
print("ai/：速查.md、精选.jsonl、清单 ×", len(files))
