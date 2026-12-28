"""2026-12-27：按品牌搜 B站 官方号和它们的片。公开接口、如实 UA、间隔 1.5 秒；非 0 返回或非 JSON 就停。
用法：python -I -X utf8 search2.py users | videos
结果：users.json（品牌 → 机构认证号）、search2.json（bvid → 搜索结果里的字段）
"""
import json, subprocess, sys, time, os, re, urllib.parse
UA = 'baokuan-video-library/1.0'
BRANDS = ['小米', '大疆', 'vivo', 'OPPO', '荣耀', '华为', '一加', '影石Insta360', '理想汽车', '蔚来', '小鹏汽车', '比亚迪', '美团', '京东', '天猫', '淘宝', '支付宝', '腾讯', '网易', '哔哩哔哩', '快手', '抖音', '泡泡玛特', '安踏', '李宁', '蒙牛', '伊利', '五芳斋', '方太', '中国银联', '蜜雪冰城', '瑞幸咖啡', '喜茶', '元气森林', '珀莱雅', '联想', '海尔', '美的', '饿了么', '小红书', '知乎', '网易云音乐', '宇树科技', '追觅', '石头科技', '科沃斯', '极氪', '红旗', '耐克', '苹果']
KWS = ['宣传片', '广告', '短片']
def get(url):
    r = subprocess.run(['curl', '-s', '-m', '20', '-A', UA, url], capture_output=True).stdout.decode('utf8', 'ignore')
    time.sleep(1.5)
    try:
        j = json.loads(r)
    except Exception:
        print('STOP 非JSON', url, r[:80]); sys.exit(1)
    if j.get('code') != 0:
        print('STOP code', j.get('code'), j.get('message'), url); sys.exit(1)
    return j['data']
def load(f, d):
    return json.load(open(f, encoding='utf8')) if os.path.exists(f) else d
strip = lambda s: re.sub(r'<[^>]+>', '', s or '')
if sys.argv[1] == 'users':
    out = load('users.json', {})
    for b in BRANDS:
        if b in out: continue
        d = get('https://api.bilibili.com/x/web-interface/search/type?search_type=bili_user&keyword=' + urllib.parse.quote(b))
        out[b] = [{'mid': u['mid'], 'uname': u['uname'], 'fans': u['fans'], 'videos': u['videos'], 'verify': (u.get('official_verify') or {}).get('desc', ''), 'vtype': (u.get('official_verify') or {}).get('type')} for u in (d.get('result') or [])[:8]]
        json.dump(out, open('users.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        print(b, [(u['uname'], u['vtype'], u['fans']) for u in out[b][:4]], flush=True)
else:
    out = load('search2.json', {}); done = load('search2_done.json', [])
    kws = sys.argv[2:] or [b + ' ' + k for b in BRANDS for k in KWS]
    for kw in kws:
        if kw in done: continue
        d = get('https://api.bilibili.com/x/web-interface/search/type?search_type=video&order=click&keyword=' + urllib.parse.quote(kw))
        for v in d.get('result') or []:
            if v.get('type') != 'video': continue
            out.setdefault(v['bvid'], {'t': strip(v['title']), 'o': v['author'], 'mid': v['mid'], 'v': v['play'], 'du': v['duration'], 'pd': v['pubdate'], 'desc': (v.get('description') or '')[:200], 'tag': v.get('tag', '')[:120], 'kw': kw})
        done.append(kw)
        json.dump(out, open('search2.json', 'w', encoding='utf8'), ensure_ascii=False)
        json.dump(done, open('search2_done.json', 'w', encoding='utf8'), ensure_ascii=False)
        print(kw, len(out), flush=True)
