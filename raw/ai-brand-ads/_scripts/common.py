import json,urllib.request,urllib.parse,concurrent.futures as cf,sys,os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
def oembed(vid):
    u='https://www.youtube.com/oembed?url='+urllib.parse.quote('https://www.youtube.com/watch?v='+vid,safe='')+'&format=json'
    try:
        with urllib.request.urlopen(u,timeout=30) as r:
            return r.status,json.loads(r.read().decode())
    except Exception as e:
        return getattr(e,'code',0),None
IND={'AI与软件','消费电子','汽车出行','美妆个护','食品饮料','服饰运动','游戏娱乐','金融','电商零售','文旅地产','公益政府','医疗健康','教育','家居家电','其他'}
KIND={'产品发布片','功能演示','品牌片','电视广告','信息流广告','口播广告','AI制作短片','MV与创意短片','其他'}
AI={'全AI','部分AI','非AI','不确定'}
def Y(id,brand,ind,kind,ai,tags,why,region='海外',lang='en',pub=None,maker=None,awards=None,cn=None):
    return dict(kind_src='yt',id=id,brand=brand,industry=ind,kind=kind,ai_made=ai,tags=tags.split(),why_cn=why,region=region,lang=lang,published=pub,maker=maker,awards=awards,title_cn=cn)
def B(bv,title,dur,pub,brand,ind,kind,ai,tags,why,maker=None,awards=None,cn=None):
    m,s=dur.split(':')[-2:]; h=dur.split(':')[0] if dur.count(':')==2 else 0
    return dict(kind_src='bili',id=bv,title=title,duration_s=int(h)*3600+int(m)*60+int(s),brand=brand,industry=ind,kind=kind,ai_made=ai,tags=tags.split(),why_cn=why,region='国内',lang='zh',published=pub,maker=maker,awards=awards,title_cn=cn)
def build(rows,outname,page=None):
    ids=[r['id'] for r in rows if r['kind_src']=='yt']
    with cf.ThreadPoolExecutor(8) as ex: res=dict(zip(ids,ex.map(oembed,ids)))
    items=[];seen=set();bad=[]
    for r in rows:
        if r['id'] in seen: bad.append(('dup',r['id']));continue
        seen.add(r['id'])
        if r['kind_src']=='yt':
            st,j=res[r['id']]
            if st!=200: bad.append((st,r['id']));continue
            url='https://www.youtube.com/watch?v='+r['id'];title=j['title'];mk=r['maker'] or j.get('author_name')
        else:
            url='https://www.bilibili.com/video/'+r['id'];title=r['title'];mk=r['maker']
        for k,allowed in (('industry',IND),('kind',KIND),('ai_made',AI)):
            assert r[k] in allowed,(r['id'],k,r[k])
        assert 2<=len(r['tags'])<=7,(r['id'],r['tags'])
        it=dict(title=title,url=url,brand=r['brand'],maker=mk,industry=r['industry'],kind=r['kind'],ai_made=r['ai_made'],tags=r['tags'],why_cn=r['why_cn'],region=r['region'],lang=r['lang'])
        if r['title_cn']: it['title_cn']=r['title_cn']
        if r['published']: it['published']=r['published']
        if r['awards']: it['awards']=r['awards']
        if r.get('duration_s'): it['duration_s']=r['duration_s']
        if page: it['page_url']=page
        items.append(it)
    json.dump(items,open(os.path.join(ROOT,outname,'items.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(outname,len(items),'bad:',bad)
    for r in rows:
        if r['kind_src']=='yt' and res.get(r['id'],(0,))[0]==200: print(' ',r['id'],res[r['id']][1]['title'][:70])
