"""2026-12-27：读广告门案例文章页，取片名、品牌、代理、浏览量、站内视频直链。如实 UA，间隔 1.2 秒，连续 3 次非 200 就停；返回阿里云验证页（12-27 读到第 100 篇后出现）也停，不绕。
用法：python -I -X utf8 pages.py      结果 pages.json（文章号 → 字段），可断点续跑
"""
import json, re, time, subprocess, html, os, sys
UA = 'baokuan-video-library/1.0'
ids = list(json.load(open('all_list.json', encoding='utf8')).keys()) + [x['id'] for x in json.load(open('list.json', encoding='utf8'))]
ids = list(dict.fromkeys(ids))
out = json.load(open('pages.json', encoding='utf8')) if os.path.exists('pages.json') else {}
txt = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def field(s, name):
    m = re.search(name + r'：\s*</[^>]+>(.*?)</div>\s*</div>', s, flags=re.S) or re.search(name + r'：(.{0,400}?)</div>', s, flags=re.S)
    return txt(m.group(1)) if m else ''
bad = 0
for n, i in enumerate(ids):
    if i in out: continue
    r = subprocess.run(['curl', '-s', '-m', '25', '-A', UA, '-w', '\n%{http_code}', 'https://www.adquan.com/article/' + i], capture_output=True).stdout.decode('utf8', 'ignore')
    code = r[-3:]; s = r[:-4]
    time.sleep(1.2)
    if code != '200':
        bad += 1; print('非200', i, code, flush=True)
        if bad >= 3: print('STOP'); break
        continue
    if 'aliyun_waf' in s[:2000] or '<title>' not in s:
        print('STOP 返回的是阿里云验证页，不是文章', i, flush=True); break
    bad = 0
    t = re.search(r'<title>\s*(.*?)\s*\|', s, flags=re.S)
    pv = re.search(r'浏览量：(\d+)', s); pt = re.search(r'发布时间：([\d\- :]+)', s)
    vids = list(dict.fromkeys(re.findall(r'src="(https?://[^"]+\.mp4)"', s)))
    ifr = list(dict.fromkeys(re.findall(r'<iframe[^>]+src="([^"]+)"', s)))
    kw = re.search(r'name="keywords" content="([^"]*)', s); desc = re.search(r'og:description" content="([^"]*)', s); img = re.search(r'og:image" content="([^"]*)', s)
    out[i] = {'title': txt(t.group(1)) if t else '', 'pub': pt.group(1).strip() if pt else '', 'views': int(pv.group(1)) if pv else None,
              'industry': field(s, '行业'), 'type': field(s, '类型'), 'area': field(s, '地区'), 'brand': field(s, '品牌方'), 'agency': field(s, '广告创意'),
              'mp4': vids, 'iframe': ifr, 'kw': html.unescape(kw.group(1)) if kw else '', 'desc': html.unescape(desc.group(1)) if desc else '', 'img': img.group(1) if img else ''}
    if len(out) % 25 == 0:
        json.dump(out, open('pages.json', 'w', encoding='utf8'), ensure_ascii=False); print(len(out), flush=True)
json.dump(out, open('pages.json', 'w', encoding='utf8'), ensure_ascii=False)
print('done', len(out), 'of', len(ids))
