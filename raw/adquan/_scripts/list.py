import json,re,time,subprocess,sys,html
out={}
def get(url):
    return subprocess.run(['curl','-s','-m','25','-A','Mozilla/5.0','-H','X-Requested-With: XMLHttpRequest','-H','Accept: application/json',url],capture_output=True).stdout.decode('utf8','ignore')
extra=sys.argv[1] if len(sys.argv)>1 else ''
maxp=int(sys.argv[2]) if len(sys.argv)>2 else 30
for p in range(1,maxp+1):
    r=get(f'https://www.adquan.com/case_library/index?page={p}{extra}')
    try: d=json.loads(r)['data']
    except Exception as e: print('fail',p,r[:100]);break
    items=re.findall(r'<div class="article_1">(.*?)</div>\s*</div>\s*</div>\s*</div>',d,flags=re.S) or d.split('<div class="article_1">')[1:]
    n=0
    for it in d.split('<div class="article_1">')[1:]:
        m=re.search(r'href="https://www.adquan.com/article/(\d+)"',it)
        if not m: continue
        ps=re.findall(r'<p[^>]*>(.*?)</p>',it,flags=re.S)
        img=re.search(r'article_1_img" src="([^"]+)"',it)
        out.setdefault(m.group(1),{'id':m.group(1),'desc':html.unescape(ps[0].strip()) if ps else '','date':ps[1].strip() if len(ps)>1 else '','title':html.unescape(ps[2].strip()) if len(ps)>2 else '','img':img.group(1) if img else ''});n+=1
    print(p,n,len(out))
    if n==0:break
    time.sleep(1)
json.dump(list(out.values()),open('list%s.json'%re.sub(r'\W','',extra),'w',encoding='utf8'),ensure_ascii=False,indent=0)
