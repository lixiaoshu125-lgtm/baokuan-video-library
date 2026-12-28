"""2026-12-28：逐条打开金瞳奖条目的文章链接，看页里有没有能播的成片。如实 UA，间隔 2.5 秒。
见到阿里云验证页、403 / 412 或别的非 200 就停，不重试；没查到的留空。结果 film_check.json：文章号 → {status, title, mp4[], iframe[]}
用法：python -I -X utf8 check_film.py
"""
import json, re, time, subprocess, os, html
UA = 'baokuan-video-library/1.0'
items = json.load(open('../items.json', encoding='utf8'))
out = json.load(open('film_check.json', encoding='utf8')) if os.path.exists('film_check.json') else {}
for it in items:
    aid = it['url'].split('/')[-1]
    if aid in out: continue
    r = subprocess.run(['curl', '-s', '-m', '25', '-A', UA, '-w', '\n%{http_code}', it['url']], capture_output=True).stdout.decode('utf8', 'ignore')
    code, s = r[-3:], r[:-4]
    if code != '200':
        print('STOP 非200', aid, code); break
    if 'aliyun_waf' in s[:3000] or '<title>' not in s:
        print('STOP 验证页', aid); break
    t = re.search(r'<title>\s*(.*?)\s*\|', s, flags=re.S)
    out[aid] = {'status': 'ok', 'title': html.unescape(t.group(1)).strip() if t else '',
                'mp4': list(dict.fromkeys(re.findall(r'src="(https?://[^"]+\.mp4)"', s))),
                'iframe': list(dict.fromkeys(re.findall(r'<iframe[^>]+src="([^"]+)"', s))),
                'video_tag': len(re.findall(r'<video\b', s))}
    json.dump(out, open('film_check.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    print(aid, len(out[aid]['mp4']), len(out[aid]['iframe']), flush=True)
    time.sleep(2.5)
print('查到', len(out), '共', len(items))
