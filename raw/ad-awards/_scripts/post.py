import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from reslib import finalize
ok=json.load(open('resolved_raw.json',encoding='utf8'))
ex=set()
for d in ['cannes-lions','superbowl','yt-ads-leaderboard','tech-launch-classics']:
    for i in json.load(open(f'../../{d}/items.json',encoding='utf8')): ex.add(i['url'].split('v=')[-1][:11])
out=[]
for it in ok:
    if it['url'].split('v=')[-1] in ex: print('dup',it['title']); continue
    v=it.pop('_views',None)
    if v: it['stats']={'views':int(v),'collected_at':'2026-12-08'}
    if not it.get('duration_s'): it.pop('duration_s',None)
    out.append(it)
r=finalize(out,'../items.json'); print(len(r))
