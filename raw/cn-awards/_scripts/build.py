"""2026-12-27：从 _scripts/ccma_film_gold.json（广告门金瞳奖案例库 2023–2026 年名单里，短片 / 视频 / 影视广告 / 动画类拿到金奖以上的 60 条）生成 ../items.json。
没看过片。12-28 用 check_film.py 逐条打开了文章页（没被拦），结果在 _scripts/film_check.json：页内有站内视频或 B站 播放器的写进 film，没有的标 no_film（评审里 hold，退回备选池）。片名、品牌、奖项是名单页上的原文。
去掉：游戏 CG / PV（库不收游戏演示）、名单上片名不全的、已在 raw/adquan 里的 2 条。
用法（在 raw/cn-awards 下）：python -I -X utf8 _scripts/build.py
"""
import json, re
G = json.load(open('_scripts/ccma_film_gold.json', encoding='utf8'))
FC = json.load(open('_scripts/film_check.json', encoding='utf8'))
DROP = {'363381', '363419', '355343', '339925', '339887', '310433', '334920', '323919', '356547', '352103'}
# 文章号: (品牌, 行业)；名单上品牌栏是空的或写法乱的在这里补，依据是片名
B = {'359567': ('美团', 'AI与软件'), '355713': ('美团买药', 'AI与软件'), '359836': ('小红书', 'AI与软件'), '355706': ('华为', '消费电子'), '358795': ('中国银联', '金融'),
     '352955': ('华为', '消费电子'), '364061': ('巴黎欧莱雅', '美妆个护'), '364084': ('阿里妈妈', 'AI与软件'), '358236': ('百事可乐', '食品饮料'), '353537': ('古茗', '食品饮料'),
     '355226': ('美团团购', 'AI与软件'), '363449': ('大众点评', 'AI与软件'), '356016': ('故宫博物院 × 火山引擎', 'AI与软件'), '359193': ('快手', 'AI与软件'), '351082': ('瑞幸咖啡', '食品饮料'),
     '349658': ('快手', 'AI与软件'), '349200': ('伊利', '食品饮料'), '348994': ('伊利', '食品饮料'), '355377': ('', '其他'), '355421': ('天猫', '电商零售'), '355422': ('', '其他'),
     '345359': ('特仑苏', '食品饮料'), '355451': ('阿里云', 'AI与软件'), '346515': ('华为', '消费电子'), '349616': ('美团团购', 'AI与软件'), '344802': ('大众点评', 'AI与软件'),
     '355555': ('华为', '消费电子'), '355614': ('', '其他'), '343114': ('哔哩哔哩', 'AI与软件'), '337331': ('vivo', '消费电子'), '334001': ('大众点评', 'AI与软件'), '339611': ('快手', 'AI与软件'),
     '342859': ('伊利', '食品饮料'), '338684': ('饿了么', 'AI与软件'), '336568': ('腾讯', 'AI与软件'), '338631': ('华为', '消费电子'), '339089': ('哔哩哔哩', 'AI与软件'),
     '339849': ('中国工商银行信用卡', '金融'), '343173': ('vivo', '消费电子'), '339210': ('中国银联', '金融'), '334372': ('伊利', '食品饮料'), '340056': ('华润置地', '文旅地产'),
     '315082': ('美团外卖', 'AI与软件'), '335803': ('', '其他'), '324057': ('美团', 'AI与软件'), '335791': ('海尔', '家居家电'), '317052': ('vivo', '消费电子'), '319321': ('小度', '消费电子'),
     '321905': ('哔哩哔哩', 'AI与软件'), '335777': ('联想', '消费电子')}
LV = {'评审团大奖': 4, '全场大奖': 3, '金奖': 2, '银奖': 1}
out = []
for x in G:
    if x['id'] in DROP: continue
    brand, ind = B[x['id']]
    aw = x['film_awards']; cats = ' '.join(a[1] for a in aw)
    awards = list(dict.fromkeys(f"金瞳奖 {x['year']} {a[1]} {a[0]}" for a in sorted(aw, key=lambda a: -LV.get(a[0], 0))))
    anim = bool(re.search('动画', cats)); ai = 'AI技术应用组' in cats
    kind = '电视广告' if '影视广告类' in cats and not anim else '品牌片'
    tags = ['金瞳奖'] + (['手绘动画'] if anim else []) + (['故事片'] if re.search('微电影|脚本|商业短片', cats) else [])   # 只按奖项类别标，画面没看过
    top = max(aw, key=lambda a: LV.get(a[0], 0))
    fc = FC.get(x['id']) or {}
    bv = [re.search(r'bvid=(BV\w+)', u).group(1) for u in fc.get('iframe', []) if 'bvid=' in u]
    film = ['https://www.bilibili.com/video/' + b for b in bv] or fc.get('mp4', [])
    head = (f"【没看片】文章页里有成片（12-28 打开核过，{'B站播放器' if bv else '站内视频'} {len(film)} 段）。" if film else '【只有获奖名单，没找到成片】12-28 打开文章页，页里没有视频。')
    why = head + f"{x['year']} 金瞳奖 {top[1]} {top[0]}" + (f"，另有 {len(awards) - 1} 项短片 / 视频类奖" if len(awards) > 1 else '') + f"。只知道片名和奖项：{x['title']}。" + ('名单上归在 AI 技术应用组，哪部分用了 AI 没核。' if ai else '')
    out.append({'title': x['title'], 'url': 'https://www.adquan.com/article/' + x['id'], 'page_url': 'https://www.adquan.com/prizeCcma', 'brand': brand or '（名单上没写品牌）', 'industry': ind, 'kind': kind,
                'ai_made': '部分AI' if ai else '不确定', 'tags': tags, 'awards': awards, 'why_cn': why, 'why_auto': True, 'region': '国内', 'lang': 'zh'})
for o, x in zip(out, [g for g in G if g['id'] not in DROP]):
    fc = FC.get(x['id']) or {}
    bv = [re.search(r'bvid=(BV\w+)', u).group(1) for u in fc.get('iframe', []) if 'bvid=' in u]
    film = ['https://www.bilibili.com/video/' + b for b in bv] or fc.get('mp4', [])
    if film: o['film'] = film
    else: o['no_film'] = True
json.dump(out, open('items.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(out)); print(out[0]['why_cn']); print(out[0]['awards'], out[0]['tags'])
