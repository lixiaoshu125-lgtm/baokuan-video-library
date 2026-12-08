import json,re,time,subprocess,html,urllib.parse,os
def get(url):
    return subprocess.run(['curl','-s','-m','25','-A','Mozilla/5.0','-H','X-Requested-With: XMLHttpRequest',url],capture_output=True).stdout.decode('utf8','ignore')
out=json.load(open('all_list.json',encoding='utf8')) if os.path.exists('all_list.json') else {}
kws=['宣传片','品牌片','预告片','春节','形象片','短视频','影片']
for k in kws:
    for p in range(1,7):
        r=get('https://www.adquan.com/case_library/index?page=%d&keyword=%s'%(p,urllib.parse.quote(k)))
        try:d=json.loads(r)['data']
        except: break
        n=0
        for it in d.split('<div class="article_1">')[1:]:
            m=re.search(r'article/(\d+)"',it)
            if not m: continue
            ps=re.findall(r'<p[^>]*>(.*?)</p>',it,flags=re.S)
            img=re.search(r'article_1_img" src="([^"]+)"',it)
            if m.group(1) not in out:
                out[m.group(1)]={'id':m.group(1),'desc':html.unescape(ps[0].strip()),'date':ps[1].strip(),'title':html.unescape(ps[2].strip()) if len(ps)>2 else '','img':img.group(1) if img else '','kw':k};n+=1
        print(k,p,n,len(out),flush=True)
        if not d.strip(): break
        time.sleep(1)
    json.dump(out,open('all_list.json','w',encoding='utf8'),ensure_ascii=False)
