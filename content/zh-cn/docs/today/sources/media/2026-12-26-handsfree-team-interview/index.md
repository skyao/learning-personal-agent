---
title: "Today 团队做 AI 应用的最新领悟：交互决定智能上限"
linkTitle: "HandsFree 团队访谈"
date: 2026-12-26
sourceUrl: "https://www.163.com/dy/article/LF324QLV0511N33R.html"
author: "黄小艺、Mengze"
publisher: "网易（硅星人）"
language: zh
fidelity: 全文
translation: 不需要
collectedAt: 2026-12-31
tags: [模型, 实测评测]
products: [today]
---

{{< source-info >}}

**收录说明**：网易转载硅星人原文，直接下载抽取。

**内容摘要**：硅星人对话 HandsFree 负责人 Mengze：自 2026 年 8 月带队训练 Tango Live，HandsFree 在 Skydive 发布后数日内推出，团队自述实时交互、流式 Computer Use、工程与评测。

**保留理由**：架构与产品机制的团队一手披露。

---

[网易首页](https://www.163.com/ "网易首页")

[应用](https://www.163.com/#f=topnav)

- [*网易新闻*](https://m.163.com/newsapp/#f=topnav)
- [*网易公开课*](https://open.163.com/#f=topnav)
- [*网易红彩*](https://hongcai.163.com/?from=pcsy-button)
- [*网易严选*](https://u.163.com/aosoutbdbd8)
- [*邮箱大师*](https://mail.163.com/client/dl.html?from=mail46)
- [*网易云课堂*](https://study.163.com/client/download.htm?from=163app&utm_source=163.com&utm_medium=web_app&utm_campaign=business)

*快速导航*

- ### [新闻](https://news.163.com)
- [国内](https://news.163.com/domestic)
- [国际](https://news.163.com/world)
- [王三三](https://news.163.com/special/wangsansanhome/)

- ### [体育](https://sports.163.com)
- [NBA](https://sports.163.com/nba)
- [CBA](https://sports.163.com/cba)
- [综合](https://sports.163.com/allsports)
- [中超](https://sports.163.com/zc)
- [国际足球](https://sports.163.com/world)
- [英超](https://sports.163.com/yc)
- [西甲](https://sports.163.com/xj)
- [意甲](https://sports.163.com/yj)

- ### [娱乐](https://ent.163.com)
- [明星](https://ent.163.com/star)
- [电影](https://ent.163.com/movie)
- [电视](https://ent.163.com/tv)
- [音乐](https://ent.163.com/music)
- [封面故事](https://ent.163.com/special/fmgs/)

- ### [财经](https://money.163.com)
- [股票](https://money.163.com/stock)
- [原创](https://money.163.com/special/caijingyuanchuang/)
- [智库](https://money.163.com/special/wycjzk-pc/)

- ### [汽车](https://auto.163.com)
- [购车](https://auto.163.com/buy)
- [车型库](http://product.auto.163.com)

- ### [科技](https://tech.163.com)
- [网易智能](https://tech.163.com/smart/)
- [原创](https://tech.163.com/special/S1554800475317/)
- [IT](https://tech.163.com/it)
- [互联网](https://tech.163.com/internet)
- [通信](https://tech.163.com/telecom/)

- ### [时尚](https://fashion.163.com)
- [艺术](https://fashion.163.com/art)
- [旅游](https://travel.163.com)

- ### [手机](https://mobile.163.com) / [数码](https://digi.163.com/)
- [惊奇科技](https://mobile.163.com/special/jqkj_list/)
- [易评机](https://mobile.163.com/special/cpshi_list/)
- [家电](https://hea.163.com/)

- ### [房产](https://house.163.com) / [家居](https://home.163.com)
- [北京房产](https://bj.house.163.com)
- [上海房产](https://sh.house.163.com)
- [广州房产](https://gz.house.163.com)
- [楼盘库](https://xf.house.163.com/)
- [设计师库](https://designer.home.163.com/search)
- [案例库](https://photo.home.163.com/)

- ### [教育](https://edu.163.com)
- [留学](https://edu.163.com/liuxue)
- [高考](https://edu.163.com/gaokao)

[查看网易地图](https://sitemap.163.com/)

[登录](https://reg.163.com/)

[注册免费邮箱](https://mail.163.com/register/index.htm?from=163navi&regPage=163)

- [注册VIP邮箱（特权邮箱，付费）](https://reg1.vip.163.com/newReg1/reg?from=new_topnav&utm_source=new_topnav)
- [免费下载网易官方手机邮箱应用](https://mail.163.com/client/dl.html?from=mail46)

安全退出

- [*移动端*](https://www.163.com/newsapp/#f=163nav)

  [![](//static.ws.126.net/f2e/include/common_nav/images/topapp.jpg)](https://www.163.com/newsapp/#f=163nav)
- [*网易公开课*](https://open.163.com/#ftopnav0)

  - [TED](https://open.163.com/ted/#ftopnav1)
  - [中国大学视频公开课](https://open.163.com/cuvocw/#ftopnav2)
  - [国际名校公开课](https://open.163.com/ocw/#ftopnav3)
  - [赏课·纪录片](https://open.163.com/appreciation/#ftopnav4)
  - [付费精品课程](https://vip.open.163.com/#ftopnav5)
  - [北京大学公开课](https://open.163.com/special/School/beida.html#ftopnav6)
  - [英语课程学习](https://open.163.com/newview/movie/courseintro?newurl=ME7HSJR07#ftopnav7)
- [*网易严选*](https://you.163.com/?from=web_fc_menhu_xinrukou_1)

  - [新人特价](https://act.you.163.com/act/pub/ABuyLQKNmKmK.html?from=out_ynzy_xinrukou_2)
  - [9.9专区](https://you.163.com/topic/v1/pub/Pew1KBH9Au.html?from=out_ynzy_xinrukou_3)
  - [新品热卖](https://you.163.com/item/newItemRank?from=out_ynzy_xinrukou_4)
  - [人气好物](https://you.163.com/item/recommend?from=out_ynzy_xinrukou_5)
  - [居家生活](https://you.163.com/item/list?categoryId=1005000&from=out_ynzy_xinrukou_7)
  - [服饰鞋包](https://you.163.com/item/list?categoryId=1010000&from=out_ynzy_xinrukou_8)
  - [母婴亲子](https://you.163.com/item/list?categoryId=1011000&from=out_ynzy_xinrukou_9)
  - [美食酒水](https://you.163.com/item/list?categoryId=1005002&from=out_ynzy_xinrukou_10)
- [*支付*](https://ecard.163.com/)

  - [一卡通充值](https://ecard.163.com/#f=topnav)
  - [一卡通购买](https://ecard.163.com/script/index#f=topnav)
  - [我的网易支付](https://epay.163.com/)
  - [网易跨境支付](https://globalpay.163.com/home)
- *邮箱*

  - [免费邮箱](https://email.163.com/#f=topnav)
  - [VIP邮箱](https://vipmail.163.com/#f=topnav)
  - [企业邮箱](https://qiye.163.com/?from=NetEase163top)
  - [免费注册](https://mail.163.com/register/index.htm?from=ntes_nav&regPage=163)
  - [客户端下载](https://mail.163.com/dashi/dlpro.html?from=mail46)

[网易首页](https://www.163.com/) > [网易号](https://dy.163.com/) > 正文
[申请入驻](https://dy.163.com/wemedia/index.html)

# Today团队做AI应用的最新（最痛）领悟：交互决定智能上限

2026-12-26 13:39:11　来源: [硅星人](https://www.163.com/dy/media/T1506509934914.html)
![](https://static.ws.126.net/163/f2e/dy_media/dy_media/static/images/ipLocation.f6d00eb.svg)北京
 [举报](https://www.163.com/special/0077jt/tipoff.html?title=Today%E5%9B%A2%E9%98%9F%E5%81%9AAI%E5%BA%94%E7%94%A8%E7%9A%84%E6%9C%80%E6%96%B0%EF%BC%88%E6%9C%80%E7%97%9B%EF%BC%89%E9%A2%86%E6%82%9F%EF%BC%9A%E4%BA%A4%E4%BA%92%E5%86%B3%E5%AE%9A%E6%99%BA%E8%83%BD%E4%B8%8A%E9%99%90)

[0](# "点击查看跟贴")

分享至

用微信扫码二维码

分享至好友和朋友圈

![](https://nimg.ws.126.net/?url=http%3A%2F%2Fdingyue.ws.126.net%2F2026%2F1226%2Fc4ba2d0aj00tqn11700dqd200u000u0g00u000u0.jpg&thumbnail=660x2147483647&quality=80&type=jpg)

作者 **｜****黄小艺、Mengze**

**编辑** ｜王兆洋

过去几年，大模型行业把绝大部分精力都花在了推高智能上限上，而“交互”可能是其中被低估得最厉害的赛道。

最近两周，OpenAI 接连放出的两个演示把交互的价值重新推到了台前。一个是上周发布的 Skydive：AI 和你盯着同一块屏幕，听你说话、替你操作电脑；很多时候你一句话还没交代完，它已经动起手来，你可以边看它做边往下说，甚至根据屏幕上的中间结果随时改主意。另一个是本周公布的前沿模型 GPT-Ada：研究员像钢琴老师带学生一样给机器人提意见，不到 20 分钟，一段 59 个音的曲子，机器人就从漏弹 12 个音练到了一音不差。

这两个画面指向了同一个临界点：**当模型已经聪明到足以理解一个复杂、动态变化的环境时，它能以多快的速度、多丰富的方式与这个环境（无论是电脑屏幕还是物理世界）实时交互，就开始成为决定它究竟能干多少活的关键变量。**

“突然间很多东西盘活了，之前大家挺焦虑的。”Skydive 发布后，Today AI 研究员、HandsFree 项目负责人 Mengze 这样形容团队的状态。

早在今年 8 月，整个行业的讨论还集中在推理、强化学习和 Agent 上时，长期研究实时交互的 Mengze 就已经开始带队训练原生全双工交互模型 Tango Live。而在 Skydive 发布后的短短几天内，一批应用团队迅速跟进，Today AI 也推出了由 Tango Live 驱动的实时电脑操作产品 HandsFree。

为什么过去几年实时交互叫好不叫座，今天却被 Computer Use 一下子盘活了？在行业卷了几年模型智力之后，“Scaling 交互”究竟意味着什么？

我们和 Mengze 聊了聊，这是他和团队的最新，也可以说是最bitter lesson的思考，希望对更多在研究交互和智能的创业者和研究员们有所启发。

1

**当AI 拥有近乎神的智能，“人怎么把事说清楚”成了瓶颈**

从我个人的角度来看，过去几年大家做大模型，其实就在卷三件事。

**一是 Input，从文字到音频、视频等模态。二是 Output，从生成文字到实时生成语音、视频。三是交互模式，比如从你说完我再说，到你一边说，我一边听、一边做。**

**我押的是第三件事，因为即使有一天，模型会变得足够聪明，能够解决人类交给它的绝大多数问题，但人也可能出现“问题”——用户未必能把自己想让模型做的事情说清楚。**

**也就是哪怕有一天 AI 拥有了近乎神的智能，能够解决人类交给它的绝大多数问题，人依然需要解决一个问题，就是怎么和“神”沟通。**

首先，真实世界里的人类指令天然带有大量噪声。比如两个人凑在电脑屏幕前，其中一人拿鼠标指了指说：“把这几条整理到旁边的表格里。”面对面时这句话清晰无比，但如果把它转成纯文本单独丢给模型，哪怕模型再聪明，也无从判断“这几条”是哪几条、“旁边”又是哪张表格。

其次，人在开始做一件事之前，往往连自己都没想清楚想要什么结果。大量真实需求并不是提前写好的一段完整 Prompt，而是在和对方反复交互、看见反馈的过程中才一步步明确的。如果不解决实时交互的问题，再强的模型智能也会卡在人类表达的带宽上。

1

**过去全双工困在“打电话”里，好交互与高智能彼此“冲突”**

虽然对长期价值很笃定，但过去几年做实时交互最痛苦的地方，是始终找不到一个足够扎实的产品出口。

当时行业对全双工的想象，基本停留在“让 AI 跟人打明白一通视频电话”。围着这个形态做模型和评测，走了不少弯路——比如测一个人对着摄像头喝水但没拧开瓶盖，看 AI 能不能主动提醒他没喝到水；或者提前约好“看到我比耶就说一声 Yeah”，测它能不能准时开口。

现在回头看，忍不住想问一句：**这玩意儿到底有什么用？**

落到客服这类真实通话场景里，传统的级联方案（ASR 语音识别 + 大模型 + TTS 语音合成）虽然本质还是“一问一答”的回合制，却已经够好用了。

近一两年像 GPT-Live 这样的原生实时交互方向热起来后，大家一边定义能力树、造新评测集，一边仍在自我怀疑。

**产生怀疑的核心原因在于：最擅长和人交互的模型，往往不是最聪明的那个模型。** 两者在底层训练和推理上存在三重冲突：

**思考预算被锁死**：最前沿的回合制模型可以花几秒甚至几十秒做深度推理，但实时交互为了不冷场，必须把响应压进几百毫秒内，天生没有慢思考的时间预算。

**数据与模态的天然落差**：纯文本领域有海量的逻辑、代码和知识数据，而原生音视频实时交互数据在规模和质量上都差着量级；不少研究也发现，把音视频模态放进大模型联合训练，很容易稀释掉原有的纯文本推理能力。

**模型注意力被交互控制分散**：传统模型只用专心生成“回答内容”，而实时交互模型既要顾着语义和语气，又要实时做话轮控制（何时开口、何时闭嘴、被打断怎么切）。这种“快交互”与“慢思考”的冲突，分走了模型大量注意力。

技术上的掣肘直接导致了落地场景的尴尬错配：在聊天、陪伴、打视频电话的场景里，实时交互优势明显，但用户并不需要顶尖推理能力，回合制往往就够用了；而在编程、复杂研究、数据分析这些真正需要最前沿智能的场景里，电话打得再好也没用，用户最后还是会退回需要打字、等回复的模型。

**行业一直缺一个高频刚需场景——既必须用到足够强的智能，又非得靠实时交互不可。**

1

**流式 Computer Use 第一次让交互也可以Scaling**

Skydive 最大的启发，是让我们看到了全双工原生应用（Native Application）该有的样子。它用 Computer Use 补上的，恰恰是过去实时交互一直缺少的“动手干活”这一环，同时改写了过去的三个底层假设：

![](https://nimg.ws.126.net/?url=http%3A%2F%2Fdingyue.ws.126.net%2F2026%2F1226%2F12aa8ce4j00tqn117005cd200ku00dyg00hh00bp.jpg&thumbnail=660x2147483647&quality=80&type=jpg)

**1. 生态假设变了：GUI 取代 API 成为通用接口**

以前做 AI 助手，默认要等软件开放 API 再挨个接入工具，永远有覆盖盲区。现在图形界面本身成了通用接口，人能操作的软件 AI 就能直接上手，过去几年在实时语音、全双工、多模态交互上的积累，一下子接进了人类每天最高频的电脑工作里。

**2. 协同假设变了：模型干活的过程，反过来帮人形成需求**

以前默认用户得先想清楚、写好完整指令再交给模型；现在变成了边做边收敛。假设用户正在开会，临时要对比两年财报的销售数据，他可能会随口说：“帮我把去年的财报，还有前年的都拉出来。然后看一看销售额，画个柱状图……不，要不画个饼图吧。”

在理想的实时系统里，说到“去年财报”时检索已经启动，补充“前年”时检索范围同步扩大，提到“销售额”时数据已开始提取，等话音落下，饼图已经画在屏幕上了。甚至很多时候，用户最初根本没想好看什么数据，直到模型把两份财报打开摊在眼前，才意识到应该单独比较海外业务。模型工作的过程本身，成了帮用户明确需求的一部分。

![](https://nimg.ws.126.net/?url=http%3A%2F%2Fdingyue.ws.126.net%2F2026%2F1226%2Fe4618fa3j00tqn117004kd200ku00dyg00hh00bp.jpg&thumbnail=660x2147483647&quality=80&type=jpg)

**3. 技术飞轮变了：模型智能与交互体验首次有了共同的量化目标**

过去两边各自卡在瓶颈里：传统 Computer Use 走的是“截图—慢思考—点击”的串行循环，感知是离散的，等想好下一步，屏幕可能早变了；而实时交互则困在价值难以衡量——大家聊对话风格、回答长短、Markdown 渲染好不好看，多是感性评价，就算把响应延迟从几秒压到几百毫秒，也很难量化究竟给用户带来了多大价值。

**流式 Computer Use 直接把两边打通了。**

模型在执行中持续感知屏幕变化与新指令、随时调整行动；同时，实时交互终于拿到了明确的任务指标：事情做成了没有？花了多长时间？中间需要人介入多少次？有没有产生额外风险？

依托高频桌面场景的长程反馈，哪里经常听错、做错，就能抽出来专门评测优化，再放回原场景验证。

**模型智能和交互体验，开始有了共同的优化目标。**

**有了这套闭环，交互能力才有机会像当年的文本模型一样真正 Scale 起来。**

![](https://nimg.ws.126.net/?url=http%3A%2F%2Fdingyue.ws.126.net%2F2026%2F1226%2Ff1ef01ccj00tqn118004od200ku00dyg00hh00bp.jpg&thumbnail=660x2147483647&quality=80&type=jpg)

1

**自然交互背后全是工程与评测硬仗**

**Skydive 发布后，我们越来越觉得，把产品做好，其实模型要做什么也就很清楚了。**

Today AI 最近也推出了自己的实时电脑操作产品 HandsFree（链接：

https://handsfree.todayai.cn/

https://tango.todayai.cn/），目前是 Beta 版，欢迎大家在官网申请体验，我们也在持续优化中。

结合最近对 Skydive 的研究和我们自己做产品的经历，我们觉得有几个技术问题值得重新思考。

**第一，模型能力要从“听说双向”重塑为“听、看、说、做”四路并行。**

前几天我们六个人围着测 Skydive，全程大家一直在旁边闲聊讨论，几乎没干扰它干活。中途我们让它从网上找某人的三张照片打包发 Slack 给同事；做到一半故意叫停，插进去画图、做表等别的杂事；过了一阵子只随口说了一句“刚刚那个没完成的任务你继续”，它不仅准确接上了收集照片发压缩包的任务，甚至还给下载好的照片逐一命了名。

外界都在夸延迟低，但低延迟在工程上有很多优化办法；真正惊艳的其实是这种**在随时改需求、插任务下的长程状态管理能力**——既要盯紧当下，又要维护历史任务的完成度、中断点以及哪些前置信息依然有效。过去实时交互的核心是话轮控制（Turn-taking），到了桌面操作里，它与意图识别、上下文理解、任务规划彻底强耦合，必须重训三块能力：

**话轮控制升级为行动控制**：判断何时直接动手、何时边干边解释、何时必须停手等用户确认。

**多模态实时指代对齐**：在高速变化的画面里，把“点旁边那个”“把上面这段删了”等模糊口语精准对应到界面元素上。

**可随时中断的长程规划**：任务中途被打断或界面突然弹窗报错时，能及时停下、保留上下文并重新规划。

**第二，前端消灭越多按钮与框选，底层工程扛的变化就越苛刻。**

做 HandsFree 时，我们的思路是用全模态模型的智力决策逐步取代传统按钮交互，把过去人自己费劲做的操作交给系统。

比如为了省去和 AI 交流时繁琐的截图、拉框和位置描述，我们把早期讲 PPT 常用的荧光笔搬到了全局桌面上：按住 Fn 键就能直接在屏幕上圈选、画图或写字；笔迹约 5 秒后慢慢淡出不挡视线，但在 20 秒内模型会重点锁定这片区域。后来这又自然延伸到了感知鼠标位置与移动轨迹——鼠标移过去直接问“我指的这道题怎么做”，AI 就能懂。

但前端越自然，底层模型与工程的要求就越高：屏幕视频流每秒若只输一两帧就会漏掉连续动作，为省推理成本压缩画面又会看不清小按钮；录 Demo 时指令干干净净，真实用户说话却经常含糊、反复改口，还会随时自己动鼠标接管——哪怕模型已经算好下一步点哪里，用户一上手，系统就必须立刻刹住。**今天做个操作电脑的 Demo 很容易，难的是在这些突发变化里又快又准地把复杂工作做完。**

**第三，行业极度缺乏衡量“协作过程”的实时交互 Benchmark。**

目前行业还在沿用很多老旧、甚至非全双工的评测集。比如测打断，老题库只要模型闭嘴就算对，不管停下后说了什么、也不卡时延。但真实打断远不是简单的二分类问题：假设我跟AI说“查下明天天气”，转头跟朋友聊“那明天咱俩吃什么去？”，AI 很可能被闲聊误导开始推荐餐厅；它必须分清哪句话是对它说的，即便确定是对它说的，听到“继续”“说得对”时也不该停下。

![](https://nimg.ws.126.net/?url=http%3A%2F%2Fdingyue.ws.126.net%2F2026%2F1226%2Fd094a7b4j00tqn118004rd200ku00dyg00hh00bp.jpg&thumbnail=660x2147483647&quality=80&type=jpg)

同样，传统 Agent 的“任务成功率”在这里也会失真：一个慢吞吞靠用户反复纠正甚至接管鼠标才做完的模型，和一个速度飞快却在本该请示用户的环节越权直接执行的模型，只看成功率会拿到一模一样的分数。

就连“用户介入次数”也不是越少越好——模型找错财报年份被迫纠正，是模型的失误成本；模型打开财报后启发用户临时加看海外业务，这一下介入恰恰是交互创造的价值。真正与人共事的 Agent，整个执行过程里的细分能力都值得被重新评测。

1

**端到端在当下未必赢过多模型系统，Computer Use 也只是原子能力**

如果把视野从单款产品拉大到技术演进，关于底层架构和能力边界有两个值得冷静看待的现实：

**其一，好的交互与好的智能，现阶段未必非得塞进同一个模型里。**

Skydive 发布后，业内很关心它究竟是单一端到端模型原生实现的，还是多模型协同实现的。从基础模型研发的角度，大家当然向往端到端，我们自己也在原生全双工模型 Tango Live 上投入了很长时间——像话轮控制这类事，模型原生去做肯定有优势，只是优势多大取决于训得好不好。

**但站在产品交付的角度，由于过去几年最前沿的回合制模型在推理、编程、电脑操作上迭代极快，靠多模型协同系统拼出来的实时交互，现阶段的实际体验还真不一定比单一端到端模型差。**

**其二，Computer Use 只是一项补齐最后一公里的“原子能力”，而非终局产品本身。**

操作图形界面（GUI）只是众多行动方式中的一种，平行的还有命令行（CLI）、手机操作（Phone Use），乃至通过机器人在物理世界干活。

![](https://nimg.ws.126.net/?url=http%3A%2F%2Fdingyue.ws.126.net%2F2026%2F1226%2F49658128j00tqn119003wd200ku00dyg00hh00bp.jpg&thumbnail=660x2147483647&quality=80&type=jpg)

虽然我们自己做了 HandsFree，但把单项原子能力单独封装成产品，用户其实并不关心——用户只关心自己的活儿能不能交出去解决。现阶段 GUI 操作补上了数字世界的最后一公里；往后看，一个实时交互的 AI 背后完全可以按需调用不同的智能模型、切换不同的工具与终端设备，而对用户来说，始终只是在和同一个 AI 打交道。

1

**终极人机关系： Always-on 的 AI不意味着用户也需要 Always-on**

有一次我在测 HandsFree，我老板在旁边看了一会儿说：

“你现在这个样子特别像个包工头，一直在那儿发号施令。”

这句话点破了当下实时交互产品的一个过渡态。今天大家用 Skydive 觉得爽，是因为可以坐在电脑前动动嘴，看着 AI 干活，不对就随时纠偏，有新想法就随时加塞。但再往深想一步：**我为什么要一直坐在电脑前盯着它呢？**

我们一直很关注 Always-on Agent 这种形态：人从电脑前起身离开，拿起手机或戴上眼镜，手头那件事的上下文依然无缝延续，不必重新交代；甚至人已经去忙别的事了，AI 还在后台接着把刚才的活儿干完。

一旦走到这一步，实时交互就会撞上技术与产品上都极其棘手的新命题——**主动性（Proactivity）**。技术上，模型在没有明确指令时如何持续观察环境、判断何时该主动开口找人，依然很难；产品上更难回答的是，用户到底在什么情况下才希望 AI 主动介入？AI 干活时，人究竟需要参与到什么程度？

这很像现实里公司的老板：老板完全可以只出现在电话里，打个电话把任务安排下去，至于员工怎么操作电脑、先开哪个软件、先点哪里后点哪里，根本不需要在旁边盯着；碰到需要拍板做决定的事，员工再打个电话过来请示就够了。

**一个 Always-on 的 AI，并不意味着用户也需要 Always-on。**

**我们做实时交互，当然希望人拥有随时开口、随时改主意、随时接管任务的自由；但同样重要的是，人也要拥有随时离开的自由。**

坦白讲，现在用 Skydive，给它派个活儿转身就走，我还不敢。但我们希望有一天，把事情交代给 AI 后就能放心地离开电脑，半个小时后，收到一条完工汇报。这样的智能才是我们想要的，而这样的智能只有靠交互的突破才能实现。

**点个****“****爱心****”**，再走

特别声明：以上内容(如有图片或视频亦包括在内)为自媒体平台“网易号”用户上传并发布，本平台仅提供信息存储服务。

Notice: The content above (including the pictures and videos if any) is uploaded and posted by a user of NetEase Hao, which is a social media platform and only provides information storage services.

*/*阅读下一篇*/*

### 

[返回网易首页](https://www.163.com/?f=post2020_dy)
[下载网易新闻客户端](https://www.163.com/newsapp/#f=post2020_dy)

相关推荐

热点推荐

- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little9991ef0926bj00tquiac002id0013z00tvg.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFDF8NKI05118O92.html?f=post2020_dy_recommends)

  ### [对Anthropic安全员Tao Lin的末日预言，先别太当真](https://www.163.com/dy/article/LFDF8NKI05118O92.html?f=post2020_dy_recommends)

  钛媒体APP 2026-12-30 14:40:55

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFDF8NKI05118O92.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little262b1a0eecaj00tqvv36062bd001z40140c.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFFB7OTA051288FS.html?f=post2020_dy_recommends)

  ### [Grok被曝秘密蒸馏Claude超一年，两家的算力合作没有停](https://www.163.com/dy/article/LFFB7OTA051288FS.html?f=post2020_dy_recommends)

  通信世界 2026-12-31 08:09:13

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFFB7OTA051288FS.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/three554fb090bc7j00tqv0ee0021d200u000csg00u000cs.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFE5B3GU0511ABV6.html?f=post2020_dy_recommends)

  ### [赶超Skydive！全球首个原生全双工Agent模型开源，国产AI竟能塞进iPad？](https://www.163.com/dy/article/LFE5B3GU0511ABV6.html?f=post2020_dy_recommends)

  新智元 2026-12-30 21:06:42

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFE5B3GU0511ABV6.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1102/cc6b1669j00tnv5m900jgd000v900d9p.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LAO6BMQH0511AQHO.html?f=post2020_dy_recommends)

  ### [多项指标排名第一，全双工实时交互系统MOSS-Live发布](https://www.163.com/dy/article/LAO6BMQH0511AQHO.html?f=post2020_dy_recommends)

  机器之心 2026-11-02 15:18:29

  [0

  *跟贴* 0](https://www.163.com/dy/article/LAO6BMQH0511AQHO.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20261103/8Xf92O3Me_cover.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/v/video/VV9SNAC53.html?f=post2020_dy_recommends)

  ### [能改文件、玩贪吃蛇 这个终端竟是AI装出来的](https://www.163.com/v/video/VV9SNAC53.html?f=post2020_dy_recommends)

  量子位 2026-11-03 13:02:43

  [0

  *跟贴* 0](https://www.163.com/v/video/VV9SNAC53.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1225/34dc3c2cj00tql0kc006yd000oy00alp.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LF08KP2Q0511DSSR.html?f=post2020_dy_recommends)

  ### [语音Coding爽飞！豆包输入法超进化：免跳转、支持中英混打、工位“气声”也能识别](https://www.163.com/dy/article/LF08KP2Q0511DSSR.html?f=post2020_dy_recommends)

  量子位 2026-12-25 11:35:08

  [27

  *跟贴* 27](https://www.163.com/dy/article/LF08KP2Q0511DSSR.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little645f535a43dj00tqrs3b000md000co00g0c.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LF9LI6JB051288FS.html?f=post2020_dy_recommends)

  ### [黄仁勋透露英伟达将拓展前沿AI模型业务](https://www.163.com/dy/article/LF9LI6JB051288FS.html?f=post2020_dy_recommends)

  通信世界 2026-12-29 03:14:03

  [0

  *跟贴* 0](https://www.163.com/dy/article/LF9LI6JB051288FS.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little95001110d66j00tqvra000nrd000sg00g0c.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFF6H8JR05198NMR.html?f=post2020_dy_recommends)

  ### [自研芯片还不够？OpenAI硬件副总裁：不排除自建晶圆厂，实现彻底的垂直整合](https://www.163.com/dy/article/LFF6H8JR05198NMR.html?f=post2020_dy_recommends)

  华尔街见闻官方 2026-12-31 06:46:50

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFF6H8JR05198NMR.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little656eedc6d90j00tqvvag003cd000zk00k0c.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFFBFVF3051288FS.html?f=post2020_dy_recommends)

  ### [美国国家安全局警告AI冲击加密技术 企业升级清单仍待明确](https://www.163.com/dy/article/LFFBFVF3051288FS.html?f=post2020_dy_recommends)

  通信世界 2026-12-31 08:13:32

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFFBFVF3051288FS.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little405a5d9cb91j00tqvmzr04vmd001z40140c.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFF17KAU051288FS.html?f=post2020_dy_recommends)

  ### [加州人工客服新规将落地，呼叫中心要重算合规成本](https://www.163.com/dy/article/LFF17KAU051288FS.html?f=post2020_dy_recommends)

  通信世界 2026-12-31 05:14:21

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFF17KAU051288FS.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1231/6128d40ej00tqvwpc01jad000v900v9p.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFFCIKBI0511DSSR.html?f=post2020_dy_recommends)

  ### [翁家翌365字节代码复现宇树转笔，“训具身模型的都是骗子”](https://www.163.com/dy/article/LFFCIKBI0511DSSR.html?f=post2020_dy_recommends)

  量子位 2026-12-31 08:44:22

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFFCIKBI0511DSSR.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little30289eceee9j00tqvt2h00b6d001z40140c.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFF8O4C4051288FS.html?f=post2020_dy_recommends)

  ### [OpenAI高管称不排除自建晶圆厂，垂直整合需迈过重资产门槛](https://www.163.com/dy/article/LFF8O4C4051288FS.html?f=post2020_dy_recommends)

  通信世界 2026-12-31 07:25:33

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFF8O4C4051288FS.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little3398752fce7j00tqvpo0002jd000zk00k0c.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFF4HI8D051288FS.html?f=post2020_dy_recommends)

  ### [早报 | AI治理提速 算力与智驾竞逐升级](https://www.163.com/dy/article/LFF4HI8D051288FS.html?f=post2020_dy_recommends)

  通信世界 2026-12-31 06:12:05

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFF4HI8D051288FS.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little7496aba4a90j00tqvshv0036d000zk00k0c.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFF81G6I051288FS.html?f=post2020_dy_recommends)

  ### [OpenAI硬件副总裁称算力需求极其庞大，不排除未来自建晶圆厂](https://www.163.com/dy/article/LFF81G6I051288FS.html?f=post2020_dy_recommends)

  通信世界 2026-12-31 07:13:11

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFF81G6I051288FS.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little363ff888fa2j00tqvw6101l6d200kf0cn3g00u00iko.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFFCIOHJ05199A0B.html?f=post2020_dy_recommends)

  ### [吴晓波科技人文秀：总曝光4亿，全平台直播破3900万，让我们一起走向春雷滚滚的2027！](https://www.163.com/dy/article/LFFCIOHJ05199A0B.html?f=post2020_dy_recommends)

  吴晓波频道 2026-12-31 08:32:27

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFFCIOHJ05199A0B.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little81963db236bj00tqvxpp00exd000sg00hvc.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFFEFPUT05198NMR.html?f=post2020_dy_recommends)

  ### [称人类“愚蠢”“傻子”，迟早被“AI巨头敲骨吸髓”，Meta首席AI官Alexandr Wang“暴论”遭“群殴”](https://www.163.com/dy/article/LFFEFPUT05198NMR.html?f=post2020_dy_recommends)

  华尔街见闻官方 2026-12-31 09:05:53

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFFEFPUT05198NMR.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20261121/wc24XRnKI_cover.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/v/video/VDBBVOKG3.html?f=post2020_dy_recommends)

  ### [田永鸿阐述AI三阶段路线：未来重在物理世界交互](https://www.163.com/v/video/VDBBVOKG3.html?f=post2020_dy_recommends)

  通信世界 2026-11-21 21:34:37

  [0

  *跟贴* 0](https://www.163.com/v/video/VDBBVOKG3.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/three1728dfeb68bj00tqr8vo001ed000hs00bog.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LF8UV4SC05278R4J.html?f=post2020_dy_recommends)

  ### [大模型上车，该换一本账了](https://www.163.com/dy/article/LF8UV4SC05278R4J.html?f=post2020_dy_recommends)

  盖世汽车 2026-12-28 20:39:06

  [1

  *跟贴* 1](https://www.163.com/dy/article/LF8UV4SC05278R4J.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/three8784534b428j00tqu6t0002kd000zk00npg.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFFDJ8320527EIDC.html?f=post2020_dy_recommends)

  ### [大模型上车只是第一步，弋途科技正在押注“AI+汽车”的下一场竞赛](https://www.163.com/dy/article/LFFDJ8320527EIDC.html?f=post2020_dy_recommends)

  车东西 2026-12-31 08:50:11

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFFDJ8320527EIDC.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little872c4effc31j00tqlo37000sd000p000gog.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFE8LVSJ05118K7K.html?f=post2020_dy_recommends)

  ### [小鹏汽车投资极睿智芯](https://www.163.com/dy/article/LFE8LVSJ05118K7K.html?f=post2020_dy_recommends)

  亿欧 2026-12-30 22:05:04

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFE8LVSJ05118K7K.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little1973671417aj00tqvy6o005jd000zk00npg.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFFF4G7U05198CJN.html?f=post2020_dy_recommends)

  ### [推理放量、训练验证、迈向十万卡集群……2027年国产算力进入兑现窗口|年终特稿](https://www.163.com/dy/article/LFFF4G7U05198CJN.html?f=post2020_dy_recommends)

  财联社 2026-12-31 09:17:05

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFFF4G7U05198CJN.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little462c7fe44b8j00tqvx3g00nhd000rs00fhp.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFFDNUT905119UK1.html?f=post2020_dy_recommends)

  ### [月之暗面，走向垂直产业的深处](https://www.163.com/dy/article/LFFDNUT905119UK1.html?f=post2020_dy_recommends)

  产业深观 2026-12-31 08:53:00

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFFDNUT905119UK1.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20261227/eo5gVzhRO_cover.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/v/video/VXE8K76OM.html?f=post2020_dy_recommends)

  ### [你的边界，决定别人怎么对你 #人际交往 #强者思维逻辑](https://www.163.com/v/video/VXE8K76OM.html?f=post2020_dy_recommends)

  叫我金主编 2026-12-27 21:02:14

  [1

  *跟贴* 1](https://www.163.com/v/video/VXE8K76OM.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20261230/VphNQ2A1U_cover.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/v/video/VFEFUVDEK.html?f=post2020_dy_recommends)

  ### [从全民养虾到赛博许愿，2026 年的 AI Agent 到底经历了什么？](https://www.163.com/v/video/VFEFUVDEK.html?f=post2020_dy_recommends)

  锋潮评测 2026-12-30 17:24:54

  [3

  *跟贴* 3](https://www.163.com/v/video/VFEFUVDEK.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20261212/Moa2JIWqi_cover.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/v/video/VVD10GSSN.html?f=post2020_dy_recommends)

  ### [医疗大模型要给用户最适合当下情境的建议和解决方案](https://www.163.com/v/video/VVD10GSSN.html?f=post2020_dy_recommends)

  量子位 2026-12-12 11:47:37

  [0

  *跟贴* 0](https://www.163.com/v/video/VVD10GSSN.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20261017/XyeZcFmLH_cover.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/v/video/VD8GVB71B.html?f=post2020_dy_recommends)

  ### [一行看不见的字，就能指挥你的 AI](https://www.163.com/v/video/VD8GVB71B.html?f=post2020_dy_recommends)

  新智元 2026-10-17 13:16:24

  [0

  *跟贴* 0](https://www.163.com/v/video/VD8GVB71B.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20261012/AMt0gsdp2_cover.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/v/video/VD84H7DL2.html?f=post2020_dy_recommends)

  ### [卡帕西：75%的人几乎没碰过大模型，只有5000人看到了另一个世界](https://www.163.com/v/video/VD84H7DL2.html?f=post2020_dy_recommends)

  新智元 2026-10-12 17:18:47

  [0

  *跟贴* 0](https://www.163.com/v/video/VD84H7DL2.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little955e617d434j00tquhu400j5d200u000gxg01gy00tu.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFDECPJO0556DREL.html?f=post2020_dy_recommends)

  ### [年底最后一件大事，必须说一下](https://www.163.com/dy/article/LFDECPJO0556DREL.html?f=post2020_dy_recommends)

  程序员鱼皮 2026-12-30 14:25:40

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFDECPJO0556DREL.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20260728/pW1z9oaRk_cover.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/v/video/VM20MNCOR.html?f=post2020_dy_recommends)

  ### [黄仁勋、马斯克：看好中国大模型](https://www.163.com/v/video/VM20MNCOR.html?f=post2020_dy_recommends)

  每日经济新闻 2026-07-28 16:03:44

  [0

  *跟贴* 0](https://www.163.com/v/video/VM20MNCOR.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://cms-bucket.ws.126.net/2026/1230/6aeb9dc4p00tquwdo0018c0009c0070c.png&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFDV47OB0514BE2Q.html?f=post2020_dy_recommends)

  ### [公安部刑侦局发布提醒 有国有大行接通知拔U盾](https://www.163.com/dy/article/LFDV47OB0514BE2Q.html?f=post2020_dy_recommends)

  中国新闻周刊 2026-12-30 19:18:05

  [4150

  *跟贴* 4150](https://www.163.com/dy/article/LFDV47OB0514BE2Q.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20261227/aAGJ5O8sz_cover.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/v/video/VZE8PA7I6.html?f=post2020_dy_recommends)

  ### [印度战机模型巡游，三哥觉得自己又行了](https://www.163.com/v/video/VZE8PA7I6.html?f=post2020_dy_recommends)

  历史系的记录者 2026-12-27 22:31:16

  [17

  *跟贴* 17](https://www.163.com/v/video/VZE8PA7I6.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://cms-bucket.ws.126.net/2026/1229/eb732258p00tqt8fv002ic000gt00cec.png&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFBDCH4B0534A4SC.html?f=post2020_dy_recommends)

  ### [两部门：个人消费者新购新能源车最高补助1.3万元](https://www.163.com/dy/article/LFBDCH4B0534A4SC.html?f=post2020_dy_recommends)

  界面新闻 2026-12-29 19:29:34

  [7063

  *跟贴* 7063](https://www.163.com/dy/article/LFBDCH4B0534A4SC.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20261229/SN1h5f7Rk_cover.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/v/video/VQECLEBO7.html?f=post2020_dy_recommends)

  ### [网友把AI写稿的过程变成动画，没想到操作过程这么快速，网友：AI真的太先进了。（来源：四十五岁的老猫)](https://www.163.com/v/video/VQECLEBO7.html?f=post2020_dy_recommends)

  星沙时报 2026-12-29 10:40:35

  [7

  *跟贴* 7](https://www.163.com/v/video/VQECLEBO7.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20261229/G15pyMZqf_cover.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/v/video/VMED43RMF.html?f=post2020_dy_recommends)

  ### [金属罐的生产过程，工人操作行云流水，人机配合效率拉满！](https://www.163.com/v/video/VMED43RMF.html?f=post2020_dy_recommends)

  爱搞笑猪猪女 2026-12-29 14:56:59

  [1

  *跟贴* 1](https://www.163.com/v/video/VMED43RMF.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little352651c191bj00tqvuwy000ud200u000k0g06dc048w.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFFB17JB0512D8L6.html?f=post2020_dy_recommends)

  ### [百万销量之外：零跑如何将组织打造成“高效自动化流水线”？](https://www.163.com/dy/article/LFFB17JB0512D8L6.html?f=post2020_dy_recommends)

  哈佛商业评论 2026-12-31 08:05:24

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFFB17JB0512D8L6.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://cms-bucket.ws.126.net/2026/1230/f6ca52dap00tqui8a0024c000s600e3c.png&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFDD4PVB05129QAF.html?f=post2020_dy_recommends)

  ### [新一届惠州市委领导班子产生，陈宇航当选市委书记](https://www.163.com/dy/article/LFDD4PVB05129QAF.html?f=post2020_dy_recommends)

  南方都市报 2026-12-30 14:03:49

  [197

  *跟贴* 197](https://www.163.com/dy/article/LFDD4PVB05129QAF.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little6414b669d73j00tqu8uc000od000hs007pg.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFD5LAKV0514BE2Q.html?f=post2020_dy_recommends)

  ### [字节出海杀疯了，又做出一个亿级爆款](https://www.163.com/dy/article/LFD5LAKV0514BE2Q.html?f=post2020_dy_recommends)

  中国新闻周刊 2026-12-30 11:53:02

  [133

  *跟贴* 133](https://www.163.com/dy/article/LFD5LAKV0514BE2Q.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://cms-bucket.ws.126.net/2026/1230/ae9652d1p00tquboh0010c0009c0070c.png&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/news/article/LFD6OR6T00019B3E.html?f=post2020_dy_recommends)

  ### [芬兰总统回应俄导弹误入领空：普京道歉确实相当罕见](https://www.163.com/news/article/LFD6OR6T00019B3E.html?f=post2020_dy_recommends)

  红星新闻 2026-12-30 12:24:43

  [2506

  *跟贴* 2506](https://www.163.com/news/article/LFD6OR6T00019B3E.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little128944b3ea3j00tqus1q00jrd000p000ang.jpg&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFDRBG4N051180F7.html?f=post2020_dy_recommends)

  ### [支撑Agent跑起来，推理节点真正比拼什么？海光用两套方案给出答案](https://www.163.com/dy/article/LFDRBG4N051180F7.html?f=post2020_dy_recommends)

  智东西 2026-12-30 18:12:09

  [0

  *跟贴* 0](https://www.163.com/dy/article/LFDRBG4N051180F7.html?f=post2020_dy_recommends)
- [![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/doccover_gen/c38b8422_8_cover.png&thumbnail=140y88&quality=80&type=jpg)](https://www.163.com/dy/article/LFDPTSK8053469RG.html?f=post2020_dy_recommends)

  ### [盘后，利好来了！七部门，重磅发布！](https://www.163.com/dy/article/LFDPTSK8053469RG.html?f=post2020_dy_recommends)

  证券时报 2026-12-30 17:47:14

  [979

  *跟贴* 979](https://www.163.com/dy/article/LFDPTSK8053469RG.html?f=post2020_dy_recommends)

[![后续…网友疯狂转账谭秦东，他走后，有人下架产品，他的橱窗销量一夜新增4万单....](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little117fe7c61e5j00tquq93001ed200u000mdg00xi00oy.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFDOOVE5055643TS.html?f=post1603_tab_news "后续…网友疯狂转账谭秦东，他走后，有人下架产品，他的橱窗销量一夜新增4万单....")

### [后续…网友疯狂转账谭秦东，他走后，有人下架产品，他的橱窗销量一夜新增4万单....](https://www.163.com/dy/article/LFDOOVE5055643TS.html?f=post1603_tab_news "后续…网友疯狂转账谭秦东，他走后，有人下架产品，他的橱窗销量一夜新增4万单....")

潇拾亿郎

2026-12-30 17:27:05

[![英国学者把话挑明：西方恨的不只是中国富，是中国富了还帮别人富](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/big620ac3d8dbbj00tqvtkv002pd000zk00iop.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFF9D04T0556BP6N.html?f=post1603_tab_news "英国学者把话挑明：西方恨的不只是中国富，是中国富了还帮别人富")

### [英国学者把话挑明：西方恨的不只是中国富，是中国富了还帮别人富](https://www.163.com/dy/article/LFF9D04T0556BP6N.html?f=post1603_tab_news "英国学者把话挑明：西方恨的不只是中国富，是中国富了还帮别人富")

门前小溪下

2026-12-31 07:37:49

[![2020年广西玉林女护士向副主任借钱，对方借机要求发生性关系，护士一怒之下将其杀害碎尸，还转走近10万元](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1230/751483fcj00tqusif0023d000wc00ncm.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFDRIU7A0552OWBV.html?f=post1603_tab_news "2020年广西玉林女护士向副主任借钱，对方借机要求发生性关系，护士一怒之下将其杀害碎尸，还转走近10万元")

### [2020年广西玉林女护士向副主任借钱，对方借机要求发生性关系，护士一怒之下将其杀害碎尸，还转走近10万元](https://www.163.com/dy/article/LFDRIU7A0552OWBV.html?f=post1603_tab_news "2020年广西玉林女护士向副主任借钱，对方借机要求发生性关系，护士一怒之下将其杀害碎尸，还转走近10万元")

磊子讲史

2026-12-30 18:16:15

[![俄媒曾说：如果中国陷入了战争，可能会有很多国家来对付中国，但如果中国彻底将对手打疼了，才能换来真正的尊重与和平](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1201/3a105c97j00tpciym00amd000fa00jep.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LD2D298I0553E8Q1.html?f=post1603_tab_news "俄媒曾说：如果中国陷入了战争，可能会有很多国家来对付中国，但如果中国彻底将对手打疼了，才能换来真正的尊重与和平")

### [俄媒曾说：如果中国陷入了战争，可能会有很多国家来对付中国，但如果中国彻底将对手打疼了，才能换来真正的尊重与和平](https://www.163.com/dy/article/LD2D298I0553E8Q1.html?f=post1603_tab_news "俄媒曾说：如果中国陷入了战争，可能会有很多国家来对付中国，但如果中国彻底将对手打疼了，才能换来真正的尊重与和平")

扶苏聊历史

2026-12-01 11:07:36

[![46岁男保姆：女雇主每月给我8000工资，却要求我满足她的过分要求](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/big9390e0705fej00tq6kvd00pqd000xw00mop.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LEC68NJ0055642UZ.html?f=post1603_tab_news "46岁男保姆：女雇主每月给我8000工资，却要求我满足她的过分要求")

### [46岁男保姆：女雇主每月给我8000工资，却要求我满足她的过分要求](https://www.163.com/dy/article/LEC68NJ0055642UZ.html?f=post1603_tab_news "46岁男保姆：女雇主每月给我8000工资，却要求我满足她的过分要求")

秀秀情感课堂

2026-12-30 16:30:10

[![联赛第一！北京双杀广州10连胜 布朗29+6+5+4摩西被驱逐](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/big517df3f2c73j00tqv1td00n8d000ls00gwm.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFE710CD0529RKNN.html?f=post1603_tab_news "联赛第一！北京双杀广州10连胜 布朗29+6+5+4摩西被驱逐")

### [联赛第一！北京双杀广州10连胜 布朗29+6+5+4摩西被驱逐](https://www.163.com/dy/article/LFE710CD0529RKNN.html?f=post1603_tab_news "联赛第一！北京双杀广州10连胜 布朗29+6+5+4摩西被驱逐")

醉卧浮生

2026-12-30 21:37:28

[![一汽 - 大众 CC 扛不住了！给出 7.7 万优惠，网友：还好没白等它](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/big766eb02ec03j00tqv327004sd0012w00t6m.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFE8J0NU052781GQ.html?f=post1603_tab_news "一汽 - 大众 CC 扛不住了！给出 7.7 万优惠，网友：还好没白等它")

### [一汽 - 大众 CC 扛不住了！给出 7.7 万优惠，网友：还好没白等它](https://www.163.com/dy/article/LFE8J0NU052781GQ.html?f=post1603_tab_news "一汽 - 大众 CC 扛不住了！给出 7.7 万优惠，网友：还好没白等它")

汽车网评

2026-12-30 22:03:50

[![《伪装者》续写：明楼到死都不肯信，潜伏4年出卖十二名同志的内鬼，竟是他最信任的人](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1228/9f2a271bj00tqqqos00e1d000r300eep.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LF86T4T905563RA1.html?f=post1603_tab_news "《伪装者》续写：明楼到死都不肯信，潜伏4年出卖十二名同志的内鬼，竟是他最信任的人")

### [《伪装者》续写：明楼到死都不肯信，潜伏4年出卖十二名同志的内鬼，竟是他最信任的人](https://www.163.com/dy/article/LF86T4T905563RA1.html?f=post1603_tab_news "《伪装者》续写：明楼到死都不肯信，潜伏4年出卖十二名同志的内鬼，竟是他最信任的人")

唠叨说历史

2026-12-28 13:57:11

[![中戏毕业知名演员送外卖，拒绝600元日薪，至今未婚仍独自养家](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1230/943d2e1dj00tquj0y002md0011z00pcm.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFDFRK1005566X6X.html?f=post1603_tab_news "中戏毕业知名演员送外卖，拒绝600元日薪，至今未婚仍独自养家")

### [中戏毕业知名演员送外卖，拒绝600元日薪，至今未婚仍独自养家](https://www.163.com/dy/article/LFDFRK1005566X6X.html?f=post1603_tab_news "中戏毕业知名演员送外卖，拒绝600元日薪，至今未婚仍独自养家")

林雁飞

2026-12-31 08:40:08

[![iPhone20Pro特别版：手感无敌](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/big29116004c7dj00tqumgt0013d200u000fhg00zk00ic.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFDK39SI0512ER4R.html?f=post1603_tab_news "iPhone20Pro特别版：手感无敌")

### [iPhone20Pro特别版：手感无敌](https://www.163.com/dy/article/LFDK39SI0512ER4R.html?f=post1603_tab_news "iPhone20Pro特别版：手感无敌")

搞机小帝

2026-12-30 16:05:20

[![11人大交易！曝骑士酝酿三方大交易，米切尔去篮网，普尔加盟黄蜂](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1230/e40e51edj00tqui0z002jd000zc00nkm.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFDEJSQ00556BEVX.html?f=post1603_tab_news "11人大交易！曝骑士酝酿三方大交易，米切尔去篮网，普尔加盟黄蜂")

### [11人大交易！曝骑士酝酿三方大交易，米切尔去篮网，普尔加盟黄蜂](https://www.163.com/dy/article/LFDEJSQ00556BEVX.html?f=post1603_tab_news "11人大交易！曝骑士酝酿三方大交易，米切尔去篮网，普尔加盟黄蜂")

球盲姐

2026-12-30 14:31:52

[![用我大舅家的教训，劝告所有父母：在钱最有用的时候给出去——给子女的最佳窗口，是二十六到三十五岁](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1230/abb6a782j00tquzxx004pd000s800l6m.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFE4ONEM0523CCFG.html?f=post1603_tab_news "用我大舅家的教训，劝告所有父母：在钱最有用的时候给出去——给子女的最佳窗口，是二十六到三十五岁")

### [用我大舅家的教训，劝告所有父母：在钱最有用的时候给出去——给子女的最佳窗口，是二十六到三十五岁](https://www.163.com/dy/article/LFE4ONEM0523CCFG.html?f=post1603_tab_news "用我大舅家的教训，劝告所有父母：在钱最有用的时候给出去——给子女的最佳窗口，是二十六到三十五岁")

觉叔说

2026-12-30 20:56:44

[![格林大概率加盟76人，詹姆斯笑了！格林若加盟费城，也有两个隐患](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1230/bd0e0960j00tquecu003md0010e00obm.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFDA3BOS05299ITG.html?f=post1603_tab_news "格林大概率加盟76人，詹姆斯笑了！格林若加盟费城，也有两个隐患")

### [格林大概率加盟76人，詹姆斯笑了！格林若加盟费城，也有两个隐患](https://www.163.com/dy/article/LFDA3BOS05299ITG.html?f=post1603_tab_news "格林大概率加盟76人，詹姆斯笑了！格林若加盟费城，也有两个隐患")

南海浪花

2026-12-30 13:10:54

[![4年睡19个男人，16岁已是人间尤物，嫁给老实人后收心安分做老婆](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little1070a6a42b1j00toa1fx006pd000dw00cip.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LBCSL03U0556KDO1.html?f=post1603_tab_news "4年睡19个男人，16岁已是人间尤物，嫁给老实人后收心安分做老婆")

### [4年睡19个男人，16岁已是人间尤物，嫁给老实人后收心安分做老婆](https://www.163.com/dy/article/LBCSL03U0556KDO1.html?f=post1603_tab_news "4年睡19个男人，16岁已是人间尤物，嫁给老实人后收心安分做老婆")

新一说史

2026-11-10 16:12:55

[![东体：国安留住张玉宁不仅是因为工资，还因俱乐部帮他解决生活中的实际困难](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/big1875c279ddcj00tqt31a002hd000u000k0m.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFBFJ1CD0549AFIX.html?f=post1603_tab_news "东体：国安留住张玉宁不仅是因为工资，还因俱乐部帮他解决生活中的实际困难")

### [东体：国安留住张玉宁不仅是因为工资，还因俱乐部帮他解决生活中的实际困难](https://www.163.com/dy/article/LFBFJ1CD0549AFIX.html?f=post1603_tab_news "东体：国安留住张玉宁不仅是因为工资，还因俱乐部帮他解决生活中的实际困难")

体坛风之子

2026-12-30 07:00:13

[![美议员质问奥特曼：你囤枪、囤金、建地堡，“备战末日”？网友：TikTok末日短剧看多了…](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/big217353a3810j00tqvuv00019d200u000kag00x500me.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFFAVA3A0556NGFK.html?f=post1603_tab_news "美议员质问奥特曼：你囤枪、囤金、建地堡，“备战末日”？网友：TikTok末日短剧看多了…")

### [美议员质问奥特曼：你囤枪、囤金、建地堡，“备战末日”？网友：TikTok末日短剧看多了…](https://www.163.com/dy/article/LFFAVA3A0556NGFK.html?f=post1603_tab_news "美议员质问奥特曼：你囤枪、囤金、建地堡，“备战末日”？网友：TikTok末日短剧看多了…")

大厂财经社

2026-12-31 08:04:21

[![大瓜！世界第一吴宜泽与大十岁女演员恋爱？大量聊天记录疑流出！](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1228/6ff6563bj00tqr1ck001ud000qo00odm.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LF8KDSLM0517RUP3.html?f=post1603_tab_news "大瓜！世界第一吴宜泽与大十岁女演员恋爱？大量聊天记录疑流出！")

### [大瓜！世界第一吴宜泽与大十岁女演员恋爱？大量聊天记录疑流出！](https://www.163.com/dy/article/LF8KDSLM0517RUP3.html?f=post1603_tab_news "大瓜！世界第一吴宜泽与大十岁女演员恋爱？大量聊天记录疑流出！")

一盅情怀

2026-12-28 17:36:41

[![福建省委：坚决拥护党中央决定](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/big377bf88f826j00tqv4ab0014d200u000k0g00is00ci.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFEA40DL051482MP.html?f=post1603_tab_news "福建省委：坚决拥护党中央决定")

### [福建省委：坚决拥护党中央决定](https://www.163.com/dy/article/LFEA40DL051482MP.html?f=post1603_tab_news "福建省委：坚决拥护党中央决定")

政知新媒体

2026-12-30 22:30:12

[![微软CEO纳德拉长文谈AI：只有能够掌握自己命运的人，才会觉得自己身处黄金时代](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little679375192ffj00tqumeb0093d000hr00dcg.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFDL0G8I0511B8LM.html?f=post1603_tab_news "微软CEO纳德拉长文谈AI：只有能够掌握自己命运的人，才会觉得自己身处黄金时代")

### [微软CEO纳德拉长文谈AI：只有能够掌握自己命运的人，才会觉得自己身处黄金时代](https://www.163.com/dy/article/LFDL0G8I0511B8LM.html?f=post1603_tab_news "微软CEO纳德拉长文谈AI：只有能够掌握自己命运的人，才会觉得自己身处黄金时代")

IT之家

2026-12-30 16:21:17

[![韩媒：降级三年不离不弃，水原三星球迷兑现承诺迎回K1联赛](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little830a81763d6j00tqvogo0011d000hs00ceg.jpg&thumbnail=140y88&quality=90&type=jpg)](https://www.163.com/dy/article/LFF4JGHG0549BAP0.html?f=post1603_tab_news "韩媒：降级三年不离不弃，水原三星球迷兑现承诺迎回K1联赛")

### [韩媒：降级三年不离不弃，水原三星球迷兑现承诺迎回K1联赛](https://www.163.com/dy/article/LFF4JGHG0549BAP0.html?f=post1603_tab_news "韩媒：降级三年不离不弃，水原三星球迷兑现承诺迎回K1联赛")

懂球帝

2026-12-31 06:13:03

2026-12-31 09:35:00

[![硅星人](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2023/1023/e56f6928j00s2yvwu000vd000be00bep.jpg&thumbnail=160y160&quality=80&type=jpg)
![incentive-icons](https://static.ws.126.net/m/newsapp/reading/vip/bluenew.png)](https://www.163.com/dy/media/T1506509934914.html)

[硅星人](https://www.163.com/dy/media/T1506509934914.html)

[硅（Si）是创造未来的基础，欢迎来到这个星球。](https://www.163.com/dy/media/T1506509934914.html)

[*3692*](https://www.163.com/dy/media/T1506509934914.html)文章数
[*10558*](https://www.163.com/dy/media/T1506509934914.html)关注度

往期回顾 [全部](https://www.163.com/dy/media/T1506509934914.html)

## [科技要闻](https://tech.163.com/)

[![](https://nimg.ws.126.net/?url=http://cms-bucket.ws.126.net/2026/1231/f138eb33p00tqvvab005kc000s600e3c.png&thumbnail=300x150&quality=90&type=jpg)

### 最炫的一年，最震荡的一年：2026具身智能](https://www.163.com/tech/article/LFFBG2K400097U7T.html)

- ### [闹大了！Grok被曝偷偷蒸馏Claude，马斯克回怼](https://www.163.com/tech/article/LFFB35GV00097U7T.html)
- ### [离大谱！谷歌旗舰大模型代码被偷](https://www.163.com/tech/article/LFCO014L00097U7T.html)
- ### [“和AI比我们全是弱智！”Meta首席AI官急道歉](https://www.163.com/tech/article/LFCS84O800097U7T.html)
- ### [美百年高校豪赌“全员学AI”！一年半后，尴尬了](https://www.163.com/tech/article/LFDMF9DO00097U7T.html)

## [头条要闻](https://news.163.com/?f=post2020_dy_news_bj)

[![](https://nimg.ws.126.net/?url=http://cms-bucket.ws.126.net/2026/1231/8944ff24p00tqvtdl001mc0009c0070c.png&thumbnail=300x150&quality=90&type=jpg)

### 字节最怕的事发生了 AI开始替用户绕开推荐算法](https://www.163.com/dy/article/LFEAARLC055280CT.html)

- ### [“一辈子就这一次”的营销术语 终于骗不动年轻人了](https://www.163.com/dy/article/LEV2BU70055280CT.html)
- ### [31国发言英法“罕见唱反调” 仅一国完全支持美国](https://www.163.com/dy/article/LFEBGKAP051482MP.html)
- ### [“谭秦东本人”账号更新直播预告 谭秦东表弟发声](https://www.163.com/dy/article/LFEBA93P0512B07B.html)
- ### [鸿茅药酒清空网店商品链接 产品被指“非常特殊”](https://www.163.com/dy/article/LFEJ60510512B07B.html)

## [头条要闻](https://news.163.com/?f=post2020_dy_news)

[![](https://nimg.ws.126.net/?url=http://cms-bucket.ws.126.net/2026/1231/8944ff24p00tqvtdl001mc0009c0070c.png&thumbnail=300x150&quality=90&type=jpg)

### 字节最怕的事发生了 AI开始替用户绕开推荐算法](https://www.163.com/dy/article/LFEAARLC055280CT.html)

- ### [“一辈子就这一次”的营销术语 终于骗不动年轻人了](https://www.163.com/dy/article/LEV2BU70055280CT.html)
- ### [31国发言英法“罕见唱反调” 仅一国完全支持美国](https://www.163.com/dy/article/LFEBGKAP051482MP.html)
- ### [“谭秦东本人”账号更新直播预告 谭秦东表弟发声](https://www.163.com/dy/article/LFEBA93P0512B07B.html)
- ### [鸿茅药酒清空网店商品链接 产品被指“非常特殊”](https://www.163.com/dy/article/LFEJ60510512B07B.html)

## [体育要闻](https://sports.163.com/)

[![](https://nimg.ws.126.net/?url=http://cms-bucket.ws.126.net/2026/1230/a40a4969j00tqu20h0023c000s600e3c.jpg&thumbnail=300x150&quality=90&type=jpg)

### 一觉醒来库眉联手，金州勇士总冠军？](https://www.163.com/sports/article/LFCQM0LS0005877U.html)

- ### [东契奇复出40分10助湖人大胜火箭，申京30+8+6杜兰特16分](https://www.163.com/dy/article/LFDBCLNS0529AL9S.html)
- ### [联赛第一！北京双杀广州10连胜 布朗29+6+5+4摩西被驱逐](https://www.163.com/dy/article/LFE710CD0529RKNN.html)
- ### [世界杯冠军球星，咋成了“民科大神”？](https://www.163.com/sports/article/LFDGHJLI00059A7T.html)
- ### [王哲林22+9爆发上海力克青岛 古德温20+8韦瑟斯庞24+5+5](https://www.163.com/dy/article/LFE6B42V0529RKNN.html)

## [娱乐要闻](https://ent.163.com/)

[![](https://nimg.ws.126.net/?url=http://cms-bucket.ws.126.net/2026/1230/8d4ee9bep00tqusi1006bc000s600e3c.png&thumbnail=300x150&quality=90&type=jpg)

### 吴彦祖现身唐人街，合影却被嫌颜值下滑](https://www.163.com/dy/article/LFDG0SCU0552Q24A.html)

- ### [金晨事件风波升级，王楚然被牵连，海底捞官方沦陷，客服也发声了](https://www.163.com/dy/article/LF8FG0F905178QIN.html)
- ### [曝刘浩存王安宇恋情引热议，双方均回应“假”](https://www.163.com/dy/article/LFDQ34GC0517U8SU.html)
- ### [TVB小花游嘉欣拒绝父女恋！不想另一半大10岁以上](https://www.163.com/dy/article/LFDPQIQ50517SNLE.html)
- ### [57岁孙楠瘦到128斤！3餐吃素、10点半准时睡觉](https://www.163.com/dy/article/LFDNVVNF0556QIXW.html)

## [财经要闻](https://money.163.com/)

[![](https://nimg.ws.126.net/?url=http://cms-bucket.ws.126.net/2026/1231/2c6d36eej00tqvunb00aec000s600e3c.jpg&thumbnail=300x150&quality=90&type=jpg)

### 书籍面临空前毁灭](https://www.163.com/dy/article/LFF7GGHD0519DKT1.html)

- ### [凌晨，加息大消息！美联储，重磅发布！](https://www.163.com/dy/article/LFF883BT0519JFL1.html)
- ### [美股回调到什么程度，美联储才会在意？](https://www.163.com/dy/article/LFF3DEKU05198NMR.html)
- ### [韩国拟砸逾9万亿韩元追赶前沿AI](https://www.163.com/dy/article/LFERJIAR05198NMR.html)
- ### [江瀚视野2027新年献词|站稳了，把日子过暖](https://www.163.com/dy/article/LFBQ292P0519A56K.html)

## [汽车要闻](https://auto.163.com/)

[![](https://nimg.ws.126.net/?url=http://cms-bucket.ws.126.net/2026/1230/b8c24ec0j00tqu68400yuc000s600e3c.jpg&thumbnail=300x150&quality=90&type=jpg)

### 跟着A6L e-tron 探秘奥迪冰雪试验场](https://www.163.com/v/video/VKEF6BF4S.html)

- ### [华为乾崑智驾ADS 5有多强？ 北京复杂路况一次通关](https://www.163.com/v/video/VKEG6IGPU.html)
- ### [限量300台 揽胜运动20周年纪念版](https://www.163.com/v/video/VKEFSF0RE.html)
- ### [「丈量山河」成都站启程仪式中 有一台特殊车衣的神行者8](https://www.163.com/v/video/VKEFSCTFK.html)
- ### [腾势Z9GT，驾驭山路，毫无压力，即将揭晓](https://www.163.com/v/video/VZEF51D95.html)

## 态度原创

- ### [*+arrTaiduYuanC[i].tag+'* | '+arrTaiduYuanC[i].title+']('+arrTaiduYuanC[i].link+')

  \

[教育](https://edu.163.com/)

[艺术](https://art.163.com/)

[房产](https://house.163.com/)

[手机](https://mobile.163.com/)

[旅游](https://travel.163.com/)

## [教育要闻](https://edu.163.com/)

[![](https://nimg.ws.126.net/?url=http://videoimg.ws.126.net/cover/20261230/XMonKsBbD_cover.jpg&thumbnail=300x150&quality=90&type=jpg)

### 商务英语实战口语之人力资源篇：薪酬福利沟通与绩效考核面谈](https://www.163.com/v/video/VVEF10SP2.html)

- ### [爸爸：答案不唯一！女儿：思维转换](https://www.163.com/v/video/VJEDIFAUU.html)
- ### [Smell you later是什么鬼？晚一点再闻你？？变态啊你！](https://www.163.com/dy/article/LFF2CA1J0516CLVF.html)
- ### [上学时要有这个就好了！看不懂的圈一下就讲给你](https://www.163.com/v/video/VZEGSH7TD.html)
- ### [一句提示词快速入门如何领域](https://www.163.com/v/video/VZEGSHKAV.html)

## [艺术要闻](https://art.163.com/)

[![](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1230/338b3b64j00tqv1dg0017d000hs00dcp.jpg&thumbnail=300x150&quality=90&type=jpg)

### 210米！福州鼓楼第一高楼，幕墙大面积亮相！](https://www.163.com/dy/article/LFE6DJF00514ETGI.html)

- ### [她拍的不是人，是没说出口的心事！Vanessa Wunsch镜头太会抓了，静态照片里全是暗涌](https://www.163.com/dy/article/LFE1Q5FD0514F1DO.html)
- ### [一眼沦陷！Vanessa Wunsch把照片拍成了电影，连沉默都有台词](https://www.163.com/dy/article/LFE1C0N50514F1DO.html)
- ### [耗资31亿！赛力斯全球研发中心像“飞碟”，进度已到90%](https://www.163.com/dy/article/LFE12SJ50514ETGI.html)

## [房产要闻](https://house.163.com/)

[![](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1230/5e1039aej00tqv379000cd000i0007og.jpg&thumbnail=300x150&quality=90&type=jpg)

### 重磅！海南发布城市更新新政！](https://www.163.com/dy/article/LFE8P2SU05158HDK.html)

- ### [亿元级成交全国第一背后，广州顶豪正在重塑市场标准](https://www.163.com/dy/article/LFDODII30515963U.html)
- ### [单周劲销42套！中粮铂悦壹号，引领三亚楼市热销潮！](https://www.163.com/dy/article/LFBG9OA305158HDK.html)
- ### [方案曝光！海口房价最贵片区，新盘来了！](https://www.163.com/dy/article/LFAB800405158HDK.html)

## [手机要闻](https://mobile.163.com/)

[![](https://nimg.ws.126.net/?url=http://bjnewsrec-cv.ws.126.net/little420c638f4f2j00tqvek0000kd000hs00a0g.jpg&thumbnail=300x150&quality=90&type=jpg)

### iOS 27.4 测试版代码显示触控功能可能被取消 苹果拍照控制按钮或将简化](https://www.163.com/dy/article/LFEP58MS0511BLFD.html)

- ### [2026年中国折叠屏手机销量预计达1044万台：华为独占61%份额、苹果仅9%](https://www.163.com/dy/article/LFEH7MGR0511CPVM.html)
- ### [iOS 27.4泄露新机秘密：苹果将简化iPhone 18相机键](https://www.163.com/dy/article/LFEFUJB90511CPVM.html)
- ### [2027年安卓首款万元直板机皇！三星Galaxy S27系列发布会定档2月](https://www.163.com/dy/article/LFEFUJBE0511CPVM.html)

## [旅游要闻](https://travel.163.com/)

[![](https://nimg.ws.126.net/?url=http://dingyue.ws.126.net/2026/1231/da8662b5j00tqvvsi002bd000m800cem.jpg&thumbnail=300x150&quality=90&type=jpg)

### “以前排队两小时，现在只剩荒草”？知名景区被传“结业变废墟”，记者实探；曾豪掷35亿元开园、昔日年接待游客超300万人次](https://www.163.com/dy/article/LFFC44UE05129QAF.html)

- ### [比起周庄同里，我更偏爱黎里：暗弄回声、落日廊棚，烟火未散](https://www.163.com/dy/article/LFDGIOEF05568KPD.html)
- ### [融合向“深”、文旅向“新”湖南文旅融合发展成果丰硕](https://www.163.com/dy/article/LFF8VA300514R9M0.html)
- ### [2026—2027铁岭冰雪季诚邀八方来客](https://www.163.com/dy/article/LFF8V6OA0514R9M0.html)

[![](https://static.ws.126.net/f2e/www/index2014/images/sprite_dw2.png)](https://www.163.com/newsapp/#f=qr)

© 1997-2026 网易公司版权所有
[About NetEase](https://corp.163.com/) |
[公司简介](https://corp.163.com/gb/about/overview.html) |
[联系方法](https://corp.163.com/gb/contactus.html) |
[招聘信息](https://corp.163.com/gb/job/job.html) |
[客户服务](https://help.163.com/) |
[隐私政策](https://corp.163.com/gb/legal.html) |
[不良信息举报 Complaint Center](https://www.163.com/special/0077jt/tipoff.html) |
[廉正举报](https://jubao.163.com/) |
[侵权投诉](https://corp.163.com/special/008397U0/reporting_infringements.html)

[无障碍浏览](javascript:void(0))
[进入关怀版](javascript:void(0))
