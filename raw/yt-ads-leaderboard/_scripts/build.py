import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reslib import *
L19="https://www.brandinginasia.com/most-popular-youtube-ads-since-last-years-cannes-lions/"
L23="https://searchengineland.com/youtube-ads-leaderboard-0622-0523-427874"
L24="https://business.google.com/us/think/search-and-video/best-creative-storytelling-youtube-ads/"
A19="YouTube Cannes 广告榜 2019（2018.6–2019.5）Top 10 第 %d 名"
A23="YouTube Cannes 广告榜 2023（2022.6–2023.5）Top 10"
C=[]; a=C.append
def y(q,must,title,brand,ind,kind,tags,awards,why,page,maker=None,chan=None,lang="en",cn=None):
    a(c(q,must,title,brand,maker,ind,kind,tags,awards,why,page,lang=lang,chan=chan,cn=cn))
# 2019 list
y("Coca-Cola Vai no Gás",["vai no g"],"Coca-Cola | Vai no Gás","Coca-Cola","食品饮料","电视广告",["实拍","幽默","卡点音乐"],A19%1,"巴西市场的可口可乐广告，位列 2019 年 YouTube Cannes 榜首，靠本地化的音乐和节奏取胜。",L19,lang="pt")
y("Amazon Not Everything Makes the Cut Super Bowl 2019",["not everything makes the cut"],"Not Everything Makes the Cut – Amazon Super Bowl LIII Commercial","Amazon","消费电子","电视广告",["实拍","幽默","明星代言"],A19%2,"亚马逊 2019 年超级碗广告，以一连串让 Alexa 接管的荒诞产品为笑点，位列榜单第二。",L19,chan=["amazon"])
y("Orange GO Ali Rabie إعلان",["orange go"],"إعلان Orange GO – علي ربيع","Orange","其他","电视广告",["实拍","明星代言","幽默"],A19%3,"埃及电信商 Orange 请本地喜剧明星出演的广告，位列 2019 年榜单第三，体现中东明星代言的流量。",L19,lang="ar",cn="Orange GO 广告（阿里·拉比）")
y("QUANG HẢI THẮP LỬA NHỮNG GIẤC MƠ LG Vietnam",["quang h"],"QUANG HẢI – THẮP LỬA NHỮNG GIẤC MƠ – Vietnam","LG","消费电子","品牌片",["实拍","明星代言","情感"],A19%4,"LG 越南请足球明星阮光海出演的励志品牌片，位列 2019 年榜单第四，主打本土体育明星情感牌。",L19,lang="vi")
y("Apple iPhone XS Growth Spurt",["growth spurt"],"iPhone XS — Growth Spurt — Apple","Apple","消费电子","电视广告",["实拍","幽默","极简"],A19%5,"苹果 iPhone XS 的短广告，以成长期少年的小故事带出产品，位列 2019 年榜单第五。",L19,chan=["apple"])
y("Shopee 12.12 Birthday Sale Blackpink TVC",["shopee","blackpink"],"Shopee TVC: Shopee 12.12 Birthday Sale Blackpink (30 sec.)","Shopee","电商零售","电视广告",["实拍","明星代言","卡点音乐"],A19%6,"Shopee 请 BLACKPINK 代言的 12.12 大促广告，30 秒版，位列 2019 年榜单第六，靠粉丝带动播放。",L19,chan=["shopee"],lang="en")
y("Turkish Airlines LEGO Movie Characters Safety Video",["lego movie","safety"],"The LEGO Movie Characters present: Safety Video – Turkish Airlines","Turkish Airlines","文旅地产","品牌片",["三维渲染","幽默","混剪"],A19%7,"土耳其航空和《乐高大电影》联名的安全须知短片，把枯燥的流程用乐高角色演出来，位列榜单第七。",L19,chan=["turkish"])
y("Nike Dream Crazy Colin Kaepernick",["dream crazy"],"Nike – Dream Crazy","Nike","服饰运动","品牌片",["实拍","混剪","情感"],A19%8,"以科林·卡佩尼克的旁白串起各类运动员的画面，立场鲜明，位列 2019 年榜单第八，也是争议最大的品牌片之一。",L19,chan=["nike"])
y("Bosch Internet of Things presents #LikeABosch",["likeabosch"],"The Internet of Things presents – #LikeABosch","Bosch","家居家电","品牌片",["实拍","幽默","混剪"],A19%9,"博世用一系列夸张的物联网场景短片做病毒传播，口号 #LikeABosch，位列 2019 年榜单第九。",L19,chan=["bosch"])
y("Samsung Galaxy Note9 Fortnite Supply Drop",["fortnite"],"Galaxy Note9: Fortnite Supply Drop","Samsung","消费电子","产品发布片",["实拍","混剪","游戏娱乐"][:2]+["卡点音乐"],A19%10,"三星借 Fortnite 联名推 Note9，用游戏玩家熟悉的空投画面做钩子，位列 2019 年榜单第十。",L19,chan=["samsung"])
# 2021
y("Hyundai x BTS For the Earth",["bts","earth"],"Hyundai x BTS | For the Earth","Hyundai","汽车出行","品牌片",["实拍","明星代言","情感"],"YouTube Cannes 广告榜 2021（2020.6–2021.5）第 1 名","车企与 BTS 联名的环保主题短片，位列 2021 年榜单第一，粉丝流量和品牌主张结合得很紧。","https://www.youtube.com/ads/leaderboard/",chan=["hyundai"])
# 2023
y("Netflix Wednesday Addams Dance ad",["wednesday"],"Wednesday | Netflix","Netflix","游戏娱乐","品牌片",["实拍","电影感","混剪"],A23+" 第 1 名","Netflix《星期三》的宣传片，以舞蹈和哥特氛围制造话题，位列 2023 年榜单第一。",L23,chan=["netflix"])
y("Telecom Egypt WE Summer Campaign Akram Hosny",["we","akram"],"WE Summer Campaign (Akram Hosny)","Telecom Egypt","其他","电视广告",["实拍","明星代言","幽默"],A23+" 第 2 名","埃及电信 WE 请本地明星阿克拉姆·霍斯尼出演的夏季广告，位列 2023 年榜单第二。",L23,lang="ar")
y("Apple Introducing iPhone 14 Pro",["iphone 14 pro"],"Introducing iPhone 14 Pro","Apple","消费电子","产品发布片",["实拍","界面录屏","极简"],A23+" 第 3 名","苹果 iPhone 14 Pro 发布片，靠灵动岛和相机升级卖点，位列 2023 年榜单第三。",L23,chan=["apple"])
y("The Last of Us HBO Max Official Trailer",["last of us","trailer"],"The Last of Us | Official Trailer | HBO Max","HBO Max","游戏娱乐","品牌片",["实拍","电影感","强音效"],A23+" 第 4 名","HBO Max《最后生还者》官方预告，位列 2023 年榜单第四，靠游戏 IP 与电影化质感拉满期待。",L23,chan=["hbo","max"])
# 2024 highlights
y("Louis Vuitton Emma Stone conversation Nicolas Ghesquière",["louis vuitton","emma stone"],"Louis Vuitton conversation with Emma Stone","Louis Vuitton","服饰运动","品牌片",["实拍","纪录感","明星代言"],"YouTube 2024 年度广告案例（Think with Google）","11 分钟的对话式长内容，观看时长比行业平均高 20%，证明奢侈品也可以用长视频留住观众。",L24,chan=["louis vuitton"])
y("CeraVe Michael CeraVe Super Bowl 2024",["cerave"],"Michael CeraVe","CeraVe","美妆个护","电视广告",["实拍","明星代言","幽默"],["YouTube 2024 年度广告案例（Think with Google）","戛纳国际创意节 2024 多项大奖"],"用演员迈克尔·塞拉与品牌名 Cera 的谐音做梗，30 秒超级碗广告配合创作者内容，拿下多个戛纳奖项。",L24,chan=["cerave"])
y("Kitchenaid song from customer review ad",["kitchenaid"],"KitchenAid review song","KitchenAid","家居家电","品牌片",["实拍","幽默","MG动效"][:2]+["极简"],"YouTube 2024 年度广告案例（Think with Google）","把顾客的评论写成一首歌，用真实用户的话做创意，是用户评论转内容的做法。",L24,chan=["kitchenaid"])
y("M&S Christmas ad 2025 official",["m&s"],"M&S Christmas ad 2025","Marks & Spencer","电商零售","品牌片",["实拍","情感","故事片"],"YouTube 英国圣诞广告榜 2025（Think with Google UK）","M&S 的圣诞广告，榜单资料提到它用多次小型内容发布来延长热度，是英国圣诞广告的主力案例。","https://business.google.com/uk/think/search-and-video/youtube-christmas-ads-leaderboard-2025-uk-strategies/",chan=["marks","m&s"])
y("Waitrose Christmas ad 2024 official",["waitrose"],"Waitrose Christmas ad 2024","Waitrose & Partners","电商零售","品牌片",["实拍","情感","故事片"],"YouTube 英国圣诞广告榜 2024 第 1 名（截至 11 月 20 日，940 万播放）","Waitrose 的 2024 圣诞广告，榜单截至 11 月 20 日以 940 万播放居首，是英国圣诞季大成本片的代表。","https://www.marketing-beat.co.uk/2024/11/22/youtube-top-festive-campaigns/",chan=["waitrose"])

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    ok, bad = run(C, here)
    json.dump(ok, open(os.path.join(here, "resolved_raw.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(C), len(ok), "FAIL:", bad)
