"""把缓存里下好的片子交给 Neon（Gemini 4 Neon，本机 agy）看，逐镜头拆解，存成 shots/<卡号>.json。

要先跑 tools/shots_fetch.py 把片子下到缓存。要在关沙箱的终端里跑（agy 的登录信息在沙箱外）。
用法：
  python -I -X utf8 tools/shots_neon.py <卡号> [...]        # 指定几条
  python -I -X utf8 tools/shots_neon.py --all               # 缓存里所有还没拆的
  选项：--jobs 3（同时跑几条，≤4）  --model gemini-4-neon-medium  --keep-video（拆完不删原片）
输出格式说明在 tools/shots_spec.md（Neon 自己去读，任务文字里不能有英文双引号：会被 PowerShell 拆坏参数）。
Neon 原始回答存在缓存文件夹的 _neon/ 里；拆完默认删掉原片。
每条打印一行：卡号、镜头数、用时或错误。
"""
import json, re, subprocess, sys, time, os
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(os.environ.get("TEMP", str(ROOT))) / "baokuan-shots-videos"
SHOTS = ROOT / "shots"
SPEC = ROOT / "tools" / "shots_spec.md"
ASK = Path.home() / ".claude" / "skills" / "neon" / "scripts" / "ask-neon.ps1"
ERRS = SHOTS / "_errors.json"
SCALES = "大远景 远景 全景 中景 近景 特写 大特写 界面全屏 界面局部 图形字卡".split()
TAGS = "开头钩子 节奏与剪辑 界面动效 文案与结构 画面与运镜 声音与配乐 故事与情感 幽默与创意 AI制作手法 结尾引导".split()
FORMS = "界面录屏与动效 真人口播 实拍 三维渲染 图形动画 AI生成影像 混合".split()


def clean(s):
    return (s or "").replace('"', "「").replace("\n", " ")[:160]


def probe(v):
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)],
                             capture_output=True, text=True, timeout=60).stdout.strip()
        return round(float(out), 1)
    except Exception:
        return None


def validate(d, dur):
    """返回问题清单（空 = 没问题）。小问题就地修：首镜对齐 0、末镜对齐片长、相邻缝隙。"""
    probs = []
    sh = d.get("shots") or []
    if not sh:
        return ["没有 shots"]
    for i, s in enumerate(sh):
        try:
            s["start"] = round(float(s["start"]), 1); s["end"] = round(float(s["end"]), 1)
        except Exception:
            probs.append(f"第{i+1}镜秒数不是数字"); continue
        if s["end"] <= s["start"]:
            probs.append(f"第{i+1}镜 end<=start")
        if i and abs(s["start"] - sh[i - 1]["end"]) > 0.05:
            if abs(s["start"] - sh[i - 1]["end"]) <= 0.5:
                s["start"] = sh[i - 1]["end"]
            else:
                probs.append(f"第{i}–{i+1}镜之间不连续（{sh[i-1]['end']}→{s['start']}）")
        if s.get("scale") not in SCALES:
            probs.append(f"第{i+1}镜景别「{s.get('scale')}」不在取值里")
    if sh[0].get("start", 0) <= 0.5:
        sh[0]["start"] = 0.0
    if dur:
        last = sh[-1].get("end", 0)
        if abs(last - dur) <= 1.5:
            sh[-1]["end"] = dur
        else:
            probs.append(f"最后一镜结束 {last}s，片长 {dur}s")
    for lp in d.get("learn_points") or []:
        if lp.get("tag") not in TAGS:
            probs.append(f"learn_points 标签「{lp.get('tag')}」不在取值里")
    if d.get("form") not in FORMS:
        probs.append(f"form「{d.get('form')}」不在取值里")
    d["learn"] = [x for x in (d.get("learn") or []) if x in TAGS]
    if (d.get("remake") or {}).get("level") not in ("低", "中", "高"):
        probs.append("remake.level 不是 低/中/高")
    return probs


def run_one(sid, item, model, keep_video):
    vids = [v for v in CACHE.glob(f"{sid}.*") if v.suffix in (".mp4", ".webm", ".mkv")]
    if not vids:
        return sid, None, "缓存里没有原片，先跑 shots_fetch.py"
    v = vids[0]
    spec = CACHE / "_spec.md"  # 和原片放同一个文件夹：-File 方式传不了两个 -AddDir
    spec.write_text(SPEC.read_text(encoding="utf-8"), encoding="utf-8")
    dur = probe(v) or item.get("duration_s")
    # 先用 ffmpeg 测硬切，交给 Neon 当镜头边界（2026-12-13：Copilot Marcel 那条 Neon 自己编了 4 个切点、漏了 3 个）
    sys.path.insert(0, str(ROOT / "tools")); import shots_snap
    hard = shots_snap.machine_cuts(v, 10)
    cut_line = ("ffmpeg 测到的硬切（秒）：" + "、".join(f"{c:.2f}" for c in hard) +
                "。这些都是真实切点，每一个都必须是一个镜头的边界，不要合并；界面里明显的整屏切换、叠化等软过渡可以另加边界，但不要凭感觉加。\n"
                if hard else "ffmpeg 没测到硬切：可能是一镜到底或全是软过渡，按画面判断。\n")
    prompt = (f"请直接观看这个视频文件（画面和声音都要看/听）：{v}\n"
              f"片名：{clean(item.get('title'))}\n品牌/账号：{clean(item.get('brand'))}\n时长：约 {dur} 秒\n" + cut_line + "\n"
              f"输出格式和验收标准写在这个文件里，先完整读它，严格照做：{spec}\n"
              f"只交那个文件要求的 JSON 代码块。")
    raw_dir = CACHE / "_neon"; raw_dir.mkdir(parents=True, exist_ok=True)
    out = raw_dir / f"{sid}.md"
    t0 = time.time()
    p = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ASK),
                        "-Prompt", prompt, "-Out", str(out), "-AddDir", str(CACHE),
                        "-Model", model, "-TimeoutSec", "900"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=1000)
    secs = int(time.time() - t0)
    if not out.exists():
        msg = (p.stderr or p.stdout).strip().splitlines()
        return sid, None, f"Neon 没交回结果（{secs}s）：{msg[-1][:200] if msg else ''}"
    txt = out.read_text(encoding="utf-8")
    m = re.search(r"```json\s*(\{.*\})\s*```", txt, re.S) or re.search(r"(\{.*\})", txt, re.S)
    try:
        d = json.loads(m.group(1))
    except Exception as e:
        return sid, None, f"JSON 解析失败（{secs}s）：{e}"
    probs = validate(d, dur)
    if not probs:   # 切点对齐到 ffmpeg 测到的真实切点（tools/shots_snap.py）
        try:
            sys.path.insert(0, str(ROOT / "tools")); import shots_snap
            d = shots_snap.snap(d, v)
        except Exception as e:
            probs.append(f"切点对齐没做成：{e}")
    rec = {"id": sid, "video_duration": dur, "by": model, "date": str(date.today()), "secs": secs,
           "checked": "未核对", "problems": probs, **d}
    rec["shots"] = d["shots"]
    SHOTS.mkdir(exist_ok=True)
    (SHOTS / f"{sid}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    if not keep_video:
        v.unlink(missing_ok=True)
    return sid, rec, ""


def main():
    args = sys.argv[1:]
    opt = {"--jobs": "3", "--model": "gemini-4-neon-medium"}
    for k in list(opt):
        if k in args:
            i = args.index(k); opt[k] = args[i + 1]; del args[i:i + 2]
    keep = "--keep-video" in args
    args = [a for a in args if a != "--keep-video"]
    cat = {s["id"]: s for s in json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))}
    if args == ["--all"]:
        done = {p.stem for p in SHOTS.glob("*.json")}
        args = sorted({v.stem for v in CACHE.glob("*.mp4")} - done - {"_spec"})
    errs = json.loads(ERRS.read_text(encoding="utf-8")) if ERRS.exists() else {}
    with ThreadPoolExecutor(max_workers=min(4, int(opt["--jobs"]))) as ex:
        futs = [ex.submit(run_one, sid, cat.get(sid, {}), opt["--model"], keep) for sid in args]
        for f in futs:
            sid, rec, err = f.result()
            if rec:
                errs.pop(sid, None)
                print(sid, f"{len(rec['shots'])}镜", f"{rec['secs']}s", ("问题：" + "；".join(rec["problems"])) if rec["problems"] else "")
            else:
                errs[sid] = err
                print(sid, "失败", err)
            if "429" in err or "额度用完" in err:
                print("Neon 额度用完，停。"); ex.shutdown(cancel_futures=True); break
    SHOTS.mkdir(exist_ok=True)
    ERRS.write_text(json.dumps(errs, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")


if __name__ == "__main__":
    main()
