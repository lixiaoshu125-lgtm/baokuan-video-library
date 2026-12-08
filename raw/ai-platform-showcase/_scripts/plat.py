import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','ai-brand-ads','_scripts'))
from common import *
S='AI与软件'
def P(id,brand,kind,tags,why,pub=None,maker=None,awards=None,cn=None,ai='全AI',ind=S,region='海外',lang='en'):
    return Y(id,brand,ind,kind,ai,tags,why,region=region,lang=lang,pub=pub,maker=maker,awards=awards,cn=cn)
R=[
# OpenAI Sora
P('HK6y8DAPN_0','OpenAI Sora','产品发布片','超现实 电影感 无对白 Sora','2024年2月Sora首发片，用一分钟左右的多段提示词演示东京街头、猛犸象等镜头，引爆“文生视频”话题，是AI视频模型发布片的起点。',cn='介绍Sora——OpenAI文生视频模型'),
P('gzneGhpXwjU','OpenAI Sora 2','产品发布片','口播 电影感 强音效 Sora','Sora 2发布片，强调物理更真实、画面与声音同步生成，并介绍Sora App与客串功能，是新一代带音频视频模型的发布方式参考。',cn='介绍Sora 2'),
P('lEcg6AJ6DVY','OpenAI Sora 2','产品发布片','强音效 电影感 超现实 Sora','OpenAI用一分钟短片展示Sora 2的画面和音效，切换多种风格与镜头，是展示AI视频“带声音”能力的快节奏样片。',cn='这就是Sora 2'),
P('1PaoWKvcJP0','OpenAI Sora 2','产品发布片','强音效 电影感 Sora','“Sound on”主题的Sora 2片，约两分钟，重点演示音画同步、对白与环境声，适合看如何把音频作为发布卖点。',cn='Sora 2 开声音'),
P('9oryIMNVtto','OpenAI × shy kids','AI制作短片','故事片 幽默 超现实 Sora','多伦多团队shy kids用Sora做的短片《Air Head》，主角是气球脑袋的男人，早期最出圈的AI短片之一，后期靠大量人工剪辑和调色补足连贯性。',maker='shy kids',cn='气球头 air head'),
P('7y2s9ZsI8fM','OpenAI × Paul Trillo','AI制作短片','纪录感 电影感 Sora','导演Paul Trillo用Sora做的《The Golden Record》预告，用旅行者金唱片意象串联画面，展示Sora在艺术短片里的用法。',maker='Paul Trillo',cn='金唱片 预告'),
P('9nTlU8U54WA','OpenAI × Tribeca','AI制作短片','故事片 情感 Sora','MTH Studio为OpenAI x Tribeca短片计划创作的《Thank you, mom》，用Sora讲亲情故事，是电影节首批Sora短片之一。',maker='MTH Studio',cn='谢谢你，妈妈'),
# Google
P('ODyROOW1dCo','Google Veo 3','产品发布片','强音效 电影感 超现实 Veo','Google I/O 2025发布Veo 3：首次把对白、音效、配乐和画面一起生成，片中演示多段带声音的AI镜头，掀起“声音也由AI生成”的讨论。',maker='Google',cn='认识Veo 3'),
P('mCFMn0UkRt0','Google DeepMind','功能演示','电影感 强音效 Veo','Veo 3官方演示短片“Sailor and the sea”，一个老水手在海上说话的单镜头，展示对白唇形与海浪环境声同步的生成效果。',maker='Google DeepMind',cn='Veo 3 演示：水手与海'),
P('I06Ef8alr2Y','Google Veo 3.1','产品发布片','电影感 口播 Veo','Veo 3.1官方介绍，重点是更强的叙事和更细的镜头控制，配合Flow做创作；可看谷歌如何把视频模型包装成创作者工具。',maker='Google DeepMind',cn='Veo 3.1——为创作者而设计'),
P('B78BJuPxmBU','Google Flow','功能演示','界面录屏 Veo','Veo 3.1与Flow的更多艺术控制演示，包括参考图、延展镜头等功能，只有45秒，适合学习功能演示片的节奏。',maker='Google DeepMind',cn='Flow中的Veo 3.1与更多艺术控制'),
P('ecTqFLS-9mg','Google Gemini × Veo 3','功能演示','竖屏 强音效 Veo','Veo 3在Gemini应用登陆英国的宣传片，33秒，用多个提示词一镜到底演示一句话出带声音视频，是消费级功能推广的样例。',maker='Google',cn='Gemini里的Veo 3登陆英国'),
P('KqaKDhwTW1Q','Google Gemini','功能演示','竖屏 界面录屏 Veo','Google官方的“用Veo 3把照片变视频”功能片，25秒，用真实照片转动态演示，卖点是人人可用。',maker='Google',cn='在Gemini中用Veo 3把照片变成视频'),
P('KUyRq7szZsM','Google Gemini Omni','产品发布片','电影感 强音效 超现实','Gemini Omni“任意内容生成任意内容”的发布片，55秒，约2600万播放，用连续变幻的画面演示多模态生成。',maker='Google',cn='介绍Gemini Omni'),
P('oKjDeMtBZ4g','Google Flow','功能演示','界面录屏 口播','Google官方介绍Flow这款AI创意工作室，约3分钟，从提示词到剪辑完整走一遍，是AI电影工具教学型官方片的样本。',maker='Google',cn='用Flow创作'),
P('HEs9miwtwh4','Primordial Soup × Google DeepMind','AI制作短片','故事片 电影感 情感 Veo','达伦·阿伦诺夫斯基Primordial Soup与谷歌DeepMind合作，Eliza McNitt执导的《ANCESTRA》，以母亲生产与宇宙起源交织，混合实拍与Veo生成画面。',maker='Eliza McNitt',cn='祖先'),
P('QUCIA6HALcg','Primordial Soup × Google DeepMind','AI制作短片','电影感 超现实 Veo','《ANCESTRA》预告，41秒，用宇宙诞生与母体意象制造史诗感，是好莱坞导演用Veo做的第一批短片之一。',maker='Eliza McNitt',cn='《祖先》预告'),
P('WLDARkKs-T4','Google × Darren Aronofsky','其他','纪录感 Veo','《ANCESTRA》幕后：阿伦诺夫斯基与谷歌DeepMind团队讲实拍与Veo如何结合、AI镜头怎么筛选，适合了解专业团队用AI的流程。',maker='Google',cn='ANCESTRA 制作幕后'),
P('BmECe8LlQik','Google I/O 2025 × Henry Daubrez','AI制作短片','超现实 电影感 Veo','Henry Daubrez在Google I/O 2025展示的AI短片《Electric Pink》，用饱和色彩和超现实造型演示Veo的美学潜力，作者本人是知名广告导演。',maker='Henry Daubrez',cn='电光粉'),
P('pD4q9zwWvRg','Google Flow × Dave Clark','AI制作短片','故事片 电影感 强音效 Veo','Flow出品、导演Dave Clark用Veo 3做的短片《THE CLEANER》，约3分钟，带声音与对白，24万播放，是Veo 3做叙事短片的代表作。',maker='Dave Clark',cn='清洁工'),
# Runway
P('nByslCkykj8','Runway Gen-3 Alpha','产品发布片','电影感 超现实 无对白 Runway','Runway Gen-3 Alpha上线官宣片，112万播放，展示人物表情、转场和镜头运动的进步，是2024年AI视频竞争的标志节点之一。',maker='Runway',cn='Gen-3 Alpha：现已可用'),
P('uRkfzKYFOxc','Runway Gen-4','产品发布片','电影感 故事片 Runway','Runway Gen-4发布片，强调角色与场景在多镜头中保持一致，片内穿插短片《The Herd》等案例，约8分钟，是“一致性”卖点的代表发布方式。',maker='Runway',cn='介绍Runway Gen-4'),
P('Z0P6qjMUl34','Runway Gen-4','AI制作短片','故事片 电影感 Runway','Runway官方Gen-4短片《The Herd》，约两分钟，用同一批角色和场景展示多镜头一致性，是Gen-4的标杆演示片。',maker='Runway',cn='牧群'),
P('z3F0ei62Kmk','Runway Act-One','功能演示','口播 数字人 Runway','Runway Act-One发布片：用一段真人表演视频驱动AI角色的表情和口型，演示低成本做表演型动画，是“表演迁移”类功能的代表。',maker='Runway',cn='介绍Act-One'),
P('KUHx-2uz_qI','Runway Aleph','功能演示','实拍 混剪 Runway','Runway Aleph发布片，演示对已有视频做换天气、换物体、换角度等编辑与生成，展示“视频编辑也由AI完成”的方向。',maker='Runway',cn='介绍Runway Aleph'),
P('ei2PsDpPbB4','Runway Gen-4.5','产品发布片','电影感 超现实 Runway','Runway Gen-4.5发布片，约1.5分钟，强调动态质量和提示词遵循，用一组高质量镜头做展示。',maker='Runway',cn='介绍Gen-4.5'),
P('zpAeygE4d1A','Runway AI Film Festival','AI制作短片','纪录感 超现实 无对白','Jacob Adler的《Total Pixel Space》，约9分钟，哲学随笔式讲述像素空间里所有图像的可能，获首届Runway AI电影节大奖，是AI短片入围影展的代表。',pub='2023',maker='Jacob Adler',awards=['Runway AI Film Festival 2023 Grand Prix（首届大奖）']),
P('-87zR06PkOc','Runway AI Film Festival','AI制作短片','故事片 电影感 情感 Runway','Andrew Salter的《JAILBIRD》，Runway AI电影节相关作品，3分半的情感短片，可看AI短片如何靠叙事而非技术炫技。',maker='Andrew Salter'),
P('tbuZXvNrXYM','Runway AI Film Festival','其他','纪录感 混剪 Runway','Runway Studios的AI Film Festival 2024宣传短片，37秒，剪入历届参赛作品片段，可看电影节如何自我宣传。',maker='Runway Studios',cn='AI电影节 2024'),
P('8JOcCFmnXu4','Runway Gen:48','AI制作短片','故事片 电影感 Runway','OLD NEW RARE的《BEATRICE》，Gen:48（48小时AI电影挑战）大奖作品，两分钟内讲完整故事，可看限时赛事里短片的叙事节奏。',maker='OLD NEW RARE',awards=['Runway Gen:48 大奖']),
P('ad_QPI9oYg4','Runway Gen:48','AI制作短片','故事片 情感 电影感 Runway','Ezra Li的《HOME》，Gen:48第四届大奖作品，约3分钟，片尾完成度和情绪是亮点，适合学习限时赛的作品设计。',maker='Ezra Li',awards=['Runway Gen:48 第四届大奖']),
P('yZefgqg2OU8','Runway Gen:48','AI制作短片','故事片 超现实 Runway','Alex Naghavi的《Feast》，Runway Gen:48第四届获奖短片，两分钟，近1.2万播放，以食物与饥饿为核心意象。',maker='Alex Naghavi',awards=['Runway Gen:48 第四届获奖']),
P('7K65pYWa220','Runway Gen:48','AI制作短片','故事片 幽默 Runway','Gabe Michael的《LET US EXPLORE》，获Gen:48“最佳角色”奖，约1.5分钟，4.5万播放，可看AI短片如何塑造角色。',maker='Gabe Michael',awards=['Runway Gen:48 最佳角色']),
P('qfC9u96wHXw','Runway Gen:48','AI制作短片','故事片 电影感 Runway','YZA Voku的《LAPSE》，获Gen:48“最佳制作”奖，近两分钟，画面完成度高，约1.4万播放。',maker='YZA Voku',awards=['Runway Gen:48 最佳制作']),
P('DNyxZi9Gp_4','Waymark','AI制作短片','故事片 超现实 纪录感','Waymark的《The Frost》第一、二部，用AI生成画面和合成配音讲述冰冷世界的故事，是早期AI叙事短片的重要作品。',pub='2023',maker='Waymark',cn='霜 第一、二部'),
# Kling
P('XD_7FNPhZQY','可灵 Kling AI','产品发布片','电影感 口播 可灵','Kling 3.0发布片，约2分钟，口号“人人都是导演”，强调多镜头叙事、音画同步与角色一致，是可灵向“AI导演”定位升级的官方宣言。',maker='Kling AI',cn='可灵3.0：人人都是导演'),
P('nlM7kL3kv_Y','可灵 Kling AI','产品发布片','电影感 口播 可灵','Kling 4.0发布片，约2分钟，“你来指挥”，约16万播放，展示新一代模型更强的镜头控制和叙事能力。',maker='Kling AI',cn='认识可灵4.0'),
P('wcgqz5q1x7A','可灵 Kling AI','AI制作短片','故事片 情感 可灵','可灵NextGen创意大赛入围作品《Lost & Found》，约2分钟，可看官方大赛如何用短片展示模型的叙事上限。',maker='Kling AI NextGen',awards=['可灵 NextGen 创意大赛']),
P('SgI7YyOQs84','可灵 Kling AI','AI制作短片','幽默 故事片 可灵','NextGen创意大赛作品《VIRAL: The Last Reel》，约2.5分钟，以病毒视频为主题的叙事短片，展示可灵的多镜头生成能力。',maker='Kling AI NextGen',awards=['可灵 NextGen 创意大赛']),
P('Rt1DaZz0tZQ','可灵 Kling AI','AI制作短片','情感 故事片 可灵','NextGen创意大赛作品《Alzheimer》，近7分钟，以阿尔茨海默症为题的情感短片，是可灵长片叙事的案例。',maker='Kling AI NextGen',awards=['可灵 NextGen 创意大赛']),
# ByteDance Seedance / Alibaba / others
P('Uh0hlPkwmGQ','字节 Dreamina Seedance 2.0','功能演示','电影感 强音效 即梦','BytePlus发布的Seedance 2.0 4K演示，35秒，强调每个细节的分辨率与稳定性，是字节面向海外推Seedance的官方物料。',maker='BytePlus',cn='Seedance 2.0 4K：为每个细节而生'),
P('OlqRqjWGEAY','字节 Dreamina Seedance 2.0','产品发布片','电影感 故事片 即梦','BytePlus发布的Seedance 2.0 4K“每个细节都有故事”，一分钟，用多场景故事镜头展示模型质感。',maker='BytePlus',cn='Seedance 2.0 4K：每个细节都有故事'),
P('sF9SexIUUk8','字节 Dreamina Seedance 2.5','产品发布片','电影感 强音效 即梦','Seedance 2.5 4K官方展示，31秒，约74万播放，快节奏拼接多种风格的高质量镜头。',maker='BytePlus',cn='Seedance 2.5 4K：近距离欣赏'),
P('ktDogWm7Hac','阿里 Wan 2.2','产品发布片','电影感 超现实 无对白','阿里云发布的Wan 2.2官方片，约1.5分钟，强调“为电影语言打造”，演示光影、构图和运镜控制。',maker='Alibaba Cloud',cn='Wan 2.2：为电影语言而生的生成式AI'),
P('o-bxChmO5Ew','阿里 Wan 2.6','AI制作短片','情感 电影感 Wan','阿里云官方用Wan 2.6做的圣诞短片，25秒，用温暖场景展示模型的节日题材能力。',maker='Alibaba Cloud',cn='用AI创造的圣诞魔法'),
# Luma
P('Zb3tffmBPRE','Luma Dream Machine','产品发布片','超现实 电影感 无对白','2024年6月Luma Dream Machine首发片，34秒，约20万播放，一批大规模真实感镜头引发“Sora之外的另一选择”热议。',maker='Luma',cn='介绍Luma Dream Machine'),
P('LQHlOdLP2_E','Luma Ray2','产品发布片','电影感 超现实 Luma','Luma Ray2官方介绍片，70秒，强调更自然的运动和物理，是Luma第二代模型的主打展示。',maker='Luma',cn='介绍Ray2'),
P('z2UIcD2xvsA','Luma Ray3','产品发布片','电影感 超现实 Luma','Luma官方Ray3展示片，约1分钟，强调推理型视频模型与HDR等能力。',maker='Luma',cn='这就是Ray3'),
P('4s-wRxtSKC0','Luma Ray3 Modify','功能演示','实拍 混剪 Luma','Luma Ray3 Modify演示，44秒，用真人表演素材改风格、改场景，是视频到视频编辑的功能片。',maker='Luma',cn='介绍Ray3 Modify'),
P('3j5Mo15RmS0','Luma Modify Video','功能演示','实拍 混剪 Luma','Luma Modify Video功能介绍，约1分钟，演示对已拍视频做风格和场景改写，适合参考AI编辑功能的演示方式。',maker='Luma',cn='介绍Modify Video'),
# Midjourney / Higgsfield / others
P('E9PvSeIO5NY','Midjourney V1 Video','产品发布片','超现实 极简 Midjourney','Midjourney首个视频模型V1发布片，约2分半，演示图生视频的美术感，9900万播放，说明Midjourney用户基数和审美号召力。',maker='Midjourney',cn='介绍Midjourney V1视频'),
P('CVzfQuC0aMU','Higgsfield','AI制作短片','故事片 电影感 强音效','Higgsfield原创系列《Hell Grind》官方预告，约3分钟，约26万播放，平台自制剧集预告，可看平台如何用原创内容做自我展示。',maker='Higgsfield',cn='地狱磨练 官方预告'),
P('ZncA70OAgPw','Higgsfield','AI制作短片','故事片 手绘动画 幽默','Higgsfield Originals的AI动画短片《Passport Rush》，约4.5分钟，22万播放，可看平台出品的动画叙事水平。',maker='Higgsfield Animation',cn='护照冲刺'),
P('v3jtZYGOrWw','Higgsfield Film Festival','AI制作短片','故事片 手绘动画 幽默','Higgsfield电影节参赛动画短片《DON’T POISON IVY》，约15分钟，可看平台电影节里的长一点的AI动画作品。',maker='Higgsfield Film Festival'),
P('VaNWoD7JORo','Higgsfield Global Film Festival','其他','纪录感 混剪','Higgsfield全球电影节颁奖回顾，约24分钟，揭晓奖金100万美元的获奖者，可了解平台电影节的评奖标准和获奖片类型。',maker='Higgsfield'),
P('xj47xORqWV0','Higgsfield × OpenAI','产品发布片','极简 界面录屏','Higgsfield与OpenAI合作发布的官方短片，19秒，用快速演示宣布新功能上线。',maker='Higgsfield',cn='Higgsfield × OpenAI 官方发布'),
P('nu4_8F3sbXk','PixVerse','产品发布片','强音效 卡点音乐 超现实','PixVerse V5.6官方上线片，72秒，用多段风格化镜头展示多镜头与音频能力。',maker='PixVerse',cn='PixVerse V5.6正式上线'),
P('vx-zI5X4YMs','PixVerse','AI制作短片','故事片 超现实 电影感','PixVerse Canvas创作者展示片《The Uninvited Sea》，2分40秒，海面幻想叙事，可看PixVerse推广创作者作品的方式。',maker='JaneDoeCreates',cn='不速之海'),
P('WkzdhRombi8','PixVerse','AI制作短片','故事片 电影感 国风','PixVerse Canvas工作流展示《Batu Khan-6》冬季战争片段，37秒，战争史诗题材，展示多镜头战场场景的生成水平。',maker='PixVerse',cn='拔都汗-6：冬季战争'),
P('W_jodbWS5yQ','海螺 Hailuo AI / MiniMax','AI制作短片','超现实 电影感 海螺','Hailuo AI视频挑战赛获奖作品《Children Favored by the Moon》，61秒，创作者AIGC_GUAN，可看官方挑战赛获奖片的美术水准。',maker='AIGC_GUAN',awards=['Hailuo AI Video Challenge 获奖']),
P('LPKR7qnrJEw','海螺 Hailuo AI / MiniMax','AI制作短片','混剪 超现实 海螺','Hailuo AI视频挑战赛“混剪赛道”铜奖《The Door to Desire》，71秒，用AI做情绪混剪，可参考混剪赛道作品。',maker='MiniMax Design',awards=['Hailuo AI Video Challenge 混剪赛道 铜奖']),
P('5Dc_7YLZhWI','海螺 Hailuo AI / MiniMax','其他','纪录感 混剪 海螺','Hailuo AI与NYU Gen Art AI电影黑客松的获奖作品合集，约8分钟，可看学生团队用海螺做的多种短片。',maker='MiniMax Design'),
P('Zb3tffmBPRE_dup','x','x','x','x') if False else None,
P('gNwjjqB6CZw_x','x','x','x','x') if False else None,
P('Sup8uTHk5oo','Higgsfield Talent Contest','AI制作短片','故事片 情感 电影感','Bruno4madz参加Higgsfield人才大赛的AI短片《I PROMISE》，7分钟，约4.8万播放，可看平台竞赛中的个人叙事作品。',maker='Bruno4madz'),
B('BV1rkfmYdEXt','央视2','00:00','2025-01-27','可灵 AI','AI与软件','品牌片','全AI','电影感 国风','可灵AI官方账号发布，用AI视频展现央视春晚相关主题的短片，约1分钟，展示可灵在国风和节日题材上的能力。',maker='可灵AI（官方账号）') if False else None,
]
R=[r for r in R if r]
R+= [
B('BV1x2Hae7E1n','史诗级国产AI视频生成！3分钟生成大片质感广告片！','00:53','2024-09-01','海螺 Hailuo AI / MiniMax','AI与软件','产品发布片','全AI','电影感 强音效 超现实','MiniMax海螺官方账号发布的AI视频样片，53秒，强调3分钟生成大片质感广告片，是国内AI视频官方宣传的早期案例。',maker='MiniMaxDesign（官方账号）'),
B('BV1VYEczsEJS','用2帧画面开启想象','03:25','2025-05-13','通义万相 / 千问AI平台','AI与软件','功能演示','全AI','电影感 超现实 混剪','千问AI平台官方账号发布，介绍用首尾两帧生成视频的功能与示例，3分多钟，约1.3万播放。',maker='千问AI平台（官方账号）'),
B('BV13oFjzJEaL','Seedance2.0第二弹，没错，这些都是AI视频','01:16','2026-02-06','即梦 / Seedance 2.0','AI与软件','功能演示','全AI','电影感 强音效 混剪','AIwood爱屋发布的Seedance 2.0第二弹样片集，1分16秒，83.5万播放，用多段高写实镜头说明“这些都是AI视频”，在B站传播很广。',maker='AIwood爱屋（B站UP主）'),
]
build(R,'ai-platform-showcase')
