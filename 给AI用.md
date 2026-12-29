# 给 AI 用：爆款视频库

> **往后只收两种（2026-12-28 定）**：**经典**（值得借鉴的真广告、真片子）和**元素**（拆干净、换字换颜色就能和别的拼的零件）。旧的条目照用，不再大改；自家练手片的画面不再往里收。

写给 Claude（或别的 AI 助手）。本机仓库 `C:\Users\langh\repos\baokuan-video-library`。这是一个**参考片库**：只有链接、数据、标签和看点，没有原片文件。
用户做 AI 广告片、产品发布片、数字人片、科普短视频；他要的水平是「新片场编辑推荐里的 AI 宣传片那个档次或稍低」。

在线版（不在这台电脑上也能用）：看板 https://lixiaoshu125-lgtm.github.io/baokuan-video-library/ ；AI 入口 https://lixiaoshu125-lgtm.github.io/baokuan-video-library/llms.txt 。

## 三种查法（任选）
1. **插件**（装过的话工具名是 `mcp__baokuan-video-library__*`）：`search_videos`、`get_video`、`list_facets`；看着挑用 `pick_wall`、`similar_videos`、`record_pick`、`pick_history`（见下面「看着挑」一节）。
2. **命令行**（没装插件就用这个，输出 JSON）：
   ```
   python -I -X utf8 C:\Users\langh\repos\baokuan-video-library\mcp\server.py search "视频生成 快剪" --kind 产品发布片 --min_views 1000000 --max_duration 60 --limit 8
   python -I -X utf8 C:\Users\langh\repos\baokuan-video-library\mcp\server.py get <卡号>
   python -I -X utf8 C:\Users\langh\repos\baokuan-video-library\mcp\server.py facets
   ```
3. **直接读** `catalog.json`（精选的完整字段，约 2 MB，用 python / jq 过滤）。字段见 `tools/adapters/SCHEMA.md`，合成时加的字段见 README「字段」一节。

## 先知道：库分精选和备选池
- **精选 1,103 条**（`tier=精选`，2026-12-28）：评审过、值得模仿和学习的。检索、看板首页、`ai/` 下的清单默认只给精选。**默认只在精选里挑。**
- 备选池 9,315 条：没进精选的，**不在网站上**，只在本机仓库 `pool/备选池.json`。精选里实在没有合适的再去翻（本机检索加 `--tier 全部`）。
- 看板详情里能直接看片（YouTube / B站 / X / Meta 广告都嵌了播放器）；给用户看候选时发看板链接（网址加 `#卡号`）。
- 精选按两条线分：`product`（给什么产品做的）和 `learn`（值得学哪一点）；另有 `form`（画面形式）、`kind`（片种）。取值和各类条数看 `ai/速查.md`。
- `note` 是「凭什么值得学」，`keep` 是 1–5 分。**这些是模型读资料（片名、文案、数据、团队标记、奖项）写的，没看片**；`form` 最容易错。用之前先看原片。
- `learn` 和别的库对应：画面与运镜 → 运镜库；声音与配乐 → 声音库；界面动效、节奏与剪辑、AI制作手法 → 视频风格图鉴；开头钩子、文案与结构、结尾引导 → 爆款拆解库。

用户常这样找：「给〔某类产品〕做片，别人怎么做的」→ 按 `product` 搜；「想学〔开头 / 节奏 / 配乐…〕」→ 按 `learn` 搜；两个可以一起用。
```
python -I -X utf8 C:\Users\langh\repos\baokuan-video-library\mcp\server.py search --product Agent与办公效率 --learn 开头钩子 --limit 8
```

## 每条结果末尾的「看过片没有」（2026-12-28）
- `看过：…` 的才是真看过成片写的（Neon 看整条，写明核没核对）；`没看片：…` 的看点、评语、画面形式都是模型读资料写的，**只能当线索，判对不对口要先看原片**。精选 1,103 条里看过的只有 75 条。
- 要找「某一段怎么拍」先用 `search_shots`（命令行 `server.py shots "词"`）：只在看过片的 68 条里搜，返回带秒数的片段。搜不到不等于库里没有，只说明看过的片里没有。
- 搜 0 条时换个说法再搜一次（中文、英文、更宽的词）；常搜的中文说法已对到卡上的别的写法，凭别名中的会写「〔也算：…〕」。还是没有就照实说库里没有，别拿不相干的顶。

## 用户说不清要什么：铺墙让他看着挑（优先用这个）
用户能判断合不合适、说不清想要什么。别让他描述感觉，按这三步：
1. **铺墙**：`pick_wall(direction)`（命令行 `server.py wall 产品发布片`），direction 填片种或产品（也能填关键词）。一次 12 条，画面形式、节奏、时长、风格差得最开。把编号、片名和看板链接放在同一条消息里给用户，或直接发看板的墙：`https://lixiaoshu125-lgtm.github.io/baokuan-video-library/#wall:片种:产品发布片`。都不要 → 把这批 id 放进 `exclude` 再铺一批。
2. **收窄**：用户挑中某条 → `similar_videos(卡号)`（命令行 `server.py similar <卡号>`），排出最像的 9 条，每条带「为什么像」。发看板链接 `…/#like:<卡号>`（第一格是原来那条，方便对照）。可以连着收窄几轮。
3. **记下**：用户拍板后 `record_pick(project, chosen, candidates, user_words)`（命令行 `server.py pick --project … --candidates … --chosen … --words "原话"`）。user_words 照抄用户原话。记录存本机 `picks/挑选记录.jsonl`，不进 git、不上网站；以后铺墙和找相似会把团队选过的往前提。`pick_history` 看以前选过什么。
- 「为什么像」和「差在哪」是按字段算的（片种、产品、画面形式、值得学、标签、节奏、时长），`form` 和标签是模型读资料写的、没看片；有 `shots/<卡号>.json`（看过片的镜头描述）的会多比一项「镜头描述相近」。节奏「不详」= 没有切点数据。

## 用户给了主题让你挑参考片
0. 先按上一节用 `product` / `learn` 在精选里搜；下面几步是精选里不够、要到备选池里找时用的。
1. 先定片种（`kind`）和行业；用户做的多半是 AI 产品的发布片 / 广告 → `industry=AI与软件`，再用赛道词做 `query`（视频生成、Agent、开发者工具…）。要 AI 制作的标杆加 `ai_made=AI`。
2. 先 `picked_only=true` 搜（人挑过的：奖项榜单、策展人打分、公司团队标过好的、人工整理的来源），不够再放开按热度排。
3. 挑 3–5 条**差别拉开**的（不同结构、不同手法），每条给：片名、一句理由、原片链接和看板链接。让用户点开看原片拍板，不要只给文字描述。
4. 用户选定后，**先看原片再动手**：把原片链接交给 neon 技能（或便宜模型的子代理）看，拆镜头、节奏、文案结构；库里的「看点」只是引子，不能代替看片。X 上的片子在公司 launch 库详情页（`page_url`）有逐帧、切点、字体、调色的近似分析。

## 这个库是干什么的（用户 2026-12-08 的原话意思）
给**拆解**用：方便找到我们要拆的爆款视频。用法是直接把库交给 AI，让 AI 按需挑，所以分类要准。是不是插件不重要，能被 AI 当资源读到就行（命令行、`ai/` 下的小索引、GitHub 上的文件都算）。

## 数据怎么读（别读错）
- `kind_conf`（片种分类可信度）：高＝人逐条看过或原站标「高」；中＝原站 / 子代理整理、只抽查过；低＝按标题关键词或机器低置信度猜的。**按片种挑片时默认只用高和中**（检索工具已经这样做，要含「低」加 `include_low_conf`）；用「低」的条目前先看原片确认片种。
- `stats.views` 是 `stats.collected_at` 那天的数。品牌官方频道的高播放常含广告投放，不等于自然爆款；想看「内容本身好不好」，优先看点赞率、`team_marks`（公司团队标记，人数）、`rating`（launchvideo.com 策展人打分 1–5）、`awards`。
- `why_auto: true` 的看点是机器标签拼的，不是人的评价；没有这个字段的是人写的评语或人工整理。
- `heat`：千万以上 / 百万以上 / 十万以上 / 一万以上 / 一万以下（按播放）；投放前 1% / 前 5% / 靠后（Meta 广告库里该品牌在投广告的排名）；获奖 / 上榜（无播放数）；无热度数据。
- `ai_made`：全AI / 部分AI / 非AI / 不确定。来源是 `search-ai-ads` 的「部分AI」只表示标题自称用了 AI。
- `picked: true`：人挑过的。`internal: true`：来自公司内部站，`page_url` 是内部站地址，别发给外人。

## 和别的库怎么配
- 挑画面风格、运镜、脚本结构：`video-style-atlas` 插件（`search_styles`）。这里每条的 `uses` 字段用的是它的「用途」取值（产品发布 / 宣传广告 / 品牌片 / 数字人口播…），可以直接拿去当 `use` 参数。
- 发布片的 6 种脚本结构：风格图鉴里 `kind=脚本结构` 的 `launchtpl-*` 卡。
- 做片流程：ai-film 插件（`ai-film-start` 开工，`ai-film-breakdown` 拆参考片）。

## 规矩
- 只借结构和手法，画面、文案、角色按用户的产品重新设计；成片里不出现别家品牌、不照搬别家文案。
- 不批量下载原片；要看片交给子代理或 neon，看完不留原片文件在仓库里。
- 生成任何视频前先报哪几段、怎么做、多少钱，等用户明确同意。
- 库里没有的片子，用户说「把这条加进去」：照 README「继续加条目」做。
