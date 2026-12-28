"""2026-12-27：读广告门「金瞳奖案例库」https://www.adquan.com/prizeCcma 的获奖名单（页面自己翻页用的接口），按年份翻到空为止。
如实 UA，间隔 1.5 秒。结果 ccma.json：[{id,title,brand,year,awards:[[级别,组别-奖项],...],img}]
用法：python -I -X utf8 ccma.py 2026 2025 2024 2023
"""
import json, re, sys, time, subprocess, html, os
UA = 'baokuan-video-library/1.0'
out = json.load(open('ccma.json', encoding='utf8')) if os.path.exists('ccma.json') else []
have = {(x['id'], x['year']) for x in out}
for year in sys.argv[1:]:
    for page in range(0, 12):
        r = subprocess.run(['curl', '-s', '-m', '30', '-A', UA, '-H', 'X-Requested-With: XMLHttpRequest', f'https://www.adquan.com/prizeCcma?page={page}&year={year}'], capture_output=True).stdout.decode('utf8', 'ignore')
        time.sleep(1.5)
        try:
            d = json.loads(r)['data']
        except Exception:
            print('STOP 非JSON', year, page, r[:80]); sys.exit(1)
        blocks = d.split('<div class="industry_data">')[1:] if d else []
        n = 0
        for b in blocks:
            m = re.search(r'article/(\d+)', b)
            if not m or (m.group(1), year) in have: continue
            ps = [html.unescape(re.sub(r'\s+', ' ', x)).strip() for x in re.findall(r'<p[^>]*>(.*?)</p>', b, flags=re.S)]
            img = re.search(r'industry_data_img" src="([^"]+)"', b)
            aw = ps[2:]
            out.append({'id': m.group(1), 'title': ps[0], 'brand': ps[1], 'year': year, 'awards': [aw[i:i + 2] for i in range(0, len(aw) - 1, 2)], 'img': img.group(1) if img else ''})
            have.add((m.group(1), year)); n += 1
        print(year, page, len(blocks), n, flush=True)
        if not blocks: break
    json.dump(out, open('ccma.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('共', len(out))
