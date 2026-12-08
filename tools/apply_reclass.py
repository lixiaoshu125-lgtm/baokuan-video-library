"""把 reclass/out_*.json（便宜模型按片名和文案重新分的片种）合成 tools/kind_overrides.json。
用法：python -I -X utf8 tools/apply_reclass.py   然后 tools/rebuild.py --no-enrich
覆盖表按卡号记：{"卡号": {"kind": 片种, "sure": 1/0}}。sure=1 的可信度升为「中」，sure=0 的仍是「低」。
重新分类的做法：tools/reclass 导出见 进度.md；分类标准在 reclass/说明.md。
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KIND = {"产品发布片", "功能演示", "品牌片", "电视广告", "信息流广告", "口播广告", "AI制作短片", "MV与创意短片", "科普解说", "动效片", "游戏交互", "教程", "其他"}
ovp = ROOT / "tools" / "kind_overrides.json"
ov = json.loads(ovp.read_text(encoding="utf-8")) if ovp.exists() else {}
miss = bad = 0
moves = Counter()
for f in sorted((ROOT / "reclass").glob("in_*.json")):
    o = ROOT / "reclass" / f.name.replace("in_", "out_")
    src = {x["id"]: x for x in json.loads(f.read_text(encoding="utf-8"))}
    if not o.exists():
        print(f.name, "还没有结果")
        miss += len(src)
        continue
    got = {x.get("id"): x for x in json.loads(o.read_text(encoding="utf-8")) if isinstance(x, dict)}
    for i, x in src.items():
        g = got.get(i)
        if not g or g.get("kind") not in KIND:
            bad += 1
            continue
        ov[i] = {"kind": g["kind"], "sure": 1 if g.get("sure") else 0}
        moves[(x["now"], g["kind"])] += 1
ovp.write_text(json.dumps(ov, ensure_ascii=False, indent=0), encoding="utf-8")
print(f"覆盖表 {len(ov)} 条；没结果 {miss}，结果缺或片种不合法 {bad}；拿得准 {sum(v['sure'] for v in ov.values())}")
for (a, b), n in moves.most_common(25):
    print(f"  {a} → {b}: {n}")
