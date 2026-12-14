"""把精选片下到本地缓存文件夹（不在仓库里），给 Neon 看片拆镜头用。看完由 shots_clean 删掉。

用法：
  python -I -X utf8 tools/shots_fetch.py <卡号> [<卡号> ...] [--dir 缓存文件夹]
  python -I -X utf8 tools/shots_fetch.py --todo 20      # 挑 20 条还没拆过、能下的精选

能下的：YouTube / B站 / X 用 yt-dlp（720p 以内）；Meta 广告用 MCP 拆解站存的成片（media.video）。
下不了的（新片场、官网等）记进 shots/_skipped.json，写原因。
每条只打印一行：卡号、结果、大小。
"""
import json, subprocess, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DIR = Path(__import__("os").environ.get("TEMP", str(ROOT))) / "baokuan-shots-videos"
SHOTS = ROOT / "shots"
SKIP = SHOTS / "_skipped.json"
MAX_MB = 95  # Neon read_file 上限约 100 MB


def load_skip():
    return json.loads(SKIP.read_text(encoding="utf-8")) if SKIP.exists() else {}


def save_skip(d):
    SHOTS.mkdir(exist_ok=True)
    SKIP.write_text(json.dumps(d, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")


def fetch(it, out_dir):
    sid = it["id"]
    out_dir.mkdir(parents=True, exist_ok=True)
    have = list(out_dir.glob(f"{sid}.*"))
    if have:
        return have[0], ""
    vid = (it.get("media") or {}).get("video")
    if vid:
        dst = out_dir / f"{sid}.mp4"
        try:
            req = urllib.request.Request(vid, headers={"User-Agent": "baokuan-video-library/1.0"})
            with urllib.request.urlopen(req, timeout=120) as r, open(dst, "wb") as f:
                f.write(r.read())
            return dst, ""
        except Exception as e:
            dst.unlink(missing_ok=True)
            return None, f"成片下载失败：{e}"
    if it.get("platform") not in ("YouTube", "B站", "X"):
        return None, f"平台 {it.get('platform')} 没有可下载的成片"
    cmd = ["yt-dlp", "-q", "--no-warnings", "--no-playlist", "-f",
           "bv*[height<=720][ext=mp4]+ba[ext=m4a]/b[height<=720][ext=mp4]/bv*[height<=720]+ba/b[height<=720]/b",
           "--merge-output-format", "mp4", "-o", str(out_dir / f"{sid}.%(ext)s"), it["url"]]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    except subprocess.TimeoutExpired:
        return None, "yt-dlp 超时"
    have = [x for x in out_dir.glob(f"{sid}.*") if not x.name.endswith((".part", ".ytdl"))]
    if not have:
        err = (p.stderr or p.stdout).strip().splitlines()
        return None, "yt-dlp：" + (err[-1][:200] if err else "没下到")
    f = have[0]
    if f.stat().st_size > MAX_MB * 1024 * 1024:  # 太大压成 480p
        small = out_dir / f"{sid}.small.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-vf", "scale=-2:480", "-r", "15",
                        "-c:v", "libx264", "-crf", "30", "-c:a", "aac", "-b:a", "64k", str(small)])
        f.unlink()
        small.rename(out_dir / f"{sid}.mp4")
        f = out_dir / f"{sid}.mp4"
    return f, ""


def main():
    args = sys.argv[1:]
    out_dir = DEFAULT_DIR
    if "--dir" in args:
        i = args.index("--dir"); out_dir = Path(args[i + 1]); del args[i:i + 2]
    cat = {s["id"]: s for s in json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))}
    skip = load_skip()
    if "--todo" in args:
        i = args.index("--todo"); n = int(args[i + 1]); del args[i:i + 2]
        done = {p.stem for p in SHOTS.glob("*.json") if not p.name.startswith("_")}
        args = [k for k, s in sorted(cat.items(), key=lambda kv: (kv[1].get("duration_s") or 999))
                if k not in done and k not in skip][:n]
    for sid in args:
        it = cat.get(sid)
        if not it:
            print(sid, "不在精选里"); continue
        f, err = fetch(it, out_dir)
        if f:
            skip.pop(sid, None)
            print(sid, "OK", f"{f.stat().st_size/1048576:.1f}MB", f)
        else:
            skip[sid] = {"platform": it.get("platform"), "why": err, "url": it.get("url")}
            print(sid, "跳过", err)
    save_skip(skip)


if __name__ == "__main__":
    main()
