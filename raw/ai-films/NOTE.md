# ai-films
- 采集日期：2026-12-07
- 条数：59（YouTube 32 + B站 27）
- 来源：YouTube 搜索（Dor Brothers、Curious Refuge、Neural Viz、Paul Trillo、Asteria / Moonvalley、Promise Studios / Dave Clark、1 Billion Followers Summit AI 电影奖、KCAIF、班加罗尔 Gen AI 黑客松、独立创作者长短片），oembed 验证；B站搜索结果页（国内 AI 短片、上海 / 北京国际电影节 AIGC 单元相关、央视 / 《千秋诗颂》《团圆令》《AI我中华》等）。
- 没收到：Wonder Studios、Secret Level 自己的作品、AiMation 没搜到可靠的官方片；《Unanswered Oddities》第一集 oembed 返回 401（禁止嵌入）按“验证不过不收”剔除；戛纳 / 威尼斯 AI 奖没找到可核实的链接。
- 带 awards 的条目都是照片名或标题里写明的奖项抄的；“据标题”表示只有标题自称，未另行核实。
- B站链接没有用 view API 校验：普通 curl 请求 api.bilibili.com 和 yt-dlp 的 bilisearch 都返回 412（反爬），按规矩没有去伪装请求头绕过。B站条目改为：在内置浏览器里正常打开 B站搜索结果页，读页面上渲染出来的卡片（BV号、标题、UP主、时长、发布日期），所以 BV 号都是页面上真实出现过的；播放量只显示“x万”这种取整数，按“不估”规矩没有填 stats，也没填封面。发布日期只显示“月日”的按 2026 年处理。
- 脚本：_scripts/films.py
