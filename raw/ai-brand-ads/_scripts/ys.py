import sys,subprocess,json,concurrent.futures as cf
qs=[l.strip() for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
n=sys.argv[2] if len(sys.argv)>2 else '3'
def f(q):
    try:
        r=subprocess.run(['yt-dlp',f'ytsearch{n}:{q}','--flat-playlist','-J'],capture_output=True,timeout=90,encoding='utf-8')
        d=json.loads(r.stdout)
        return q,[(e['id'],e.get('title'),e.get('channel') or e.get('uploader'),e.get('duration'),e.get('view_count')) for e in d['entries']]
    except Exception as ex: return q,[('ERR',str(ex)[:50],'','','')]
with cf.ThreadPoolExecutor(8) as ex:
    for q,es in ex.map(f,qs):
        print('##',q)
        for e in es: print(' ',*e,sep=' | ')
