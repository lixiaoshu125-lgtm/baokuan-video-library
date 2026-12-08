import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reslib import *
import build
C = [x for x in build.C if x["title"] in ("Louis Vuitton conversation with Emma Stone",) or x["brand"] in ("Coca-Cola","Amazon","Orange","LG","Apple","Shopee","Turkish Airlines","Nike","Bosch","Samsung","Hyundai") and x["title"] not in ("Introducing iPhone 14 Pro",)]
C = [x for x in C if x["title"] != "Introducing iPhone 14 Pro"]
a = C.append
US="https://business.google.com/us/ad-solutions/youtube-ads/best-ads/"
UK="https://business.google.com/uk/ad-solutions/youtube-ads/best-ads/"
AU="YouTube 官方「best in ads」精选页（美国站，2026-12-07 采集）"
AK="YouTube 官方「best in ads」精选页（英国站，2026-12-07 采集）"
def u(q,must,title,brand,ind,kind,tags,why,page=US,aw=AU,chan=None,ai="非AI",cn=None):
    a(c(q,must,title,brand,None,ind,kind,tags,aw,why,page,chan=chan,ai=ai,cn=cn))
u("Anthropic What we make of this moment will make this moment",["what we make of this moment"],"What we make of this moment, will make this moment.","Anthropic","AI与软件","品牌片",["实拍","极简","情感"],"Anthropic 的品牌片，标题一句话点出立场，不讲产品参数，上榜 YouTube 官方精选页。",chan=["anthropic"])
u("Adobe Firefly Introducing Creator Cards Endless Ways to Reimagine Yourself",["creator cards"],"Introducing Creator Cards, Endless Ways to Reimagine Yourself | Adobe Firefly","Adobe","AI与软件","产品发布片",["界面录屏","MG动效","字卡快剪"],"Adobe Firefly 新功能发布片，用创作者卡片把 AI 重塑形象的玩法演示一遍，功能展示直观。",chan=["adobe"])
u("Tiffany Co Love is a Gift A Tiffany Co Holiday with Amanda Seyfried",["tiffany"],"Love is a Gift—A Tiffany & Co. Holiday with Amanda Seyfried","Tiffany & Co.","服饰运动","品牌片",["实拍","明星代言","情感"],"蒂芙尼的节日品牌片，由阿曼达·塞弗里德出演，走奢侈品的温情礼赠路线。",chan=["tiffany"])
u("Chipotle From Ground to Sound London Vegetable Orchestra Beacon Street Studios",["ground to sound"],"From Ground to Sound | Chipotle x Beacon Street Studios x London Vegetable Orchestra","Chipotle","食品饮料","品牌片",["实拍","强音效","微距特写"],"墨西哥卷饼连锁与伦敦蔬菜乐团合作，用蔬菜做乐器把原料变成声音，音画节奏是看点。",chan=["chipotle"])
u("Uber Large Antiques ad",["large antiques"],"Large Antiques | Uber","Uber","汽车出行","电视广告",["实拍","幽默"],"Uber 的短广告，以搬运大件古董的情境讲运送服务，上榜官方精选页。",chan=["uber"])
u("Samsung Bedrot Galaxy Z Fold8 Flip8",["bedrot"],"Bedrot | Galaxy Z Fold and Flip8 | Samsung","Samsung","消费电子","产品发布片",["实拍","幽默","竖屏"],"三星折叠屏新品广告，以 Bedrot 这个年轻人窝在床上刷手机的说法切入，贴近 Z 世代。",chan=["samsung"])
u("Android Lando Norris x Intelligent Eyewear",["lando norris"],"Lando Norris x Intelligent Eyewear","Android","消费电子","品牌片",["实拍","明星代言","极简"],"F1 车手兰多·诺里斯代言智能眼镜，把可穿戴设备放进赛车手视角，名人加场景化展示。",chan=["android"])
u("Jeep Avengers Doomsday A Jeep 4x4 For Any Universe",["avengers"],"Jeep® | Avengers: Doomsday: A Jeep® 4x4 For Any Universe","Jeep","汽车出行","品牌片",["实拍","电影感","混剪"],"Jeep 与《复仇者联盟：末日》联动，借电影宇宙概念推销四驱车，影视 IP 联名的做法。",chan=["jeep"])
u("A Verizon Christmas Carol Jonathan Bailey Ego Nwodim",["verizon christmas carol"],"A Verizon Christmas Carol | Jonathan Bailey & Ego Nwodim","Verizon","其他","品牌片",["实拍","明星代言","幽默"],"Verizon 改编《圣诞颂歌》的节日短片，由乔纳森·贝利和伊戈·恩沃迪姆出演，借经典故事做名人喜剧。",chan=["verizon"])
u("Carhartt For Those Who Make the Holidays Possible",["holidays possible"],"For Those Who Make the Holidays Possible","Carhartt","服饰运动","品牌片",["实拍","情感","纪录感"],"工装品牌 Carhartt 的节日片，标题把视角放在让节日成为可能的工作者身上，立场与品牌调性一致。",chan=["carhartt"])
u("Nordstrom Rack Holiday 2026 Great Brands Great Prices No Drama",["nordstrom rack"],"Great Brands. Great Prices. No Drama. | Nordstrom Rack Holiday 2026","Nordstrom Rack","电商零售","电视广告",["实拍","幽默"],"折扣零售商的 2026 节日广告，以 No Drama 为主线讲折扣，上榜官方精选页。",chan=["nordstrom"])
u("Liberty Mutual Happy Birthday LiMu Emu Doug short",["happy birthday","limu"],"Happy Birthday (Short) | LiMu Emu & Doug | Liberty Mutual Insurance Commercial","Liberty Mutual","金融","电视广告",["实拍","幽默","字卡快剪"],"保险公司 LiMu Emu 与道格的系列广告短版，靠固定角色搭档累积品牌记忆。",chan=["liberty mutual"])
u("Progressive Insurance Commercial Engine's Time",["engine"],"Progressive Insurance Commercial | Engine's Time","Progressive","金融","电视广告",["实拍","幽默"],"Progressive 保险的新广告，上榜官方精选页，延续该品牌固定角色喜剧的做法。",chan=["progressive"])
u("PetSmart Holiday Pet Gifts 2026 Anything for Your Everything",["petsmart"],"Holiday Pet Gifts 2026 | Anything for Your Everything | PetSmart","PetSmart","电商零售","电视广告",["实拍","情感","幽默"],"宠物连锁的 2026 年节日广告，以 Anything for Your Everything 为口号，围绕给宠物送礼。",chan=["petsmart"])
u("Petco Holiday 2026 The Feasts They Deserve",["petco"],"The Feasts They Deserve | Petco Holiday 2026","Petco","电商零售","电视广告",["实拍","情感","幽默"],"宠物连锁 Petco 的 2026 年节日广告，以给宠物准备盛宴为主题，上榜官方精选页。",chan=["petco"])
u("Whole Foods Market Just the Facts Anthem",["just the facts"],"Just the Facts \"Anthem\" | Whole Foods Market","Whole Foods Market","食品饮料","品牌片",["实拍","字卡快剪","极简"],"全食超市 Just the Facts 系列之一，从标题看是用事实陈述的口吻讲品质标准。",chan=["whole foods"])
u("Grammarly Find the Right Tone for Confident Communication",["right tone"],"Find the Right Tone for Confident Communication with Grammarly","Grammarly","AI与软件","功能演示",["界面录屏","极简"],"Grammarly 的语气建议功能演示，把一个具体的写作场景讲清楚，上榜官方精选页。",chan=["grammarly"])
u("Kayak Meeting the family is complicated Planning the trip doesn't have to be",["kayak"],"Meeting the family is complicated. Planning the trip doesn't have to be.","Kayak","文旅地产","电视广告",["实拍","幽默"],"旅行搜索 Kayak 的广告，以见家人这一尴尬场景铺垫，再带出规划行程的功能。",chan=["kayak"])
u("Disney Holiday Short The Invisible Horse DisneyUK",["invisible horse"],"A Disney Holiday Short: The Invisible Horse","Disney","游戏娱乐","品牌片",["三维渲染","情感","故事片"],"迪士尼英国的节日短片，以隐形的马为主角讲一个温情故事，上榜英国站精选页。",page=UK,aw=AK,chan=["disney"])
u("British Airways An Original British Briefing",["original british briefing"],"British Airways | An Original British Briefing","British Airways","文旅地产","品牌片",["实拍","幽默","字卡快剪"],"英国航空以英式简报口吻做的品牌片，用国民气质做记忆点，上榜英国站精选页。",page=UK,aw=AK,chan=["british airways"])
u("Sports Direct Unwrap Potential Haaland Leah Williamson Dina Asher-Smith Henry Pollock Aitch",["unwrap potential"],"Unwrap Potential ft. Haaland, Leah Williamson, Dina Asher-Smith, Henry Pollock & Aitch","SportsDirect.com","服饰运动","品牌片",["实拍","明星代言","混剪"],"Sports Direct 的圣诞广告，哈兰德等体育与音乐名人同框，用明星阵容撑起零售促销。",page=UK,aw=AK,chan=["sports direct","sportsdirect"])
u("ASOS Hotline Ziwe Olivia Neill Harry Collett Law Roach",["asos hotline"],"ASOS Hotline Ft Ziwe, Olivia Neill, Harry Collett, Farron Clark & Stylist In Residence Law Roach","ASOS","服饰运动","品牌片",["实拍","明星代言","幽默"],"ASOS 的造型热线短片，请 Ziwe、造型师 Law Roach 等人出镜做内容，主打年轻群体。",page=UK,aw=AK,chan=["asos"])
u("Boots Christmas Advert 2026 Give It Some Boots",["boots"],"Boots Christmas Advert 2026 | Give It Some Boots","Boots","美妆个护","品牌片",["实拍","情感","幽默"],"英国药妆连锁 Boots 的 2026 年圣诞广告，口号 Give It Some Boots，上榜英国站精选页。",page=UK,aw=AK,chan=["boots"])
u("FLANNELS Christmas 2026",["flannels"],"FLANNELS Christmas 2026","Flannels","服饰运动","品牌片",["实拍","电影感"],"英国时尚零售商 Flannels 的 2026 年圣诞广告，上榜英国站精选页。",page=UK,aw=AK,chan=["flannels"])
u("Zoopla Nana's Cottage Just Ask Zoopla",["nana"],"Nana's Cottage | Just Ask Zoopla","Zoopla","文旅地产","电视广告",["实拍","幽默","故事片"],"英国房产平台 Zoopla 的 Just Ask 系列，以奶奶的小屋为场景，上榜英国站精选页。",page=UK,aw=AK,chan=["zoopla"])
u("BYD DENZA BAO 5 vs Boeing 747 180 Tonnes Just TWO Wheels for Traction",["boeing 747"],"DENZA BAO 5 vs Boeing 747 | 180 Tonnes. Just TWO Wheels for Traction.","BYD","汽车出行","品牌片",["实拍","纪录感","强音效"],"比亚迪腾势 BAO 5 与波音 747 的牵引对比，用极端实验证明牵引力，标题自带钩子。",page=UK,aw=AK,chan=["byd","denza"])
u("DFS What's Your Thing 4 60 Second Advert",["what s your thing"],"DFS | What's Your Thing 4 | 60 Second Advert","DFS","家居家电","电视广告",["实拍","幽默","卡点音乐"],"英国沙发品牌 DFS 的 What's Your Thing 系列第四集，一分钟版，靠系列设定累积记忆。",page=UK,aw=AK,chan=["dfs"])
u("Kia EV2 Kia UK",["ev2"],"The Kia EV2 | Kia UK","Kia","汽车出行","产品发布片",["实拍","三维渲染","极简"],"起亚英国为小型电动车 EV2 做的发布片，上榜英国站精选页。",page=UK,aw=AK,chan=["kia"])
u("British Airways Holidays Take Your Holiday Seriously Proposal",["take your holiday seriously"],"British Airways Holidays | Take Your Holiday Seriously | Proposal","British Airways Holidays","文旅地产","电视广告",["实拍","幽默"],"英航假期的 Take Your Holiday Seriously 系列之一，以求婚场景为题，上榜英国站精选页。",page=UK,aw=AK,chan=["british airways"])

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    ok, bad = run(C, here)
    json.dump(ok, open(os.path.join(here, "resolved_raw.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(C), len(ok), "FAIL:", bad)
