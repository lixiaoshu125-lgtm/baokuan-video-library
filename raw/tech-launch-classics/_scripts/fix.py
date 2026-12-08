s=open('final.py',encoding='utf-8').read()
R={"Nothing 头戴耳机 Headphone (1) 的官方片，副标题 Control your sound 聚焦声音控制。":"Nothing 头戴耳机 Headphone (1) 的官方片，副标题聚焦声音控制。",
"Nothing Phone (3a) 系列发布片，以 Power in Perspective 为题，围绕拍摄视角的卖点。":"Nothing Phone (3a) 系列发布片，以 Power in Perspective 为题，围绕拍摄视角。",
"The Browser Company 的 Arc 1.0 发布片，以 Everything or nothing 为题，是浏览器品牌叙事的参考。":"The Browser Company 的 Arc 1.0 发布片，题为 Everything or nothing，浏览器品牌叙事参考。"}
for k,v in R.items():
    assert k in s; s=s.replace(k,v)
open('final.py','w',encoding='utf-8').write(s)
