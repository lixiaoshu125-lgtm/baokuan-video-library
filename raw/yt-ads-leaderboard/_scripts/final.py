import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reslib import *
import build2
here=os.path.dirname(os.path.abspath(__file__))
items=json.load(open(os.path.join(here,'resolved_raw.json'),encoding='utf-8'))
cand=[x for x in build2.C if x["brand"]=="Kayak"][0]
u="https://www.youtube.com/watch?v=dEad0bt_i5k"; o=oembed(u); assert o
it={k:v for k,v in cand.items() if k not in("q","must","chan")}; it["url"]=u; items.append(it)
items=[i for i in items if i["title"]!="The Kia EV2 | Kia UK"]
W={
"Bedrot | Galaxy Z Fold and Flip8 | Samsung":"两位嘉宾聊换机太累，扫码迁移数据的功能点破“懒得换”，用 Bedrot 一词做话题钩子。",
"Lando Norris x Intelligent Eyewear":"兰多·诺里斯戴智能眼镜，借 Gemini 为青训车队找歌单灵感，把 AI 眼镜放进真实场景。",
"Jeep® | Avengers: Doomsday: A Jeep® 4x4 For Any Universe":"Jeep 借 12 月 18 日上映的《复仇者联盟：末日》做联名，口号 Any road, any universe。",
"A Verizon Christmas Carol | Jonathan Bailey & Ego Nwodim":"Verizon 改编《圣诞颂歌》的节日短片，由乔纳森·贝利和伊戈·恩沃迪姆出演，借经典故事带出黑五优惠。",
"For Those Who Make the Holidays Possible":"片子不拍树和彩灯，而拍铲雪、伐木等让节日成为可能的无名劳动者，立场与工装品牌调性一致。",
"Great Brands. Great Prices. No Drama. | Nordstrom Rack Holiday 2026":"折扣零售商的 2026 节日广告，以 No Drama 为口号，讲最高省 70% 的礼物选购，信息单一明确。",
"Happy Birthday (Short) | LiMu Emu & Doug | Liberty Mutual Insurance Commercial":"对着野生鸸鹋唱生日歌很危险：保险公司用固定角色鸸鹋与道格的系列喜剧，累积品牌记忆。",
"Progressive Insurance Commercial | Engine's Time":"Progressive 为推广 Vehicle Protection 附加险拍的广告，延续品牌固定角色喜剧路线。",
"Holiday Pet Gifts 2026 | Anything for Your Everything | PetSmart":"PetSmart 2026 节日广告，以“他们不只是宠物，是你的全部”为情感主线，推荐服饰、玩具和零食礼物。",
"The Feasts They Deserve | Petco Holiday 2026":"Petco 的 2026 年节日广告，以给宠物准备盛宴为主题，上榜 YouTube 官方美国站精选页。",
"Just the Facts \"Anthem\" | Whole Foods Market":"全食超市以一连串反问点出无激素、无抗生素、无人工色素的标准，一句 real food 收尾，信息密度高。",
"Find the Right Tone for Confident Communication with Grammarly":"Grammarly 的 Paraphraser 功能演示，围绕“语气决定信任”的职场场景展示改写，功能和场景绑定。",
"Meeting the family is complicated. Planning the trip doesn't have to be.":"Kayak 以“见家人很复杂，规划行程不必复杂”的对比句切入，把行程规划功能放进家庭出游的场景。",
"A Disney Holiday Short: The Invisible Horse":"导演 Dougal Wilson 执导：男孩杰克觉得自己过圣诞太老了，结识一只看不见的生物，重新找回节日魔力。",
"British Airways | An Original British Briefing":"英航新品牌片，在多个目的地拍摄，14 位英航员工出镜，用安全简报的口吻写出发旅行的心情。",
"Unwrap Potential ft. Haaland, Leah Williamson, Dina Asher-Smith, Henry Pollock & Aitch":"Sports Direct 把 A.I. 玩成 Athlete Intelligence，哈兰德等同框，礼物要看人的潜力。",
"ASOS Hotline Ft Ziwe, Olivia Neill, Harry Collett, Farron Clark & Stylist In Residence Law Roach":"Ziwe 主持的 ASOS 电视热线，与造型师 Law Roach 和封面人物接听来电，用综艺形式做圣诞选品。",
"Boots Christmas Advert 2026 | Give It Some Boots":"Boots 以“送他们不会塞进橱柜的礼物”为主线，用生动的动作描写，推荐美妆个护类圣诞礼物。",
"FLANNELS Christmas 2026":"Flannels 的圣诞广告，用“冬天来了，每个人的回应不同”切入，按派对型、休闲型等状态展示造型。",
"Nana's Cottage | Just Ask Zoopla":"Zoopla 的 Just Ask 系列：一句 Well, that was awkward 点出尴尬，再引到查房屋估值。",
"DENZA BAO 5 vs Boeing 747 | 180 Tonnes. Just TWO Wheels for Traction.":"腾势 BAO 5 在雨天跑道上牵引 180 吨波音 747，抓地力减半，用极端实验证明牵引能力。",
"British Airways Holidays | Take Your Holiday Seriously | Proposal":"片尾给出数据：37% 英国在职成年人难以在假期放松，英航假期以“把度假当正事”的反差玩梗。",
"What we make of this moment, will make this moment.":"以“我们”开篇，列出德州食物银行、东京博士生的浮动鱼形机器人等真实用户，用人的故事而非产品讲 AI。",
"Introducing Creator Cards, Endless Ways to Reimagine Yourself | Adobe Firefly":"把用户做成限量收藏卡的玩法，10 种角色风格对应 10 个世界，用交易卡片的包装讲 Firefly 的重塑形象功能。",
"Love is a Gift—A Tiffany & Co. Holiday with Amanda Seyfried":"阿曼达·塞弗里德出演，围绕代代相传的记忆和传统，说最珍贵的礼物会一直留下，奢侈品情感路线。",
"From Ground to Sound | Chipotle x Beacon Street Studios x London Vegetable Orchestra":"伦敦蔬菜乐团把新鲜蔬菜做成乐器，在艾比路录音室录一首原创歌，呼应 Chipotle 53 种真实食材。",
"Large Antiques | Uber":"一句“你附近有大件古董，所以你附近有司机”，用反常的逻辑讲 Uber 的大件运输需求，短而有梗。",
"Louis Vuitton conversation with Emma Stone":"路易威登新系列首集，艾玛·斯通与女装艺术总监尼古拉·盖斯基埃尔回顾他十年历程，长对话形式留住观众。",
}
for it in items:
    if it["title"] in W: it["why_cn"]=W[it["title"]]
    if it["title"]=="Louis Vuitton conversation with Emma Stone":
        it["title"]="Nicolas Ghesquière: Shaping Fashion | Episode 1: Emma Stone | Louis Vuitton"
        it["page_url"]="https://business.google.com/us/think/search-and-video/best-creative-storytelling-youtube-ads/"
out=finalize(items,os.path.join(here,'..','items.json'))
print(len(out))
for o in out:
    if not 30<=len(o["why_cn"])<=60: print("LEN",len(o["why_cn"]),o["title"])
