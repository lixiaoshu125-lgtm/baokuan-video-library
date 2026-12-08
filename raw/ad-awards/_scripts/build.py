import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reslib import *
C=[]; a=C.append
def w(q,must,title,brand,maker,ind,kind,tags,awards,why,page,chan=None,ai="非AI",lang="en"):
    a(c(q,must,title,brand,maker,ind,kind,tags,awards,why,page,chan=chan,ai=ai,lang=lang))
OS22="https://www.oneclub.org/press/-tos2022-may20-winners"
OS23="https://www.oneclub.org/press/-tos2023-may19-winners"
OS24="https://www.oneclub.org/press/-os2024-may17-winners"
OS25="https://www.oneclub.org/press/-tos2025-may16-winners"
OS26="https://www.oneclub.org/press/-os2026-may15-winners"
DA22="https://www.creativeboom.com/news/further-winners-dandad-2022/"
DA23="https://www.creativereview.co.uk/dandad-awards-2023/"
DA24="https://www.thestable.com.au/dad-awards-four-black-pencils-awarded/"
DA25="https://www.shootonline.com/article/3-black-pencil-winners-emerge-at-63rd-dad-awards/"
DA26="https://www.thestable.com.au/dad-black-pencils-to-isle-of-any-x2-uncommon-creative-studio-publicis-conseil/"
CL25="https://www.apmultimedianewsroom.com/multimedia-newsroom/2025-clio-awards"
CL26="https://clios.com/press-article/grand-clio-winners-celebrated-for-creativity-at-67th-awards-ceremony/"
CL24="https://www.adweek.com/agencyspy/2024-grand-clio-winners-announced/"
WB26="https://www.marketingbrew.com/stories/2026/04/21/advertising-media-pr-webby-winners-30th"
AW25="https://www.adweek.com/creativity/the-20-best-ads-of-2025/"
AW24="https://www.adweek.com/creativity/the-20-best-ads-of-2024/"
AA25="https://smugglersite.com/news/p/the-25-best-ads-of-2025/"
w("The Lost Class Change the Ref Leo Burnett",["lost class"],"The Lost Class","Change the Ref","Leo Burnett Chicago","公益政府","品牌片",["实拍","情感","超现实"],["The One Show 2022 全场最佳（Best of Show）","D&AD 2022 影片类黑铅笔"],"控枪公益片，用 AI 技术让校园枪击中的遇难学生以成年人的样子写信给议员，开头一句“Dear…”就抓人。",OS22,ai="部分AI")
w("Burberry Open Spaces film",["open spaces"],"Open Spaces","Burberry","Riff Raff Films","服饰运动","品牌片",["实拍","电影感","情感"],["The One Show 2022 影片类 Best of Discipline"],"伯宝利的英国乡野主题品牌片，拿下 One Show 2022 影片类最佳，属奢侈品牌电影化叙事的代表。",OS22,chan=["burberry"])
w("Apple The Greatest accessibility film",["the greatest"],"The Greatest","Apple","Apple London","消费电子","品牌片",["实拍","情感","纪录感"],["The One Show 2023 全场最佳（Best of Show）"],"苹果为国际残障人士日（2022 年 12 月 3 日）发布的无障碍功能短片，展示产品如何帮助残障用户，全场最佳。",OS23,chan=["apple"])
w("Pharrell Williams 21 Savage Tyler the Creator Cash In Cash Out",["cash in cash out"],"Cash In Cash Out","Pharrell Williams ft. 21 Savage & Tyler, The Creator","Division / Electric Theatre Collective","游戏娱乐","MV与创意短片",["实拍","三维渲染","超现实"],["D&AD 2023 视效工艺类黑铅笔"],"一支以视觉特效见长的音乐录影带，拿下 D&AD 2023 视效工艺黑铅笔，两位说唱歌手与特效团队的合作。",DA23)
w("Orange WoMen's Football Marcel",["women"],"WoMen's Football","Orange","Marcel Paris","文旅地产","品牌片",["实拍","混剪","情感"],["The One Show 2024 全场最佳","D&AD 2024 黑铅笔（数字与社交类）"],"法国电信品牌借足球点出女子足球的待遇差，一支片同时拿下 One Show 全场最佳和 D&AD 黑铅笔。",OS24)
w("Sydney Opera House Play It Safe The Monkeys",["play it safe"],"Play It Safe","Sydney Opera House","The Monkeys Sydney","公益政府","品牌片",["实拍","幽默","电影感"],["Clio 2024 影片工艺类 Grand Clio"],"悉尼歌剧院的宣传片，拿下 Clio 2024 影片工艺类 Grand Clio，反向叙事让人想走进剧场。",CL24)
w("Movistar This Is Not a Game VML Mexico",["not a game"],"This Is Not a Game","Movistar","VML Mexico City / Landia Mexico","游戏娱乐","品牌片",["实拍","情感","故事片"],["The One Show 2025 影片与视频类 Best of Discipline"],"关于游戏玩家的情感故事，获 One Show 2025 影片与视频类最佳，同时也是戛纳 2024 金狮。",OS25)
w("A$AP Rocky Tailor Swif music video",["tailor swif"],"Tailor Swif","A$AP Rocky","Iconoclast Los Angeles","游戏娱乐","MV与创意短片",["实拍","超现实","强音效"],["D&AD 2025 音乐录影带类黑铅笔"],"D&AD 2025 三个黑铅笔之一，Iconoclast 洛杉矶执导的 A$AP Rocky 音乐录影带，视觉风格鲜明。",DA25)
w("Coordown Assume That I Can",["assume that i can"],"Assume That I Can","CoorDown","","医疗健康","品牌片",["实拍","情感","纪录感"],["Clio 2025 影片类 Grand Clio"],"唐氏综合征公益片，用反转的叙述让观众重新审视自己的预设，获 Clio 2025 影片类 Grand Clio。",CL25)
w("Coinbase Your Way Out Isle of Any",["your way out"],"Your Way Out","Coinbase","Isle of Any","金融","电视广告",["实拍","三维渲染","字卡快剪"],["D&AD 2026 视觉特效类黑铅笔","D&AD 2026 制作设计类黑铅笔"],"加密货币平台的超级碗广告，在 D&AD 2026 一支片拿下视觉特效和制作设计两个黑铅笔，工艺突出。",DA26,chan=["coinbase"])
w("AXA Three Words Publicis Conseil",["three words"],"Three Words","AXA","Publicis Conseil Paris","金融","品牌片",["实拍","情感","纪录感"],["The One Show 2026 全场最佳","D&AD 2026 影响力类黑铅笔"],"保险公司的心理健康片，One Show 2026 全场最佳，同时拿下健康类最佳和 D&AD 黑铅笔。",OS26)
w("DECIEM The Ordinary The Periodic Fable Uncommon",["periodic fable"],"The Periodic Fable","DECIEM / The Ordinary","Uncommon Creative Studio","美妆个护","品牌片",["三维渲染","手绘动画","极简"],["D&AD 2026 美术指导类黑铅笔"],"护肤品牌 The Ordinary 的寓言式短片，拿下 D&AD 2026 美术指导黑铅笔，美术设计是最大看点。",DA26)
w("La Union The Shooting Grey Mexico",["shooting"],"The Shooting","La Unión Newspaper","Grey Mexico City / Oriental Films","公益政府","品牌片",["实拍","纪录感","电影感"],["The One Show 2026 影片与视频类 Best of Discipline"],"墨西哥报纸 La Unión 的新闻自由主题片，获 One Show 2026 影片与视频类最佳。",OS26)
w("L'Oreal Paris The Final Copy of Ilon Specht full film",["ilon specht"],"The Final Copy of Ilon Specht","L'Oréal Paris","McCann Paris","美妆个护","品牌片",["实拍","纪录感","情感"],["Clio 2026 影片类 Grand Clio","戛纳国际创意节 2025 影片类全场大奖"],"回溯 Because I'm worth it 这句广告语作者的长片，Clio 2026 影片类 Grand Clio。",CL26)
w("The Unanswered Children Accenture Song Denmark",["unanswered children"],"The Unanswered Children","Accenture Song Brand Denmark","Accenture Song Brand Denmark","公益政府","品牌片",["实拍","情感","纪录感"],["Webby 2026 长片视频广告类"],"Webby 第 30 届长片视频广告类获奖作品，Accenture Song 丹麦团队出品。",WB26)
w("Innovation Changes Everything MullenLowe",["innovation changes everything"],"Innovation Changes Everything","MullenLowe U.S.","MullenLowe U.S.","其他","品牌片",["实拍","字卡快剪"],["Webby 2026 短片视频广告类"],"Webby 第 30 届短片视频广告类获奖作品，MullenLowe 美国出品。",WB26)
w("BritBox See it Differently Uncommon",["see it differently"],"See it Differently","BritBox","Uncommon","游戏娱乐","品牌片",["实拍","混剪","幽默"],["Webby 2026 中长度视频广告类"],"Webby 第 30 届中长度视频广告类获奖作品，Uncommon 为 BritBox 制作。",WB26,chan=["britbox"])
w("McDonald's Take a Trip Through McDonaldland",["mcdonaldland"],"Take a Trip Through McDonaldland","McDonald's","","食品饮料","品牌片",["三维渲染","超现实","混剪"],["Adweek 2025 年度最佳广告 20 强（第 1 名）"],"麦当劳带观众重游麦当劳乐园的怀旧品牌片，被 Adweek 排在 2025 年度最佳广告第一位。",AW25)
w("Apple TV Severance The Cube Grand Central",["severance"],"The Cube (Severance)","Apple TV","","游戏娱乐","品牌片",["实拍","纪录感","超现实"],["Adweek 2025 年度最佳广告 20 强（前五）"],"Apple TV 把《人生切割术》搬进纽约中央车站，让通勤者走进剧中的诡异世界，线下装置加视频传播。",AW25)
w("Gap KATSEYE Better in Denim",["katseye","gap"],"Gap x KATSEYE denim","Gap","","服饰运动","品牌片",["实拍","明星代言","卡点音乐"],["Adweek 2025 年度最佳广告 20 强（前五）"],"Gap 请女团 KATSEYE 拍的牛仔广告，抓住 Z 世代，被 Adweek 评为 2025 年度前五。",AW25,chan=["gap"])
w("Nike So Win Super Bowl 2025",["so win"],"So Win","Nike","Wieden+Kennedy","服饰运动","电视广告",["实拍","混剪","强音效"],["Adweek 2025 年度最佳广告 20 强（前五）","Adweek 2025 超级碗最佳"],"耐克 2025 超级碗广告，用运动员群像表达胜利的定义，被 Adweek 同时列入年度和超级碗榜单。",AW25,chan=["nike"])
w("Uber Eats Football Is for Food",["football is for food"],"Football Is for Food","Uber Eats","","电商零售","电视广告",["实拍","明星代言","幽默"],["Adweek 2025 年度最佳广告 20 强（前五）"],"Uber Eats 2025 年的超级碗品牌广告，把足球和吃东西画等号，被 Adweek 评为年度前五。",AW25,chan=["uber eats"])
w("Mountain Dew Super Bowl 2025 Seal ad",["seal","mountain dew"],"Mountain Dew x Seal Super Bowl","Mountain Dew","","食品饮料","电视广告",["实拍","明星代言","幽默"],["Adweek 2025 年度最佳广告 20 强"],"把歌手 Seal 变成一只真正的海豹，用谐音梗做超级碗广告，Adweek 年度榜单提及。",AW25)
w("OpenAI The Intelligence Age Super Bowl 2025",["intelligence age"],"The Intelligence Age","OpenAI","","AI与软件","电视广告",["MG动效","极简","字卡快剪"],["Ad Age / Designerly 2025 超级碗广告最佳之一"],"OpenAI 的 2025 年超级碗广告，用点阵动画回顾人类技术史到 ChatGPT，被几家媒体评为最佳之一。",AA25,chan=["openai"])
w("OpenAI ChatGPT Dish Pull-Up Road Trip Miles Jay film",["chatgpt"],"ChatGPT film Dish / Pull-Up / Road Trip","OpenAI","Miles Jay","AI与软件","品牌片",["实拍","幽默","极简"],["Ad Age 2025 年度最佳广告 25 强"],"导演 Miles Jay 为 OpenAI 拍的 ChatGPT 系列短片，被 Ad Age 列入 2025 年度最佳广告。",AA25,chan=["openai"])
w("Facebook Secret Santa Droga5 film",["secret santa"],"Secret Santa","Facebook","Droga5 / Miles Jay","其他","品牌片",["实拍","情感","幽默"],["Ad Age 读者票选 2025 年度最佳广告"],"Facebook 的圣诞短片，Droga5 出品，被 Ad Age 读者投为 2025 年度最佳广告。",AA25,chan=["facebook","meta"])
w("DoorDash All the Ads Super Bowl 2024",["doordash","all the ads"],"All the Ads","DoorDash","","电商零售","电视广告",["实拍","字卡快剪","幽默"],["Adweek 2024 年度最佳广告 20 强"],"DoorDash 的 2024 超级碗广告，把广告本身当产品，被 Adweek 列入年度榜单。",AW24,chan=["doordash"])
w("Squarespace Super Bowl 2024 Waldo existential crisis",["waldo"],"Squarespace Waldo","Squarespace","","AI与软件","电视广告",["实拍","幽默"],["Adweek 2024 年度最佳广告 20 强"],"以 Waldo 的存在危机做超级碗广告，被 Adweek 的 2024 年度榜单提及。",AW24)
w("Disney The Boy and The Octopus ad",["boy and the octopus"],"The Boy and The Octopus","Disney","","游戏娱乐","品牌片",["实拍","手绘动画","情感"],["Adweek 2024 创意人嫉妒榜（Jealous List）"],"被 Adweek 的创意人“嫉妒榜”列为最受欢迎之一的迪士尼品牌片。",AW24,chan=["disney"])
w("Lynx The Power of Fragrance Funeral Robbery LOLA MullenLowe",["power of fragrance"],"The Power of a Fragrance","Axe / Lynx","LOLA MullenLowe","美妆个护","电视广告",["实拍","幽默","无对白"],["Adweek 2024 创意人嫉妒榜（Jealous List）"],"Lynx 的 Power of Fragrance 系列，被 Adweek 的嫉妒榜列为最受欢迎之一，用气味做视觉笑点。",AW24)
w("Spotify Spreadbeats FCB New York",["spreadbeats"],"Spreadbeats","Spotify","FCB New York","游戏娱乐","品牌片",["实拍","幽默"],["The One Show 2025 全场最佳","D&AD 2025 数字营销类黑铅笔"],"Spotify 的 Spreadbeats 项目，One Show 2025 全场最佳，同时拿下 D&AD 数字营销黑铅笔。",OS25)

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    ok, bad = run(C, here)
    json.dump(ok, open(os.path.join(here, "resolved_raw.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(C), len(ok), "FAIL:", bad)
