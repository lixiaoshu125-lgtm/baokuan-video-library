s=open('final.py',encoding='utf-8').read()
R={
"Ciara Miller 与 Dylan Efron 和 Dr. Orna 聊换机的疲惫，扫码迁移数据的功能点破“懒得换”，Bedrot 做话题钩子。":"两位嘉宾聊换机太累，扫码迁移数据的功能点破“懒得换”，用 Bedrot 一词做话题钩子。",
"兰多·诺里斯戴着 Gentle Monster 智能眼镜，借 Gemini 为青训车队找歌单灵感，把 AI 眼镜放进真实使用场景。":"兰多·诺里斯戴智能眼镜，借 Gemini 为青训车队找歌单灵感，把 AI 眼镜放进真实场景。",
"Any road, any universe：Jeep 借 12 月 18 日上映的《复仇者联盟：末日》做联名，影视 IP 联名的做法。":"Jeep 借 12 月 18 日上映的《复仇者联盟：末日》做联名，口号 Any road, any universe。",
"Progressive 为推广 Vehicle Protection 附加险拍的广告，上榜 YouTube 官方精选页，延续品牌固定角色喜剧。":"Progressive 为推广 Vehicle Protection 附加险拍的广告，延续品牌固定角色喜剧路线。",
"Sports Direct 把 A.I. 玩成 Athlete Intelligence，哈兰德等运动员同框，礼物要看人的潜力。":"Sports Direct 把 A.I. 玩成 Athlete Intelligence，哈兰德等同框，礼物要看人的潜力。",
"Zoopla 的 Just Ask 系列：一句 Well, that was awkward 点出尴尬场面，再引到查询房屋估值。":"Zoopla 的 Just Ask 系列：一句 Well, that was awkward 点出尴尬，再引到查房屋估值。",
"Shopee 请 BLACKPINK 代言的 12.12 大促广告，三十秒版本，位列 2019 年榜单第六，靠粉丝量带动播放。":"Shopee 请 BLACKPINK 代言的 12.12 大促广告，30 秒版，位列 2019 年榜单第六，靠粉丝带动播放。",
}
for k,v in R.items():
    if k in s: s=s.replace(k,v)
    else: print("miss",k[:20])
open('final.py','w',encoding='utf-8').write(s)
