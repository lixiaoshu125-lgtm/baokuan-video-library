"""核对 Neon 的镜头表：在每个镜头中间截一帧，左上角标镜头号，拼成一张图（放缓存文件夹，不进仓库）。
不到 1 秒的快切镜头在前后多截一帧。核对的人只看这张图，逐格对照 shots/<卡号>.json。

用法：python -I -X utf8 tools/shots_sheet.py <卡号> [...]
输出：%TEMP%\\baokuan-shots-videos\\_sheets\\<卡号>.jpg，每行打印一个路径。
"""
import json, os, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(os.environ.get("TEMP", str(ROOT))) / "baokuan-shots-videos"
FONT = "C\\:/Windows/Fonts/arial.ttf"


def sheet(sid):
    d = json.loads((ROOT / "shots" / f"{sid}.json").read_text(encoding="utf-8"))
    vids = [v for v in CACHE.glob(f"{sid}.*") if v.suffix in (".mp4", ".webm", ".mkv")]
    if not vids:
        return None, "缓存里没有原片（shots_neon 默认拆完就删，核对要加 --keep-video）"
    v = vids[0]
    points = []
    for i, s in enumerate(d["shots"], 1):
        a, b = float(s["start"]), float(s["end"])
        if b - a < 1.0:
            points += [(f"{i}a", a + 0.15), (f"{i}b", max(a, b - 0.15))]
        else:
            points.append((str(i), (a + b) / 2))
    tmp = Path(tempfile.mkdtemp(prefix="sheet-"))
    for n, (lab, t) in enumerate(points):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(v), "-frames:v", "1", "-vf",
                        f"scale=320:-2,drawtext=text='{lab}':x=6:y=6:fontsize=30:fontcolor=yellow:box=1:boxcolor=black@0.6:fontfile='{FONT}'",
                        str(tmp / f"f{n:03d}.png")])
    cols = 6
    rows = (len(points) + cols - 1) // cols
    out = CACHE / "_sheets" / f"{sid}.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "1", "-i", str(tmp / "f%03d.png"),
                    "-vf", f"tile={cols}x{rows}:padding=4", "-frames:v", "1", "-q:v", "3", str(out)])
    for f in tmp.glob("*"):
        f.unlink()
    tmp.rmdir()
    return out, ""


if __name__ == "__main__":
    for sid in sys.argv[1:]:
        p, err = sheet(sid)
        print(p if p else f"{sid} {err}")
