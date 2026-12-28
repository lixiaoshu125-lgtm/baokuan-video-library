"""把 curate/out_*.json（模型逐条评审的结果，标准见 curate/说明.md）合成 tools/curation.json，build_catalog.py 会读它。
用法：python -I -X utf8 tools/apply_curation.py     然后 python -I -X utf8 tools/rebuild.py --no-enrich
规则（用户 2026-12-08 定的方向：精选几百条、别删过头、每个分类至少 3 条能对比）：
- keep ≥ 4 进精选；
- keep = 3 但属于冷门类的也补进精选（THIN_P 里的产品、口播广告、信息流广告、真人口播），标 promo；
- 评审条目带 "hold": true 的不管几分都留在备选池（2026-12-28 加：有硬证据但没找到成片的，比如只有获奖名单）；
- 其余进备选池；keep = 1（不是成片）的 build 时不进库。
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THIN_P = {"汽车", "硬件与机器人", "美妆个护", "服饰运动", "游戏娱乐", "语音与音乐AI"}
R = {}
for f in sorted((ROOT / "curate").glob("out_*.json")):
    for r in json.loads(f.read_text(encoding="utf-8")):
        R[r["id"]] = r
cur = {}
for i, r in R.items():
    promo = r["keep"] == 3 and (r["kind"] in ("信息流广告", "口播广告") or r["product"] in THIN_P or r["form"] == "真人口播")
    promo = promo and not r.get("hold")
    cur[i] = {"keep": r["keep"], "tier": "精选" if (r["keep"] >= 4 or promo) and not r.get("hold") else "备选", "product": r["product"],
              "form": r["form"], "learn": r["learn"], "kind": r["kind"], "note": r["note"]}
    if promo:
        cur[i]["promo"] = True
(ROOT / "tools" / "curation.json").write_text(json.dumps(cur, ensure_ascii=False, indent=0), encoding="utf-8")
print(f"评审过 {len(cur)} 条，精选 {sum(1 for c in cur.values() if c['tier'] == '精选')} 条（其中补位 {sum(1 for c in cur.values() if c.get('promo'))} 条）")
print("分数：", sorted(Counter(c["keep"] for c in cur.values()).items()))
