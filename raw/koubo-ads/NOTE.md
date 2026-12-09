# koubo-ads：口播广告参考

- 采集日期：2026-12-08
- 条数：40 条（全部 YouTube）。分类：经典代言人/创始人对镜头口播 25 条；AI/软件产品创始人或真人口播上线片 7 条；AI 数字人/AI 生成口播官方样片 8 条；B站 0 条。
- 来源与方法：用 `yt-dlp "ytsearch4:关键词"` 找候选，再对每条用 `yt-dlp --skip-download --dump-json` 取标题、频道、时长、发布日期、播放、点赞、评论数；封面用 YouTube 标准缩略图网址。没下载视频。时长全部 5 分钟以内。
- 口径：`why_cn` 只写标题、简介和公认事实能支撑的内容，画面细节没看过的不写。`ai_made`：AI 工具公司自家片里用数字人出镜的填全AI，数字人加界面演示的填部分AI，其余非AI。`awards` 只填了 Old Spice「Questions」的艾美奖（凭记忆，未在网上核对，用前请复核）。部分经典片（Old Spice、Dollar Shave Club）的 `maker` 同样是已知公开信息、未逐条核。
- 注意：Veronica Mars 众筹片是 Rotten Tomatoes Trailers 频道的转载，Old Spice、OxiClean（Billy Mays 2000 年原片）、ShamWow 系列部分是品牌或原主上传。
- 没收到 / 卡在哪：
  - B站：search 接口先能用一次，之后连续返回 HTTP 412（反爬），按规矩不绕；能拿到的结果多是转载剪辑、电视广告合集，不是品牌口播成片，所以 0 条。国内口播广告和数字人广告需要换办法（比如人工给 BV 号，再走 view 接口取数）。
  - Dos Equis「最有趣的人」官方上传需要登录验证年龄，没收。
  - HeyGen、Argil、D-ID 的官方频道里没找到够格的「数字人广告成片」，多是教程和功能讲解，所以 HeyGen 只收 1 条、Argil/D-ID 没收。Synthesia 频道页 @synthesiaIO 打不开，是靠关键词搜索找到的官方视频。
  - Harmon Brothers 的 Lume、Kodiak Cakes、Orabrush、Dude Wipes 等没验证到合适的正片链接，没收。
