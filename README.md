# 爆款视频库（baokuan-video-library）

把值得当参考的产品发布片、广告片、品牌片、AI 制作的宣传片收成一个能检索的库：**人在看板上挑，AI 用插件或命令行搜**。做片前先来这里找同类参考片，看数据不靠印象。

- 只存元数据、链接和封面缩略图，**不存原片**。
- **在线看板（发给同事用这个）：https://lixiaoshu125-lgtm.github.io/baokuan-video-library/**；GitHub 公开仓库 https://github.com/lixiaoshu125-lgtm/baokuan-video-library ，推送到 main 后约 1–2 分钟网页自动更新。
- **给任何 AI 用：把 https://lixiaoshu125-lgtm.github.io/baokuan-video-library/llms.txt 这个网址丢给它**，里面写了按什么顺序读哪些文件。
- 做法照 `C:\Users\langh\repos\video-style-atlas`（视频风格图鉴）：数据文件 + 本地看板 + 给 AI 的检索工具。两个库字段对得上：这里每条的 `uses` 用的是风格图鉴的「用途」取值。

<!-- 数字区：tools/build_catalog.py 之后照 统计.json 手改，或直接看 ai/速查.md（自动生成，永远是最新的） -->
## 精选（2026-12-08 下午，用户定的方向）
用户原话：「数量非常多……但是良莠不齐，很多都没必要」「要精选一下我们能拿来当做模仿或学习的，当然也不要精简太过头」「可以是几百条精品，但每个分类必须要有至少三条对比，而且每个分类你觉得确实留不下三条的就要再去找」「后期是要与运镜库和视频风格库和爆款拆解库和音乐音效库同时作为视频制作的基础设施来用的……不能徒有其表」。找片主要按「给什么产品做的」和「想学哪一点」；他说自己还不太懂片种，多在做的过程中探索。收藏功能他说先不做。

- **范围**：只留 AI 产品的发布片和广告、用 AI 做的宣传片、传统大牌广告。游戏演示、教程、访谈和发布会片段不进库（`build_catalog.py` 里过滤，raw 里还在）。
- **精选 1,103 条**（`tier=精选`，2026-12-28；其中国内 192 条），其余约 9,600 条是备选池，12-09 起不放网站，存 `pool/备选池.json`。12-27 新进的 71 条国内片都没看过片（12-28 核过点开都有成片），看点开头标了【没看片】。
- **怎么定的**：按硬信号（团队标记、策展人打分、奖项榜单、投放排名、播放加点赞率）圈 1,834 条候选 → 17 批 sonnet 子代理按 `curate/说明.md` 逐条读资料打 1–5 分、标 `product` / `form` / `learn`、写一句 `note` → `tools/apply_curation.py` 合成 `tools/curation.json`：4 分以上进精选，冷门类（汽车、硬件、美妆、服饰、游戏、语音、口播、信息流）3 分的补位。**模型只读资料，没看片。**
- **新字段**：`tier`、`keep`（分数）、`product`（给什么产品做的，16 类）、`learn`（值得学哪一点，10 类，1–3 个）、`form`（画面形式，7 类）、`note`（凭什么值得学）。
- **每类条数**都在 3 条以上：产品最少的是美妆个护 12、硬件与机器人 13；学什么最少的是结尾引导 13；片种最少的是科普解说 12。「产品 × 学什么」交叉后有些格子不到 3 条（比如食品饮料 × 界面动效），多数是本来就不搭的组合。
- **要重新评**：改 `curate/说明.md` → 重跑评审写 `curate/out_*.json` → `python -I -X utf8 tools/apply_curation.py` → `python -I -X utf8 tools/rebuild.py --no-enrich`。新加的条目没评审过会落在备选池，要进精选得走一遍评审。

## 2026-12-31：照缺口单补 15 条，精选 1,118 条
小店搞笑、戴耳机踩节拍、焊接、清单勾掉、打字贴近跟字、照片认东西变卡片、规格大数字等。都抽帧看过，带秒数，只有链接和文字。

## 2026-12-28：搜出来的每一条写明「看过片没有」，补 16 条看过的片（资源库十轮第 8 轮）
- **每条结果末尾多一格「看过片没有」**（`search_videos`、`pick_wall`、`similar_videos`，看板详情，`ai/` 清单每行末尾）。取值在目录字段 `seen`（`tools/build_catalog.py` 写）：`看过：…`（Neon 看过整条，或拆过镜头、写明核没核对）/ `没看片：…`（看点和分类是模型读资料写的）/ `没看准：…`（拆过但描述有错）。**精选 1,103 条里看过的 75 条，没看片 1,024 条，没看准 4 条。**
- **搜词**：评语（`note`）和看过片后写的短语（`shots/<卡号>.json` 的 `search_text`）也算进全文；`mcp/server.py` 的 `ALIAS` 把常搜的中文说法对到卡上的别的写法（「老人」对 grandma、「投影仪」对 projector 等 19 组），凭别名中的那条会写「〔也算：老人←grandma〕」。
- **补 16 条**（来源 `ref-films`，卡号 `ref-films-…`）：旧片开工时找过、库里没有的 8 类里补了 7 类：老人出行 3、投影仪 3、一道光 2、可爱家居小物 2、深色斜立界面 1、创始人出镜发布 2、录屏带真人小窗 2、旅行 1。每条 Neon 看过整条并拆了镜头，4 条抽帧对过，其余没核对（卡上写着）。本地小店广告没找到能下的成片，仍然缺。
- **另有 32 条 X 上的精选片交 Neon 拆了镜头**（每个产品类取评分最高的两三条，12–75 秒），有镜头描述、能按片段搜的片 20 → 68 条。其中最靠前的 10 条 12-28 截帧逐镜核对过，改成「已核对」（一条改了 3 镜的秒数，细节在各文件的 `check_note`），其余 22 条仍标「未核对」。
- 63 条【没看片】的国内片这次又试了一遍，还是拿不到成片（广告门的片源主机连不上，B站 403），一条没改。
- 试过一种新分法（按「这条片主要在讲什么 / 画面主要长什么样」分，大白话的名字），**12-28 考过，没赢，没进库**：同一份 12 件新题，带新分法的一组和不带的一组各 36 份答卷，都是 9 份找到对口的，3 个人里只用了 6 次新筛选。标签不在目录里，`--jiang` / `--yang` 筛选只有目录带了这两个字段才会出现（代码留着没删）。经过和归档的标签在 `jiqiren-jiqun\流程\资源库十轮_第8轮_爆款库.md`。

## 2026-12-09：网站只留精选 + 网页里直接看片
用户原话：「没进精选的不要放在这个网站里，打开速度都比较慢了，可以放在别的仓库或不要摆出来，精选的这些视频能否直接把视频能直接在网站页面上看到，不是转到其他网站才能看见的那种」。
- 网站、`catalog.json`、`ai/` 只有精选 1,016 条（页面数据 13 MB → 1.3 MB，封面 53 MB → 12 MB）。备选池 9,315 条存 `pool/备选池.json`：在仓库里、不发布到网页；本机检索加 `--tier 全部` 才会读它。`ai/全部.jsonl` 删了。
- 详情面板直接嵌播放器：YouTube（254 条）、B站（27）用官方嵌入播放器；X（541）用 X 官方的嵌入帖子，载入要几秒到十秒，连不上 X 的电脑看不到；Meta 广告（56）直接放 MCP 广告拆解站存的成片；官网类 21 条嵌不了，只能点出去。都不自动播放。

## 现在有多少（2026-12-08）

**精选 1,016 条 ＋ 备选池约 9,400 条，17 个来源**。下表是各来源采到的原始条数（含后来按范围拿掉的 1,826 条）。

| 来源（短名） | 收进 | 网址 |
|---|---|---|
| AIwatch launch 视频库（`launchlab`） | 7288 | https://launchvideo-clone.vercel.app/ |
| Vivago MCP 广告拆解站（`mcpads`） | 71 | https://vivago-mcp-scripts.vercel.app/ |
| Opus 5.5 客户视频库（`opus55lab`） | 3242 | https://opus55-video-lab.vercel.app/ |
| 品牌官方 YouTube 频道（`yt-official`） | 977 | https://www.youtube.com/ |
| B站高播放广告 / 发布片（`bilibili`） | 63 | https://www.bilibili.com/ |
| YouTube Ads Leaderboard（`yt-ads-leaderboard`） | 39 | https://www.thinkwithgoogle.com/ |
| 戛纳国际创意节（`cannes-lions`） | 50 | https://www.canneslions.com/ |
| 超级碗广告（USA Today Ad Meter）（`superbowl`） | 50 | https://admeter.usatoday.com/ |
| 海外广告奖与年度榜（`ad-awards`） | 17 | 多个站，见 NOTE.md |
| 科技发布片名作（`tech-launch-classics`） | 41 | 多个站，见 NOTE.md |
| 品牌 AI 广告案例（`ai-brand-ads`） | 57 | 多个站，见 NOTE.md |
| AI 视频平台官方案例（`ai-platform-showcase`） | 53 | 多个站，见 NOTE.md |
| AI 影像比赛与工作室作品（`ai-films`） | 59 | 多个站，见 NOTE.md |
| 新片场（间接收的）（`xinpianchang-indirect`） | 1 | https://www.xinpianchang.com/recommend/editor |
| 关键词搜到的 AI 广告片（YouTube + B站）（`search-ai-ads`） | 33 | 多个站，见 NOTE.md |
| 广告门案例库（`adquan`，12-27） | 32 | https://www.adquan.com/ |
| 国内奖项：金瞳奖（`cn-awards`，12-27） | 50 | https://www.adquan.com/prizeCcma |

- 按片种：产品发布片 3542、功能演示 3415、动效片 1337、其他 986、游戏交互 577、品牌片 493、科普解说 476、AI制作短片 305、教程 249、电视广告 242、信息流广告 185、MV与创意短片 164、口播广告 33
- 片种分类可信度：中 7487、高 3737、低 780（低＝模型只看片名也拿不准的，按片种检索默认不含）
- 按 AI 制作：不确定 8221、全AI 2611、部分AI 921、非AI 251
- 按热度：一万以上 4370、一万以下 3575、十万以上 2446、百万以上 940、无热度数据 327、千万以上 278、投放靠后 49、投放前 5% 10、投放前 1% 5、获奖 / 上榜（无播放数） 4
- 按地区：海外 11403、国内 601
- 采集日期：内部站数据截至 2026-11-14 / 11-19 / 12-05（各自 NOTE.md），其余 2026-12-07 至 12-08。

最新数字以 `统计.json` 和 `ai/速查.md` 为准（每次重建自动更新）。每个来源怎么采的、卡在哪，看 `raw/<来源>/NOTE.md`。

## 第一次用（新电脑 / 新账号）

要求：Python 3.10+（标准库就够；下封面要 `pip install pillow`；补 YouTube 数据要 `yt-dlp`）。

```powershell
cd C:\Users\langh\repos\baokuan-video-library
python -I -X utf8 tools/serve.py
```

浏览器开 `http://127.0.0.1:8772/site/index.html`。左栏按片种、AI 制作、热度、时长、行业、地区、来源筛，上面搜索和排序，点开一条看看点、数据和原片链接。

给 AI 装插件（装一次，所有会话都能用；不装也行，AI 可以直接跑命令行）：

```powershell
claude mcp add --scope user baokuan-video-library -- python -I -X utf8 C:\Users\langh\repos\baokuan-video-library\mcp\server.py
```

## AI 怎么用

写在 [给AI用.md](给AI用.md)。一句话：新会话先读 `ai/速查.md`（一屏），再读 `ai/精选-<片种>.md` 或跑检索，**不要整份读 `catalog.json`**。

```powershell
python -I -X utf8 mcp/server.py search "视频生成 快剪" --kind 产品发布片 --min_views 1000000 --max_duration 60 --limit 8
python -I -X utf8 mcp/server.py search --ai_made AI --kind 信息流广告 --picked_only
python -I -X utf8 mcp/server.py get mcpads-2547591879060004
python -I -X utf8 mcp/server.py facets
```

插件的工具和命令行一一对应：`search_videos`、`get_video`、`list_facets`，以及看着挑用的 `pick_wall`（wall）、`similar_videos`（similar）、`record_pick`（pick）、`pick_history`（picks）。

### 看着挑（2026-12-13）：挑片墙 → 找相似 → 记挑选
用户能判断合不合适、说不清想要什么，所以找参考先铺一批让他挑，挑中一条再找像的，一步步收窄，不靠打字搜。
- **挑片墙**：看板左上「🧱 挑片墙：看着挑」，选一个片种或产品，铺 12 条画面形式、节奏、时长、风格差得最开的，封面带编号，点开直接播；「换一批」每个方向最多 4 批。网址 `#wall:片种:产品发布片`、`#wall:产品:汽车`。
- **找相似**：每张卡和详情里都有「找像这条的」，按片种、产品、画面形式、值得学、标签、节奏、时长的重合度排 9 条，每条写为什么像；第一格是原来那条，方便对照。有镜头级描述（`shots/<卡号>.json`）的两条之间还比描述文字。网址 `#like:<卡号>`。
- **记挑选**：每次在项目里给用户挑参考、用户拍板后，记项目名、候选、选了哪条、没选哪条、用户原话，存 `picks/挑选记录.jsonl`（**不进 git、不上网站**）。AI 用 `record_pick`；本机看板（`tools/serve.py` 开的）里点「选这条」再点「记下」也行，在线版不能记。`pick_wall` / `similar_videos` 会把团队选过的往前提、端上来没选的往后放；看板上不参考记录（只在本机显示「团队选过 N 次」）。
- 算法在 `tools/similar.py`（看板和插件共用）；看板是静态网页，结果由 `tools/build_similar.py` 预先算进 `site/similar.js`（`rebuild.py`、`pack_site.py` 都会跑）。

跟 AI 说话的例子：
- 「去爆款视频库挑 5 条 AI 视频工具的 30 秒发布片当参考，要差别拉开的。」
- 「参考爆款视频库里的 `launchlab-1729510078959497562`，先看原片拆结构，再给我们的产品写一版镜头表。」

## 目录

| 什么 | 在哪 |
|---|---|
| 来源清单、被卡住没收到的站 | `sources.json`（`sources` 和 `blocked`） |
| 每个来源的条目和采集说明 | `raw/<来源>/items.json`、`raw/<来源>/NOTE.md`；格式 `tools/adapters/SCHEMA.md` |
| 总目录（AI 和检索工具读） | `catalog.json`（`tools/build_catalog.py` 生成） |
| 给 AI 读的小索引 | `ai/速查.md`、`ai/精选-<片种>.md`、`ai/全部.jsonl`（`tools/build_ai_index.py` 生成） |
| 统计 | `统计.json` |
| 看板 | `site/index.html`，数据 `site/catalog.js`，找相似和挑片墙 `site/similar.js`，封面 `site/thumbs/` |
| 挑选记录（本机，不进 git） | `picks/挑选记录.jsonl`，一行一次：time、project、direction、candidates、chosen、rejected、user_words、note、by |
| 插件 + 命令行检索 | `mcp/server.py`（只用标准库） |
| 采集进度、下一批做什么 | `进度.md` |

脚本：

| 脚本 | 干什么 |
|---|---|
| `tools/rebuild.py` | 一条命令重建全部（补数据 → 合目录 → 下封面 → 索引 → 找相似）。加完条目跑它 |
| `tools/build_similar.py` | 重算看板的找相似和挑片墙（`site/similar.js`）；改了 `tools/similar.py` 的打分后跑 |
| `tools/adapters/internal_sites.py [--fetch]` | 公司 launch 视频库、MCP 广告拆解站 → `raw/launchlab`、`raw/mcpads` |
| `tools/adapters/opus55lab.py [--fetch]` | 老板的 Opus 5.5 客户视频库 → `raw/opus55lab` |
| `tools/adapters/youtube_channels.py` | 品牌官方 YouTube 频道播放最高的短片 → `raw/yt-official`（频道清单 `youtube_channels.json`） |
| `tools/adapters/search_ai_ads.py` | 关键词搜 YouTube / B站 的 AI 广告片 → `raw/search-ai-ads` |
| `tools/enrich.py [--refresh] [来源…]` | 给 YouTube / B站 链接补播放、点赞、时长、日期、封面，标出失效链接 |
| `tools/fetch_thumbs.py [--all]` | 下封面缩略图（默认只下人挑过的和 10 万播放以上的） |

## 字段

来源文件里写的字段见 `tools/adapters/SCHEMA.md`（片名、链接、品牌、行业、片种、是否 AI 制作、时长、发布时间、热度数据和采集日期、封面、标签、奖项、一句话看点）。合成 `catalog.json` 时再加：

| 字段 | 含义 |
|---|---|
| `id` | 卡号：`<来源短名>-<平台上的编号>` |
| `source` / `source_name` / `also_in` | 来源短名、中文名；同一条片在别的来源也收过时列在 `also_in` |
| `platform` | 原片在哪：X / YouTube / B站 / Meta 广告库 / 抖音… |
| `heat` / `hot_score` | 热度档（千万以上 / 百万以上 / 十万以上 / 一万以上 / 一万以下 / 投放前 1%…）和排序用的分 |
| `picked` | 人挑过的：奖项榜单、策展人打分 ≥ 4、公司团队正面标记 ≥ 2、人工整理的来源 |
| `why_auto` | `true` = 看点是机器标签拼的，不是人的评价 |
| `uses` | 对应 video-style-atlas 的「用途」，可直接当它 `search_styles` 的 `use` 参数 |
| `internal` | 来自公司内部站，`page_url` 别发给外人 |
| `media.poster` | 看板用的封面：本地 `thumbs/<id>.jpg`，没下的用外链 |
| 来源专有 | `team_marks`（公司团队标记人数）、`rating`（launchvideo.com 策展人 1–5 分）、`cuts_per_minute`、`editing_level`、`breakdown`（MCP 广告逐条拆解）、`models` / `stack` / `remake_level`（Opus 视频库：用的模型、工具、复刻难度 1–3） |

片种：产品发布片 / 功能演示 / 品牌片 / 电视广告 / 信息流广告 / 口播广告 / AI制作短片 / MV与创意短片 / 科普解说 / 动效片 / 游戏交互 / 教程 / 其他。

## 继续加条目

**加一条片**（用户说「把这条加进去」）：在 `raw/manual/items.json`（没有就新建，一个 JSON 数组）里加一条，照 `SCHEMA.md` 填 `title url brand industry kind ai_made tags why_cn region`；YouTube / B站 链接的播放、时长、封面不用填。然后 `python -I -X utf8 tools/rebuild.py`。

**加一个来源**：
1. 在 `sources.json` 的 `sources` 里登记（key、名字、网址、里面有什么）。
2. 把条目写进 `raw/<key>/items.json`，同文件夹写 `NOTE.md`（网址、条数、采集日期、怎么采的、卡在哪）。能脚本化的写成 `tools/adapters/<key>.py`；要读网页整理的派便宜模型的子代理或 neon 去做，把 `SCHEMA.md` 给它。
3. `python -I -X utf8 tools/rebuild.py`，开看板看一眼，更新 `进度.md` 和本文件的数字，提交。

**更新热度数据**：`python -I -X utf8 tools/enrich.py --refresh` 重取 YouTube / B站 的数；内部站的加 `--fetch` 重跑对应 adapter；再 `tools/rebuild.py --no-enrich`。

规矩：
- 链接必须是真抓到的，不凭记忆编；数字必须是页面上看到的，写 `collected_at`。
- 验证码、滑块、登录墙不绕。卡住的记进 `sources.json` 的 `blocked` 和 `进度.md`。
- 不批量下载原片。
- 看点没人写过就标 `why_auto: true`，别把机器标签写成评价。

## 没收到的（被卡住）

见 `sources.json` 的 `blocked` 和 `进度.md`。主要是**新片场编辑推荐页**（全站滑块验证）、**TikTok Creative Center Top Ads**（要登录）；12-27 加了数英（403）、广告门文章页（读 100 篇后出验证页）、B站搜索接口（412）、YouTube 单条视频下载（要登录）。

## 公开的事（2026-12-08 用户定）
用户原话：「即使我之前给你的内部的网站，其实也是公开的，所以不需要太在意是否必须私有，直接公开就行。这个网站也是要给同事直接使用的。」所以仓库和在线版都是公开的。仍然不进仓库的只有内部站的原始下载文件（体积大、带同事姓名，见 `.gitignore`）；目录里的团队标记只有人数。在线版由 `tools/pack_site.py` 打包、`.github/workflows/pages.yml` 发布。
