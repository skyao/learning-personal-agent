---
title: "WorkBuddy：记忆与上下文"
linkTitle: "记忆与上下文"
weight: 20
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  WorkBuddy 的上下文分两层：每晚从会话中提取的个人记忆，加上工作空间和项目里的记忆文件与资料库。用户能查看、编辑、清空、关闭记忆，但本地记忆与云端记忆的关系没有官方说明。11 月起任务可按分组关联多个本地文件夹，连同分组记忆迁到另一台电脑；Buddy One 让它能检索腾讯文档、会议、ima 中已授权的内容。12 月灰度的 5.13.0 新增「临时对话」，继承主对话上下文、共享工作文件，关闭即消失；助理则始终只有一个会话、暂不支持清空。
---

## 概要

- 个人记忆从会话历史中提取事实、偏好、人物关系和近期跟进事项，每晚整理当天的会话，默认开启，仅本人可见；使用时注入系统提示词，也支持检索会话历史。
- 用户可以在设置中查看、清空、一键关闭，也可以在对话里让它记住或忘记什么；还能从其他 AI 产品导入记忆。官方承认自动抽取的记忆「可能存在概括偏差或时效性问题」。
- 12-08 版模型页把「记忆筛选」列为可单独指定模型的内部辅助任务之一；程序员鱼皮 12-04 的实测所见与 7 月的记忆页一致：每晚从历史对话提炼、不消耗积分、可编辑或重置。
- 工作层面的上下文来自工作空间的 `MEMORY.md`、项目级 `CODEBUDDY.md` 和项目资料库（每个项目默认 5 GB，以 RAG 方式注入）。天工开智的作者在公司台式机和家里笔记本上读写同一份资料库，下次派类似的活时直接引用库里的内容。
- 5.13.0（12-09，灰度中）的「临时对话」在主任务运行中开一路旁支：继承主对话历史上下文、共享工作文件，可以另配模型，关闭标签即消失、没有历史记录。
- 助理（远程任务）始终只有一个会话，12-08 版帮助页写明保留完整历史、「暂不支持清空」；但可以设置「自动截断上下文时间」，5.12.2（11-30）修复后，空闲超过设定时长再发消息会重置上下文。
- 本地长期记忆（07-21 起可展示编辑）与云端记忆（10-22 起「可记住项目相关内容」）并存，二者如何分工资料没有说明。
- 5.11.3 的「分组」把任务按工作组织起来：一个分组最多关联 16 个本地文件夹，WorkBuddy 优先参考主要文件夹，同组任务共用主要文件夹里的工作记忆文件；分组内的记忆可以随跨设备迁移带到另一台电脑。
- 四篇迁移实测一致：任务、对话、分组、定时任务能带走，迁移后对话可以接着做；MCP、日志、平台下发的技能、专家、全局记忆带不走，云端记忆跟账号走。迁移是一次性导入，不是实时同步。
- Buddy One 打通后，对话中可以同时检索 WorkBuddy 资料库、腾讯文档、ima 中已授权的内容，结果标注来源；跨应用的「记忆共享」据全天候科技仍在推进。
- 个人数据主要经本地文件和连接器接入，没有像平台型产品那样直接调用账号里的邮件、相册、购物记录。

## 个人记忆：每晚提取，注入提示词

帮助中心的记忆页（最后更新 2026-07-08）写明（[帮助：记忆]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-memory" >}})）：

- **提取内容**：事实信息、偏好习惯、人物关系、近期跟进事项等「具有参考价值的个人信息」。
- **频率**：「每晚整理当天会话，仅您本人可见」；默认开启。提取由 WorkBuddy「自费完成」，不消耗用户积分。
- **使用方式**：一是注入系统提示词作为上下文，二是检索会话历史（如「上周做过什么」）。
- **用户控制**：在「设置 - 记忆」查看；在对话中告诉它记住或忘记什么；清空或一键关闭。记忆摘要每晚重新生成。关闭或删除后数据停止用于后续对话，但已生成的输出不追溯撤回。
- **导入**：把示例提示词复制到其他 AI 对话里，再把结果粘贴回来「添加到记忆」。
- **局限**：官方提醒记忆由模型自动抽取，依赖它做重要判断前应核验。

更新日志显示记忆功能的演变（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：4.6.2（03-20）Working Memory 改为按工作空间独立存储；4.7.0 初始化工作空间时自动创建 `MEMORY.md`；5.3.3（07-21）个性化页新增「本地长期记忆展示与编辑」；5.4.5（08-30）个人面板新增「记忆与进化」入口；5.9.1（10-22）「优化云端记忆，可记住项目相关内容」。5.2.6（07-12）写有「专享版禁用 Memory 个性化功能」。记忆开关也出过问题：4.22.12 修复「关闭再打开记忆开关导致记忆丢失」，5.8.1 修复记忆删除后重新导入不显示。

12-08 版模型页新增「辅助任务模型」一节：增强提示词、生成标题、会话摘要、记忆筛选等内部辅助任务可以单独指定模型，不影响主对话所用模型，默认跟随产品的默认模型（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。这是官方文档第一次提到「记忆筛选」由模型完成；三哥据官方描述推断，此举是把杂活从主模型剥离出去以省积分（[临时对话与辅助模型]({{< relref "/docs/workbuddy/sources/community/2026-12-10-workbuddy-temporary-chat" >}})）。

程序员鱼皮 12-04 的实测中，自动记忆的入口在「设置 → 记忆与进化」，系统每晚从历史对话提炼工作背景和办公习惯，不消耗积分，记了不需要的内容可以随时编辑或重置（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})），与 7 月的记忆页一致。天工开智的作者提到可以把别家 AI 产品的记忆迁移进来，但没有实测（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。

推断：记忆页只描述一套「每晚提取」的机制，而日志同时出现「本地长期记忆」和「云端记忆」。可能本地与云端各存一份，或云端记忆专指项目内容，资料不足以判断。

## 工作空间与项目的上下文

项目中发起任务时，上下文由三部分拼成：项目指令拼入模型上下文，项目资料库以 reference 形式进入，个人记忆也拼入上下文（[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})）。具体做法（[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})）：

- **资料库**：内容以 RAG 形式注入，Agent 也可用 read-file 读取；每个项目默认 5 GB，依托腾讯网盘。
- **项目记忆文件**：`.codebuddy/CODEBUDDY.md` 存放项目架构、约定、常用命令等团队知识，兼容 `AGENTS.md`。
- **共享**：项目的指令、Skill、专家、连接器配置存在云端，成员共享。
- **任务转交**：原任务的完整上下文（对话记录、调用记录、中间产物）复制到新会话，附自动生成的进度摘要。

品玩的作者把资料库看作 WorkBuddy 的「底座」：Office、HTML、Markdown、CSV 放进同一个工作空间，个人资料库存模板和方法，团队资料库沉淀案例与背景，下一个项目可以把整个目录加载进对话；作者用团队资料库里往年活动的文档和设计思路生成新活动页，称复用效果「复刻得很到位」（[品玩]({{< relref "/docs/workbuddy/sources/media/2026-08-14-pingwest-beyond-office" >}})）。

喻继鹏（中国电子下属信创 ERP 负责人，TVP 专栏约稿）把多年资料建成本地知识库交给 WorkBuddy 调用，理由是含客户真实数据不能外传、客户现场常没网；他把方法论写成技能文件、把术语和数值写死，以免口径漂移（[喻继鹏：ERP 成本还原实战]({{< relref "/docs/workbuddy/sources/community/2026-11-30-yujipeng-erp-cost-workflow" >}})）。这是作者自建的知识体系，不是 WorkBuddy 的内置能力。

两篇 11 月下旬至 12 月初的上手实测补充了资料库的日常用法：

- 天工开智的作者称资料库「有点像云盘」：派活产出的文件、交给它的资料、自己写的笔记都归进去；5 GB 容量，用了一段时间才占一百五十多兆；公司台式机和家里笔记本「读写的是同一份资料库」；AI 读过、生成过的东西也记在库里，下次派类似的活直接引用，不用重新喂材料（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。
- 程序员鱼皮的实测中，生成满意的文档后点右上角云朵图标即可存进资料库，或推送到腾讯文档、ima、乐享知识库；新任务里在输入框敲 @ 可以引用资料库里的历史文档，也可以划词让 AI 局部修改（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。5.13.0 又新增资料库文档与文件夹的快捷方式（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

资料库依托腾讯网盘、存在云端（[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})），所以两台电脑可以共用；本地任务、分组和分组记忆则要靠下文的一次性迁移才能带到另一台电脑。

长对话的上下文靠压缩控制成本。5.12.2（11-30）修复助理「自动截断上下文时间」不生效：空闲超过设定时长后，在桌面端或企业微信发消息会重置上下文（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。「经济模式」（设置 → 智能体）在个人版默认开启，会在合适时机自动压缩上下文；关闭后保留完整上下文，但积分消耗明显增加（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。12-08 版模型页写明每轮对话都把当前上下文完整发给模型，上下文越大单轮积分越多；部分模型可以在「上下文用量」面板切换「默认 / 适中 / 超长」档位，档位只对当前任务生效（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。日志中多个版本修复过压缩后消息错序、`/clear` 后压缩仍带旧内容等问题（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

## 临时对话：继承主对话上下文的旁支

5.13.0（12-09，日志标注灰度中）新增「临时对话」，日志的说法是「继承主对话上下文且可共享工作文件」，适合名词解释、方案对照等不中断主对话的场景（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。三哥据读者提供的线索和截图介绍了细节（[临时对话与辅助模型]({{< relref "/docs/workbuddy/sources/community/2026-12-10-workbuddy-temporary-chat" >}})）：

- 入口在任务右侧边栏的「新建临时对话」，主任务运行中或结束后都能开，不中断主任务。
- 自动继承主对话的历史上下文，可以共享工作文件；和主对话一样能添加文件、调用专家团和连接器，有单独的上下文窗口用量统计。
- 可以指定和主对话不同的模型，例如主对话用主力模型、临时对话用 flash 或限免模型。
- 关闭标签后临时对话就消失，没有回看的历史记录。
- 截至 12-10，5.13.0 仍在灰测，只有部分用户收到推送。

推断：临时对话读取主对话的上下文，自身却不留历史，它产生的内容是否会被每晚的记忆提取或主对话的会话摘要用到，资料没有说明。

## 分组与跨设备迁移

据 AI异类弗兰克对桌面端 5.11.3 的实测（[分组与跨设备迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-grouping-cross-device-migration" >}})）：

- **分组**：左栏「任务」改为「最近」，「空间」升级为「分组」；可以拖拽归类、排序、置顶。一个分组最多关联 16 个本地文件夹，第一个默认为主要文件夹，WorkBuddy 优先参考；移除关联不删除本地文件。
- **迁移**：可以把任务与产物（含对话记录）、分组（含文件夹关系、分组内的记忆、任务的本地 Skill）、定时任务迁到同账号的另一台电脑；单个产物文件不超过 100 MB；作者验证导入后历史上下文可以接续。
- 作者提醒，关联了文件不等于 AI 能准确理解全部资料，关键数据仍要核实。

其他四篇迁移实测（[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})、[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})、[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})、[钱栈up：双机记忆库对齐]({{< relref "/docs/workbuddy/sources/community/2026-11-28-qianzhanup-cross-device-memory-sync" >}})）补充了范围和效果：

| 方面 | 实测 |
| --- | --- |
| 带不走的 | MCP 配置、日志、平台全局下发的 Skill、专家、全局记忆（[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})、[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})）；gdplay 也称专家、技能、连接器不在导入范围，个性化里的规则要手动搬，专家可以让 WorkBuddy 打包后在新电脑重建（[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})） |
| 跟账号走的 | 云端记忆不用导（[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})） |
| 本地文件 | 任务引用的本地文件不会跟着走，gdplay 建议先按原路径拷到新电脑再导入，否则任务打得开、运行时找不到文件（[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})） |
| 接续效果 | 甲木未来派把 MacBook Pro 上一百多条对话和工程文件迁到另一台电脑，之后在原任务里让它复述进度，之前定下的要求仍在上下文里（[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})）；郭震从 Windows 迁到 MacBook Air，83 项约 24 秒导完，在迁来的对话里不再提供材料就续写了摘要（[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})） |
| 性质 | 一次性导入，与 8 月起的手机、电脑、小程序多端同步是两回事（[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})）；5.11.2（11-10）起桌面端与移动端的侧栏数据（置顶、最近、分组）实时同步（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})） |

郭震还描述了分组的工作记忆：同一分组的任务共用主要文件夹里生成的工作记忆文件，核对结论记在里面，产物也优先存到主要文件夹（[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})）。他的测试中，指令里不写路径，WorkBuddy 从三个关联文件夹的 34 份周报里找出埋下的一处数据错误、列出纪要中 4 项未完成事项并注明出处（[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})）。

两台电脑之间持续同步记忆，目前只有用户自建的做法：钱栈up 用每天 21:00 的定时任务把 Mac 与 Windows 上的 `.workbuddy/memory` 双向合并，按「推、拉、日志并集、需人工」四级处理并逐级核验（[钱栈up：双机记忆库对齐]({{< relref "/docs/workbuddy/sources/community/2026-11-28-qianzhanup-cross-device-memory-sync" >}})）。这说明内置功能没有覆盖本地记忆的持续同步。

迁移和分组相关的修复：5.12.1（11-27）修复换机或数据迁移后本地分组丢失，5.12.0 修复侧边栏升级后本地任务分组消失（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

5.9.1（10-22）的日志已有「从其他电脑导入任务」（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})），5.11.3 把分组和分组记忆也纳入迁移。甲木未来派还提到，本机若有 Claude Code、Cursor、ChatGPT 的记录，可以先用「导入其他应用数据」导进 WorkBuddy 再一起迁（[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})）。云电脑上的任务则在云端，跨设备共享，不需要迁移（[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})）。

## Buddy One：跨产品检索

2026-11-11 的 Buddy One 功能页写明，开通后在对话中描述检索需求，AI 会同时检索 WorkBuddy 资料库、腾讯文档、ima 并汇总，每条结果标注来源、可以跳转；没有独立入口，也不同于只检索本地任务、分组、产物、资料库的 Ctrl+K 全局搜索（12-03 版把「空间」改为「分组」，与 5.11.3 的改名一致）；未授权或未同步的内容检索不到（[帮助：Buddy One 功能]({{< relref "/docs/workbuddy/sources/official/2026-11-11-help-buddy-one-features" >}})）。腾讯会议关联后，也可以在 WorkBuddy 中检索会议内容（[帮助：Buddy One 积分]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-buddy-one-credits" >}})）。程序员鱼皮 12-04 的实测写到另一种开法：在「设置 → 智能体」打开「Agent 全应用检索」后，提问时可以跨资料库、腾讯文档、腾讯会议和腾讯网盘一起找资料（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）；这个开关与 Buddy One 功能页所说的检索是否为同一功能，资料没有说明。

据全天候科技，目前的打通主要是账号互通、授权检索、积分共享和统一存储，更进一步的跨应用记忆共享「仍在推进中」（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。

## 个人数据怎么进来

WorkBuddy 没有直接读取某个账号体系里全部个人数据的设计，个人数据主要有三条来路：

- **本地文件**：授权后读写工作空间里的文件（[帮助：简介]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-overview" >}})）。
- **连接器**：如 QQ 邮箱连接器可读取收件箱近一个月的邮件（[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})），详见[连接器]({{< relref "/docs/workbuddy/analysis/connectors" >}})。
- **企业微信**：企业微信里的 WorkBuddy 可获得消息、文档、会议、网盘等能力权限，聊天消息经企业微信助手「大圆」检索；实测中它汇总群聊、文档、表格中的进度生成看板（[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})、[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）。企业微信账号与原 WorkBuddy 账号的数据不互通（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})），两边的记忆是否共通资料没有说明。
- **转发**：5.5.0 起可通过系统分享入口把微信聊天记录发给 WorkBuddy；5.5.5 起从企业微信转发聊天记录后，自动读取其中的文档、微盘文件、日程、待办、会议和智能纪要（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

## 跨渠道共用一个会话

助理（远程任务）只有一个会话，所有远程指令集中处理，保留完整历史；接入指南写「不可清空」（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})），12-08 改写后的助理页写「暂不支持清空」，并与普通任务对照：普通任务可以建多个、可以清空历史重新开始（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）。12-08 版助理页还写明，助理页面集中展示远程任务的执行记录，可以在手机发起任务、回到电脑接着处理（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）。不能清空并不等于上下文无限增长：5.12.2（11-30）修复了助理「自动截断上下文时间」设置，空闲超过设定时长后再发消息会自动重置上下文（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。数智奔流的企业微信实测发现，企业微信和 WorkBuddy 客户端「两边共享同一个会话记忆，回复却只发回消息的来路」：企业微信发来的消息同步到客户端，客户端里的对话不同步到企业微信。问「看看我最近在忙啥」时，它翻了自己的会话记录，又列出桌面和素材文件夹的目录来回答（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。

## 第三方的说法

程序员鱼皮把 WorkBuddy 这类桌面端 Agent 描述为「下次找它还得重新交代」，以此与有长期记忆的 Personal Agent 对比（[程序员鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）。这与官方记忆页的说明不一致；该文没有实测 WorkBuddy，本页以官方说明为准。黑咖啡全景解读的对比表把 WorkBuddy 的上下文概括为「工作任务、项目记忆、文件与用户偏好」，Personal Agent 则是「长期个人记忆、目标与现状」（[黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})）。

## 资料缺口

- 本地长期记忆与云端记忆的关系、存放位置、同步方式。
- 记忆数据的保存期限；关闭记忆后已提取的数据是否删除。
- 7-08 之后记忆页是否更新（资料页只存档了这一版；程序员鱼皮 12-04 所见的入口与机制与该版一致）。
- 记忆实际效果的实测：提取是否准确，跨会话能否用上（目前只有迁移后上下文可接续、资料库内容可被下次任务引用两类）；「记忆筛选」换用较弱的辅助任务模型后效果是否变化。
- 临时对话的内容会不会进入记忆提取或会话摘要，正式版的开放范围；助理的单一会话与个人记忆、上下文自动重置之间的关系。
- 「Agent 全应用检索」开关与 Buddy One 跨产品检索的关系。
- 分组工作记忆与个人记忆、项目记忆文件、云端记忆的关系（官方没有说明，「全局记忆不迁」「云端记忆跟账号走」都来自社区实测）；云电脑任务能否用到本地记忆。
- 本地记忆在多台电脑之间持续同步的官方方案。

## 主要资料

- 官方：[帮助：记忆]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-memory" >}})（个人记忆机制）、[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})（项目上下文、资料库、转交）、[帮助：Buddy One 功能]({{< relref "/docs/workbuddy/sources/official/2026-11-11-help-buddy-one-features" >}})、[帮助：Buddy One 积分]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-buddy-one-credits" >}})（Buddy One 跨产品检索）、[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})（云端任务跨设备）、[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})（经济模式、上下文档位、辅助任务模型）、[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})、[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})（助理单一会话）、[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})（QQ 邮箱读取范围）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（记忆功能演变、聊天记录转发、临时对话）
- 媒体：[品玩]({{< relref "/docs/workbuddy/sources/media/2026-08-14-pingwest-beyond-office" >}})（资料库作为底座）、[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})（资料库双机共用）、[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})（跨应用记忆共享的进度）、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})、[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})（企业微信数据）
- 社区：[临时对话与辅助模型]({{< relref "/docs/workbuddy/sources/community/2026-12-10-workbuddy-temporary-chat" >}})（临时对话与辅助任务模型）、[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})（自动记忆、资料库、全应用检索）、[分组与跨设备迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-grouping-cross-device-migration" >}})、[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})、[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})、[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})（分组与跨设备迁移）、[钱栈up：双机记忆库对齐]({{< relref "/docs/workbuddy/sources/community/2026-11-28-qianzhanup-cross-device-memory-sync" >}})（自建双机记忆同步）、[喻继鹏：ERP 成本还原实战]({{< relref "/docs/workbuddy/sources/community/2026-11-30-yujipeng-erp-cost-workflow" >}})（本地知识库）、[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})（跨渠道共享会话记忆的实测）、[程序员鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})（第三方对比）
