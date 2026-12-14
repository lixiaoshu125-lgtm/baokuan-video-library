"""把 Neon 标的切点对齐到 ffmpeg 测到的真实切点（Neon 大约每秒看一帧，切点常早 0.1–0.3 秒）。

2026-12-13 试跑 10 条量过：真剪辑的片 Neon 切点多数在真实切点 1 秒内、中位早 0.07–0.26 秒；
界面录屏片里 Neon 把界面状态变化也算成镜头，机器测不到硬切，这种切点保持原样。
规则：Neon 的切点 0.6 秒内有机测切点（scdet 阈值 5）就对齐过去，否则不动；镜头标 cut=硬切(机测) / 软切(没测到)。
shots_neon.py 拆完自动调；也能单独跑：python -I -X utf8 tools/shots_snap.py <卡号> [...]（要缓存里还有原片）
"""
import json, os, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(os.environ.get("TEMP", str(ROOT))) / "baokuan-shots-videos"
WIN = 0.6


def machine_cuts(video, threshold=5):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", f"scdet=threshold={threshold}", "-an", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    return sorted({round(float(x), 2) for x in re.findall(r"lavfi\.scd\.time:\s*([\d.]+)", r.stderr)})


def snap(d, video):
    cuts = machine_cuts(video)
    sh = d.get("shots") or []
    n_snap = 0
    for i in range(1, len(sh)):
        t = sh[i]["start"]
        c = min(cuts, key=lambda c: abs(c - t), default=None)
        lo = sh[i - 1]["start"] + 0.2
        hi = sh[i]["end"] - 0.2
        if c is not None and abs(c - t) <= WIN and lo < c < hi:
            sh[i]["start"] = sh[i - 1]["end"] = round(c, 1)
            sh[i]["cut"] = "硬切(机测)"
            n_snap += 1
        else:
            sh[i]["cut"] = "软切或没测到"
    if sh:
        sh[0]["cut"] = "开头"
    d["cut_check"] = {"neon_cuts": max(0, len(sh) - 1), "snapped": n_snap, "machine_cuts": len(cuts),
                      "rule": f"Neon 切点 {WIN} 秒内有 ffmpeg scdet(5) 切点就对齐"}
    return d


if __name__ == "__main__":
    for sid in sys.argv[1:]:
        p = ROOT / "shots" / f"{sid}.json"
        vids = [v for v in CACHE.glob(f"{sid}.*") if v.suffix in (".mp4", ".webm", ".mkv")]
        if not vids:
            print(sid, "缓存里没有原片"); continue
        d = json.loads(p.read_text(encoding="utf-8"))
        if d.get("cut_check"):
            print(sid, "已经对齐过", d["cut_check"]); continue
        d = snap(d, vids[0])
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        print(sid, d["cut_check"])
