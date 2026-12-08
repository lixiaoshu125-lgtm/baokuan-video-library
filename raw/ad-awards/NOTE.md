# ad-awards 采集说明
- 来源：D&AD / One Show / Clio / Webby / Adweek / Ad Age 年度最佳（2022-2026），获奖信息来自各奖项新闻稿页（见 page_url）。
- 日期：2026-12-08。共 17 条，已与 cannes-lions、superbowl、yt-ads-leaderboard、tech-launch-classics 按 YouTube ID 去重（去掉 4 条重复）。
- 方法：yt-dlp ytsearch --flat-playlist 搜索，标题关键词匹配 + oembed 校验；view_count、duration 来自搜索结果；未对单条视频做完整提取。
- 去掉非官方频道的转载（Gap x KATSEYE、Mountain Dew x Seal、OpenAI Intelligence Age、McDonaldland）。
- 没搜到可靠 YouTube 链接而未收：Apple The Greatest、The Unanswered Children、Secret Santa、Squarespace Waldo、Disney The Boy and The Octopus、Lynx The Power of Fragrance。
- 部分条目的 url 是官方案例解读片（case study）而非原广告，已在片名对应的频道中体现，使用前请人工看一眼。
- 未达 30 条：时限 8 分钟。草稿脚本在 _scripts/。
