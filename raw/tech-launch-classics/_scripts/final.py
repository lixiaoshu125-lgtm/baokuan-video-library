import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reslib import *
here=os.path.dirname(os.path.abspath(__file__))
items=json.load(open(os.path.join(here,'prepped.json'),encoding='utf-8'))
W=[
"苹果 iPhone 17 Pro 一分钟官方产品片，沿用特写镜头加极简口播的发布片模板，适合参考硬件展示。",
"苹果官方 AirPods Pro 3 产品片，48 秒内把新品卖点压成几个清晰镜头，节奏紧凑。",
"苹果春节短片，用 iPhone 拍摄，约 12 分钟长片加幕后花絮，是 Shot on iPhone 长片的代表。",
"Nothing 首款手机的官方发布片，围绕透明背板和灯效建立品牌的极简科技调性。",
"Nothing Phone (2) 的官方片，副标题聚焦光线、拍摄与更少干扰的使用方式，延续品牌调性。",
"以“为什么花了这么久”的自问切入 Phone (3)，用制作过程讲新品理念，是品牌内容式的发布。",
"Nothing 耳机 Ear (note) 的官方介绍片，延续透明设计与极简视觉。",
"Nothing 头戴耳机 Headphone (1) 的官方片，副标题聚焦声音控制。",
"Nothing Phone (3a) 系列发布片，以 Power in Perspective 为题，围绕拍摄视角。",
"Nothing 子品牌 CMF 的官方品牌片，主打更亲民的设计，视觉延续 Nothing 的极简语言。",
"特斯拉 Cybertruck 发布会视频，以现场演示为核心，是产品发布会式传播的典型案例。",
"特斯拉人形机器人第二代的演示视频，用行走、抓取等动作直接展示进展，不加旁白式吹嘘。",
"特斯拉讲新款 Model Y 设计过程的官方片，用设计思路而不是参数来铺陈产品。",
"特斯拉 Cybercab 无人出租车发布会，现场以演示加宣布的形式把愿景讲给观众。",
"特斯拉 Roadster 的发布活动录像，官方上传，可看活动式发布的结构。",
"Notion 日历的官方发布片，界面录屏加极简风格，重点演示与 Notion 数据的打通。",
"Notion Mail 的发布片，以新时代邮件为主题，界面录屏讲清产品思路。",
"Notion 3.0 引入 AI 智能体的官方发布片，演示智能体如何接手重复工作。",
"Figma 年度大会 Config 2025 的新品合集，把多个功能快速剪在一起，适合参考发布合集的节奏。",
"Linear 的 Linear Agent 官方发布片，延续 Linear 一贯简洁克制的产品视频风格。",
"Arc 1.0 发布片，题为 Everything or nothing，浏览器品牌叙事的参考。",
"Dia 浏览器发布片，用“不必再解释自己”的口号讲 AI 浏览器，定位清晰。",
"为 Arc 引入 AI 的 Arc Max 官方片，演示 AI 在浏览器内的具体用法。",
"Humane 的 Ai Pin 官方介绍片，主打无屏可穿戴设备，发布时引发大量讨论，可看概念型产品的讲法。",
"Teenage Engineering 的 OP-1 field 合成器概览片，用极简画面和实机演奏展示产品。",
"Teenage Engineering 便携混音器 TX-6 的官方概览片，同样是极简视觉加实物展示。",
"Framer 的品牌片，以“设计师喜爱的专业建站工具”为主线，演示建站流程。",
"Stripe 年度大会 Sessions 2024 的开场主题演讲，可看支付基础设施公司的发布会结构。",
"Vercel 的 Ship 2026 年度发布大会官方视频，集中展示新功能。",
"Vercel 的 v0 发布片，演示用提示词生成界面，开发者工具发布片的参考。",
"Next.js 年度大会 2025 的开场主题演讲，官方上传。",
"OpenAI 2026 年 ChatGPT Work 发布，由 Codex 与 GPT-5.6 驱动，演示办公场景。",
"OpenAI 的 GPT-4o 发布，以实时语音和视觉对话的现场演示为主，是多模态发布的参考。",
"OpenAI 的 Sora 2 片段，强调带声音的视频生成，用成片本身来展示能力。",
"OpenAI 的 GPT-5 发布直播，官方上传，可看大模型发布会的结构。",
"OpenAI 12 天发布活动第一天，发布 o1 与 o1 pro 模式，系列化的发布节奏值得参考。",
"OpenAI 2026 年超级碗广告，以农耕世代传承为题讲 ChatGPT，用人物故事而不是功能说话。",
"OpenAI 的 Sora 2 官方发布片，展示生成视频的效果与可玩性。",
"Anthropic 的 Keep thinking 品牌 campaign 片，主打思考的品牌理念，而不是功能清单。",
"Claude Code 的官方发布片，演示在终端里用自然语言协作写代码。",
"Anthropic 的 Claude Opus 4.5 官方发布片，延续其简洁的模型发布视频风格。",
"Google 的 Gemini 时代发布片，用统一的品牌视觉介绍 Gemini 系列模型。",
"Pixel 的 2024 年超级碗广告，讲述视障摄影爱好者使用拍照辅助功能的故事，以人物而非参数说话。",
"Google DeepMind 的 Veo 3.1 官方片，面向创作者展示视频生成能力。",
"Meta Connect 2025 上对带显示屏的 Ray-Ban 智能眼镜的发布片段，官方上传。",
"Runway Gen-3 Alpha 开放发布片，用生成的视频本身做宣传，生成式视频发布的参考。",
"Midjourney 首个视频模型 V1 的官方发布片，用成品展示视频生成效果。",
"Raycast 新版本的预告片，界面和动效统一，开发者工具预告的参考。",
"Perplexity 的 Comet AI 浏览器发布片，演示在浏览器里直接提问和执行任务。",
"大疆 Osmo Pocket 3 的官方发布片，主打口袋云台相机，用实拍样片说话。",
"Duolingo On Ice 完整歌曲，把语言学习做成冰上表演的品牌娱乐内容，播放量在品牌内容里很高。",
"艺人们揭晓 Spotify 2025 年度总结的官方片，年度回顾式内容的参考。",
"戴森 Airwrap 多功能造型器的官方电视广告，特写镜头加造型效果演示。",
"苹果 iPhone Duo 的官方发布片，近三分钟，展示折叠、可立放和耐用性等卖点。",
"苹果 iPhone 18 Pro 的官方发布长片，近三分钟，强调相机和续航升级。",
"苹果 MacBook Neo 的发布片，近四分钟，以 Hello 为题延续 Mac 发布调性。",
"苹果 iPhone Air 的一分钟产品片，强调轻薄但不牺牲 Pro 级性能。",
"苹果节日短片《The Dreamer》，约四分钟，用故事带出 MacBook Neo，是苹果节日片的参考。",
"苹果无障碍系列短片，约三分钟，讲述苹果产品如何让校园生活更易参与。",
"苹果手表 Dear Apple 系列，约两分半，用用户来信形式讲健康救助故事，情感类产品片的参考。",
"用 iPhone 18 Pro 拍摄的 ROSÉ 音乐内容，36 秒，用艺人内容展示手机拍摄能力。",
"苹果介绍 iOS 26 液态玻璃设计语言的官方片，约四分半，系统设计发布片的参考。",
"苹果 Apple Watch Series 12 的发布片，约一分四十秒，主打心率感应的准确度。",
"苹果首款带触控的 MacBook Pro 发布片，约两分钟，官方上传，是 Mac 发布片的代表。",
"苹果 HomeView 的发布片，三分多钟，围绕家居中枢设备的使用场景展开。",
"苹果隐私系列广告的一分钟版，主打 Safari 屏蔽追踪，延续苹果拿隐私当卖点的广告路线。",
"苹果无障碍系列短片，约两分钟，讲无障碍功能如何让育儿更方便，情感路线。",
"苹果手表真实用户故事系列的 35 秒短版，用真实救助经历讲跌倒检测功能。",
"苹果用 iPhone 拍摄的艾尔米塔什博物馆一镜到底长片预告，拍摄噱头本身就是看点。",
"Apple Vision Pro 沉浸式影片《Submerged》的预告，约一分钟，展示空间视频内容。",
"苹果 Mac 学生系列，约一分半，讲大学里从想法到成果的过程。",
"Apple Arcade 的短广告，39 秒，以停车场场景表现随处可玩的特点。",
"用现场录制音乐创作的方式展示 Mac，31 秒，创作者内容式的产品片。",
"苹果新 Mac mini 的 43 秒产品片，沿用苹果特写加极简配乐的产品片结构。",
]
assert len(W)==len(items),(len(W),len(items))
for it,w in zip(items,W):
    it["why_cn"]=w
    t=it["title"]
    if it["brand"]=="Apple":
        if any(k in t for k in ["Dreamer","Not Remarkable","Dear Apple","Glad I Met You","Accessibility","Hermitage","Mac Students","Fall Detection","ROSÉ"]):
            it["kind"]="品牌片"; it["tags"]=["实拍","情感","纪录感"]
        if "Hermitage" in t: it["tags"]=["实拍","一镜到底","纪录感"]
        if "Dreamer" in t or "Glad I Met You" in t: it["tags"]=["实拍","情感","故事片"]
        if "ROSÉ" in t: it["tags"]=["实拍","卡点音乐"]
        if "Privacy" in t: it["kind"]="品牌片"; it["tags"]=["实拍","幽默"]
        if "Liquid Glass" in t: it["tags"]=["界面录屏","MG动效"]; it["kind"]="产品发布片"; it["industry"]="消费电子"
        if "Arcade" in t: it["industry"]="游戏娱乐"; it["kind"]="电视广告"
        if "Created live" in t: it["tags"]=["实拍","卡点音乐"]
    if it["ai_made"]=="全AI": it["ai_made"]="不确定"
    if it["brand"]=="Nothing" and "CMF" in t: it["tags"]=["实拍","极简","MG动效"]
    for k in ("page_url","awards","chan"):
        it.pop(k,None) if it.get(k) in (None,[]) else None
out=finalize(items,os.path.join(here,'..','items.json'))
print(len(out))
for o in out:
    if not 30<=len(o["why_cn"])<=60: print("LEN",len(o["why_cn"]),o["title"][:50])
