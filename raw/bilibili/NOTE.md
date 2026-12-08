# B站（bilibili）国内品牌片

- 来源：https://www.bilibili.com ；采集日期 2026-12-08；收 26 条（Apple 新春系列 11 条、华为终端发布片 15 条）。
- 做法：上一个代理留下的 `_scripts/bvs.txt`（743 个 BV，来自 B站搜索「苹果新春 / 华为宣传片 / 小米宣传片」，噪声很大）用 `_scripts/verify.py`（UA 为 baokuan-video-library/1.0，间隔 1 秒）调公开接口 `x/web-interface/view`，code=0 才收；播放、点赞、评论、分享、收藏、时长、发布日期、封面均为接口返回值。再人工挑出真正的品牌片，`_scripts/build.py` 生成 items.json。
- 卡在哪：8 分钟限时，只验证了约前 150 个 BV（后面的未验证；小米、大疆、vivo、OPPO 基本没覆盖）；《后浪》《入海》没有拿到真实 BV 号，没收。部分条目是个人 / 搬运号上传的官方片，maker 填的是上传者。
- 早先用浏览器 UA 请求被拦（返回 HTML 页），改用诚实 UA 后正常。
