"""给 AI 读的小索引：catalog.json 有十几兆，AI 不该整份读。这里生成 ai/ 下的几份小文件，新会话先读它们就能挑片。
用法：python -I -X utf8 tools/build_ai_index.py      （build_catalog.py 之后跑）
- ai/速查.md：库里有什么、各分类多少条、怎么查（一屏读完）
- ai/精选-<片种>.md：每个片种「人挑过的」里热度最高的 40 条 + 没人挑过但播放最高的 20 条，一条一行
- ai/全部.jsonl：每条一行的精简版（卡号、片名、品牌、片种、行业、AI、时长、日期、播放、点赞、标签、看点、链接），方便 grep / 按行过滤
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AI = ROOT / "ai"
AI.mkdir(exist_ok=True)
cat = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
st = json.loads((ROOT / "统计.json").read_text(encoding="utf-8"))


def n(v):
    return "" if v is None else f"{v/1e8:.1f}亿" if v >= 1e8 else f"{v/1e4:.0f}万" if v >= 1e4 else str(v)


def line(s):
    stt = s.get("stats") or {}
    heat = f"{n(stt['views'])}播放" if stt.get("views") else s["heat"]
    why = (s.get("why_cn") or "").replace("\n", " ")[:110]
    return (f"- `{s['id']}`｜{s['title'][:60]}｜{s.get('brand','')}｜{round(s['duration_s']) if s.get('duration_s') else '?'}秒｜"
            f"{s.get('published') or '?'}｜{heat}｜AI:{s['ai_made']}｜{'、'.join((s.get('tags') or [])[:4])}｜{why}｜{s['url']}")


with (AI / "全部.jsonl").open("w", encoding="utf-8") as f:
    for s in cat:
        stt = s.get("stats") or {}
        f.write(json.dumps({"id": s["id"], "t": s["title"][:80], "b": s.get("brand"), "k": s["kind"], "kc": s.get("kind_conf"), "ind": s["industry"],
                            "sub": s.get("sub_industry"), "ai": s["ai_made"], "d": s.get("duration_s"), "date": s.get("published"),
                            "v": stt.get("views"), "l": stt.get("likes"), "heat": s["heat"], "pick": bool(s.get("picked")),
                            "tags": s.get("tags"), "why": (s.get("why_cn") or "")[:160], "auto": bool(s.get("why_auto")),
                            "src": s["source"], "url": s["url"]}, ensure_ascii=False, separators=(",", ":")) + "\n")
kinds = [k for k, _ in Counter(s["kind"] for s in cat).most_common()]
for k in kinds:
    L = sorted((s for s in cat if s["kind"] == k and s.get("kind_conf") != "低"), key=lambda s: -(s.get("hot_score") or 0))
    pk, rest = [s for s in L if s.get("picked")][:40], [s for s in L if not s.get("picked")][:20]
    (AI / f"精选-{k}.md").write_text(
        f"# {k}：先看这些（共 {len(L)} 条，{st['生成日期']} 生成）\n\n每行：卡号｜片名｜品牌｜时长｜发布｜热度｜AI 制作｜标签｜看点｜原片链接。"
        "要更多或换条件筛，用 mcp/server.py search（见 给AI用.md）。播放量是采集时的数，可能含广告投放。\n\n"
        f"## 人挑过的（奖项榜单 / 策展人打分 / 团队标记 / 人工整理），按热度\n\n" + ("\n".join(map(line, pk)) or "（没有）") +
        f"\n\n## 没人挑过、播放最高的\n\n" + ("\n".join(map(line, rest)) or "（没有）") + "\n", encoding="utf-8")
tbl = lambda rows: "\n".join(f"| {a} | {b} |" for a, b in rows)
(AI / "速查.md").write_text(f"""# 爆款视频库 · 速查（{st['生成日期']} 生成，{st['总条数']} 条，{st['来源数']} 个来源，人挑过的 {st['人挑过的']} 条）

这是参考片库：只有链接、数据、标签、看点，没有原片。用法和规矩看仓库根目录的 `给AI用.md`。
**别整份读 catalog.json（十几兆）**：以下命令在仓库根目录（C:/Users/langh/repos/baokuan-video-library）跑。先读本文件，再读 `ai/精选-<片种>.md`，或用命令行按条件搜：

```
python -I -X utf8 mcp/server.py search "关键词" --kind 产品发布片 --ai_made AI --min_views 100000 --picked_only --limit 10
python -I -X utf8 mcp/server.py get <卡号>
```
`ai/全部.jsonl` 是每条一行的精简版，适合 grep。

## 片种
| 片种 | 条数 |
|---|---|
{tbl(st['按片种'])}

## 来源
| 来源（search 的 --source 填短名） | 收进 |
|---|---|
{tbl((f"{r['name']}（{r['key']}）", r['收进']) for r in st['按来源'])}

## 片种分类可信度（kind_conf）
高＝人逐条看过或原站标「高」；中＝原站 / 子代理整理、只抽查过；低＝按标题关键词或机器低置信度猜的。精选清单和按片种的检索默认不含「低」。
{tbl(st['按分类可信度'])}

## AI 制作
{tbl(st['按AI制作'])}

## 行业
{tbl(st['按行业'])}

## 热度
{tbl(st['按热度'])}

## 常见标签（前 50）
{'、'.join(f"{t}({c})" for t, c in Counter(t for s in cat for t in s.get('tags') or []).most_common(50))}
""", encoding="utf-8")
print("ai/：速查.md、全部.jsonl、精选 ×", len(kinds))
