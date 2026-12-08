import json, subprocess, time, os
bvs = list(dict.fromkeys(open('bvs.txt').read().strip().split(',')))
out = json.load(open('meta.json', encoding='utf8')) if os.path.exists('meta.json') else {}
n = 0
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36'
for b in bvs:
    if b in out:
        continue
    r = subprocess.run(['curl', '-s', '-m', '15', '-A', UA, 'https://api.bilibili.com/x/web-interface/view?bvid=' + b], capture_output=True).stdout.decode('utf8', 'ignore')
    try:
        j = json.loads(r)
    except Exception:
        print('bad', b, r[:60], flush=True)
        time.sleep(5)
        continue
    if j['code'] == 0:
        d = j['data']
        out[b] = {'t': d['title'], 'v': d['stat']['view'], 'l': d['stat']['like'], 'c': d['stat']['reply'], 'sh': d['stat']['share'], 'sv': d['stat']['favorite'], 'du': d['duration'], 'pd': d['pubdate'], 'pic': d['pic'], 'o': d['owner']['name'], 'tn': d['tname'], 'desc': (d.get('desc') or '')[:200]}
    else:
        out[b] = {'code': j['code']}
    n += 1
    if n % 50 == 0:
        json.dump(out, open('meta.json', 'w', encoding='utf8'), ensure_ascii=False)
        print(n, flush=True)
    time.sleep(0.8)
json.dump(out, open('meta.json', 'w', encoding='utf8'), ensure_ascii=False)
print('done', len(out))
