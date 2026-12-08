import json, subprocess, concurrent.futures as cf, sys
items=json.load(open('prepped.json',encoding='utf-8'))
def d(it):
    r=subprocess.run(["yt-dlp","--skip-download","--print","%(duration)s|%(description).230s","--no-warnings",it["url"]],capture_output=True,text=True,encoding="utf-8")
    return it["title"], r.stdout.strip().replace("\n"," ")
with cf.ThreadPoolExecutor(8) as ex:
    for i,(t,x) in enumerate(ex.map(d,items)): print(i,t[:70],"::",x)
