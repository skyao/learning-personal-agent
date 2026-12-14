---
title: "蚂蚁灵光 资料分析和总结"
linkTitle: "分析总结"
weight: 20
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-12
description: >
  灵光 2.0 是蚂蚁集团 2026-10-27 在原灵光 App 上重构推出的个人 AI 助理，定位「能管事」：以「事项」为单元在云端持续盯价、汇总、提醒，个人数据以支付宝账单为核心，被多家媒体称为国内大厂首个 Personal Agent；分析覆盖截至 2026-12-12 收集的 37 篇灵光资料和 15 篇涉及灵光的行业资料。
---

## 概要

- 灵光 2.0 不是新产品，而是把 2025 年 11 月上线的灵光 App（以一句话生成闪应用为主打）重构成个人助理。1.0 下载起量快，但 2026 年 3 月三日留存约 21%、跌出月活前十。2.0 的交互单元从「对话」改为「事项」（内部称 THREAD），官方口号是从「任务执行者」走向「事务管理者」。
- 核心是「帮我管」：每件事是一个持续的线程，灵光在云端按自己排定的频率盯价格、汇总消息、在节点提醒。实测中这部分评价最好；团队的路线是「先读、再盯、最后才办」，托管目前多停留在盯着和提醒。（[持续执行]({{< relref "/docs/lingguang/analysis/continuous-execution" >}})、[运行环境]({{< relref "/docs/lingguang/analysis/runtime" >}})）
- 调度层是推倒开源方案后自研的 Agent Runtime；「独立云主机」指任务与数据隔离，不等于每人独占一台服务器。部分动作走手机本机（短信、闹钟、快捷指令）。（[运行环境]({{< relref "/docs/lingguang/analysis/runtime" >}})）
- 个人数据以支付宝账单为核心。账单只有扣款流水，实测中出现自动续费一漏一误、把出差判为休闲。CTO 林怿把记忆分为长期偏好、事实、临时事项三类，承认自动总结会「总结过度」。（[记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}})）
- 连接从 11 月初的 40 项增至 12-03 的 63 项、12-08 的 79 项，新增微信 ClawBot、QQ 机器人等消息渠道和大量腾讯系、知识管理类服务。12-08 起可在对话中唤起支付宝内的商家小程序（首批 16 项），12-09 接入支付宝 AI付，官方称首批瑞幸、肯德基等五家商家可在对话内下单并支付；这两项都是官方消息经媒体刊发，尚无独立实测。在此之前的实测都是「读多写少」：付款只能跳转，发消息要确认或被拦截，淘宝、阿里邮箱接不上，微信、抖音、美团等未开放授权；除付款外，这些限制在新资料中没有变化。（[连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})、[交互渠道]({{< relref "/docs/lingguang/analysis/channels" >}})）
- 安全以 APASS 为中心，凭证与智能体分离，动作分级，支付都由用户确认（12-09 接入 AI付 后，官方称首次使用须授权，支付时须刷脸、指纹或密码核验）；发布前做过红蓝攻防演练。没有提示注入防护的具体机制和安全事件的资料。（[安全]({{< relref "/docs/lingguang/analysis/security" >}})）
- 模型底座是蚂蚁自研的百灵，两支团队「强耦合」；具体型号未公开，灵光负责人认为瓶颈在环境与供给而不在模型。（[模型]({{< relref "/docs/lingguang/analysis/models" >}})）
- 免费、全量开放、不需要邀请码，只在中国提供。核心指标是「托管量」：上线一周 116 万项，11-11 累计超 300 万项（厂商自报）；2000 万用户是「灵光系列累计」。商业模式未定，团队看好服务分发与交易转化。12-08 据《科创板日报》，蚂蚁整合灵光与阿宝的产研团队，成立新的灵光团队，由蔡伟负责（[IT之家：整合阿宝团队]({{< relref "/docs/lingguang/sources/media/2026-12-08-ithome-ant-lingguang-abao-merger" >}})；[开放与价格]({{< relref "/docs/lingguang/analysis/access-pricing" >}})、[商业与规模]({{< relref "/docs/lingguang/analysis/business" >}})）
- 评测者的共同判断仍是「有管事的意图，还没有办事的工具」。12 月鲸选AI 的五款国内产品同题实测补充了账单梳理、云包场推送、带图表的健康报告等做得到的案例，也记录了买咖啡卡在填密钥、比价只能按网页预估。12-12 科技新知与字节小豆的三轮同题实测称两者能力边界不同：灵光在账单、行程提醒这类要接真实服务的事务上更能落地，订房购票仍不代付；小豆的内容与主动建议更丰富。最长的实测是一周，没有完成率和一个月以上的长期数据。（[实际效果与可靠性]({{< relref "/docs/lingguang/analysis/reliability" >}})）

## 定位

官方发布稿称，灵光已从多模态 AI 助手升级为主动式个人智能体，实现从「任务执行者」向「任务管理者」的转变（[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})）；11 月的官方消息改写为「事务管理者」（[雷峰网：六项连接器]({{< relref "/docs/lingguang/sources/media/2026-11-12-leiphone-six-connectors" >}})）。App Store 简介称它是「能管事的个人助理」，口号由「让复杂，变简单」改为「平凡日子里的小目标，交个灵光就好」（[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})、[三哥：1.0 与 2.0]({{< relref "/docs/lingguang/sources/community/2026-10-13-chanpinbiji-1-0-vs-2-0" >}})）。CTO 林怿称 2.0 面向普通消费者，「希望把强大的能力做成普通人也能使用的产品」（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。

2.0 是在原 App 上的重构：「对话」tab 改名「灵光」，去掉打电话和开眼两个 tab，新增「我的生活」和「个人」，应用生成和灵光圈仍保留但权重降低（[三哥：1.0 与 2.0]({{< relref "/docs/lingguang/sources/community/2026-10-13-chanpinbiji-1-0-vs-2-0" >}})）。银杏科技称发布半个月后，社交媒体上用户谈得最多的仍是手搓低代码应用（[银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}})）。

在蚂蚁的 AI 布局中，阿福做健康，阿宝依托支付宝服务大众日常需求，灵光负责前沿探索（[36氪]({{< relref "/docs/lingguang/sources/media/2026-10-27-36kr-lingguang-2-china-muse" >}})、[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})）。韩歆毅称「灵光是一个尝试的逻辑，而阿福是一个必须要赢的逻辑」（[银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}})）；有媒体认为灵光与 2026 年 6 月起在支付宝内邀测的阿宝定位重叠，灵光可能是阿宝的「前哨实验室」（[银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}})）。

12-08，据 IT之家转引《科创板日报》，蚂蚁整合灵光、阿宝产研团队，成立新的灵光团队，「以更集中地投入个人智能体产品创新」，由灵光负责人蔡伟负责（[IT之家：整合阿宝团队]({{< relref "/docs/lingguang/sources/media/2026-12-08-ithome-ant-lingguang-abao-merger" >}})）。两个产品此后是否合并、阿宝是否继续在支付宝内单独存在，报道没有说。

与其他跟踪产品及国内同类产品相比，资料中的主要差异是：

| 对比对象 | 差异 | 资料 |
| --- | --- | --- |
| Meta Muse | 智东西称灵光形式上是「中国版」Muse，内容上是「中国化」Muse：Muse 靠邮箱等开放通道和云端浏览器，灵光须接入支付宝、钉钉、飞书、米家等本土服务。APPSO 称 Muse 是「跑腿型」，灵光是「管事型」 | [智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})、[APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}}) |
| Today | 光锥智能称 Today AI 先画像再服务，更像 Muse 的复刻，灵光是「克制的管家」，授权更少、跨任务记忆更弱；霞光AI实验室称灵光是「工具型」，Today AI 是「工具 + 陪伴型」，后者有微信入口和每日简报；鲸选AI 12-04 的同题实测称灵光提问偏生活、属「管家型」，Today AI 只问工作、偏个人助理，但 Today 的早晚报是主动的，灵光的日报要用户设置 | [光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})、[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| OpenAI Dots | 华尔街见闻称 dots 的上下文来自 Codex（工作侧），灵光离生活侧的上下文（支付宝账单、会员、出行）最近 | [华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}}) |
| 千问 Go（未跟踪） | 都想用自家服务承接个人事务；千问能进淘宝购物车、在 App 内点单，灵光不能；比价时千问只查淘宝，灵光比对京东和淘宝 | [极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})、[生活有变量]({{< relref "/docs/industry/sources/community/2026-10-30-shenghuoyoubianliang-big-tech-defense" >}}) |
| 字节小豆、腾讯小元（未跟踪） | 11-24、11-27 才邀请制公测或内测；灵光是国内大厂中最早全量开放的 | [新浪财经：中国时间]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}}) |
| 字节小豆（未跟踪），同题实测 | 科技新知 12-12 用同一指令测跨年计划、短途游、自动续费三项任务，称两者「不是谁全面碾压」：灵光背靠支付宝，账单这类事务能直接落地；小豆背靠抖音内容生态，内容与主动建议更丰富，查自动续费只搭了框架、没有找到扣款 | [科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}}) |

品玩认为灵光与 Muse 的差异「未必来自 Agent 框架，而来自它站在支付宝里」（[品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}})）。林怿认为国内是几个从支付到购物闭环的超级生态，agent 在生态内打通更容易，「也许有可能」比海外更早落地（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。蔡伟则把 Personal Agent 视为服务业，认为短期看智能，中长期看供给和安全（[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})）。

36氪 10-14 认为能绕开一切的通用 Muse 在国内大概率走不通，可能落地的是超级 App 把这些能力「悄悄内化」，「支付宝里的灵光」只做「自己围墙里的管家」（[36氪：伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})）；一篇 12-02 的个人博客调研把灵光归入「生态原生」路线，优势是连接器不用配、授权链路短，劣势是「天花板由生态决定」（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。

## 时间线

| 日期 | 事件 | 资料 |
| --- | --- | --- |
| 2025-03 | 蚂蚁组建相对独立的 AGI 项目组织，何征宇负责，蔡伟任灵光产品负责人 | [数智奔流]({{< relref "/docs/lingguang/sources/media/2026-11-04-shuzhibenliu-lingguang-pa-push" >}}) |
| 2025-11-18 | 灵光 App 首次发布（App Store 记为 11-17，UTC），主打「30 秒生成闪应用」；第六天下载超 200 万 | [数智奔流]({{< relref "/docs/lingguang/sources/media/2026-11-04-shuzhibenliu-lingguang-pa-push" >}})、[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})、[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}}) |
| 2026 年初至 7 月 | 论证并酝酿 2.0：21世纪经济报道称春节到 4 月，寺二称三、四月，林怿称六七月 | [21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})、[晚点：托管量]({{< relref "/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric" >}})、[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}}) |
| 2026-03 | 新增用户三日留存 21.2%，跌出 AI 应用月活前十 | [数智奔流]({{< relref "/docs/lingguang/sources/media/2026-11-04-shuzhibenliu-lingguang-pa-push" >}})、[AI故事计划：二线厂]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}}) |
| 2026-04-20 至 04-24 | 推出 1 亿元创作者激励计划与灵光圈（数智奔流写 4-20，App Store 1.0.70 为 4-24） | [数智奔流]({{< relref "/docs/lingguang/sources/media/2026-11-04-shuzhibenliu-lingguang-pa-push" >}})、[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}}) |
| 2026-06 | 市场消息称原负责人寒洛调岗支援阿福，蚂蚁未回应 | [数智奔流]({{< relref "/docs/lingguang/sources/media/2026-11-04-shuzhibenliu-lingguang-pa-push" >}})、[银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}}) |
| 2026-10-11 | 据新浪科技报道，灵光 2.0 内测，新增「我的生活」板块；36氪 10-14 称蚂蚁「近日开启灵光2.0小范围内测」 | [36氪：伪命题]({{< relref "/docs/industry/sources/media/2026-10-14-muse-china-false-proposition" >}})、[AI新榜]({{< relref "/docs/industry/sources/media/2026-10-12-aixinbang-do-people-need" >}}) |
| 2026-10-13 | 内测并邀请部分用户公测，评测文章陆续发出 | [三哥：1.0 与 2.0]({{< relref "/docs/lingguang/sources/community/2026-10-13-chanpinbiji-1-0-vs-2-0" >}})、[特工宇宙：内测]({{< relref "/docs/lingguang/sources/community/2026-10-13-tegongyuzhou-beta-hands-on" >}}) |
| 2026-10-27 | 蚂蚁发布灵光 2.0，在原 App 内升级，全量开放 | [官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})、[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}}) |
| 2026-11-03 / 11-04 | 新增哈啰打车、麦当劳、微信读书等，外部连接器达 40 项 | [亿邦]({{< relref "/docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks" >}})、[雷峰网：300 万]({{< relref "/docs/lingguang/sources/media/2026-11-11-leiphone-3-million-tasks" >}}) |
| 2026-11-05 | 公布上线一周数据：托管超 116 万项事务、执行超 360 万次任务、用户超 2000 万 | [亿邦]({{< relref "/docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks" >}})、[财经网]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}}) |
| 2026-11-10 | 接入什么值得买 | [雷峰网：什么值得买]({{< relref "/docs/lingguang/sources/media/2026-11-10-leiphone-smzdm-connector" >}}) |
| 2026-11-11 | 公布累计托管超 300 万项、执行超 1100 万次 | [雷峰网：300 万]({{< relref "/docs/lingguang/sources/media/2026-11-11-leiphone-3-million-tasks" >}}) |
| 2026-11-12 | 新增微信 ClawBot、QQ 机器人等 6 项，连接增至 47 项 | [雷峰网：六项连接器]({{< relref "/docs/lingguang/sources/media/2026-11-12-leiphone-six-connectors" >}}) |
| 2026-11-20 前后 | 新增企业微信、腾讯文档、腾讯会议、飞常准、相册与快捷指令等 7 项，增至 54 项 | [雷峰网：54 项]({{< relref "/docs/lingguang/sources/media/2026-11-20-leiphone-seven-connectors" >}}) |
| 2026-11-23 | 晚点聊播出蔡伟访谈 | [晚点聊：蔡伟]({{< relref "/docs/lingguang/sources/media/2026-11-23-latetalk-190-caiwei" >}}) |
| 2026-12-03 | 新增 Steam、Notion、同花顺、高德、携程、知乎等 9 项，增至 63 项 | [AIbase：63 项]({{< relref "/docs/lingguang/sources/media/2026-12-03-aibase-lingguang-63-connectors" >}})、[新浪新闻：63 项]({{< relref "/docs/lingguang/sources/media/2026-12-03-sina-lingguang-63-connectors" >}}) |
| 2026-12-08 | 上线小程序直连，首批瑞幸、肯德基等 16 项支付宝商家小程序；外部连接器累计 79 项 | [中金在线：小程序直连]({{< relref "/docs/lingguang/sources/media/2026-12-08-lingguang-miniprogram-direct-access" >}}) |
| 2026-12-08 | 据《科创板日报》，蚂蚁整合灵光、阿宝产研团队，成立新的灵光团队，蔡伟负责 | [IT之家：整合阿宝团队]({{< relref "/docs/lingguang/sources/media/2026-12-08-ithome-ant-lingguang-abao-merger" >}}) |
| 2026-12-09 | 接入支付宝 AI付，首批瑞幸、肯德基、星巴克、乐乐茶、蜜雪冰城 | [IT之家：接入 AI付]({{< relref "/docs/lingguang/sources/media/2026-12-09-ithome-lingguang-alipay-ai-pay" >}}) |

## 整体架构

用户在灵光 App（iOS、Android）或 LingGuang.com 上与它对话；11-12 起也可以通过微信 ClawBot、QQ 机器人派任务（[交互渠道]({{< relref "/docs/lingguang/analysis/channels" >}})）。交代一件事后，灵光在「我的生活」中生成一张事务卡片，对应一个持续的线程，记下目标、条件和进展（[记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}})）。自研的 Agent Runtime 在云端调度这些事项：何时检查、何时唤醒、调用什么工具，环境里有浏览器，可安装 Skill 和命令行工具；读短信、设闹钟等动作在手机本机完成（[运行环境]({{< relref "/docs/lingguang/analysis/runtime" >}})）。有变化或到节点时，灵光通过 App 通知提醒，默认不走系统推送（[持续执行]({{< relref "/docs/lingguang/analysis/continuous-execution" >}})）。

数据和服务的主干是支付宝的账单、会员与出行服务，外围通过授权、MCP、CLI、Skill 和支付宝小程序直连接入外部服务，官方称截至 12-08 累计 79 项（[连接器]({{< relref "/docs/lingguang/analysis/connectors" >}})）。模型底座是蚂蚁百灵（[模型]({{< relref "/docs/lingguang/analysis/models" >}})）。账号与授权凭证由 APASS 托管，动作分级，转账、对外发消息交还用户确认或完成；付款此前只能跳转，12-09 起官方称经 AI付 在对话内由用户确认并核验身份（[安全]({{< relref "/docs/lingguang/analysis/security" >}})）。个人用户免费使用，商业模式未定（[开放与价格]({{< relref "/docs/lingguang/analysis/access-pricing" >}})、[商业与规模]({{< relref "/docs/lingguang/analysis/business" >}})）。

## 主题分析

| 主题 | 要点 |
| --- | --- |
| [运行环境]({{< relref "/docs/lingguang/analysis/runtime" >}}) | 云端「独立云主机」（任务与数据隔离、资源池调度）加手机本机能力；自研 Agent Runtime，以事项（THREAD）为单元；规格、额度未公布 |
| [记忆与上下文]({{< relref "/docs/lingguang/analysis/memory" >}}) | 记忆以事务为单位，事务内延续性好、跨事务画像弱；林怿的三类记忆；账单只有扣款流水，出现漏检和误判；查看、删除方式没有资料 |
| [持续执行]({{< relref "/docs/lingguang/analysis/continuous-execution" >}}) | 盯价、定时汇总、节点提醒，频率常由灵光自定；「先读、再盯、后办」，主动提醒只做到第一层加少量第二层；没有长期数据 |
| [连接器]({{< relref "/docs/lingguang/analysis/connectors" >}}) | 40 项增至 79 项（12-08），跨出蚂蚁阿里生态；12-08 小程序直连、12-09 接入 AI付，官方称可在对话内下单支付，尚无实测；MCP、A2A、Browser Use 的取舍；淘宝、微信、美团等仍不通 |
| [交互渠道]({{< relref "/docs/lingguang/analysis/channels" >}}) | App 与网页为主，提醒默认在 App 内；11-12 起可在微信、QQ 里派任务，尚无实测；没有自己的号码或邮箱 |
| 设备 | 资料不足，不单独成页。终端以手机为主（iOS 15.0 及以上），网页版次之；11-20 起可通过快捷指令修改壁纸、备忘录；智能家居、汽车、手表、体脂秤通过连接器接入；林怿把耳机、车机、眼镜视为 3.0 的方向；没有专用硬件。鲸选AI 实测中灵光读取手机「健康」App 同步的 Apple Watch 数据，生成带可点击图表的健康报告（[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})、[雷峰网：54 项]({{< relref "/docs/lingguang/sources/media/2026-11-20-leiphone-seven-connectors" >}})、[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})、[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})） |
| [模型]({{< relref "/docs/lingguang/analysis/models" >}}) | 百灵是模型底座，团队强耦合训练；具体型号与路由未公开；负责人认为模型不是瓶颈 |
| [安全]({{< relref "/docs/lingguang/analysis/security" >}}) | APASS 托管凭证，动作分级，支付都由用户确认，AI付 要求刷脸、指纹或密码核验；发布前红蓝攻防；没有注入防护细节与安全事件资料 |
| 隐私 | 资料不足，不单独成页。官方只称 APASS 把隐私保护嵌入执行过程、授权可随时撤销；光锥智能称灵光授权比 Today AI 克制；林怿认为广告会损害用户信任。是否用于训练、保存期限、导出删除、群聊中他人信息的处理都没有资料（[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})、[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})） |
| [开放与价格]({{< relref "/docs/lingguang/analysis/access-pricing" >}}) | 10-27 全量开放、不用邀请码，只在中国；免费、零积分零会员；收费计划未公布 |
| [商业与规模]({{< relref "/docs/lingguang/analysis/business" >}}) | 托管量为核心指标，11-11 累计超 300 万项；2000 万为系列累计用户；1.0 留存约 21%；内部定位「尝试的逻辑」，与阿宝重叠，12-08 两支产研团队合并为新的灵光团队 |
| [实际效果与可靠性]({{< relref "/docs/lingguang/analysis/reliability" >}}) | 看和盯做得好，办做不到；小豆同题实测称两者能力边界不同；新实测记录多处错误；负责人承认长程任务不保证成功；没有完成率与长期数据 |

## 资料缺口

- 官方一手资料仍很少：只有发布稿和 App Store 页，11 月的连接器与运营数据都是官方消息经雷峰网、新浪新闻刊发，12 月的小程序直连与 AI付 同样经中金在线、IT之家刊发，原文不在库中。缺帮助文档、隐私政策、《灵光用户服务协议》原文、APASS 的技术说明。
- 运营数据的口径：2000 万用户的官方口径，2.0 的活跃与留存数值，「事务」「任务」的定义，托管事务中仍在活跃的比例。
- 底层模型的具体型号与路由；晚点聊 190 期访谈正文（库中只有时间轴与附录）。
- 收费计划与 App 内购买内容；是否引入交易佣金；单用户成本。
- 79 项连接的完整清单与读写范围（63 项之后新增的是否就是首批 16 项小程序）；11 月以来新增连接（微信 ClawBot、QQ 机器人、Notion 等）、小程序直连与 AI付 的独立实测。
- 12-08 团队整合后，灵光与阿宝两个产品的关系。
- 发布一个月以上的长期使用记录；用户自己的实测（`exploration/` 为空）。
- 隐私与数据处理：训练用途、保存期限、断开授权后的数据处理、群聊中他人信息。
