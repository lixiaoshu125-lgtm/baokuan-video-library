import json, subprocess, concurrent.futures as cf, sys
items=json.load(open('resolved_raw.json',encoding='utf-8'))
def d(it):
    r=subprocess.run(["yt-dlp","--skip-download","--print","%(description).260s","--no-warnings",it["url"]],capture_output=True,text=True,encoding="utf-8")
    return it["title"], r.stdout.strip().replace("\n"," ")
with cf.ThreadPoolExecutor(8) as ex:
    for t,x in ex.map(d,items): print(t,"::",x,"\n")
