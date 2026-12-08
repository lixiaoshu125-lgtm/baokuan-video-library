# ai-brand-ads
- 采集日期：2026-12-07
- 条数：57（YouTube 33 + B站 24）
- 来源：YouTube 搜索（yt-dlp ytsearch 找真实链接，再用 oembed 逐条验证 200 且标题对得上）；B站搜索结果页（见下）
- 内容：可口可乐 2024/2025 AI 圣诞广告及幕后、Toys"R"Us × Sora、Kalshi × Veo 3（PJ Ace）、麦当劳荷兰 AI 圣诞广告、亨氏 A.I. Ketchup、维珍航海 Jen AI、雷克萨斯 IBM Watson 脚本广告，以及一批创作者的 AI 概念广告（耐克、特斯拉、阿迪达斯、宜家、法拉利等，why_cn 里写明“概念广告”，不是品牌官方投放）；国内是伊利 / 蒙牛 / 飞鹤 / 小米 / 比亚迪 / 汤臣倍健 / 小罐茶 / 淘宝造物节 / 华为问界等 B站 AIGC 广告，多数是 UP 主或代理公司作品。
- 没收到：Volvo、Under Armour、Motorola、Liquid Death、Puma、Mondelez 等官方 AI 广告，YouTube 上没搜到官方频道的真实上传（搜出来的多是第三方概念片，Puma、Mango 等只有不相干的概念片，没收）；京东、淘宝官方 AI 广告没在 B站搜索页前列找到官方号发布的。麦当劳日本 AI 广告没查到可靠链接。
- YouTube 播放量 / 时长 / 日期 / 封面留给后面的脚本补；published 只填了有把握的年月。
- 转载（第三方频道）的条目在 maker 或 why_cn 里已注明。
- B站链接没有用 view API 校验：普通 curl 请求 api.bilibili.com 和 yt-dlp 的 bilisearch 都返回 412（反爬），按规矩没有去伪装请求头绕过。B站条目改为：在内置浏览器里正常打开 B站搜索结果页，读页面上渲染出来的卡片（BV号、标题、UP主、时长、发布日期），所以 BV 号都是页面上真实出现过的；播放量只显示“x万”这种取整数，按“不估”规矩没有填 stats，也没填封面。发布日期只显示“月日”的按 2026 年处理。
- 脚本：_scripts/（ys.py 搜索，brand.py 生成 items.json）
