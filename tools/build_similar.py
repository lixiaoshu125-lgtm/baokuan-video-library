"""给看板预先算好「找相似」和「挑片墙」，写进 site/similar.js（看板是静态网页，不跑 Python）。
用法：python -I -X utf8 tools/build_similar.py
rebuild.py 和 pack_site.py（GitHub 上每次推送）都会跑。算法在 tools/similar.py。
不读 picks/挑选记录.jsonl：挑选记录只在本机用，不进网站。
"""
import importlib.util, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("similar", ROOT / "tools" / "similar.py")
sim = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sim)

N_SIM, N_WALL, MAX_BATCH = 9, 12, 4


def main():
    items = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    ix = sim.Index(items)
    # 只存卡号、分数和镜头描述相似度；「为什么像」看板按字段自己算，省体积
    similar = {}
    for s in items:
        row = []
        for sc, o, why in ix.similar(s["id"], N_SIM):
            sh = ix.shot_sim(s["id"], o["id"])
            row.append([o["id"], round(sc, 1)] + ([round(sh, 2)] if sh is not None else []))
        similar[s["id"]] = row
    feat = {s["id"]: [ix.f[s["id"]]["tempo"], sim.DUR_LABEL[ix.f[s["id"]]["dur"]] if ix.f[s["id"]]["dur"] is not None else "不详",
                      ix.facets_of(s)["风格"]] for s in items}
    walls = {}
    for group, names in (("片种", sim.KINDS), ("产品", sim.PRODUCTS)):
        for d in names:
            _, pool = sim.direction_pool(items, d)
            batches, seen = [], []
            while len(batches) < MAX_BATCH:
                b = ix.wall(pool, N_WALL, exclude=seen)
                if len(b) < 6 and batches:
                    break
                if not b:
                    break
                batches.append([s["id"] for s in b])
                seen += batches[-1]
            if batches:
                walls[f"{group}:{d}"] = {"n": len(pool), "batches": batches}
    out = ROOT / "site" / "similar.js"
    out.write_text("window.SIMILAR=" + json.dumps(similar, ensure_ascii=False, separators=(",", ":")) +
                   ";\nwindow.SIMFEAT=" + json.dumps(feat, ensure_ascii=False, separators=(",", ":")) +
                   ";\nwindow.WALLS=" + json.dumps(walls, ensure_ascii=False, separators=(",", ":")) +
                   ";\nwindow.SIM_META=" + json.dumps({"条数": len(items), "有镜头描述": ix.n_shots}, ensure_ascii=False) + ";\n",
                   encoding="utf-8")
    print(f"similar.js：{len(similar)} 条的相似结果，{len(walls)} 个方向的挑片墙，有镜头描述的 {ix.n_shots} 条，"
          f"{out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    sys.exit(main())
