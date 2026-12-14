"""一条命令重建：补数据 → 合目录 → 下封面 → 再合目录 → 生成给 AI 读的索引 → 算看板的找相似和挑片墙（site/similar.js）。
用法：python -I -X utf8 tools/rebuild.py            （加了条目、改了 raw/ 之后跑这个就行）
      python -I -X utf8 tools/rebuild.py --no-enrich （不联网补 YouTube / B站 数据，快）
"""
import subprocess, sys
from pathlib import Path

T = Path(__file__).parent
steps = ["enrich.py", "build_catalog.py", "fetch_thumbs.py", "build_catalog.py", "build_ai_index.py", "build_similar.py"]
if "--no-enrich" in sys.argv:
    steps.remove("enrich.py")
for s in steps:
    print("==", s)
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(T / s)])
    if r.returncode:
        sys.exit(f"{s} 出错，停在这一步")
