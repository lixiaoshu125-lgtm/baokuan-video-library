import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reslib import *
here=os.path.dirname(os.path.abspath(__file__))
items=json.load(open(os.path.join(here,'resolved_raw.json'),encoding='utf-8'))
import build
extra=[]
for t,u in [("Be Childlike","https://www.youtube.com/watch?v=HIwJsIpn6q8"),("Worth Remembering","https://www.youtube.com/watch?v=JWRLMBdkZbk")]:
    cand=[x for x in build.C if x["title"]==t][0]
    o=oembed(u); assert o, u
    it={k:v for k,v in cand.items() if k not in("q","must","chan")}; it["url"]=u; it["_yt_title"]=o["title"]; extra.append(it)
items+=extra
W={
"Good Will Dunkin'":"本·阿弗莱克扮成《心灵捕手》式的数学天才在邓肯打工，多位情景喜剧演员客串，靠电影梗和明星阵容抓人。",
"Knock Out":"辉瑞讲一个男孩抗癌的成长故事，用情感收束而不直接卖药，是超级碗里少见的医疗题材广告。",
"Relax Your Tight End":"诺华借橄榄球位置名 tight end 的双关，提醒前列腺癌可以用 PSA 验血筛查，用梗降低话题的严肃感。",
"Born to Play":"以加纳男孩踢球的故事讲联盟的全球化，用 born to play 一句话点题，走情感路线。",
"Somebody":"三位球员带新奥尔良的孩子，讲每个孩子都需要有人带路，联盟公益型品牌广告，情感路线。",
"Champion":"讲教练教孩子相信自己，画面穿插玩具和周边产品，是联盟的青少年体育形象片。",
"Hard Knocks: A Dove Super Bowl Film":"多芬以 45% 的女孩因身体自信不足而退出运动的数据切入，联手耐克推公益计划，纪录风短片。",
"The ULTRA Hustle":"威廉·达福和凯瑟琳·奥哈拉出演，把匹克球等运动做成喜剧场面，名人阵容是看点，W+K 出品。",
"The ULTRA Instructor":"库尔特·拉塞尔、刘易斯·普尔曼、克洛伊·金等名人出演，美乐低卡啤酒延续运动加明星的路线。",
"Jurassic Park ... Works":"劳拉·邓恩、山姆·尼尔、杰夫·高布伦原班回归《侏罗纪公园》，借经典 IP 说网络连接稳定。",
"Be A Hero In Your Neighborhood":"介绍 Ring 的 Search Party 功能：邻里用户靠户外摄像头帮走失的狗找回家，用情感故事讲功能。",
"Alexaaaa+":"克里斯·海姆斯沃斯以为 Alexa+ 要害自己，用名人的误会和闹剧演示新一代 AI 助手，与 Ring 并列第十。",
"Keg":"百威淡啤由 Anomaly 创作，据介绍走大场面和全民参与的路线，不靠自嘲梗或堆名人。",
"Big Men on Cul-De-Sac":"郊区派对里肖恩·吉利斯递出啤酒，割草机变成高科技烤肉架，波斯特·马龙加入，一路夸张到底。",
"Bud Light Hold":"迈尔斯·特勒出演的百威淡啤广告，用小品式的夸张动作做笑点，名次进入当年第六。",
"Dina & Mita":"詹娜·奥尔特加出演的多力多滋 Dinamita 新品广告，靠明星带货，名次进入当年前十。",
"When Sally Met Hellmann's":"梅格·瑞恩和比利·克里斯托回到卡茨熟食店，重演《当哈利遇见莎莉》的名场面，把主角换成蛋黄酱。",
"Rock Star":"Workday 请 KISS 的保罗·斯坦利等摇滚明星出演，用名人缓和企业软件品类的枯燥。",
"Disney100 Special Look":"迪士尼百年纪念的 Tradition 特辑，用多年来家人一起看片的传统串起经典画面，主打怀旧情绪。",
"Saving Sawyer":"亚马逊 2023 年超级碗广告，故事围绕 Sawyer 展开，位列当年第三，细节需看片。",
"Run With It":"NFL 2023 年的品牌广告，以 Run With It 为口号，位列当年第二。",
"Flag 50":"NFL 2025 年的 Flag 50 广告，位列当年第六，走联盟品牌路线。",
"David and Dave":"时代啤酒 2025 年的 David and Dave 广告，位列当年第四。",
"Century of Cravings":"Uber Eats 以一个世纪的馋嘴时刻为主题，位列 2025 年第八。",
"Lay's Golden Memories":"赛斯·罗根和保罗·路德搭档为薯片拍广告，名人对手戏是最大看点。",
"Golden Memories":"赛斯·罗根和保罗·路德搭档为薯片拍广告，名人对手戏是最大看点。",
"Push It":"Flamin' Hot Doritos 的 Push It 广告，位列 2022 年第三，走零食加洗脑节奏的路线。",
"Bring Down The House":"NFL 在 2022 年洛杉矶超级碗投放的品牌广告 Bring Down The House，位列当年第八。",
"Can't B Broken":"碧昂丝出演的 Verizon 广告，用名人加标题双关做卖点，位列 2024 年第九。",
"Last Harvest":"Lay's 连续两年排名第二（2025 年 Little Farmer，2026 年本片），走品牌情感路线。",
"The Choice":"百事 2026 年超级碗广告 The Choice，位列榜单第三，具体情节需看片。",
"Brothers":"丰田的 Brothers 广告，由 Saatchi & Saatchi 洛杉矶团队创作，位列 2022 年第五。",
"The Joneses":"丰田坦途皮卡的 The Joneses 广告，以爱兜风的 Joneses 家为主角，位列 2022 年第九。",
"Neighborly":"T-Mobile 2023 年的 Neighborly 广告，位列当年第七，走明星喜剧路线。",
"The DunKings":"本·阿弗莱克、马特·达蒙等人组成 DunKings 组合，明星自嘲加品牌周边联动，位列 2024 年第二。",
"American Icons":"配乐用 Lynyrd Skynyrd，以美国经典意象为主题，拿下 2026 年榜首，是百威第十次夺冠。",
}
for it in items:
    if it["title"] in W: it["why_cn"]=W[it["title"]]
    if it["title"]=="Alexaaaa+": pass
out=finalize(items,os.path.join(here,'..','items.json'))
print(len(out))
for o in out:
    if not 30<=len(o["why_cn"])<=60: print("LEN",len(o["why_cn"]),o["title"])
