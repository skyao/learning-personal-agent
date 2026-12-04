---
title: "WorkBuddy：实际效果与可靠性"
linkTitle: "实际效果与可靠性"
weight: 120
analyzedAt: 2026-12-04
sourcesUntil: 2026-11-29
description: >
  截至 2026-11-23 有五篇媒体与社区实测和一篇同模型横评：表格、图表、企业微信里的汇总类任务基本能完成，PPT 与海报的审美、数据准确性、定时任务的稳定性是反复出现的问题；横评中综合得分低于豆包工作。更新日志反映的高频问题是会话丢失、定时任务调度、渠道收发和长期运行后的内存膨胀。
---

## 概要

- 汇总、整理类任务多能完成：光锥智能的 8000 多行订单表去重、出图可直接用；智东西在企业微信里的群聊总结、纪要转文档、邮件归类三项都完成；掘金作者的 18 步视频工作流约 14 分钟跑通，中间能自己补环境、质检、修错。
- 反复出现的问题：数据处理有遗漏（日期格式没统一），外部检索混入错误信息，PPT 与海报不够好看，内置预览打不开成片；企业微信里审批做不了。光锥智能的结论是「能力执行处于及格的水平」。
- 沃垠AI 用相同模型横评豆包工作，六项任务中 WorkBuddy 小说和 SVG 卡片更好，海报、信息图、报告、3D 不如对方，综合 142 比 170；海报没有调用图像模型，而是写网页再截图。
- 数智奔流（2026-10-19，企业微信）测到的是可靠性问题：定时任务首次运行因模型队列已满失败；推送内容日期错一年；执行与推送状态不同步。作者称它像「一个已经学会接活、但还需要人盯交付的实习同事」。
- 更新日志每一两周一版，反复修复的问题集中在：会话丢失或打不开、定时任务卡死或误判补跑、即时通讯消息收发、上下文压缩、长期运行后内存膨胀。
- 官方在多处承认局限：模型「可能存在理解偏差或非预期行为」，记忆可能有概括偏差。
- 没有完成率、出错率或可用性数据；云电脑、电脑操控、远程控制尚无实测。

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

## 企业微信中的媒体实测

智东西在企业微信发布当天测了三项：总结群聊近 7 天的讨论、读取微盘最新周会纪要生成智能文档、把一周未读邮件分三类归纳，均完成；审批因没有相关技能无法处理（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）。爱范儿的实测中，它整理了月报、把群聊里的选题标准沉淀成 Skill、汇总多处进度生成看板，并在授权范围内建群、@负责人（[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})）。两篇都是发布当天的体验，没有记录失败或耗时。

## 18 步视频工作流

掘金作者小虎用 3 组提示词、18 步、约 14 分钟让 WorkBuddy 从分镜脚本做出竖屏 MP4（[掘金：自动化工作流实测]({{< relref "/docs/workbuddy/sources/community/2026-11-07-workbuddy-automation-workflow-video" >}})）。自我修正是这次实测的亮点：缺 edge-tts 时自行安装；合成后抽 3 帧质检，发现字幕换行处的缺字方块，自己改脚本重新渲染；分镜图中的中文渲染正确。失败点是成片无法在内置预览中播放，本地播放器也解码卡顿。作者自述从事 AI 培训，文章有推广语境。细节见[持续执行]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}})。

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

## 更新日志反映的高频问题

更新日志从 3 月到 11 月记录了几十个版本（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。4.5.2（03-06）在首批上线后「集中修复用户反馈的关键问题」，4.5.8（03-11）是「稳定性专项」。反复出现的问题类别（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：

- **会话**：历史会话打不开或丢失（4.5.2、5.0.4、5.7.0、5.8.2、5.9.3）；消息已处理后仍继续运行、重复续写（5.5.3）。
- **定时任务**：长期显示运行中、被误判为补跑（5.5.2），卡死不触发、休眠期间调度不准（5.6.0）。
- **即时通讯**：微信客服号扫码后无法发消息（5.8.1）、企微机器人生成文件后回复卡住（5.8.2）、云助理发消息后无回复（5.7.6）。
- **长期运行**：本地沙箱内存膨胀导致卡死（5.8.3），本地助理内存快速增长导致白屏或崩溃（5.3.12）。
- **误拦截**：沙箱自动审批误拦截用户明确要求的操作（5.8.1），工作区授信误判导致无法执行命令（5.9.1）。
- **产出质量**：PPT 和表格在部分设备上无法生成、公式重算不准（5.4.4），PPT 内容与配图不符（5.9.1 优化）。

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

- 云电脑、电脑操控、远程控制、微信助理的实测；本地定时任务的长期稳定性。
- 任务完成率、出错率、可用性或状态页。
- 数周以上的长期使用反馈；用户社区（论坛、应用商店评论）的整体倾向。
- 腾讯对实测问题（排队、日期错误、数据遗漏）的回应。

## 主要资料

- 官方：[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（高频问题）、[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})、[帮助：记忆]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-memory" >}})、[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})（官方承认的局限）
- 媒体：[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})
- 媒体：[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})（表格、图表、PPT、企查查实测）、[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})（企业微信实测）、[IT之家：电脑操控公测]({{< relref "/docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta" >}})（电脑操控的局限）、[IT之家：致歉与返还]({{< relref "/docs/workbuddy/sources/media/2026-11-09-workbuddy-apology-discount-refund" >}})（优惠调整致歉）
- 社区：[沃垠AI横评豆包工作]({{< relref "/docs/industry/sources/community/2026-11-18-woyinai-workbuddy-vs-doubao" >}})（与豆包工作横评）、[掘金：自动化工作流实测]({{< relref "/docs/workbuddy/sources/community/2026-11-07-workbuddy-automation-workflow-video" >}})（18 步视频工作流）、[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})（企业微信定时任务实测）、[程序员鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})、[易论AI 对谈]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})
