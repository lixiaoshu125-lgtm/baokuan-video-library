import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from reslib import *
Y22="https://finance.yahoo.com/news/usa-today-ad-meters-top-185834890.html"
Y23="https://sports.yahoo.com/complete-results-1-51-usa-153404213.html"
Y24="https://sports.yahoo.com/best-2024-super-bowl-commercials-170546541.html"
Y25="https://www.aol.com/best-2025-super-bowl-commercials-151613300.html"
Y26="https://ca.news.yahoo.com/best-2026-super-bowl-commercials-144024301.html"
C=[]; a=C.append
def sb(yr, rank, q, must, title, brand, ind, tags, why, page, maker=None, chan=None, kind="电视广告", ai="非AI"):
    a(c(q, must, title, brand, maker, ind, kind, tags, [f"USA Today Ad Meter {yr} 超级碗广告第 {rank} 名"], why, page, chan=chan, ai=ai))
# 2022
sb(2022,1,"Rocket Mortgage Dream House Anna Kendrick Barbie Super Bowl",["dream house"],"Dream House with Anna Kendrick and Barbie","Rocket Homes / Rocket Mortgage","金融",["实拍","明星代言","幽默"],"安娜·肯德里克扮演的芭比重新看房，用玩偶世界和真实房贷的反差制造笑点，拿下当年榜首。",Y22)
sb(2022,2,"Amazon Alexa Mind Reader Scarlett Johansson Colin Jost Super Bowl",["mind reader"],"Mind Reader","Amazon","消费电子",["实拍","明星代言","幽默"],"斯嘉丽·约翰逊和科林·乔斯特出演，设想 Alexa 能读心，用夫妻间的尴尬想法做喜剧。",Y22)
sb(2022,3,"Doritos Cheetos Push It Super Bowl 2022",["push it"],"Push It","Doritos / Cheetos","食品饮料",["实拍","幽默","明星代言"],"零食品牌的超级碗短剧，借一首老歌的洗脑感做喜剧节奏，名次进入当年前三。",Y22)
sb(2022,4,"Kia Robo Dog EV6 Super Bowl",["robo dog"],"Robo Dog / The All-Electric Kia EV6","Kia","汽车出行",["实拍","情感","幽默"],"机器狗拼命追赶主人的车，先让人心疼再带出 EV6，把电动车的卖点藏在一个拟人故事里。",Y22)
sb(2022,5,"Toyota Brothers Super Bowl 2022 Tundra",["brothers"],"Brothers","Toyota","汽车出行",["实拍","情感","故事片"],"丰田的兄弟题材励志广告，用人物故事而不是参数说话，名次排在当年第五。",Y22)
sb(2022,6,"Lay's Golden Memories Super Bowl Seth Rogen Paul Rudd",["golden memories"],"Golden Memories","Lay's","食品饮料",["实拍","明星代言","幽默"],"保罗·路德与赛斯·罗根出演，借回忆旧作的玩笑推广薯片，名人搭档是最大看点。",Y22)
sb(2022,7,"BMW Zeus & Hera Schwarzenegger Salma Hayek Super Bowl",["zeus"],"Zeus & Hera","BMW","汽车出行",["实拍","明星代言","幽默"],"施瓦辛格与萨尔玛·海耶克扮演退休的希腊众神，把电动车 iX 放进神话梗里，反差感强。",Y22)
sb(2022,8,"NFL Bring Down the House Super Bowl 2022",["bring down the house"],"Bring Down The House","NFL","游戏娱乐",["实拍","混剪","卡点音乐"],"联盟自家的超级碗广告，以洛杉矶主场为背景的混剪，借球场气势做品牌宣传。",Y22)
sb(2022,9,"Toyota The Joneses Super Bowl 2022",["joneses"],"The Joneses","Toyota","汽车出行",["实拍","幽默","明星代言"],"丰田的家庭喜剧广告，以邻居比拼的老梗展开，名次进入当年前十。",Y22)
sb(2022,10,"E-Trade Off the Grid Super Bowl 2022 baby",["off the grid"],"Off the Grid","E-Trade","金融",["实拍","幽默"],"在线券商的老 IP 婴儿回归，用对金融有见地的小孩做喜剧设定，名次进入前十。",Y22)
# 2023
sb(2023,1,"The Farmer's Dog Forever Super Bowl 2023",["forever"],"Forever","The Farmer's Dog","其他",["实拍","情感","无对白"],"一只狗从幼犬到老去的一生，靠配乐和蒙太奇催泪，宠物食品品牌拿下当年榜首。",Y23,chan=["farmer"])
sb(2023,2,"NFL Run With It Super Bowl 2023",["run with it"],"Run With It","NFL","游戏娱乐",["实拍","混剪","情感"],"联盟的女子旗式橄榄球广告，以接力式的人物混剪推进，名次进入当年第二。",Y23)
sb(2023,3,"Amazon Saving Sawyer Super Bowl 2023",["saving sawyer"],"Saving Sawyer","Amazon","消费电子",["实拍","情感","幽默"],"亚马逊的家庭情景广告，以一个紧急场面带出 Alexa，名次进入当年第三。",Y23)
sb(2023,4,"Dunkin Drive Thru starring Ben Affleck Super Bowl 2023",["drive thru"],"Dunkin' Drive Thru starring Ben","Dunkin'","食品饮料",["实拍","明星代言","幽默"],"本·阿弗莱克在邓肯的得来速窗口当店员，用明星打工的反差做喜剧，生活化又好记。",Y23)
sb(2023,5,"PopCorners Breaking Good Super Bowl 2023",["breaking good"],"Breaking Good","PopCorners","食品饮料",["实拍","明星代言","幽默"],"让《绝命毒师》原班演员重聚，把零食说成新的蓝色晶体梗，导演文斯·吉利根亲自执导。",Y23)
sb(2023,6,"Bud Light Hold Super Bowl 2023",["hold"],"Bud Light Hold","Bud Light","食品饮料",["实拍","幽默"],"百威淡啤的超级碗广告，用夸张的小品强调一个动作，名次进入当年第六。",Y23,chan=["bud light"])
sb(2023,7,"T-Mobile Neighborly Super Bowl 2023",["neighborly"],"Neighborly","T-Mobile","其他",["实拍","幽默","明星代言"],"T-Mobile 的邻里喜剧广告，用日常尴尬梗讲网络服务，名次进入当年前十。",Y23,chan=["t-mobile"])
sb(2023,8,"He Gets Us Be Childlike Super Bowl 2023",["childlike"],"Be Childlike","He Gets Us","公益政府",["实拍","情感","极简"],"以孩子视角讲信仰的公益品牌广告，节奏安静，在一堆搞笑广告里靠反差脱颖而出。",Y23)
sb(2023,9,"Disney100 Special Look Super Bowl 2023",["disney100"],"Disney100 Special Look","Disney","游戏娱乐",["混剪","情感","电影感"],"迪士尼百年纪念的预告，用经典角色画面拼接怀旧情绪，主打情感而不是情节。",Y23)
sb(2023,10,"Workday Rock Star Super Bowl 2023",["rock star"],"Rock Star","Workday","AI与软件",["实拍","明星代言","幽默"],"企业软件品牌找摇滚明星做喜剧，用名人表演缓和软件品类的枯燥，名次进入当年前十。",Y23)
# 2024
sb(2024,1,"State Farm Like a Good Neighbaaa Arnold Schwarzenegger Danny DeVito Super Bowl",["neighbaaa"],"Like a Good Neighbaaa","State Farm","金融",["实拍","明星代言","幽默"],"施瓦辛格和丹尼·德维托出演，把保险口号改成施瓦辛格式口音，名人搭档加口号改编拿下榜首。",Y24)
sb(2024,2,"Dunkin The DunKings Super Bowl 2024",["dunkings"],"The DunKings","Dunkin'","食品饮料",["实拍","明星代言","幽默"],"邓肯把明星组成街头乐队式的店员团体，明星自嘲加品牌周边联动，第二名。",Y24)
sb(2024,3,"Kia EV9 Perfect 10 Super Bowl 2024",["perfect 10"],"Perfect 10 | The Kia EV9","Kia","汽车出行",["实拍","幽默"],"起亚 EV9 的超级碗广告，名次进入前三，以一句 Perfect 10 的双关带出产品。",Y24)
sb(2024,4,"Uber Eats Worth Remembering Jennifer Aniston David Schwimmer Super Bowl",["worth remembering"],"Worth Remembering","Uber Eats","电商零售",["实拍","明星代言","幽默"],"《老友记》演员再度同框却互相想不起对方，用健忘梗带出 Uber Eats 的记忆点，第四名。",Y24)
sb(2024,5,"NFL Born to Play Super Bowl 2024",["born to play"],"Born to Play","NFL","游戏娱乐",["实拍","混剪","情感"],"联盟的情感向宣传片，用球员成长画面混剪，名次进入前五。",Y24)
sb(2024,6,"Dove Hard Knocks A Dove Super Bowl Film",["hard knocks"],"Hard Knocks: A Dove Super Bowl Film","Dove","美妆个护",["实拍","纪录感","情感"],"多芬把女孩运动中的受伤和退出现象拍成纪录风短片，用社会议题做超级碗广告。",Y24)
sb(2024,7,"BMW Talkin' Like Walken Christopher Walken Super Bowl",["walken"],"Talkin' Like Walken","BMW","汽车出行",["实拍","明星代言","幽默"],"克里斯托弗·沃肯的标志性说话方式被全家人模仿，用明星口癖做梗，单一笑点贯穿到底。",Y24)
sb(2024,8,"Budweiser Old School Delivery Super Bowl 2024",["old school delivery"],"Old School Delivery","Budweiser","食品饮料",["实拍","情感","电影感"],"百威传统的克莱兹代尔马送啤酒系列，用怀旧画面和动物主角打情感牌。",Y24,chan=["budweiser"])
sb(2024,9,"Verizon Can't B Broken Beyonce Super Bowl 2024",["broken"],"Can't B Broken","Verizon","其他",["实拍","明星代言","幽默"],"碧昂丝出演的电信广告，名人加网络稳定的双关，名次进入前十。",Y24,chan=["verizon"])
sb(2024,10,"Doritos Dina & Mita Super Bowl 2024",["dina"],"Dina & Mita","Doritos","食品饮料",["实拍","幽默"],"多力多滋的老奶奶系列广告，靠角色个性取胜，名次进入当年前十。",Y24)
# 2025
sb(2025,1,"Budweiser First Delivery Super Bowl 2025 Clydesdales",["first delivery"],"First Delivery","Budweiser","食品饮料",["实拍","情感","电影感"],"克莱兹代尔小马第一次送啤酒的故事，用小马成长的情感线讲品牌传统，拿下当年榜首。",Y25,chan=["budweiser"])
sb(2025,2,"Lay's The Little Farmer Super Bowl 2025",["little farmer"],"The Little Farmer","Lay's","食品饮料",["实拍","情感","故事片"],"薯片品牌的暖心广告，以一个小农场主的小故事讲原料，位列第二。",Y25)
sb(2025,3,"Michelob Ultra The ULTRA Hustle Super Bowl 2025",["hustle"],"The ULTRA Hustle","Michelob Ultra","食品饮料",["实拍","明星代言","幽默"],"美乐低卡啤酒的运动系广告，名人阵容加运动场景，位列第三。",Y25)
sb(2025,4,"Stella Artois David and Dave Super Bowl 2025",["david and dave"],"David and Dave","Stella Artois","食品饮料",["实拍","明星代言","幽默"],"时代啤酒的名人对手戏，名字双关做梗，位列第四。",Y25)
sb(2025,5,"NFL Somebody Super Bowl 2025",["somebody"],"Somebody","NFL","游戏娱乐",["实拍","混剪","情感"],"联盟的情感向品牌广告，以人物混剪构成，位列第五。",Y25)
sb(2025,6,"NFL Flag 50 Super Bowl 2025",["flag 50"],"Flag 50","NFL","游戏娱乐",["实拍","混剪","幽默"],"联盟为推广旗式橄榄球做的广告，位列第六。",Y25)
sb(2025,7,"Bud Light Big Men on Cul-De-Sac Super Bowl 2025",["cul"],"Big Men on Cul-De-Sac","Bud Light","食品饮料",["实拍","幽默","明星代言"],"百威淡啤的社区喜剧短片，以邻里聚会为背景，位列第七。",Y25,chan=["bud light"])
sb(2025,8,"Uber Eats Century of Cravings Super Bowl 2025",["century of cravings"],"Century of Cravings","Uber Eats","电商零售",["实拍","混剪","幽默"],"Uber Eats 用跨世纪的嘴馋场景做混剪，位列第八。",Y25)
sb(2025,9,"Hellmann's When Sally Met Hellmann's Super Bowl 2025 Meg Ryan Billy Crystal",["sally"],"When Sally Met Hellmann's","Hellmann's","食品饮料",["实拍","明星代言","幽默"],"梅格·瑞恩和比利·克里斯托重演《当哈利遇到莎莉》的名场面，把餐厅点单梗换成蛋黄酱。",Y25)
sb(2025,10,"Pfizer Knock Out Super Bowl 2025",["knock out"],"Knock Out","Pfizer","医疗健康",["实拍","情感","电影感"],"辉瑞的癌症题材广告，用拳击比喻写抗癌，位列第十。",Y25)
# 2026
sb(2026,1,"Budweiser American Icons Super Bowl 2026",["american icons"],"American Icons","Budweiser","食品饮料",["实拍","情感","电影感"],"百威超级碗系列的新作，拿下 2026 年榜首，是品牌第十次夺冠。",Y26,chan=["budweiser"])
sb(2026,2,"Lay's Last Harvest Super Bowl 2026",["last harvest"],"Last Harvest","Lay's","食品饮料",["实拍","情感","故事片"],"薯片品牌的收获季广告，位列 2026 年第二。",Y26)
sb(2026,3,"Pepsi The Choice Super Bowl 2026",["the choice"],"The Choice","Pepsi","食品饮料",["实拍","幽默","明星代言"],"百事的超级碗广告，位列 2026 年第三。",Y26)
sb(2026,4,"Dunkin Good Will Dunkin' Super Bowl 2026",["good will"],"Good Will Dunkin'","Dunkin'","食品饮料",["实拍","明星代言","幽默"],"邓肯借《心灵捕手》式的名字玩梗，位列 2026 年第四。",Y26)
sb(2026,5,"Michelob Ultra The ULTRA Instructor Super Bowl 2026",["instructor"],"The ULTRA Instructor","Michelob Ultra","食品饮料",["实拍","幽默","明星代言"],"美乐低卡啤酒的运动教练梗，位列 2026 年第五。",Y26)
sb(2026,6,"Xfinity Jurassic Park Works Super Bowl 2026",["jurassic"],"Jurassic Park ... Works","Xfinity","其他",["实拍","明星代言","电影感"],"康卡斯特借《侏罗纪公园》IP 讲网络稳定，用经典场景复刻，位列 2026 年第六。",Y26)
sb(2026,7,"Novartis Relax Your Tight End Super Bowl 2026",["tight end"],"Relax Your Tight End","Novartis","医疗健康",["实拍","幽默"],"诺华用橄榄球位置名双关谈身体紧张，位列 2026 年第七。",Y26)
sb(2026,8,"NFL Champion Super Bowl 2026",["champion"],"Champion","NFL","游戏娱乐",["实拍","混剪","情感"],"联盟的 2026 年品牌广告，位列第八。",Y26)
sb(2026,9,"Bud Light Keg Super Bowl 2026",["keg"],"Keg","Bud Light","食品饮料",["实拍","幽默"],"百威淡啤的酒桶梗，位列 2026 年第九。",Y26,chan=["bud light"])
sb(2026,10,"Ring Be A Hero In Your Neighborhood Super Bowl 2026",["ring"],"Be A Hero In Your Neighborhood","Ring","消费电子",["实拍","情感","故事片"],"亚马逊旗下 Ring 并列第十，以邻里互助为主题。",Y26,chan=["ring"])
sb(2026,10,"Amazon Alexa Alexaaaa+ Super Bowl 2026",["alexa"],"Alexaaaa+","Amazon Alexa","消费电子",["实拍","幽默"],"Alexa+ 的超级碗广告，名字拉长做梗，与 Ring 并列第十。",Y26)

if __name__ == "__main__":
    here = os.path.dirname(__file__)
    ok, bad = run(C, here)
    json.dump(ok, open(os.path.join(here, "resolved_raw.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(C), len(ok), "FAIL:", bad)
