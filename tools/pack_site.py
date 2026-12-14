"""打包在线版到 dist/site：看板放根目录，再带上给 AI 读的文件（llms.txt、ai/、catalog.json、给AI用.md、统计.json）。
用法：python -I -X utf8 tools/pack_site.py     （.github/workflows/pages.yml 每次推送 main 自动跑，发布到 GitHub Pages）
"""
import shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# 先按最新的 catalog.json 重算找相似和挑片墙（site/similar.js），免得网站上的是旧的
subprocess.run([sys.executable, "-I", "-X", "utf8", str(ROOT / "tools" / "build_similar.py")], check=True)
OUT = ROOT / "dist" / "site"
BASE = "https://lixiaoshu125-lgtm.github.io/baokuan-video-library/"
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(ROOT / "site", OUT)
shutil.copytree(ROOT / "ai", OUT / "ai")
if (ROOT / "shots").exists():   # 看过片的镜头级描述：看板详情点开时按卡号读，AI 也能直接抓 shots/<卡号>.json
    shutil.copytree(ROOT / "shots", OUT / "shots", ignore=shutil.ignore_patterns("_*"))
for f in ("catalog.json", "给AI用.md", "统计.json", "README.md"):
    shutil.copy(ROOT / f, OUT / f)
lists = sorted(p.name for p in (ROOT / "ai").glob("*-*.md"))
(OUT / "llms.txt").write_text(
    "# 爆款视频库（baokuan-video-library）\n\n"
    "找可以模仿和学习的参考片用的资源库：AI 产品的发布片和广告、用 AI 做的宣传片、传统大牌广告。精选几百条（评审过），"
    "按「给什么产品做的」和「值得学哪一点」分类，每条有原片链接、数据（注明采集日期）和一句凭什么值得学。只有链接和元数据，没有原片。\n\n"
    "## AI 怎么读（按这个顺序）\n"
    f"1. 速查（精选怎么分的、各类多少条、精选怎么定的）：{BASE}ai/速查.md\n"
    f"2. 用法和规矩：{BASE}给AI用.md\n"
    "3. 精选清单（一条一行，含原片链接；产品-＝给什么产品做的，学-＝值得学哪一点，片种-＝片种）：\n" +
    "".join(f"   - {BASE}ai/{k}\n" for k in lists) +
    f"4. 全部精选每条一行：{BASE}ai/精选.jsonl\n"
    f"5. 精选的完整字段：{BASE}catalog.json\n"
    f"6. 看过片的镜头级描述（逐镜头起止秒、景别、运镜、画面、字卡、声音，最值得学的几处带秒数）：{BASE}shots/<卡号>.json ；catalog.json 里 shots_n>0 的条目才有\n\n"
    f"人看的看板：{BASE}（网址后加 #卡号 直接打开那一条）\n"
    "仓库：https://github.com/lixiaoshu125-lgtm/baokuan-video-library\n\n"
    "注意：默认只用 tier=精选 的；「凭什么值得学」（note）和分类是模型读资料写的、没看片，用之前先看原片；"
    "播放量是 collected_at 那天的数，可能含广告投放。\n", encoding="utf-8")
(OUT / ".nojekyll").write_text("", encoding="utf-8")
print("打包好：", OUT)
