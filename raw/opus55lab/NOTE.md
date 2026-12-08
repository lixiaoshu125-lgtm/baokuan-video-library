# Opus 5.5 客户视频库（老板做的内部站）

- 来源：https://opus55-video-lab.vercel.app/（数据 data/list.json，站上生成于 2026-12-05 15:12）
- 条数：3252（站上全部）；采集日期见 git 记录，数据截至 2026-12-05
- 怎么采的：直接取 data/list.json，用 tools/adapters/opus55lab.py 转格式；中文标题和概述是原站写的
- 没收的：每条的详情（data/v/<id>.json：提示词原文、作者方法论、三档复刻路线）没有批量取，要看去 page_url；站上的 #/team 团队评审（公司自己片子的打分和意见，含同事姓名）、#/trends、#/articles、36 条我们自己的复刻 demo 没收
- 注意：「复刻难度」remake_level 1–3 是原站打的；ai_made 按做法路线记（纯代码 / 生成模型+代码 = 全AI，应用录屏 = 部分AI）
