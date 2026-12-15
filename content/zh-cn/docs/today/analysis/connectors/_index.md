---
title: "Today AI：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-08
description: >
  Today 国际站列出 55 项云集成，以办公协作、开发与健康设备为主；国内版接入飞书、钉钉、企业微信、腾讯文档和邮箱。它不碰外卖、打车、订票、购物等交易，淘宝、天猫明确不支持。团队称会一家家谈合作，并开放第三方提交集成。
---

## 概要

- 国际站集成页（2026-11-05 收集）列出 55 项云集成，标题写「50+」，另有 17 项标 Soon；每项写明能读什么、能做什么。会改变事物的操作先等用户确认。
- 国内版接入的是办公类入口：邮箱（含 163、QQ）、飞书、钉钉、企业微信、腾讯文档、腾讯会议、滴答清单、微信读书，社区文章另列金山文档、百度网盘；一位国内版用户实测连接列表有 36 个应用，微信读书连上后调不动，谷歌邮箱不支持（小易转述）。国际站把飞书、钉钉、腾讯文档仍标为 Soon，两个版本的清单不同。
- 交易类服务基本空白：多篇资料称 Today 现阶段不碰外卖、打车、订票、购物；实测中它明确不支持淘宝、天猫；有用户称挂号、缴费、订酒店、买机票「一个都进不去」。
- 微信不是能完整接入的数据源，但可以绑定微信作为对话入口（见[交互渠道]({{< relref "/docs/today/analysis/channels" >}})）。团队认为用户想代劳的多是非熟人网络的事，缺微信数据影响有限。
- 国内版的微信连接只是消息收发入口，不能读聊天记录、朋友圈、公众号、通讯录和文件（霞光AI实验室）。光锥智能称设置里能深度绑定的本土国民级应用都很少，灵光「只比 Today AI，多一个支付宝」；两者都无法调用淘宝、京东、拼多多查实时到手价。
- 生态策略是开放与谈判并行：集成页开放「List Your Integration」提交；被问到亚马逊封禁 Muse，团队称会「一家家去谈合作」。
- 齐俊元 12-06 把连接现实世界分三层：通用能力（Browser Use、Phone Use、打电话）、标准化接口（MCP、CLI）、人类通用接口（如打电话订餐厅）；他承认国内环境「不够 Agent-friendly」，有的平台「我就是不想让你操作」（[极客公园：对话齐俊元]({{< relref "/docs/today/sources/media/2026-12-07-geekpark-qi-junyuan-dialogue" >}})）。

## 国际站：55 项云集成

集成页把云集成与设备能力分开列出。云集成包括 Gmail、Google Calendar/Drive/Contacts、Microsoft 365、Slack、Discord、Notion、X、LinkedIn、Todoist、Asana、Linear、Zoom、GitHub、Figma、HubSpot、YNAB、QuickBooks，以及 WHOOP、Oura、Garmin、Fitbit 等健康设备。标为 Soon 的有 Feishu、Lark、DingTalk、WhatsApp、Reddit、Instagram、Jira、Tencent Docs、Salesforce、Stripe、Strava 等；官方称这些「已经建好但尚未对所有账户开放」，有的在测试，有的在等合作方审核（[集成页]({{< relref "/docs/today/sources/official/2026-11-05-integrations" >}})）。

11 月改版的首页把连接器写作「不断壮大」（国内版「丰富」）的生态，没有列清单；另列「社区技能」，示例为 Deep Research、HRV 分析、会议纪要（[国际版首页]({{< relref "/docs/today/sources/official/2026-11-28-homepage-intl" >}})、[国内版首页]({{< relref "/docs/today/sources/official/2026-11-28-homepage-china" >}})）。官方博客称健康集成遵循 Apple HealthKit 和 Android Health Connect 的权限，并称「社区 Skills」可让智能体装一次即继承一套工作流（[官方：What is Today]({{< relref "/docs/today/sources/official/2026-08-03-what-is-today" >}})）。资料中没有 Skills 的具体清单或使用实测。

## 国内版：办公入口为主

Founder Park 称国内版已接入邮箱（含 163、QQ 邮箱）、飞书、钉钉、腾讯文档（[Founder Park]({{< relref "/docs/today/sources/media/2026-10-01-founderpark-today-china-launch" >}})）；智能涌现称国内版上线后迅速支持飞书、钉钉、企业微信、滴答清单（[智能涌现]({{< relref "/docs/today/sources/media/2026-10-24-zhinengyongxian-today-ten-questions" >}})）。二阶变量看到的接入列表分本机、云端、其他设备三类，云端最上面是飞书、钉钉、企业微信、腾讯会议，另有 QQ 邮箱和微信读书（[二阶变量]({{< relref "/docs/today/sources/media/2026-11-06-erjiebianliang-today-hands-on" >}})）。

小易的拆解文（11-29）称国内版列表含飞书、钉钉、企业微信、腾讯文档、腾讯会议、金山文档、邮箱、微信读书和百度网盘；并转述一位国内版用户的实测：连接列表有 36 个应用，微信读书连上后「调不动」，微信、淘宝和谷歌邮箱都不支持。作者据此指出海外版靠 Gmail 约采访，国内版却接不了 Gmail，两版能接的应用不同；投资方里有腾讯和蚂蚁，但微信和淘宝都没有向它开放（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})，用户未点名）。鲸选AI 12-04 的同题实测称 Today AI 接入的插件「没有那么多」，但接入了 Notion、Slack 等海外应用（[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})）。

团队称接入其他连接器暂未遇到明显阻碍，MCP、对 Agent 友好的服务商和 Phone Use 都可能打通生态；关于微信，团队认为用户想让 Agent 代劳的多是非熟人网络的琐事，微信沉淀的是熟人社交，所以没有微信数据也乐观（[智能涌现]({{< relref "/docs/today/sources/media/2026-10-24-zhinengyongxian-today-ten-questions" >}})）。

## 交易类服务的空白

- 产品笔记称 Today 现阶段不碰点外卖、打车、盯低价、订票、购物，作者认为国内交易被大厂生态封闭，不碰是聪明的选择（[产品笔记]({{< relref "/docs/today/sources/community/2026-10-22-chanpinbiji-today-funding" >}})）；Founder Park 也称目前不太涉及购物、代下单（[Founder Park]({{< relref "/docs/today/sources/media/2026-10-01-founderpark-today-china-launch" >}})）。
- 二阶变量让 Today 推荐手账，它明确不支持淘宝和天猫，转而搜索当当、孔网、京东和海外文具商（[二阶变量]({{< relref "/docs/today/sources/media/2026-11-06-erjiebianliang-today-hands-on" >}})）。
- AIX财经称一位 Today 用户让 Agent 挂号、缴费、订酒店、买机票，「一个都进不去」（[AIX财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})）。

二阶变量据此称 Today 更像信息助手，是「无法执行和跑腿的秘书」（[二阶变量]({{< relref "/docs/today/sources/media/2026-11-06-erjiebianliang-today-hands-on" >}})）。这一判断与品玩（确认后发出邮件）、极客公园（汉化游戏 mod）中的执行实测不完全一致，差别在于交易与第三方平台操作，而不是一般的执行能力。

极客公园、黑咖啡、鸿煊等文章都认为，国内生活服务集中在微信、淘宝、美团、支付宝等超级 App 里，接口要一家家打通（[极客公园]({{< relref "/docs/today/sources/media/2026-10-08-geekpark-today-ten-days" >}})、[黑咖啡]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})、[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})）。

11 月的同题实测（[光锥智能实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[霞光AI实验室实测]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）：

- 光锥智能让 Today 和灵光比价，两者都只能搜网页；Today 搜索范围更广（还含苏宁易购、唯品会、索尼官方商城），但抓到的多是帖子里的过时价格。作者认为差距「不在底层的基座模型聪明程度」，而在谁能合法地多推开几扇门；豆包手机的拒绝名单列了 155 款 App，同样的墙挡在 Today 和灵光面前。
- 霞光AI实验室称 Today 的应用连接按安卓、iOS、Mac、Windows、Linux 分类，Zoom 等海外应用也能接，比灵光丰富；但「应用连接越多，不代表用户真正用得越多」。

Today 产品经理 Suki 称微信不能垄断一个人工作和生活的全部信息，Today 不少用户已授权飞书、健康、日历等数据（[智能涌现：中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})）。K姐研究社演示用 Gmail 筛出最近 30 天的订阅、续费、试用到期邮件，按紧迫度排序同步为待办；退订促销邮件要再次授权才执行（[K姐研究社]({{< relref "/docs/today/sources/community/2026-09-30-kjie-today-hands-on" >}})）。

## 授权与开放策略

集成页称权限按来源授予，可以只连日历、之后再加邮件；断开某来源即移除访问权限；任何会改变事物的操作都先等用户确认；第三方可通过「List Your Integration」提交集成，会被审核用户价值、权限和数据安全（[集成页]({{< relref "/docs/today/sources/official/2026-11-05-integrations" >}})）。官方定义文建议权限分阶段给（[官方定义文]({{< relref "/docs/today/sources/official/2026-08-04-what-is-ai-personal-agent" >}})）。

浏览器路径没有按来源授权这一层。Today 有两种浏览器：首页称云端电脑「可以打开浏览器」（[国内版首页]({{< relref "/docs/today/sources/official/2026-11-28-homepage-china" >}})），中国版 Chrome 插件则让 Today 在用户自己已登录的网站里读取页面、点击、输入和填写表单（[Chrome 插件（中国版）]({{< relref "/docs/today/sources/official/2026-10-15-chrome-extension-china" >}})）。插件商店页写到的控制只有两种：在任务里说明做到哪一步为止，例如「把这张报名表填好，先不要提交。」；以及在插件里退出登录、在 Chrome 中停用或移除插件来断开（同上）。截至 12-08 的资料里，没有网站允许或屏蔽列表、访问网站前的询问设置或按网站设只读；集成页说会改变事物的操作先等确认，但没有说明是否覆盖浏览器操作。对照其他产品，Dots 的管理员可以按域名放行或屏蔽，Grok Bot 有网络控制和管站内操作的 Auto-review 规则，Muse 有网页访问的询问档与按网站放行（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})、[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})、[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。推断：在任务里写「先不要提交」是聊天指令层面的限制，新加坡三机构的提示正提醒不要只靠这类指令约束智能体（[新加坡三机构提示原文]({{< relref "/docs/industry/sources/media/2026-11-06-csa-govtech-imda-personal-ai-agents-advisory" >}})）；插件走的是用户本人的登录状态，浏览器能做什么就等于这些账号能做什么。

晚点访谈中，被问到亚马逊封禁 Muse，受访者称会尽最大努力一家家谈合作，生态不是一成不变的（[晚点]({{< relref "/docs/today/sources/media/2026-10-16-latepost-today-ai-interview" >}})）。产品笔记作者推断，腾讯、蚂蚁在投资人之列，可能为后续开放合作提供可能（[产品笔记]({{< relref "/docs/today/sources/community/2026-10-22-chanpinbiji-today-funding" >}})）。小易的拆解文则认为，超级 App 不开放时独立 Agent 在国内能做深的「只剩办公室里的那部分工作」（[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})）；王安江认为 Today 的执行能力很大程度上取决于平台的开放程度，因此在自己的评估中把它的「执行」一项标为「待验证」（[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})）。

## 三层连接方式与「不够 Agent-friendly」（2026-12-06）

齐俊元在极客公园创新大会上讲了 Today 怎么连接国内的服务（[极客公园：对话齐俊元]({{< relref "/docs/today/sources/media/2026-12-07-geekpark-qi-junyuan-dialogue" >}})）：

| 层 | 例子 | 特点 |
| --- | --- | --- |
| 通用能力 | Browser Use、Phone Use、打电话 | 效率不一定高，泛化性足够好 |
| 标准化接口 | MCP、CLI | 性能更好，需要合理的商业结构 |
| 人类通用接口 | 打电话订餐厅 | 移动互联网之前就存在的办事方式 |

他认为国内很多公司已经数字化，但软件老旧，没有包装成智能体能用的接口，「这里有一个庞大的、社会级别的 FDE 式的工作」（同上）。阻力不只在技术：平台知道智能体操作软件能解决用户的问题，但「我就是不想让你操作」（同上）。Execution Harness 一侧，他称可调度「十几个、二十几个甚至上百个连接器」（同上）。

推断：打电话被同时列为通用能力和人类通用接口，是 Today 绕开平台不开放的一条路，这与本页「交易类服务的空白」一节的处境对应。

## 资料缺口

- 国内版完整的连接器清单与读写范围；国际站与国内版的差异对照。
- 社区 Skills 的数量、来源与审核（11 月首页只给了三个示例）。
- 连接器失效（授权过期、接口变化）的处理方式。
- 浏览器路径（云端浏览器与 Chrome 插件）有没有网站层面的设置，以及操作前确认是否覆盖浏览器操作。
- 与腾讯、蚂蚁等投资方是否有生态合作。

## 主要资料

- 官方：[集成页]({{< relref "/docs/today/sources/official/2026-11-05-integrations" >}})（云集成清单、授权与开放）；[What is Today]({{< relref "/docs/today/sources/official/2026-08-03-what-is-today" >}})、[官方定义文]({{< relref "/docs/today/sources/official/2026-08-04-what-is-ai-personal-agent" >}})。
- 媒体：[Founder Park]({{< relref "/docs/today/sources/media/2026-10-01-founderpark-today-china-launch" >}})、[智能涌现]({{< relref "/docs/today/sources/media/2026-10-24-zhinengyongxian-today-ten-questions" >}})、[二阶变量]({{< relref "/docs/today/sources/media/2026-11-06-erjiebianliang-today-hands-on" >}})（国内版清单、交易空白）；[晚点]({{< relref "/docs/today/sources/media/2026-10-16-latepost-today-ai-interview" >}})（谈合作）；[AIX财经]({{< relref "/docs/industry/sources/media/2026-11-05-aixcaijing-consensus-or-bubble" >}})（用户反馈）；[极客公园]({{< relref "/docs/today/sources/media/2026-10-08-geekpark-today-ten-days" >}})。
- 媒体（11 月）：[光锥智能实测]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})（比价、本土应用绑定）；[霞光AI实验室实测]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})（微信只做入口、连接分类）；[智能涌现：中国版 Muse 有多远]({{< relref "/docs/industry/sources/media/2026-11-01-china-muse-how-far-163" >}})（Suki）。
- 官方（11 月）：[国际版首页]({{< relref "/docs/today/sources/official/2026-11-28-homepage-intl" >}})、[国内版首页]({{< relref "/docs/today/sources/official/2026-11-28-homepage-china" >}})（社区技能）。
- 社区：[K姐研究社]({{< relref "/docs/today/sources/community/2026-09-30-kjie-today-hands-on" >}})（Gmail 筛查）；[产品笔记]({{< relref "/docs/today/sources/community/2026-10-22-chanpinbiji-today-funding" >}})；[黑咖啡]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})、[鸿煊]({{< relref "/docs/industry/sources/community/2026-11-06-hongxuan-what-is-new" >}})（国内生态围墙）。
- 社区（12 月）：[小易：拆解中美各家 PA]({{< relref "/docs/industry/sources/community/2026-11-29-china-us-personal-agents-teardown" >}})（国内版 36 项清单与不支持的应用，转述）；[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})（海外应用）；[王安江：读懂 Personal Agent]({{< relref "/docs/industry/sources/community/2026-12-05-personal-agent-valuation-ccte" >}})（执行「待验证」）。
- 媒体（12 月）：[极客公园：对话齐俊元]({{< relref "/docs/today/sources/media/2026-12-07-geekpark-qi-junyuan-dialogue" >}})（三层连接方式、FDE 式工作、平台阻力）。
