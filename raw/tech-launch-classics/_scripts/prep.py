import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reslib import *
here=os.path.dirname(os.path.abspath(__file__))
items=json.load(open(os.path.join(here,'resolved_raw.json'),encoding='utf-8'))
DROPYT={"keYat4iSYAQ","70gCxCTpvBg","N_M1noLcQYQ","7B-rzR2avR0","x3pV7rvvJQA","4Hk-F9T88MU","Spb-ka7xrR8","546ufMY7488","blzYZBswGM4","pWeCWk9M7fs","Kfad-0JcZy4","HrcpKbpuEwY","Y5FvtQomPh8","1PFkmrb4Bqg","j4fJUyEbJ3I","__ABPkb0aF8","ddTV12hErTc","Qil1fvf43iM","TFD9_8H7lPA","Tx8MS6162Ek","sFaMJjNmtG4","sHImlfVM9r4","LR04bU_yV5k"}
items=[i for i in items if i["url"].split("v=")[1] not in DROPYT]
APPLE=[("FUfGcZ092b0","Introducing the new iPhone Duo"),("Q3zwkxqh1t0","Introducing the new iPhone 18 Pro"),("u3SIKAmPXY4","Hello, MacBook Neo"),("sKJ0_NNcJzI","iPhone Air: Incredibly light and thin with pro-level performance"),("Sp54mxnWjUM","“The Dreamer”: An Apple Holiday Film featuring MacBook Neo"),("KmFPWxjmnqE","I’m Not Remarkable: Apple Products Make School More Accessible"),("N-x8Ik9G5Dg","Apple Watch — Dear Apple — Apple"),("1WLqGs7c_yA","Shot on iPhone 18 Pro: \"new trick\" by ROSÉ"),("jGztGfRujSE","iOS 26: Introducing Liquid Glass"),("MO9HJsUxEEk","Introducing the new Apple Watch Series 12: the most accurate heart rate sensing in a wearable"),("hnZI5uUSdEo","New MacBook Pro with PROLED XDR Display: The first-ever Mac with Touch"),("hkrYiZ_g9tw","Welcome Apple HomeView: Designed for life at home."),("Spb-ka7xrR8","Privacy on iPhone: Safari helps block data trackers"),("B8vBySs1oqg","Apple Accessibility: Features to make parenting more accessible."),("l40eAWni8yw","Apple Watch Fall Detection: Phil’s True Apple Watch SOS Story"),("aLLsmJfvixM","Hermitage: 5 hrs 19 min 28 sec in one continuous take - Official Trailer | Shot on iPhone"),("HjvzQeqoGRg","Apple Vision Pro: Submerged Trailer"),("77uoRieSk8s","Mac Students: The journey to great ideas in college"),("L5wx0Takylc","Wherever you are, Apple Arcade is open | Parking Lot | Apple Arcade"),("YaPx9scLwfk","Created live on Mac: “Surrender” by Labrinth"),("3WpzNmY35S4","The new Mac mini with M6"),("TNhX1uR2vO8",None),("EMmKs8vMKhU",None)]
have={i["url"].split("v=")[1] for i in items}
for vid,t in APPLE:
    if vid in have: continue
    u="https://www.youtube.com/watch?v="+vid; o=oembed(u); assert o,vid
    items.append(dict(title=o["title"],url=u,brand="Apple",industry="消费电子",kind="产品发布片",ai_made="非AI",tags=["实拍","极简"],why_cn="x",region="海外",lang="en",_yt_title=o["title"],_yt_channel=o["author_name"]))
for i in items: i["title"]=i["_yt_title"]
json.dump(items,open(os.path.join(here,'prepped.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(items))
