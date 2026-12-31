# ref-films（团队看过、拆过的参考片）
- 收什么：做片或调研时团队自己找来、看过整条、拆过的参考片，不是批量采的。每条都在本机有原片和对照材料，写明出处。
- 2026-12-17 第一条：《请慢一点》（45 秒二维手绘叙事 AI 动画，可灵 4.5 文生视频一次出完、自带原生声音）。库里第一条「二维手绘叙事 AI 动画」。
  - `url` 是博主公开分享的飞书页（2026-12-17 抓的，有提示词和片子）；原片发在哪个平台、播放多少没找到，所以没填 stats、没填 published。博主名字没记，brand 写「个人创作者」。
  - 封面 `site/thumbs/ref-films-qingmanyidian.jpg` 是原片第 8 秒抽帧（女儿黄裙红靴、父亲、红绿灯、蓝天白云同框）。
  - 按秒分段 `shots/ref-films-qingmanyidian.json`：Neon 看整条写的逐段对照 + 每秒抽一帧由 Sonnet 子代理逐张看过，两边对着写的；切点没用 ffmpeg 机测（全片名义上一镜到底，几处疑似硬切标了「疑似」）。
  - 精选评审是手写进 `tools/curation.json` 的（看过片），没走模型批量评审。

- 2026-12-28 补 16 条（资源库十轮第 8 轮，补旧片开工时找过、库里没有的几类）：老人出行 3（GMC、Kia、Specialized）、投影仪 3（XGIMI 官网产品页视频）、一道光 2（Gantri、Marie Curie）、家居小物 2（OTOTO 官网产品页视频）、软件发布 3（Linear、Raycast、Tella 的 X 帖）、录屏带真人小窗 2（Loom 的 X 帖）、旅行 1（Expedia）。
  - 怎么找的：Sonnet 子代理联网找，yt-dlp 不登录能下到成片的才要。GMC、Kia、Specialized、Gantri、Marie Curie、Expedia 的 `url` 是行业媒体 SHOOTonline 的报道页（页内有成片），不是品牌官方账号；`published_approx` 是报道日期。官网产品页视频没有单独片名和发布日期。
  - 每条 Neon（gemini-4-neon-medium）看过整条、照 `tools/shots_spec.md` 拆了镜头，`shots/ref-films-<短名>.json`，`checked` 都是「未核对」。4 条（XGIMI Elfin Flip、Loom 小窗、Marie Curie、Linear）另抽 12 帧对过，结构对得上，秒数没逐个核；写在 `tools/watched.json` 的 `watched` 里。
  - 评审 `curate/out_24.json`（看过片写的，都给 4 分）；封面是成片里截的一帧（哪一秒写在 `cover_from`）。原片下在库外 `C:\Users\langh\jiqiren-media\ziyuanku_shilun\第8轮\bu\`，没进仓库。
  - 卡号只取短名的前 24 个字，短名别超过 24 个字（这次有 4 条超了被截断，改短了）。
  - 没找到：本地小店（健身房、餐厅、理发店）自己拍的好笑广告，能下的地方没有。

- 2026-12-31 补 15 条（照资源库缺口单）：来源是 SHOOTonline 报道页、X、品牌官网和产品页里的片子直链；《Bounce》《Stroll》本机以前看过、拆过。看的办法是取播放地址边读边抽帧，没下载。没有封面。镜头描述只写了值得学的几段。
