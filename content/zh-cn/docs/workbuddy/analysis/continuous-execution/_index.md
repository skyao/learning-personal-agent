---
title: "WorkBuddy：持续执行"
linkTitle: "持续执行"
weight: 30
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  WorkBuddy 的后台工作以定时任务为主，另有邮件到达、项目 Webhook 和即时通讯消息三种触发。机制较完整，但无人值守与审批相冲突；企业微信实测遇到排队失败和日期错误，另有一篇 18 步视频工作流实测在约 14 分钟内跑通。12 月的社区实测确认定时任务新建表单默认选「允许完全访问」，也有作者用定时任务加企业微信推送搭了收盘日报。
---

## 概要

- 定时任务（2026-03-19 上线，09-08 由「自动化」改名）是主要的后台机制，分本地、项目、云端三种来源；本地任务要求电脑开机并运行客户端，云端任务不要求。
- 生命周期管理在 9–11 月逐步补齐：汇总页、运行时间线、失败分层提醒、失败后在原会话重试；5.11.0（11-03，灰度中）支持立即运行、编辑、暂停、删除。
- 无人值守与审批有冲突：默认权限下，敏感操作会让任务停在等待确认状态，定时任务页因此把「完全访问权限」标为推荐，而权限页建议只在隔离环境中短时使用完全访问。程序员鱼皮 12-04 的实测显示，新建定时任务的表单默认就选了「允许完全访问」，他建议手动改回默认权限。
- 失败处理有专门设计：模型排队满时自动重新排队；模型下线时运行前切换模型，但提示词已发出后失败就不再换模型重跑，以免重复产生副作用；检测到循环时暂停并请用户确认。
- 数量限制按套餐：自动任务数体验版 3 个、标准 15 个、高级 30 个、旗舰 99 个（前三档限免期内均为 99 个）。12-11 的国际版定价页给出同样的数字：Free 3 个、Pro 15 个、Pro+ 30 个（均「限时 99 个」）、Ultra 99 个。
- 数智奔流的实测中，定时任务首次运行因「当前模型队列已满」从 10:10 反复尝试到 10:47 全部失败；之后推送的内容日期错了一年。
- 单次长任务方面，掘金作者的实测用 3 组提示词、18 步、约 14 分钟从分镜脚本做出 MP4，中间自己装依赖、逐帧质检并修正字幕缺字。
- 5.11.3 起可以把定时任务连同任务、分组迁到同账号的另一台电脑；迁移后的定时任务默认暂停、推送关闭，以免两台电脑重复执行。
- 电脑操控让定时或无人值守的任务也能操作没有接口的桌面软件，社区实测用它在后台只读巡检微信并生成待办。
- 12 月的社区实测里，定时任务被用来跑日报：程序员鱼皮的每日 AI 早报试跑不到 1 分钟汇总 9 个信息源；挖挖的炒股防错系统把秒级盯价交给自选股服务端提醒，只让大模型在每个交易日 18:00 跑收盘日报、每周五发周报，推到企业微信。
- 5.13.0 与 5.13.1（12-09、12-10，均灰度中）修复了长任务调用超过 60 秒必定失败、连续调用工具陷入循环、关闭锁屏运行后定时任务仍在锁屏时执行等问题。

## 定时任务：三种来源

定时任务保存名称、提示词、执行时间、工作空间、权限等配置，到时间「以用户当前登录身份」自动发起（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。三种来源（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）：

| 来源 | 在哪里执行 | 限制 |
| --- | --- | --- |
| 本地 | 本机客户端 | 执行期间不能关机或退出客户端 |
| 项目 | 在项目中创建 | 个人级别，只有创建者可见、可管理，在创建者本人的会话中运行（[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})） |
| 云端 | 云端沙箱 | 电脑关机也能运行；访问不到本机文件，不能推送企业微信 |

重复规则有间隔、单次、每天、每周、每双周、每月、每年；创建方式有手动新建、从对话新建（普通对话里描述周期性需求也会自动创建）、从模板新建（如每日 AI 新闻推送、每周工作周报、会议前准备）（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。

演变（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：4.6.0（03-19）支持自动化定时任务；4.7.0 支持单次执行；4.7.2 支持临时工作空间；5.4.0（08-20）支持每月多个日期；5.5.4（09-08）统一改名「定时任务」；5.5.6（09-10）失败后可在当前会话继续重试；5.7.5（10-03）新增汇总页，同一任务的历次运行按时间线展示；5.8.0（10-09）新增任务失败分层提醒；5.11.0（11-03，灰度中）支持立即运行、编辑、重命名、删除与启动/暂停。阿言er 提醒，5.11.0 仍标「灰度中」，最新界面不能默认覆盖全部账号（[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

## 迁移到另一台电脑

据人人都是产品经理作者 AI异类弗兰克对 5.11.3 的实测，「设置 → 数据导入 → 导入其他电脑数据」可以把任务与产物、任务分组、定时任务（名称、内容、重复规则、有效期）一起迁到同账号的另一台电脑；两台电脑都要在线，旧电脑须开启「允许移动设备远程连接」。导入后的定时任务默认关闭，须手动启用，避免两台电脑同时执行、重复推送（[分组与跨设备迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-grouping-cross-device-migration" >}})）。郭震的实测中，迁来的定时任务全部暂停、推送关闭，推送目标也被清空，他认为这样避免了两台电脑周五各发一份周报（[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})）；甲木未来派、gdplay 也说要手动重新开启（[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})、[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})）。这与官方建议用一台专属常开主机跑长期任务（见[运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}})）相配合：任务可以整体搬到那台主机上。

## 定时任务的实际用法

媒体与社区资料中的用法：

- 品玩的作者让论文采集 Skill 每天上午十点搜索新论文、写入项目里的 CSV，HTML 看板随之更新，不必手动复制和重新发布（[品玩]({{< relref "/docs/workbuddy/sources/media/2026-08-14-pingwest-beyond-office" >}})）。
- 钱栈up 用每天 21:00 的定时任务做两台电脑之间的记忆合并，称目前稳定运行（[钱栈up：双机记忆库对齐]({{< relref "/docs/workbuddy/sources/community/2026-11-28-qianzhanup-cross-device-memory-sync" >}})）。
- 爱范儿与智东西的企业微信实测中，把选题标准整理成 Skill 后配合定时任务，定期生成早报发到企业微信群（[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})、[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）。
- 程序员鱼皮称左侧栏「定时任务」内置 12 个职场和生活模板；他新建「每日 AI 办公提效早报」，点「立即运行」试跑，不到 1 分钟联网汇总了 9 个信息源；触发时间在下拉框里选，提示词只写「干什么」。他提醒，只是试跑的任务要在列表里「批量管理」删掉，「免得在后台白白扣积分」；团队用企业微信时可以打开推送开关（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。

12-08 版助理接入指南给了两种长期用法：企微助理可以创建「专属任务群」长期绑定 WorkBuddy，任务完成后自动通知群聊相关人员；需要定时巡检、持续集成监控这类长期任务时，用一台专用的 Mac 或 Windows 常开主机（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。

## 实测：炒股防错系统的「动静分离」（挖挖说AI）

挖挖说AI 12-07 的文章用 WorkBuddy 连接腾讯自选股和腾讯金融科技 NeoData 两个官方 MCP，作者称全程没写代码，由 WorkBuddy 建好云数据库表、配好几条定时任务、做出在线看板并接上企业微信（[炒股防错系统]({{< relref "/docs/workbuddy/sources/community/2026-12-07-wawashuoai-stock-system" >}})）。作者按「动静分离」把工作拆成三路（[炒股防错系统]({{< relref "/docs/workbuddy/sources/community/2026-12-07-wawashuoai-stock-system" >}})）：

| 工作 | 由谁做 | 频率 |
| --- | --- | --- |
| 秒级盯价 | 腾讯自选股服务端原生提醒，「零额度消耗，绝不让大模型干死盯盘的苦力活」；看板里设的涨跌幅提醒（默认 ±5%）保存时调用 `portfolio_tips_set` 同步到服务端 | 实时 |
| 盘中总览 | 网页看板读云库快照 | 每小时 |
| 盘后归因与风险复盘 | 大模型定时任务，调 NeoData 扫过去 24 小时的公告与新闻，生成日报推企业微信并存进看板历史 | 每个交易日 18:00；周报每周五 18:30 |

日报的提示词写了四条底线：每条公告和新闻标来源与发布时间；事实和影响分开写；过去 24 小时没有新公告直接写「无新增」，「严禁翻旧闻凑数」；接口未查到单独说明，不给买卖建议（[炒股防错系统]({{< relref "/docs/workbuddy/sources/community/2026-12-07-wawashuoai-stock-system" >}})）。文章展示了企业微信收到的日报，但没有给出连续运行多少天、有无漏跑的记录。

推断：这套做法把需要持续盯的部分交给不耗积分的服务端规则，只让模型做低频的汇总，回避了 WorkBuddy 定时任务按次消耗积分、高峰期可能排队的问题。日报推送到企业微信，而官方帮助页写明云端定时任务不支持推送企业微信（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})），所以它大概率是本地定时任务，依赖电脑在 18:00 开机运行；文章没有交代这一点。

## 电脑操控：让无人值守任务碰到桌面软件

电脑操控（11-20 公测，见[运行环境]({{< relref "/docs/workbuddy/analysis/runtime" >}})）给后台任务多了一种手段：三哥设想在人离开时让它查企业微信消息、回公众号评论、整理周报（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})）；cxuanAI 写了只读巡检微信的提示词，把同事的聊天拆成独立窗口放在后台，由它读取并输出待办清单，作者称试过一次、整理出了待办（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）。同一作者也说它一步一验、速度慢、积分消耗不低，建议能用 MCP 或 API 的就不用它（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）。

两篇 11 月下旬的实测是有人在场、但不盯屏幕的用法：路人甲TM 让它在 Blender 里建宝塔动画，自己去打了一局游戏，回来已完成（[电脑操控 Blender 实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-lurenjia-computer-use-blender" >}})）；微笑哥让它依次整理微信与企业微信群消息、找附件查表格、写日报、查 PPT，单项约 7 到 16 分钟（[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})）。两篇都不是定时触发，也都是单次测试。

## 其他触发方式

- **邮件到达**：WorkBuddy 的专属邮箱收到邮件即可触发处理，结果回到对话和邮箱；官方称邮件是「办公自动化最稳定的触发器之一」（[帮助：我的邮箱]({{< relref "/docs/workbuddy/sources/official/2026-07-27-help-mailbox" >}})）。邮箱见[交互渠道]({{< relref "/docs/workbuddy/analysis/channels" >}})。
- **项目外部数据源**：5.0.0（06-03）起项目可接入外部数据源，支持定时导入与 Webhook 事件触发（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。
- **即时通讯消息**：在微信、企业微信、QQ、钉钉、飞书发一条消息，电脑上的 WorkBuddy 执行后回复到手机（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）。

除完成、待确认、失败的通知外，资料中没有 WorkBuddy 主动发起联系、长期跟进某个目标的机制。《中国新闻周刊》称「主动找人」已是个人智能体标配（[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})），但没有举 WorkBuddy 的例子。

## 无人值守与审批的冲突

定时任务页写明，「完全访问权限」（页面标「推荐」）下工具调用无需逐次确认；默认权限下敏感操作需确认，用户不在电脑前时「任务会停在等待确认状态」（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。同时，权限页称完全访问「并非更安全，只是把确认环节交给 AI 自动通过」，建议只在 Docker、虚拟机、临时目录等隔离环境中短时使用（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。两页的建议方向相反。定时任务页另提醒，涉及写入、删除、资金操作的提示词要审慎，文件改动、数据变更、对外发送应保留可追溯日志，新建后先试跑一次（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。

远程助理同理：12-08 版助理页写明文件删除、系统配置修改、批准命令执行等操作要确认后才执行，确认请求在已绑定的平台上发起（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）；4.9.1 起可以在即时通讯中用文字回复审批（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。同日版本的接入指南写明，沙箱设置和操作审批规则对远程发起的会话同样适用（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。

程序员鱼皮 12-04 的实测印证了这个冲突在界面上的样子：新建定时任务的表单默认选了红色的「允许完全访问」，他建议手动切回「默认权限」（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。也就是说，按默认设置新建的定时任务会以完全访问运行，这与定时任务页的「推荐」一致，与权限页的建议相反。

## 失败、重试与通知

- **模型排队**：当前模型队列已满时不立即失败，自动重新排队重试，多次重试仍失败才标记失败。官方列出的失败原因还有连接器未授权、登录失效、电脑离线错过执行时间（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。
- **模型下线**：每次运行前先切换到同系列新模型（没有则用「快速」档默认模型），并回写任务配置；若提示词已发出后失败，则按失败处理、不再换模型，「避免对同一个提示词重复执行产生副作用」（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。
- **循环检测**：检测到任务可能在循环时，在工具调用前暂停并弹出确认；继续照常计费，终止则已产生但未出最终回答的消耗进入退费评估（[帮助：积分]({{< relref "/docs/workbuddy/sources/official/2026-10-09-help-credits" >}})）。
- **通知**：电脑端系统通知；WorkBuddy App 关联当前电脑时，完成、待确认、失败推送到手机，标题以「定时任务：」开头；也可推送到助理已绑定的企业微信机器人，仅支持 WebSocket 长连接，推送失败不影响任务本身（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。

日志中与调度相关的修复不少：5.12.0（11-23）优化定时任务的企业微信推送，开启后可推给指定处理人，连接企业微信后执行记录不再误报中断；5.12.1（11-27）修复定时任务提示重复堆叠、企业微信推送被自动开启；5.12.3（12-04）修复后台任务运行期间切换权限模式后下一轮任务无法继续；5.13.0（12-09，灰度中）修复长任务调用超过 60 秒必定失败、连续调用工具陷入循环、云任务网络波动断连后卡在思考中；5.13.1（12-10，灰度中）修复关闭锁屏运行后定时任务仍在锁屏状态下执行（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。更早的，5.5.2 修复长期显示运行中、正常执行被误判为补跑；5.6.0 修复任务卡死不触发、休眠期间调度不准；5.3.14 优化高峰期调度、减少集中触发（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

## 数量限制

自动任务数按套餐：体验版 3 个、标准版 15 个、高级版 30 个（三档限免期内均为 99 个），旗舰版 99 个（[帮助：价格]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-pricing" >}})）。定时任务页称执行还受「任务频率、最大执行时长与系统并发控制」限制，未给数值（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。12-11 的国际版定价页数字相同：Free 3 个、Pro 15 个、Pro+ 30 个，三档都标「限时 99 个」，Ultra 99 个；同样没写限时到哪天（[国际版四档定价]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-pricing-details" >}})）。

## 实测：排队、日期错误与推送状态（数智奔流）

数智奔流在企业微信中设了每天 10:10 搜集 AI 动态并推送的定时任务（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）：

- 首次运行提示「当前模型队列已满」，换成界面标「轻微拥堵」「空闲」的模型也不行，从 10 点 10 分到 10 点 47 分反复尝试，全部失败；第二天才成功。
- 推送内容的日期写成 2025 年 10 月，执行记录显示搜索关键词一开始就是「2025年10月」；次日复制同样的提示词仍然出错，把具体日期写进提示词后才恢复。
- 任务执行与消息推送是两个状态：出现过文件已生成但企业微信没收到、任务失败却没有及时清晰反馈的情况。

作者的结论是「算力是第一道瓶颈，可靠性才是最后一道门槛」（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。

## 实测：18 步视频工作流（掘金）

掘金作者小虎（自述做 AI 培训）在 Windows 上用 3 组提示词让 WorkBuddy 从分镜脚本做到竖屏 MP4，全程 18 步、约 14 分钟（[掘金：自动化工作流实测]({{< relref "/docs/workbuddy/sources/community/2026-11-07-workbuddy-automation-workflow-video" >}})）：

- 自行检索免费工具，发现缺少 edge-tts 后自己安装，配音 4 句共 15.8 秒；写分镜脚本一步消耗 1.56 积分。
- 合成后抽 3 帧逐帧质检，发现字幕换行处出现缺字方块（Windows 换行符被渲染所致），自动改脚本重新渲染。
- 失败点：内置预览提示编码格式不支持在线预览，用本地播放器打开后解码卡顿，反复尝试也没能顺畅播放。

这是一次有人在场的单次长任务，不是无人值守的定时执行。

## 实测：ERP 成本方案（喻继鹏）

喻继鹏的 TVP 专栏约稿中，WorkBuddy 调用他自建的本地知识库和技能，从 7:37 到 8:51 共 74 分钟写出四版 ERP 成本方案，合计 44188 字、65 张表；作者称这对应原本约 23 个工作日的工作，但 74 分钟不含前期建库和写技能的投入（[喻继鹏：ERP 成本还原实战]({{< relref "/docs/workbuddy/sources/community/2026-11-30-yujipeng-erp-cost-workflow" >}})）。作者否掉了第一版中三个「逻辑漂亮但落不了地」的设计，强调拍板和验收仍由人负责（[喻继鹏：ERP 成本还原实战]({{< relref "/docs/workbuddy/sources/community/2026-11-30-yujipeng-erp-cost-workflow" >}})）。文章属厂商运营专栏的约稿，数字没有第三方核实。更多见[实际效果与可靠性]({{< relref "/docs/workbuddy/analysis/reliability" >}})。

## 资料缺口

- 定时任务的频率下限、最大执行时长、并发上限的具体数值。
- 「限免」的截止日期，以及之后各档的实际任务数（国内版与 12-11 的国际版定价页都没写）。
- 云端定时任务能用哪些工具和连接器。
- 社区搭建的定时工作流（如炒股收盘日报）连续运行数周的漏跑率与积分消耗。
- 长期（数周以上）运行的稳定性实测；云电脑上任务能否在后台持续运行、有无时长限制（帮助页未写）。

## 主要资料

- 官方：[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})（定时任务全貌）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（演变与调度修复）、[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})（模型下线时的切换规则）、[帮助：积分]({{< relref "/docs/workbuddy/sources/official/2026-10-09-help-credits" >}})（循环检测）、[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})（完全访问的风险说明）、[帮助：价格]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-pricing" >}})（自动任务数）、[国际版四档定价]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-pricing-details" >}})（国际版定时任务数）、[帮助：我的邮箱]({{< relref "/docs/workbuddy/sources/official/2026-07-27-help-mailbox" >}})（邮件触发）、[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})（远程消息触发与确认）、[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})（专属任务群、常开主机、远程会话沿用审批规则）、[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})（项目定时任务）
- 媒体：[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})、[品玩]({{< relref "/docs/workbuddy/sources/media/2026-08-14-pingwest-beyond-office" >}})（定时更新的资料库应用）、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})、[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})（企业微信早报）
- 社区：[分组与跨设备迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-grouping-cross-device-migration" >}})、[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})、[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})、[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})（定时任务迁移）、[钱栈up：双机记忆库对齐]({{< relref "/docs/workbuddy/sources/community/2026-11-28-qianzhanup-cross-device-memory-sync" >}})（定时记忆合并）、[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})、[电脑操控 Blender 实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-lurenjia-computer-use-blender" >}})、[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})（电脑操控的后台用法）、[喻继鹏：ERP 成本还原实战]({{< relref "/docs/workbuddy/sources/community/2026-11-30-yujipeng-erp-cost-workflow" >}})（74 分钟四版方案）、[掘金：自动化工作流实测]({{< relref "/docs/workbuddy/sources/community/2026-11-07-workbuddy-automation-workflow-video" >}})（18 步视频工作流）、[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})（企业微信定时任务实测）、[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})（定时任务模板、默认完全访问、试跑与删除）、[炒股防错系统]({{< relref "/docs/workbuddy/sources/community/2026-12-07-wawashuoai-stock-system" >}})（炒股收盘日报的动静分离）、[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})（灰度提醒）
