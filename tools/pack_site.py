"""打包在线版到 dist/site：看板放根目录，再带上给 AI 读的文件（llms.txt、ai/、catalog.json、给AI用.md、统计.json）。
用法：python -I -X utf8 tools/pack_site.py     （.github/workflows/pages.yml 每次推送 main 自动跑，发布到 GitHub Pages）
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "site"
BASE = "https://lixiaoshu125-lgtm.github.io/baokuan-video-library/"
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(ROOT / "site", OUT)
shutil.copytree(ROOT / "ai", OUT / "ai")
for f in ("catalog.json", "给AI用.md", "统计.json", "README.md"):
    shutil.copy(ROOT / f, OUT / f)
kinds = sorted(p.name for p in (ROOT / "ai").glob("精选-*.md"))
(OUT / "llms.txt").write_text(
    "# 爆款视频库（baokuan-video-library）\n\n"
    "给拆解找参考片用的资源库：产品发布片、广告、品牌片、AI 制作的宣传片等，每条有原片链接、品牌、片种、行业、时长、"
    "发布时间、播放点赞（注明采集日期）、风格手法标签、一句话看点。只有链接和元数据，没有原片。\n\n"
    "## AI 怎么读（按这个顺序，别一上来读 catalog.json，它有十几兆）\n"
    f"1. 速查（有什么、各分类多少条、字段含义）：{BASE}ai/速查.md\n"
    f"2. 用法和规矩：{BASE}给AI用.md\n"
    "3. 每个片种的精选清单（一条一行，含原片链接）：\n" +
    "".join(f"   - {BASE}ai/{k}\n" for k in kinds) +
    f"4. 每条一行的精简全表（约 6 MB，适合下载后按行过滤）：{BASE}ai/全部.jsonl\n"
    f"5. 完整目录：{BASE}catalog.json\n\n"
    f"人看的看板：{BASE}（网址后加 #卡号 直接打开那一条）\n"
    "仓库：https://github.com/lixiaoshu125-lgtm/baokuan-video-library\n\n"
    "注意：kind_conf（片种分类可信度）为「低」的是按标题猜的，按片种挑片时默认别用；why_auto=true 的看点是机器标签；"
    "播放量是 collected_at 那天的数，可能含广告投放。\n", encoding="utf-8")
(OUT / ".nojekyll").write_text("", encoding="utf-8")
print("打包好：", OUT)
