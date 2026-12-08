import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from reslib import *

P21 = "https://www.contagious.com/en/article/news-and-viewscannes-lions-film-winners-2021-7dc8a07fcc034d7c811b8564b81eaea5"
P22 = "https://shots.net/news/view/cannes-lions-2022-film-titanium-glass-and-sdg-winners"
P23 = "https://www.contagious.com/news-and-views/cannes-lions-film-winners-2023"
P24 = "https://www.contagious.com/en/article/news-and-views/cannes-lions-2024-film-winners-6db5ad5d12f940fdb30f3b18ab666c39"
P25 = "https://www.contagious.com/en/article/news-and-views/cannes-lions-2025-film-winners-8053b46448c04043bd48a6f99389601d"
P26 = "https://www.thestable.com.au/cannes-lions-winners-film-4/"

C = []
a = C.append
# ---- 2021
a(c("Lacoste Crocodile Inside BETC", ["crocodile"], "Crocodile Inside", "Lacoste", "BETC Paris", "服饰运动", "品牌片", ["实拍", "无对白", "电影感"], ["戛纳国际创意节 2021 影片类全场大奖"], "鳄鱼标志从衣服里钻出来，用超现实的悬念拍出一支没有台词的短片，品牌符号既是主角又是卖点。", P21, chan=["lacoste"]))
a(c("Nike You Can't Stop Us", ["can t stop us"], "You Can't Stop Us", "Nike", "Wieden+Kennedy Portland", "服饰运动", "品牌片", ["混剪", "情感", "卡点音乐"], ["戛纳国际创意节 2021 影片类全场大奖"], "把上百位运动员的画面按动作分屏拼接，左右镜头靠相似动作衔接，节奏流畅，剪辑本身就是创意。", P21, chan=["nike"]))
a(c("Libresse Bodyform Womb Stories", ["womb"], "#WombStories", "Libresse / Bodyform", "AMV BBDO London", "美妆个护", "品牌片", ["实拍", "情感", "纪录感"], ["戛纳国际创意节 2021 影片类全场大奖", "戛纳国际创意节 2021 钛狮全场大奖"], "直接拍女性子宫相关的真实经历，打破品类避讳，用坦率的口吻和直白画面让人记住品牌的态度。", P21))
a(c("Diesel Francesca ad", ["francesca"], "Francesca", "Diesel", "Division Paris", "服饰运动", "品牌片", ["实拍", "幽默", "超现实"], ["戛纳国际创意节 2021 影片工艺类金狮"], "用意大利语拟声歌曲和夸张的服装造型拍成滑稽又好看的潮牌短片，工艺和造型都很扎实。", P21))
a(c("Apple The Whole Working From Home Thing", ["working from home"], "The Whole Working From Home Thing", "Apple", "Smuggler", "消费电子", "品牌片", ["实拍", "幽默", "故事片"], ["戛纳国际创意节 2021 影片工艺类金狮"], "把居家办公的狼狈用 Mac 与 iPhone 串成一条完整的小故事，功能自然嵌进情节，不像硬广。", P21, chan=["apple"]))
a(c("Burberry Festive film 2020", ["burberry"], "Festive", "Burberry", "MPC / Riff Raff", "服饰运动", "品牌片", ["三维渲染", "电影感", "情感"], ["戛纳国际创意节 2021 影片工艺类金狮"], "节日短片用大量视效做出奇幻场景，质感精致，工艺类获奖的代表，适合参考高端品牌的视觉基调。", P21, chan=["burberry"]))
a(c("Childline Nobody is Normal", ["normal"], "Nobody Is Normal", "Childline", "The Gate London", "公益政府", "品牌片", ["手绘动画", "情感", "幽默"], ["戛纳国际创意节 2021 影片工艺类金狮"], "用手作质感的动画讲孩子的烦恼，角色可爱但议题严肃，用画风降低观众的防备再传递求助信息。", P21))
a(c("Riz Ahmed The Long Goodbye short film", ["long goodbye"], "The Long Goodbye", "WePresent / Riz Ahmed", "Somesuch / Aneil Karia", "其他", "MV与创意短片", ["实拍", "故事片", "一镜到底"], ["戛纳国际创意节 2021 影片工艺类金狮"], "从日常生活突然升级为紧张场面的短片，演员表演和长镜头调度很强，是短片叙事的工艺范本。", P21))
# ---- 2022
a(c("Channel 4 Super.Human Paralympics 2021 trailer", ["super human"], "Super.Human", "Channel 4", "4Creative", "文旅地产", "品牌片", ["实拍", "混剪", "卡点音乐"], ["戛纳国际创意节 2022 影片类全场大奖"], "东京残奥会宣传片，用节奏强烈的混剪和一首歌把运动员的力量感拍出来，开头几秒就足够抓人。", P22, chan=["channel 4", "paralympic"]))
a(c("Apple Escape from the Office Underdogs", ["escape from the office"], "Escape From The Office", "Apple", "Smuggler", "消费电子", "品牌片", ["实拍", "幽默", "故事片"], ["戛纳国际创意节 2022 影片类全场大奖"], "Underdogs 系列新一集，用一场办公室逃脱喜剧演示 Mac 与 iPhone 的协作功能，情节和功能咬得很紧。", P22, chan=["apple"]))
a(c("Penny The Wish Christmas ad Serviceplan", ["wish"], "The Wish", "Penny", "Serviceplan Germany", "电商零售", "品牌片", ["实拍", "情感", "故事片"], ["戛纳国际创意节 2022 影片工艺类全场大奖"], "德国超市圣诞广告，从孩子的心愿切入，叙事镜头和美术都很细，工艺类全场大奖，值得看节奏处理。", P22))
a(c("Heineken The Night is Young", ["night is young"], "The Night Is Young", "Heineken", "Publicis Italy", "食品饮料", "品牌片", ["实拍", "幽默", "电影感"], ["戛纳国际创意节 2022 影片类金狮"], "用一场深夜的怀旧故事推销啤酒，情节节奏轻松，品牌出现得很自然，属于叙事型饮料广告的代表。", P22, chan=["heineken"]))
# ---- 2023
a(c("Apple Relax It's iPhone R.I.P. Leon", ["leon"], "Relax, It's iPhone – R.I.P. Leon", "Apple", "Apple in-house / Biscuit Filmworks", "消费电子", "品牌片", ["实拍", "幽默", "故事片"], ["戛纳国际创意节 2023 影片类全场大奖"], "用一场荒诞的葬礼强调手机的碰撞检测和紧急求救功能，先笑后点出卖点，导演 Andreas Nilsson。", P23))
a(c("ITV CALM The Last Photo", ["last photo"], "The Last Photo", "ITV x CALM", "adam&eveDDB London", "公益政府", "品牌片", ["实拍", "情感", "纪录感"], ["戛纳国际创意节 2023 影片类全场大奖"], "关注男性自杀问题，用一张被看见了才发现问题的合影切入，克制的叙事反而更有冲击力。", P23))
a(c("Kendrick Lamar We Cry Together short film", ["we cry together"], "We Cry Together – A Short Film", "pgLANG / Kendrick Lamar", "pgLANG", "游戏娱乐", "MV与创意短片", ["实拍", "电影感", "纪录感"], ["戛纳国际创意节 2023 影片工艺类全场大奖"], "两位演员在一间厨房里的激烈争吵，一镜到底式调度，表演和摄影驱动，工艺类全场大奖。", P23))
a(c("Apple Relax It's iPhone Action Mode official", ["action mode", "apple"], "Relax, It's iPhone – Action Mode", "Apple", "Apple in-house", "消费电子", "功能演示", ["实拍", "幽默", "运动镜头"][:2] + ["故事片"], ["戛纳国际创意节 2023 影片类金狮"], "借一场混乱的家庭场面演示防抖的行动模式，镜头跟拍剧烈但画面稳定，功能效果自己说话。", P23))
a(c("IKEA Second Best High Chair", ["second best"], "Second Best High Chair", "IKEA", "David Madrid / Ingo Hamburg", "家居家电", "品牌片", ["实拍", "幽默", "极简"], ["戛纳国际创意节 2023 影片类金狮"], "用二手货被孩子偏爱的反差笑点推广二手家具，三个系列短片结构统一，一个点子反复榨出新笑话。", P23))
a(c("Uber Eats Cowboy ad", ["cowboy"], "Cowboy", "Uber Eats", "Mother London", "电商零售", "电视广告", ["实拍", "幽默", "明星代言"], ["戛纳国际创意节 2023 影片类金狮"], "Uber Eats 系列里一支，让名人演出各自荒诞的点餐小剧场，短短几十秒完成起承转合，笑点密集。", P23))
a(c("Bodyform Periodsomnia", ["periodsomnia"], "#Periodsomnia", "Bodyform", "AMV BBDO London", "美妆个护", "品牌片", ["实拍", "情感", "纪录感"], ["戛纳国际创意节 2023 影片类金狮"], "把经期失眠这一少被讨论的症状拍出来，镜头贴近真实夜晚，延续品牌打破禁忌的一贯路线。", P23))
a(c("Canal+ Papa BETC film", ["papa"], "Papa", "Canal+", "BETC Paris", "游戏娱乐", "品牌片", ["实拍", "情感", "故事片"], ["戛纳国际创意节 2023 影片类金狮"], "Canal+ 品牌片，以角色和对话推动情节，用温情结尾收束，影视频道品牌借故事自证内容品质。", P23))
a(c("Women's Aid He's Coming Home", ["coming home"], "He's Coming Home", "Women's Aid", "House 337", "公益政府", "品牌片", ["实拍", "情感", "纪录感"], ["戛纳国际创意节 2023 影片类金狮"], "借世界杯英格兰比赛日的话题谈家暴数据，把欢庆气氛与风险并置，用熟悉的口号制造反转。", P23))
# ---- 2024
a(c("Orange WoMen's Football Marcel", ["women"], "WoMen's Football", "Orange", "Marcel Paris", "文旅地产", "品牌片", ["实拍", "混剪", "情感"], ["戛纳国际创意节 2024 影片类全场大奖"], "法国电信品牌借足球点出女子足球的待遇差，用熟悉的赛事画面做出反差，传播点干净利落。", P24, cn="女子足球"))
a(c("Sydney Opera House Play It Safe The Monkeys", ["play it safe"], "Play It Safe", "Sydney Opera House", "The Monkeys Sydney", "公益政府", "品牌片", ["实拍", "幽默", "电影感"], ["戛纳国际创意节 2024 影片类全场大奖"], "悉尼歌剧院宣传片，用大胆又好笑的反向叙事让人想走进剧场，提示别只选稳妥的体验。", P24))
a(c("Hornbach The Square Meter", ["square meter"], "The Square Meter", "Hornbach", "HeimatTBWA Berlin", "家居家电", "品牌片", ["实拍", "情感", "电影感"], ["戛纳国际创意节 2024 影片工艺类全场大奖"], "德国建材品牌的年度大片，以一平方米的土地为主题，摄影美术和叙事都很完整，工艺类全场大奖。", P24, chan=["hornbach"]))
a(c("Axe Lynx Robbery Lola Mullenlowe", ["robbery"], "Robbery", "Axe / Lynx", "Lola Mullenlowe Madrid", "美妆个护", "电视广告", ["实拍", "幽默", "无对白"], ["戛纳国际创意节 2024 影片类金狮"], "一场被香气吸引的抢劫戏，把产品气味做成视觉笑点，几十秒内完成铺垫和反转。", P24))
a(c("Apple Relax It's iPhone Tractor official", ["tractor", "apple"], "Relax: Tractor", "Apple", "Apple in-house", "消费电子", "功能演示", ["实拍", "幽默", "故事片"], ["戛纳国际创意节 2024 影片类金狮"], "农场里的拖拉机遇险段子，用来演示车祸检测与紧急求助功能，情节夸张但功能说得明白。", P24, chan=["apple"]))
a(c("Apple Fuzzy Feelings", ["fuzzy feelings"], "Fuzzy Feelings", "Apple", "TBWA Media Arts Lab", "消费电子", "品牌片", ["实拍", "情感", "故事片"], ["戛纳国际创意节 2024 影片类金狮"], "围绕 iPhone 与 AirPods 里令人安心的小故事，温暖路线，情绪推进靠表演和音乐，不堆参数。", P24, chan=["apple"]))
a(c("Reporters Without Borders The First Speech Innocean Berlin", ["first speech"], "The First Speech", "Reporters Without Borders Germany", "Innocean Berlin", "公益政府", "品牌片", ["实拍", "纪录感", "情感"], ["戛纳国际创意节 2024 影片类金狮"], "借独裁者演讲的 AI 生成画面谈新闻自由，开头先以假乱真，再点破，观感冲击大。", P24, ai="部分AI"))
a(c("Krungsri First Choice What the Fast", ["what the fast"], "What the Fast!", "Krungsri First Choice", "Leo Burnett Bangkok", "金融", "品牌片", ["实拍", "幽默", "字卡快剪"], ["戛纳国际创意节 2024 影片类金狮"], "泰国金融品牌用极快语速的口播和密集剪辑讲贷款，笑点和信息量同时拉满，节奏本身就是创意。", P24))
a(c("Channel 4 idents 2023 Art Practice 4Creative", ["idents"], "Channel 4 Idents", "Channel 4", "Art Practice / 4Creative", "游戏娱乐", "品牌片", ["MG动效", "三维渲染", "极简"], ["戛纳国际创意节 2024 影片类金狮"], "电视台台标短片，用空间错觉把标志拼出来，一镜多变，是品牌识别动画的高水准示范。", P24))
a(c("Movistar This Is Not a Game VML Mexico", ["not a game"], "This Is Not a Game", "Movistar", "VML Mexico City", "游戏娱乐", "品牌片", ["实拍", "情感", "故事片"], ["戛纳国际创意节 2024 影片类金狮"], "关于游戏玩家的情感故事，用真实感较强的叙事把品牌嵌入网络游戏场景。", P24))
a(c("Uber Trains Now on Uber Mother London", ["train", "uber"], "Trains, Now on Uber", "Uber", "Mother London", "汽车出行", "电视广告", ["实拍", "幽默", "故事片"], ["戛纳国际创意节 2024 影片类金狮"], "宣布 Uber 能订火车票，用夸张的交通喜剧场面包装一条功能更新，信息简单，笑点集中。", P24))
# ---- 2025
a(c("Channel 4 Considering What Paris Paralympics 2024", ["considering what"], "Paris Paralympics 2024: Considering What?", "Channel 4", "Biscuit Filmworks", "文旅地产", "品牌片", ["实拍", "混剪", "幽默"], ["戛纳国际创意节 2025 影片类全场大奖"], "用一句反问拆掉对残疾运动员的惯常叙事，镜头里运动员的动作逐一反击偏见，口吻自信有力。", P25, chan=["channel 4", "paralympic"]))
a(c("L'Oreal Paris The Final Copy of Ilon Specht", ["ilon specht"], "The Final Copy of Ilon Specht", "L'Oréal Paris", "McCann Paris", "美妆个护", "品牌片", ["实拍", "纪录感", "情感"], ["戛纳国际创意节 2025 影片类全场大奖"], "约 18 分钟的纪录短片，追溯 Because I'm worth it 这句广告语的作者，把品牌口号挖回真人故事。", P25))
a(c("Telstra Better on a Better Network", ["better"], "Telstra – Better On A Better Network", "Telstra", "Bear Meets Eagle On Fire", "文旅地产", "电视广告", ["实拍", "幽默", "电影感"], ["戛纳国际创意节 2025 影片工艺类全场大奖", "戛纳国际创意节 2025 影片类金狮"], "澳洲电信商广告，评委因工艺给了工艺类大奖，画面调度和后期很细，信息只有一句话。", P25, chan=["telstra"]))
a(c("Apple Find Your Friends Apple official film", ["find your friends", "apple"], "Find Your Friends", "Apple", "Apple in-house", "消费电子", "功能演示", ["实拍", "情感", "故事片"], ["戛纳国际创意节 2025 影片类金狮"], "借朋友间相约相聚的小故事演示定位共享功能，剧情先于功能，功能出现时已经水到渠成。", P25, chan=["apple"]))
a(c("Libresse Never Just a Period", ["never just a period"], "Never Just A Period", "Bodyform / Libresse", "AMV BBDO London", "美妆个护", "品牌片", ["实拍", "情感", "纪录感"], ["戛纳国际创意节 2025 影片类金狮"], "讲述经期之外的子宫内膜异位等被忽视的症状，用真人经历开场，延续品牌系列坦率风格。", P25))
a(c("KFC Thailand Let There Be Cake", ["let there be cake"], "Let There Be Cake", "KFC Thailand", "Bananas / Brains & Brawn", "食品饮料", "品牌片", ["实拍", "幽默", "故事片"], ["戛纳国际创意节 2025 影片类金狮"], "泰国 KFC 的创意短片，用一个反常的小故事把品牌放进庆生场面，笑点和温情并存。", P25))
a(c("Association Valentin Haüy The Last Birthday Josiane Paris", ["last birthday"], "The Last Birthday", "Association Valentin Haüy", "Josiane Paris", "公益政府", "品牌片", ["实拍", "情感", "故事片"], ["戛纳国际创意节 2025 影片类金狮"], "法国视障人士协会的短片，从生日场景切入，情绪累积后收束到公益诉求。", P25))
a(c("New Zealand Herpes Foundation Make New Zealand The Best Place In The World To Have Herpes", ["herpes"], "Make New Zealand The Best Place In The World To Have Herpes", "New Zealand Herpes Foundation", "Finch / Motion Sickness", "医疗健康", "品牌片", ["实拍", "幽默", "纪录感"], ["戛纳国际创意节 2025 影片类金狮"], "把污名化话题当成国家级口号来做，用幽默和大张旗鼓的品牌感消解羞耻，创意点子非常反直觉。", P25))
a(c("Uber One Brian Cox Goes to College", ["brian cox"], "Brian Cox Goes to College", "Uber One", "Special / Uber", "汽车出行", "品牌片", ["实拍", "明星代言", "幽默"], ["戛纳国际创意节 2025 影片类金狮"], "演员 Brian Cox 去大学听课的名人喜剧，借他的个性把会员权益讲得好笑。", P25))
a(c("AXA Group Therapy VML Paris", ["group therapy", "axa"], "Group Therapy", "AXA", "VML Paris", "金融", "品牌片", ["实拍", "情感", "纪录感"], ["戛纳国际创意节 2025 影片类金狮"], "围绕心理健康的群体疗愈场景，保险品牌以陪伴的姿态切入，叙事克制。", P25))
# ---- 2026
a(c("Claude Anthropic Can I Get a Six Pack Quickly Super Bowl", ["six pack"], "Can I Get a Six Pack Quickly?", "Claude (Anthropic)", "Mother London", "AI与软件", "电视广告", ["实拍", "幽默", "无对白"][:2] + ["极简"], ["戛纳国际创意节 2026 影片类全场大奖"], "超级碗期间的 AI 助手广告，拿一个人人会问的小问题做反转，用幽默拍出对话式 AI 的差异化。", P26, chan=["anthropic", "claude"]))
a(c("Claude Anthropic How Can I Communicate Better with My Mom Super Bowl", ["mom"], "How Can I Communicate Better with My Mom?", "Claude (Anthropic)", "Mother London", "AI与软件", "电视广告", ["实拍", "幽默", "情感"], ["戛纳国际创意节 2026 影片类全场大奖"], "以母子沟通的日常问题推出 AI 助手，情感与笑点并重，不炫技术只讲人话。", P26, chan=["anthropic", "claude"]))
a(c("Claude Anthropic A Time and a Place", ["time and a place"], "A Time and a Place", "Claude (Anthropic)", "Mother London", "AI与软件", "品牌片", ["实拍", "情感", "极简"], ["戛纳国际创意节 2026 影片类金狮"], "Anthropic 的品牌片，Claude 系列广告的另一条主线，以平静克制的口吻表达产品态度。", P26, chan=["anthropic", "claude"]))
for t in ["Hope", "Mornings", "Picky", "Awake"]:
    a(c(f"IKEA {t} ad Try", [t.lower()], t, "IKEA", "Try", "家居家电", "品牌片", ["实拍", "情感", "极简"], ["戛纳国际创意节 2026 影片类金狮"], "宜家系列短片之一，以日常生活里的家居小场景切入，叙事简洁，情绪温暖。", P26, chan=["ikea"]))
a(c("Hornbach No Project without Drama", ["drama", "hornbach"], "No Project without Drama", "Hornbach", "Heimat TBWA", "家居家电", "品牌片", ["实拍", "幽默", "电影感"], ["戛纳国际创意节 2026 影片类金狮"], "德国建材品牌延续年度大片传统，把装修里的小灾难拍成戏剧，质感电影化。", P26, chan=["hornbach"]))
a(c("Life360 I Think of You Dying Alto", ["think of you dying"], "I Think of You Dying", "Life360", "Alto", "AI与软件", "品牌片", ["实拍", "情感", "幽默"], ["戛纳国际创意节 2026 影片类金狮"], "家庭定位应用的广告，借父母的焦虑切入，标题就足以抓人，再用反转落到产品价值。", P26))
a(c("Apple Music Bad Bunny Halftime Show Shot on iPhone", ["bad bunny"], "Apple Music x Bad Bunny Halftime Show – Shot on iPhone", "Apple", "HPLA", "消费电子", "品牌片", ["实拍", "混剪", "强音效"], ["戛纳国际创意节 2026 影片类金狮"], "用 iPhone 拍摄的中场秀预告，舞台和观众的近景混剪，表现手机拍摄的画质与现场感。", P26, chan=["apple"]))
a(c("Missing People Based on a True Story BBH", ["based on a true story", "missing"], "Based on a True Story", "Missing People", "BBH", "公益政府", "品牌片", ["实拍", "情感", "纪录感"], ["戛纳国际创意节 2026 影片类金狮"], "寻人慈善机构的短片，以电影海报式的口吻切入真实事件，增强观众代入。", P26))
a(c("Bullet Machine La Union Article 19 Grey", ["bullet machine"], "Bullet Machine", "La Unión Newspaper / Article 19", "Grey", "公益政府", "品牌片", ["实拍", "纪录感", "电影感"], ["戛纳国际创意节 2026 影片类金狮"], "围绕新闻自由与暴力的概念短片，以一台机器象征被扼杀的报道，画面意象直接。", P26))
a(c("Coinbase Your Way Out Super Bowl 2026", ["your way out"], "Coinbase – Your Way Out", "Coinbase", "Isle of Any", "金融", "电视广告", ["实拍", "幽默", "字卡快剪"], ["戛纳国际创意节 2026 影片类金狮"], "加密货币平台的超级碗广告，用一个难以忽视的视觉梗抓人，品牌信息出现在结尾。", P26, chan=["coinbase"]))

if __name__ == "__main__":
    here = os.path.dirname(__file__)
    ok, bad = run(C, here)
    DROP = {"Channel 4 Idents", "Find Your Friends"}
    ok = [i for i in ok if i["title"] not in DROP]
    out = finalize(ok, os.path.join(here, "..", "items.json"))
    print(len(C), "cands", len(out), "ok", "FAIL:", bad)
