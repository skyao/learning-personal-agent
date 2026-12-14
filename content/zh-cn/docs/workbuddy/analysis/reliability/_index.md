---
title: "WorkBuddy：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-13
description: >
  截至 2026 年 12 月上旬有二十篇左右的媒体与社区实测和两篇与豆包工作的同模型对照：表格、图表、文件整理、企业微信里的汇总类任务基本能完成，简单办公任务多在几分钟到十几分钟内交付，跨设备迁移在四篇实测中都成功；PPT 与海报的审美、写作的「AI 味」、数据准确性、复杂任务理解跑偏、高峰排队和定时任务的稳定性反复出问题，电脑操控能完成简单的跨应用操作但慢；两篇对照中 WorkBuddy 综合得分更低、花费更高。更新日志反映的高频问题是会话丢失或打不开、定时任务调度、渠道收发、专家团状态错乱和长期运行后的内存膨胀。
---

## 概要

- 汇总、整理类任务多能完成：光锥智能的 8000 多行订单表去重、出图可直接用；智东西在企业微信里的群聊总结、纪要转文档、邮件归类三项都完成；掘金作者的 18 步视频工作流约 14 分钟跑通，中间能自己补环境、质检、修错。
- 11 月下旬至 12 月初的两篇上手实测给出了更多耗时：程序员鱼皮的素材归档、报销表清洗（揪出故意埋的 320 元重复报销）和 6 页复盘 PPT 约 7 分钟一起交付，六个场景大多在几分钟内完成，主要用限免的 Hy4 flash，共花 1.46 积分；天工开智的 40 个文件整理 40/40 核对无误，QQ 邮箱 7 天合同发票清单约十几分钟。两人列出的缺点是复杂或模糊的任务容易理解跑偏、写文档 AI 味明显、Hy4 限免期高峰排队（网上截图中一个任务等了两小时）。
- 反复出现的问题：数据处理有遗漏（日期格式没统一），外部检索混入错误信息，PPT 与海报不够好看，内置预览打不开成片；企业微信里审批做不了。光锥智能的结论是「能力执行处于及格的水平」。
- 电脑操控（11 月下旬五篇实测）：打开元宝提问、代发微信并读回复、总结朋友圈、在虚拟桌面里开记事本打字都完成了；路人甲TM 用一句提示词让它在 Blender 建出圣诞树和带镜头运动的宝塔动画；微笑哥按一天办公流程在 Mac 上跑的五个场景都跑通，单项约 7 到 16 分钟、整轮 62.99 积分，但结果里有需人工核对的口径问题。问题是慢，画图第一次画成没闭合的歪线、经纠正才画好，Windows 上被命令白名单拦了几天。
- 跨设备迁移四篇实测都成功，郭震 83 项约 24 秒导完，迁来的对话能接着做；限制是专家、MCP、全局记忆带不走，源电脑必须在线。
- 沃垠AI 用相同模型横评豆包工作，六项任务中 WorkBuddy 小说和 SVG 卡片更好，海报、信息图、报告、3D 不如对方，综合 142 比 170；海报没有调用图像模型，而是写网页再截图。12-05 的掘金对照只比账单，三项任务 WorkBuddy 合计 12.39 元、豆包工作 3.79 元，差距来自单价和用量两方面；作者把用量差归于 WorkBuddy 习惯交付拆分文件、长篇 docx、带构建与冒烟测试的项目目录这类「工程化」产物。该文后半篇立场偏向豆包工作。
- 社区作者把第三方开源技能装进 WorkBuddy 做短视频、可编辑海报，都要经过几轮试错：短视频四种风格只有手绘白板可用，海报第一次生成「颜色发暗、主体像贴纸」。
- 数智奔流（2026-10-19，企业微信）测到的是可靠性问题：定时任务首次运行因模型队列已满失败；推送内容日期错一年；执行与推送状态不同步。作者称它像「一个已经学会接活、但还需要人盯交付的实习同事」。
- 更新日志每一两周一版，反复修复的问题集中在：会话丢失或打不开、定时任务卡死或误判补跑、即时通讯消息收发、上下文压缩、长期运行后内存膨胀。12 月灰度的 5.13.0、5.13.1 仍以修复为主（5.13.0 的 44 项里 25 项是修复，5.13.1 的 8 项全是修复），新出现的集中点是专家团任务的状态显示，另修了「长任务调用超过 60 秒必定失败」和「连续调用工具陷入循环」。
- 官方在多处承认局限：模型「可能存在理解偏差或非预期行为」，记忆可能有概括偏差。
- 没有完成率、出错率或可用性数据；云电脑、远程控制尚无实测；电脑操控只有个别作者的单次实测，微笑哥一篇首次给出了逐项耗时与积分。新增的实测同样是单次演示，多数只写「几分钟」「没多久」，给出积分的只有程序员鱼皮和掘金对照两篇。

## 数智奔流：企业微信里的「实习同事」

数智奔流的作者此前没有用过 WorkBuddy，在企业微信中测试了部分功能（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）：

| 测试 | 结果 |
| --- | --- |
| 总结约一小时的官方直播 | 14 分钟完成；中途它建议暂停稍后再试，继续则重复消耗积分和运行配额 |
| 「看看我最近在忙啥」 | 翻了自己的会话记录、列出桌面和素材文件夹目录作答 |
| 每天 10:10 搜集 AI 动态并推送 | 首次「当前模型队列已满」，10:10 到 10:47 反复尝试全部失败；第二天成功 |
| 推送内容的日期 | 标成 2025 年 10 月，搜索关键词一开始就写错；复制同样提示词次日仍错，写入具体日期后恢复 |
| 执行与推送 | 出现过文件已生成但企业微信没收到、任务失败却没有清晰反馈 |

作者追问日期错误时，它第一次认为自己没错，被指出后才解释，称 15 日的简报其实生成正确，只是因系统问题没推送；作者据此认为时间错误至少有模型生成和任务执行两层原因（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。这一归因来自 AI 的自述，可信度有限。

作者的结论：WorkBuddy 更像「一个已经学会接活、但还需要人盯交付的实习同事」；「算力是第一道瓶颈，可靠性才是最后一道门槛」；建议系统在检索前确认当前日期、发送前检查内容日期（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。

## 光锥智能：「能力执行处于及格的水平」

光锥智能 2026-08-07 的实测把 WorkBuddy 与字节 Trae Work、Kimi Work 对比（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）：

| 测试 | 结果 |
| --- | --- |
| 8000 多行电商订单表清洗 | 几分钟返回，删掉 2 行重复数据，但斜线格式的日期没有统一 |
| 折线图、堆叠柱状图 | 样式与数据准确，可以直接用 |
| PPT 局部修改（改数字、把图表改成纵向柱状图） | 用了 9 分钟，新内容的风格没有融入原稿，需要手改；整体美观度不如 Trae Work、Kimi Work |
| 企查查 MCP 查询 | 加了网络检索验证，结果更丰富，但混入错误信息，需要人工鉴别 |

作者还指出 AI 编辑只支持 Word、Excel、PPT、Markdown，不支持 PDF，且只能改对话中的文档，不能改资料库里的本地文件；总体结论是「能力执行处于及格的水平」，生态是长处（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）。

## 天工开智与程序员鱼皮的上手实测

两篇都是作者亲测、单次，没有给出成功率。天工开智（2026-11-24，媒体署名）没有写明所用模型，只给了部分耗时（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）；程序员鱼皮（2026-12-04）主要用限时免费的 Hy4 flash，给了每个场景的耗时，整篇 6 个实战共花 1.46 积分（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。

| 实测 | 任务 | 结果与耗时 |
| --- | --- | --- |
| 天工开智 | 40 个文件按类型分类、改名为「日期_主题」 | 动手前先备份整个文件夹，完成后自己核对，40 个全对上，原件没丢；全程没有问作者 |
| 天工开智 | QQ 邮箱找出 7 天内提到合同和发票的邮件并列清单 | 拿不准的会停下来问（只有报价没有合同算不算）；十几分钟交出按日期排列的表，附件名对得上，作者自己做要半个多小时 |
| 程序员鱼皮 | 10 页、2800 多字的 Word 评估方案 | 几分钟写完，内置 Word 预览可直接编辑 |
| 程序员鱼皮 | 9 份杂乱素材归档、清洗埋了坑的报销表、出 6 页复盘 PPT | 约 7 分钟三项全部交付；Excel 建了三个工作表、69 个自动重算的公式，揪出 320 元重复报销 BX-009 并整行标红；PPT 结论条冒出一句 AI 味的「所以呢：」 |
| 程序员鱼皮 | 计划模式做单文件网页小工具 | 约 4 分钟写好，第二轮调优不到两分钟 |
| 程序员鱼皮 | 内容创作专家团出推广方案、自建技能、每日早报定时任务 | 推广方案不到 4 分钟（16.6 KB）；技能不到两分钟；早报不到一分钟汇总 9 个信息源 |
| 程序员鱼皮 | 用内置浏览器访问编程导航、面试鸭两个网站整理对比表 | 几分钟完成，作者称「300 多个题库、10,000 多个真题」等信息都准确抓到 |

两人列出的问题：

- **复杂任务理解跑偏**：路径模糊、需求没说死时按自己的理解走，例如「最近的资料」算几天由它自己定；天工开智的作者因此把活拆碎、一步一验收（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。
- **高峰排队**：天工开智转述网上用户的截图，Hy4 限免期非高峰排在 100 名开外，高峰期排到 1000 多名，一个任务等了两个小时；提示升级会员走快速通道，但有月卡用户高峰期照样等（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。
- **写作质量**：程序员鱼皮认为与国外主流 AI 工具相比智能化程度低一些，「写文档的 AI 味儿」明显（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。
- **删除不弹窗**：默认权限下删相邻目录的普通文件，没命中黑名单规则时可能直接移进回收站，不会每次弹窗（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})），细节见[安全]({{< relref "/docs/workbuddy/analysis/security" >}})。

## 企业微信中的媒体实测

智东西在企业微信发布当天测了三项：总结群聊近 7 天的讨论、读取微盘最新周会纪要生成智能文档、把一周未读邮件分三类归纳，均完成；审批因没有相关技能无法处理（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）。爱范儿的实测中，它整理了月报、把群聊里的选题标准沉淀成 Skill、汇总多处进度生成看板，并在授权范围内建群、@负责人（[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})）。两篇都是发布当天的体验，没有记录失败或耗时。

## 18 步视频工作流

掘金作者小虎用 3 组提示词、18 步、约 14 分钟让 WorkBuddy 从分镜脚本做出竖屏 MP4（[掘金：自动化工作流实测]({{< relref "/docs/workbuddy/sources/community/2026-11-07-workbuddy-automation-workflow-video" >}})）。自我修正是这次实测的亮点：缺 edge-tts 时自行安装；合成后抽 3 帧质检，发现字幕换行处的缺字方块，自己改脚本重新渲染；分镜图中的中文渲染正确。失败点是成片无法在内置预览中播放，本地播放器也解码卡顿。作者自述从事 AI 培训，文章有推广语境。细节见[持续执行]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}})。

## 电脑操控的实测

| 实测 | 完成 | 问题 |
| --- | --- | --- |
| 三哥（产品笔记，11-21） | 打开元宝输入问题并取回结果；刷新朋友圈总结最近 3 条；在微信置顶对话里找联系人代发消息并读回复；启动千问办公发问候 | 朋友圈任务耗时长，部分原因是微信窗口设得太小；千问办公「有点点慢」；画图时第一次画成几根没闭合的歪线，口头纠正后重画成功 |
| 小虎（掘金，11-22，Windows） | 独立虚拟桌面里开记事本输入、浏览器点掉弹窗后输网址、文件管理器整理素材 | 首次使用时被命令白名单拦截（「schtasks.exe 操作被拒绝」），卡了几天才找到原因；单实例限制使两个桌面不能并行 |
| cxuanAI（掘金，11-30） | 后台只读巡检两位同事的微信聊天窗口，整理出待办清单 | 一步一验，慢，积分消耗不低；文中另外五个场景只给了提示词模板，没有实测结果 |
| 路人甲TM（公众号，11-24） | 操作 JS Paint 画出动画；一句「建一座极高细节的圣诞树」在 Blender 建模渲染成功；再让它建宝塔并「动起来」，先出静帧，最终做出镜头移动的动画，作者打了一局游戏回来已完成；全程没碰鼠标 | 作者称它「还有点笨手笨脚，能力也还在打磨」，不是什么软件都能搞定；未给耗时与积分 |
| 微笑哥（网易号，11-28，Mac） | 五个办公场景都跑通：整理微信拍摄群与企业微信接单群消息、转发 QQ 邮箱邮件、找回微信附件并检查 Excel、整理素材写日报、检查 13 页 PPT 排版 | 首次试发时停在系统权限未开；接单群消息不断进来，它写「无法精确计数」，21 条当天到期派单都要先确认是否由作者认领；Excel 的 8 处「空价」里混有「自带」「？？？」等待定项；日报列出 36 条缺少完成记录（作者称是模拟测试） |

来源：[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[掘金：电脑操控踩坑实测]({{< relref "/docs/workbuddy/sources/community/2026-11-22-workbuddy-computer-control" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})、[电脑操控 Blender 实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-lurenjia-computer-use-blender" >}})、[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})。前四篇都没有给出成功率或计时，「慢」「很快」是作者的主观描述。

微笑哥一篇是唯一给出计时与消耗的电脑操控实测（Mac，2026-11-28 前，作者亲测、单次）：找回微信附件约 10 分钟（文末建议一节又写约 16 分钟，两处不一致），日报核对约 7 分钟，13 页 PPT 检查约 10 分钟，回执列出 7 处确认问题（第 5 页表格两处遮字，第 6 到 10 页底部验收条与页眉文字重叠）；整轮前后余额从 2,400 降到 2,337.01，用掉 62.99 积分（[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})）。作者的六条提醒包括先只读不回复、群名与文件名直接复制、重要数字顺着原话核对、留足执行时间并看回执的用时与积分、最后自己检查（[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})）。

## 跨设备迁移的实测

四篇实测的迁移都成功（[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})、[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})、[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})、[分组与跨设备迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-grouping-cross-device-migration" >}})）：郭震从 Windows 迁到 MacBook Air，83 项约 24 秒，无报错；甲木未来派迁了 100 多项，但还要手动把记录拖进分组；gdplay 实测源电脑关机就导不了。迁移后的接续效果见[记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}})。

## 社区工作流实测

- **ERP 成本方案**：喻继鹏借自建知识库与技能，74 分钟写出四版方案、合计 44188 字；他称 WorkBuddy 双向推演，找到了一处 143,125 元差额的口径冲突，并给出三条带证据强度的解释，由他拍板；他否掉了第一版中三个落不了地的设计（[喻继鹏：ERP 成本还原实战]({{< relref "/docs/workbuddy/sources/community/2026-11-30-yujipeng-erp-cost-workflow" >}})）。这是厂商运营专栏的约稿。
- **Step 5 三轮测试**：单文件网页 20 多分钟完成，8 页 PPT 几分钟，小游戏可玩，没有提到失败（[产品笔记：Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-chanpinbiji-step5-hands-on" >}})）。
- **DPE 数字孪生**：一张 CAD 图生成可剖切、带动画的浏览器场景，链路跑通，但复杂曲面还原下降，文中没有耗时与失败记录（[掘金：DPE 数字样机实测]({{< relref "/docs/workbuddy/sources/community/2026-12-03-juejin-dpe-digital-twin" >}})）。
- **Step 5 四场景**：大刘在 Step 5 上线 WorkBuddy 当天（12-01）用它清洗 7 个关联 Sheet、含错账与公式错误的台账，再出汇总 Excel、Q3 复盘 Word 和 12 到 15 页 PPT，另写了一份约 1200 字的请示、一个 HTML 经营看板和一份带 DCF 模型的英伟达研判；他的体感是执行时间缩短、Token 明显更少，产出的 Word、PPT 可原生编辑，但「排版上稍有欠缺」。文中没有耗时与积分，主要是模型测评（[Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-daliu-step5-hands-on" >}})）。
- **心理学短视频**：贝壳每天用免费的 Hy4 flash 加第三方开源技能 bb-video 做短视频，技能不到 5 分钟装好；试了手绘白板、波普漫画、水墨、悬疑探秘四种风格，波普「怎么看怎么怪」，水墨的古代人物「拖着腿走路」，只有手绘白板合用，文件约为其他风格的十分之一；第一版总结页在 9:16 下看不清，让它改过才行（[一句话做短视频]({{< relref "/docs/workbuddy/sources/community/2026-12-03-beike-bb-video-shorts" >}})）。
- **可编辑海报**：橘子装第三方开源技能 editable-design 做海报，第一次生成的商品图「颜色发暗、主体像贴纸」，把不满意的点写成「不要……」重新生成后可用；该项目官方支持列表只写了苹果和 Linux，作者建议 Windows 用户先让 AI 验证导出（[可编辑海报技能]({{< relref "/docs/workbuddy/sources/community/2026-12-07-juzi-editable-design-poster" >}})）。
- **炒股防错系统**：挖挖用腾讯自选股和 NeoData 两个官方 MCP 搭了盯盘、排雷系统，秒级盯价交给自选股服务端提醒，大模型只做盘后定时复盘；他提醒普通聊天窗口问股价靠联网搜网页，「搜出来的可能是昨天的收盘价」。文中只给配置和提示词，没有系统运行后的结果（[炒股防错系统]({{< relref "/docs/workbuddy/sources/community/2026-12-07-wawashuoai-stock-system" >}})）。
- **截图提问**：三哥截图让它改网页配色，「没多久」完成，作者称读屏、读图「还是比较准确的」，没有给出具体耗时（[截图提问实测]({{< relref "/docs/workbuddy/sources/community/2026-12-09-workbuddy-screenshot-question" >}})）。
- **改造博客园首页**：Nemo（掘金，12-12）让它基于现有样式美化自己的博客园、不引入外部代码。第一轮它称没登录博客园后台，只交出可粘贴的完整方案和两个预览文件；作者点明它能操作浏览器、把已打开并登录的 Edge（Agent 工作浏览器）交给它，并要求回到真实页面看效果后，它才读取现有样式，以增量补丁加版本管理一轮轮修改、自行验证，成品全程没有引入外部脚本、字体和图片。作者称它「有时候不知道自己能操作浏览器」，登录态由作者自己的浏览器提供，没有交出密码。文中没有耗时与积分（[掘金：让WorkBuddy改博客园]({{< relref "/docs/workbuddy/sources/community/2026-12-12-nemo-cnblogs-browser-test" >}})）。

这几篇都是个人公众号或社区作者的单次演示，没有声明合作；短视频和海报用的是第三方开源技能，不是 WorkBuddy 的内置功能。

## 与豆包工作的同模型横评

沃垠AI 2026-11-18 让 WorkBuddy 与字节的豆包工作用相同或相近的模型完成六项任务，作者打分，最优 10 分（[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})）：

| 任务 | 效果 | 耗时 |
| --- | --- | --- |
| 小说（WorkBuddy 用 Hy4 正式版） | WorkBuddy 更好（伏笔设计） | 相近 |
| 海报 | 豆包工作更好；WorkBuddy 没有调用图像模型，写网页再截图 | — |
| 群聊信息图 | 豆包工作一次成功；WorkBuddy 第一版排版不好看，返工 | — |
| 电影票房调研报告 | 豆包工作更好；WorkBuddy「喜欢讲正确的废话」，数据经人工核对无误 | WorkBuddy 5 分钟，豆包 8 分钟 |
| SVG 卡片 | WorkBuddy 有动画，更吸引人；两者都一次成功 | WorkBuddy 30 分钟，豆包 15 分钟 |
| 3D 加油站模型 | 豆包工作细节更丰富 | WorkBuddy 26 分钟，豆包 31 分钟 |

综合得分豆包工作 170、WorkBuddy 142；作者认为豆包工作的 Harness 设计更好，更快也更省（[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})）。评分是作者主观打分，积分消耗对比见[开放与价格]({{< relref "/docs/workbuddy/analysis/access-pricing" >}})。

12-05 掘金的一篇对照（未署名）换了三项任务，同模型、同提示词，只比账单，按套餐折算成人民币（WorkBuddy 约 0.0175 元/积分，豆包工作约 0.0076 元/额度）（[豆包工作对 WorkBuddy]({{< relref "/docs/industry/sources/community/2026-12-05-doubao-work-vs-workbuddy-cost" >}})）：

| 任务（模型） | WorkBuddy | 豆包工作 |
| --- | --- | --- |
| 键盘打字网页游戏（DeepSeek V4.1 Flash） | 39.35 积分，0.69 元；提示词要求「尽量单文件交付」，仍拆成 game.js、style.css、index.html 加图标共 4 个产物 | 17.73 额度，0.13 元；约 70 KB 单文件 |
| AI 短剧市场调研报告（GLM 5.3） | 416.27 积分，7.28 元；291.3 KB 的 docx，标注「40 来源」，分章节配图表，结尾说明两家机构数据的口径分歧 | 80.88 额度，0.61 元；高度压缩的结论式报告 |
| Three.js 3D 火车站（Kimi K3.1 Pro） | 252.48 积分，4.42 元；项目化目录，自述生产构建与冒烟测试全部通过 | 400.08 额度，3.04 元；用量比 WorkBuddy 高约 58%，靠单价更便宜 |

三项合计 WorkBuddy 12.39 元、豆包工作 3.79 元。作者把差别归于交付取向：WorkBuddy 习惯交付工程化产物，代价是更多轮检索、更长输出和更完整的验证，豆包工作偏向「一次交付一个能直接用的成品」，称「不是能力高低，是产品取向」；他也声明这是单次、单一时段、三个任务的抽样，不是长期均值（[豆包工作对 WorkBuddy]({{< relref "/docs/industry/sources/community/2026-12-05-doubao-work-vs-workbuddy-cost" >}})）。文章后半篇专讲豆包工作的倍率下调、低消耗任务免费和 Harness 优化，立场偏向豆包工作，这些说法来自豆包一侧，本页不采用。

两篇对照的结论方向一致：同模型下 WorkBuddy 花得更多。对调研报告的评价则不同：沃垠AI 认为豆包工作的报告更好、WorkBuddy「喜欢讲正确的废话」（[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})）；掘金一文不评高下，只描述 WorkBuddy 的报告更长、更铺开（[豆包工作对 WorkBuddy]({{< relref "/docs/industry/sources/community/2026-12-05-doubao-work-vs-workbuddy-cost" >}})）。耗时只有沃垠AI 记录：WorkBuddy 的报告 5 分钟、比豆包工作的 8 分钟快（[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})），掘金一文没有记录。

另据千问办公一文转引的第三方横评，WorkBuddy、豆包工作、千问办公三款中千问办公的事实错误最多（财务数据 8 处），文中没有给出 WorkBuddy 的错误数（[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})）。

## 更新日志反映的高频问题

更新日志从 3 月到 12 月记录了几十个版本（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。4.5.2（03-06）在首批上线后「集中修复用户反馈的关键问题」，4.5.8（03-11）是「稳定性专项」。反复出现的问题类别（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：

- **会话**：历史会话打不开或丢失（4.5.2、5.0.4、5.7.0、5.8.2、5.9.3）；消息已处理后仍继续运行、重复续写（5.5.3）。
- **定时任务**：长期显示运行中、被误判为补跑（5.5.2），卡死不触发、休眠期间调度不准（5.6.0）。
- **即时通讯**：微信客服号扫码后无法发消息（5.8.1；12-08 版助理页已从平台表删去微信客服号，[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）、企微机器人生成文件后回复卡住（5.8.2）、云助理发消息后无回复（5.7.6）。
- **长期运行**：本地沙箱内存膨胀导致卡死（5.8.3），本地助理内存快速增长导致白屏或崩溃（5.3.12）。
- **误拦截**：沙箱自动审批误拦截用户明确要求的操作（5.8.1），工作区授信误判导致无法执行命令（5.9.1）。
- **产出质量**：PPT 和表格在部分设备上无法生成、公式重算不准（5.4.4），PPT 内容与配图不符（5.9.1 优化）。

11 月下旬的版本几乎全是修复：5.12.2（11-30）15 项、5.12.3（12-04）13 项都是修复，涉及 Windows 升级后白屏、长时间使用后内存占用过高、任务已完成但回复为空、多图或长内容时任务提前结束、任务异常中止时误显示「用户已取消」而看不到真实原因（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

12 月的 5.13.0（12-09）和 5.13.1（12-10）都标注灰度中。5.13.0 共 44 项，其中 25 项是修复；5.13.1 的 8 项全是修复（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。按类别：

- **会话**：升级后部分会话无法打开、历史会话恢复失败时错误提示不足、网络盘工作区中会话加载失败（5.13.1）；旧会话切换后新会话找不到工具、偶现消息发出后短暂显示思考中随后没有任何输出（5.13.0）。
- **专家团**（新出现的集中点）：成员派单与回复错位、任务结束后仍显示执行中，子成员详情页问答不成对（5.13.0）；任务终止后子成员详情页仍在计时（5.13.1）。
- **长任务与循环**：长任务调用超过 60 秒必定失败、连续调用工具陷入循环（5.13.0）。
- **云端任务**：云电脑会话出现未知错误导致任务失败、网络波动断连后卡在思考中、创建云端任务失败（5.13.0）。
- **定时任务**：关闭锁屏运行后定时任务仍在锁屏状态下执行（5.13.1）。
- **其他**：本地数据异常导致应用无法启动、错误提示只显示英文、多个插件无法安装（5.13.0）。

工具调用陷入循环也会直接耗积分。什么值得买的作者赛博老舅归纳的计费规则中，系统检测到任务可能死循环时会弹确认框，只有在这里选「终止请求」才进入退费评估，平时手动取消不一定退（[一天烧掉70块]({{< relref "/docs/workbuddy/sources/community/2026-12-07-smzdm-billing-points-analysis" >}})）；同文转述 12-05 一位用户一天用掉 70 元的帖子，评论区有人用 GLM-5.4 几分钟扣掉 900 多积分，详见[开放与价格]({{< relref "/docs/workbuddy/analysis/access-pricing" >}})。

这些是厂商自述的修复，没有说明影响面。数智奔流转述的 9 月与 10 月 16 日更新（修复企业微信机器人文件未回传、定时任务通知延迟或漏发）与实测中遇到的问题吻合（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。

## 官方承认的局限

- 定时任务页：「大模型在执行过程中可能存在理解偏差或非预期行为」，对文件改动、数据变更、对外发送的结果建议保留可追溯日志（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。
- 记忆页：记忆「可能存在概括偏差或时效性问题」（[帮助：记忆]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-memory" >}})）。
- 电脑操控：「界面识别效果会因软件而异」（据 IT之家转述的公测说明）（[IT之家：电脑操控公测]({{< relref "/docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta" >}})）；云电脑页提示部分能力与本地任务不完全一致（[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})）。
- 2026-11 积分优惠调整未及时公告，腾讯致歉返还（[IT之家：致歉与返还]({{< relref "/docs/workbuddy/sources/media/2026-11-09-workbuddy-apology-discount-refund" >}})）。
- 权限页：默认权限「不能替代备份」（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。

## 其他第三方资料

《中国新闻周刊》只给了 90 亿次任务请求和包子铺案例两处正面信息，没有 WorkBuddy 的失败案例（[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})）。其余行业文章（程序员鱼皮、黑咖啡全景解读、易论AI 对谈）都只做概念对比，没有实测（[程序员鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})、[易论AI 对谈]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})）。易论AI 对谈的嘉宾泛指 Agent 称，连续一周、环境会变的长任务综合成功率「还在 40% 以下」（[易论AI 对谈]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})），未注出处。

## 资料缺口

- 云电脑、远程控制、微信助理的实测；电脑操控的成功率，以及 Windows 上的耗时（现有计时只有微笑哥在 Mac 上的一次）；本地定时任务的长期稳定性（炒股防错系统一文只给了定时任务配置，没有运行结果）。
- 专家团多成员协作的实测：5.13.0、5.13.1 集中修复了专家团的派单、状态和计时问题，现有实测只有程序员鱼皮一次不到 4 分钟的推广方案。
- 临时对话的实测效果（截至 12-10 仍在灰测，只有功能介绍）。
- 高峰排队的官方说明：排队规则、会员快速通道的实际效果（现有说法来自天工开智转述的网上截图）。
- 同模型对照的重复测试：两篇与豆包工作的对照都是单次，对调研报告质量的评价不一致。
- 任务完成率、出错率、可用性或状态页。
- 数周以上的长期使用反馈（贝壳称每天用它做短视频，但没有记录失败率）；用户社区（论坛、应用商店评论）的整体倾向。
- 腾讯对实测问题（排队、日期错误、数据遗漏、理解跑偏）的回应。

## 主要资料

- 官方：[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（高频问题）、[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})（微信客服号已删）、[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})、[帮助：记忆]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-memory" >}})、[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})（官方承认的局限）
- 媒体：[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})
- 媒体：[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})（文件整理、邮箱清单、排队）、[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})（表格、图表、PPT、企查查实测）、[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})（企业微信实测）、[IT之家：电脑操控公测]({{< relref "/docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta" >}})（电脑操控的局限）、[IT之家：致歉与返还]({{< relref "/docs/workbuddy/sources/media/2026-11-09-workbuddy-apology-discount-refund" >}})（优惠调整致歉）
- 社区：[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[掘金：电脑操控踩坑实测]({{< relref "/docs/workbuddy/sources/community/2026-11-22-workbuddy-computer-control" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})、[电脑操控 Blender 实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-lurenjia-computer-use-blender" >}})、[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})（电脑操控实测）、[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})、[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})、[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})、[分组与跨设备迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-grouping-cross-device-migration" >}})（迁移实测）、[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})（六场景上手实测）、[喻继鹏：ERP 成本还原实战]({{< relref "/docs/workbuddy/sources/community/2026-11-30-yujipeng-erp-cost-workflow" >}})、[产品笔记：Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-chanpinbiji-step5-hands-on" >}})、[掘金：DPE 数字样机实测]({{< relref "/docs/workbuddy/sources/community/2026-12-03-juejin-dpe-digital-twin" >}})、[Step 5 上线实测]({{< relref "/docs/workbuddy/sources/community/2026-12-01-daliu-step5-hands-on" >}})、[一句话做短视频]({{< relref "/docs/workbuddy/sources/community/2026-12-03-beike-bb-video-shorts" >}})、[可编辑海报技能]({{< relref "/docs/workbuddy/sources/community/2026-12-07-juzi-editable-design-poster" >}})、[炒股防错系统]({{< relref "/docs/workbuddy/sources/community/2026-12-07-wawashuoai-stock-system" >}})、[截图提问实测]({{< relref "/docs/workbuddy/sources/community/2026-12-09-workbuddy-screenshot-question" >}})（工作流实测）、[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})、[豆包工作对 WorkBuddy]({{< relref "/docs/industry/sources/community/2026-12-05-doubao-work-vs-workbuddy-cost" >}})（与豆包工作对照）、[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})（第三方横评的事实错误）、[一天烧掉70块]({{< relref "/docs/workbuddy/sources/community/2026-12-07-smzdm-billing-points-analysis" >}})（死循环与退费）、[掘金：自动化工作流实测]({{< relref "/docs/workbuddy/sources/community/2026-11-07-workbuddy-automation-workflow-video" >}})（18 步视频工作流）、[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})（企业微信定时任务实测）、[程序员鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})、[易论AI 对谈]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})、[掘金：让WorkBuddy改博客园]({{< relref "/docs/workbuddy/sources/community/2026-12-12-nemo-cnblogs-browser-test" >}})（浏览器操作需点明）
