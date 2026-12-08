# ai-platform-showcase
- 采集日期：2026-12-07
- 条数：66（YouTube 63 + B站 3）
- 来源：各平台官方 YouTube 频道（OpenAI、Google / Google DeepMind、Runway、Kling AI、BytePlus、Alibaba Cloud、Luma、Midjourney、Higgsfield、PixVerse、MiniMax Design）的发布片、功能演示、官方电影节 / 大赛作品；全部由 yt-dlp 搜索找到真实链接，再用 oembed 验证 200 且标题对得上。
- 覆盖：Sora / Sora 2、Veo 3 / 3.1 / Flow / Ancestra、Runway Gen-3/4/4.5、Act-One、Aleph、AIFF 与 Gen:48 获奖片、可灵 3.0/4.0 与 NextGen 大赛、Seedance 2.0/2.5、Wan、Luma、Midjourney V1、Higgsfield、PixVerse、海螺挑战赛。
- 没收到：即梦 / Vidu / Pika 官方频道的标杆片没搜到可靠的官方上传（搜索结果都是教程或第三方）；可灵官方 AI 导演共创计划的短片 YouTube 上只有第三方预告，没收；B站官方号只收到海螺（MiniMax）、千问 AI 平台和 Seedance 2.0 样片集。
- Runway AIFF 2025 的《JAILBIRD》没核实到具体奖项，所以没写 awards。
- YouTube 数据留给后面的脚本补；published 只填了有把握的年月。
- B站链接没有用 view API 校验：普通 curl 请求 api.bilibili.com 和 yt-dlp 的 bilisearch 都返回 412（反爬），按规矩没有去伪装请求头绕过。B站条目改为：在内置浏览器里正常打开 B站搜索结果页，读页面上渲染出来的卡片（BV号、标题、UP主、时长、发布日期），所以 BV 号都是页面上真实出现过的；播放量只显示“x万”这种取整数，按“不估”规矩没有填 stats，也没填封面。发布日期只显示“月日”的按 2026 年处理。
- 脚本：_scripts/plat.py
