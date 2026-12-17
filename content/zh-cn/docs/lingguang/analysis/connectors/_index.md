---
title: "蚂蚁灵光：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-12
description: >
  灵光 2.0 内置支付宝账单、会员、出行服务，另通过授权、MCP、CLI、Skill 连接外部服务，数量从 11 月初的 40 项增至 12-03 的 63 项、12-08 的 79 项，新增微信 ClawBot、QQ 机器人、企业微信、Notion、Steam 与 16 项支付宝商家小程序等；12-09 接入支付宝 AI付，官方称首批商家可在对话内下单并支付，尚无独立实测。此前的实测中「读」普遍可用，「写」和付款多数做不到：发消息要确认或被拦截、付款只能跳转、淘宝进不去，微信、抖音、美团等仍未开放授权。CTO 林怿称瓶颈在利益而不只在技术。
---

## 概要

- 官方称灵光 2.0 内置支付宝账单、会员与出行服务，可连接邮箱、钉钉、飞书、米家，并在开放环境中调用 MCP 与 CLI。外部连接从 11 月初的 40 项起，11-12 增至 47 项、11-20 增至 54 项、12-03 增至 63 项、12-08 增至 79 项（均据官方消息经媒体刊发）。
- 12 月的两步把连接推向交易：12-08 上线小程序直连，可在对话中唤起支付宝内的第三方商家小程序，首批瑞幸、肯德基、星巴克、蜜雪冰城等 16 项；12-09 接入支付宝 AI付，官方称首批瑞幸、肯德基、星巴克、乐乐茶、蜜雪冰城可在同一对话中完成查找、下单和支付，支付前由用户确认并核验身份。此前各家实测中付款只能跳转的限制，在官方说法里已对这几家商家解除；资料中还没有独立实测，12-12 的实测中订房、购票仍要用户自己付款。
- 新增的连接跨出了蚂蚁与阿里：腾讯的微信 ClawBot、QQ 机器人、企业微信、腾讯文档、腾讯会议，字节的飞书，小米的米家，以及 Notion、Steam、同花顺、高德、携程、知乎等。
- 接入方式混杂：扫码授权、授权链接、邮箱授权码、官方 MCP、GitHub 上的 Skill。CTO 林怿的原则是：商家开放 MCP 就用 MCP，涉及业务逻辑的查询更适合 A2A（智能体对智能体），不愿开放的平台不硬用 Browser Use。
- 「看」和「盯」做得到，「办」做不到：读账单、群聊、网盘、设备状态基本可用；发消息要确认或被拦截，转账没有权限，点咖啡只能跳转支付宝、还要自己去取（均为 12-09 之前的实测）。
- 生态墙仍是主要限制：蚂蚁与阿里在数据和接口上合规隔离，淘宝购物车、阿里邮箱、淘宝闪购接不上；微信、抖音、小红书、美团等基本未开放授权。数量增长没有改变「读多写少」的格局。

## 从 40 项到 63 项

官方发布稿列出的范围是：内置支付宝账单、会员、出行服务，以及邮箱、钉钉、飞书、米家；开放环境中支持调用 MCP 与 CLI 等工具（[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})）。App Store 简介另提到滴滴出行和智能硬件（[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})）。智东西与新眸补充了车生活（停车、加油、充电）、QQ 邮箱、滴滴、百度网盘，并称开放能力可延伸到理想、蔚来、小鹏、华为汽车、运动手环、体脂秤和 12306，用户也可以自行添加公开 MCP（[智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})、[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})）。APPSO 列出的支付宝内置服务还包括信用卡、花呗、借呗、车生活（[APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}})）。

发布后的扩容（官方消息，经雷峰网、新浪新闻刊发；官方原文资料库中没有）：

| 日期 | 新增 | 累计 | 资料 |
| --- | --- | --- | --- |
| 11-03 / 11-04 | 哈啰打车、麦当劳、微信读书等 | 40（11-11 稿称截至 11-03「40余项」） | [亿邦]({{< relref "/docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks" >}})、[雷峰网：300 万]({{< relref "/docs/lingguang/sources/media/2026-11-11-leiphone-3-million-tasks" >}}) |
| 11-10 | 什么值得买：对比商品、监控好价，降价时主动推送 | 41（稿称「此前」40 个） | [雷峰网：什么值得买]({{< relref "/docs/lingguang/sources/media/2026-11-10-leiphone-smzdm-connector" >}}) |
| 11-12 | 微信 ClawBot、QQ 机器人、瑞幸咖啡、有道云笔记、滴答清单、腾讯新闻 | 47 | [雷峰网：六项连接器]({{< relref "/docs/lingguang/sources/media/2026-11-12-leiphone-six-connectors" >}}) |
| 11-20 前后 | 企业微信、腾讯文档、腾讯会议、飞常准等 7 项；另有相册连接，通过快捷指令修改壁纸、备忘录 | 54 | [雷峰网：54 项]({{< relref "/docs/lingguang/sources/media/2026-11-20-leiphone-seven-connectors" >}}) |
| 12-03 | Steam、Notion、同花顺、高德、携程、知乎、金谷园饺子等 9 项 | 63 | [AIbase：63 项]({{< relref "/docs/lingguang/sources/media/2026-12-03-aibase-lingguang-63-connectors" >}})、[新浪新闻：63 项]({{< relref "/docs/lingguang/sources/media/2026-12-03-sina-lingguang-63-connectors" >}}) |
| 12-08 | 小程序直连：首批瑞幸、肯德基、星巴克、蜜雪冰城等 16 项支付宝商家小程序 | 79 | [中金在线：小程序直连]({{< relref "/docs/lingguang/sources/media/2026-12-08-lingguang-miniprogram-direct-access" >}}) |
| 12-09 | 支付宝 AI付（见下文「小程序直连与 AI付」） | 79（「包括支付宝在内」） | [IT之家：接入 AI付]({{< relref "/docs/lingguang/sources/media/2026-12-09-ithome-lingguang-alipay-ai-pay" >}}) |

几点口径说明：11-20 稿正文只说「近日」，7 项中只点名了 4 个服务加相册与快捷指令；12-03 稿 9 项只点名 7 个；三次累计数前后自洽（40+1+6=47，+7=54，+9=63）。12-08 稿只说累计「增至79项」，没有列出 63 项之后新增了什么；推断：首批小程序恰为 16 项（63+16=79），79 项可能把它们逐个计入，原稿没有写明。12-08 稿另称此前已「打通支付宝账单、会员、理财等14项原生服务」（账单、出行、会员权益、芝麻信用、生活缴费、理财、快递等），这 14 项与发布稿所列的内置支付宝账单、会员、出行服务是否同一批、是否计入 79 项，也没有说明（[中金在线：小程序直连]({{< relref "/docs/lingguang/sources/media/2026-12-08-lingguang-miniprogram-direct-access" >}})）。21世纪经济报道作者实测时，App 内列有支付宝、钉钉、飞书、夸克等「25 项应用」和日历、位置、文件等「11 项系统服务」（[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})），与官方累计数的统计方式不同。11-12 的微信 ClawBot 与 QQ 机器人是消息渠道，详见[交互渠道]({{< relref "/docs/lingguang/analysis/channels" >}})。

AIbase 12-03 的报道（译自 TechWeb）列出了几项新连接的能力：Notion 可查询、搜索、阅读指定页面和数据库，也能新建、修改页面、管理数据库内容；Steam 可查看游戏库、游玩时长、好友并追踪愿望单，还可设任务在愿望单游戏打折时主动提醒；同花顺可查公司财报、设股价提醒；金谷园饺子可查门店、优惠、外卖与排队情况并在线排队取号（[AIbase：63 项]({{< relref "/docs/lingguang/sources/media/2026-12-03-aibase-lingguang-63-connectors" >}})）。这些是官方的能力描述，没有实测。

鲸选AI 12-04 的同题实测称灵光「号称可支持54项外部服务」，是五款中最多的，但「很多连接过程都特别麻烦」（[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})）；文章发表时官方累计数已是 63 项，54 项可能是作者测试时的数字。

华尔街见闻指出，54 项外部服务「分属不同阵营」：蚂蚁的支付宝，阿里的钉钉，字节的飞书，腾讯的企业微信和腾讯文档，小米的米家（[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})）。

## 小程序直连与 AI付

中金在线 12-08 的稿件（来源标注生活在线）称，用户在灵光内用语音或文字说出需求，如「帮我点杯瑞幸」，灵光调起对应服务完成商品查询、选择、下单，「支付时再由用户确认」；订机票、酒店、电影、演唱会时可唤起携程、淘票票、票星球等支付宝小程序（[中金在线：小程序直连]({{< relref "/docs/lingguang/sources/media/2026-12-08-lingguang-miniprogram-direct-access" >}})）。稿件没有写明付款是在灵光内完成，还是跳转到小程序完成。

次日 IT之家刊发的商业信息转载稿称，灵光接入支付宝「AI 付」，「用户在同一对话中即可完成点餐等服务查找、商品选择、下单和支付」：首批覆盖瑞幸、肯德基、星巴克、乐乐茶、蜜雪冰城在支付宝小程序上的支付服务，灵光生成订单、用户确认后完成支付，下单后可到对应小程序看订单状态、取餐码和出餐进度；首次使用须授权，支付时以刷脸、指纹或密码核验身份（[IT之家：接入 AI付]({{< relref "/docs/lingguang/sources/media/2026-12-09-ithome-lingguang-alipay-ai-pay" >}})）。

这改变了此前的结论：极客公园实测中灵光无法调用支付宝 AI付，点瑞幸只给出团购券的跳转链接；鲸选AI 12-04 发表的实测买瑞幸卡在填密钥（见下文）。两篇 12 月稿件都是官方消息，资料库中还没有 12-09 之后的点单实测，也不知道 AI付 何时扩展到首批五家之外。

科技新知 12-12 的同题实测（未写测试日期）中，订房和买音乐会门票时灵光仍称「购票和订房要本人支付，我这边不能代付」，只把入口备好、由用户最后点击（[科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}})）。推断：AI付 目前只覆盖首批餐饮商家的小程序支付，订票、订房这类交易仍要用户自己付款。

## 各种接入方式

AI沃茨在内测期把 15 个 App 接进灵光，接入方式各不相同（[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})）：

| 方式 | 例子 |
| --- | --- |
| 扫码授权 | 米家、百度网盘 |
| 授权链接 | 钉钉、支付宝 |
| 邮箱 IMAP/SMTP 授权码 | QQ 邮箱 |
| 官方 MCP | 滴滴（需申请 Key）、瑞幸、麦当劳、高德 |
| Skill 或 GitHub 项目 | 美团跑腿、微信读书、网易云音乐、美图、飞猪 |
| 不绑账号 | 淘宝（只查价、盯价） |

内测期的三哥称，连接应用、安装 CLI、MCP、Skill 都在对话框里告诉灵光即可（[三哥：1.0 与 2.0]({{< relref "/docs/lingguang/sources/community/2026-10-13-chanpinbiji-1-0-vs-2-0" >}})）。正式版在首页右上角有连接入口，分「应用服务」和「系统服务」（[小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}})）；小象AI 则称在 App 里「翻了半天」没找到连接阿里系应用的入口（[小象AI]({{< relref "/docs/lingguang/sources/community/2026-10-28-xiaoxiang-lingguang-2-hands-on" >}})）。

钉钉的门槛较高：个人绑定账号之外，还需要公司管理员在钉钉开放平台开通「CLI数据访问」权限；连通后体验是该次测试中较顺畅的（[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})）。
CTO 林怿在硅谷101 访谈中说明了接入方式的取舍：商家开放 MCP 就按 MCP 接入；涉及业务逻辑的查询（如「为什么额度这么低」）更适合用 A2A，由信贷业务的智能体来回答；无状态的简单查询直接用接口即可。对方不让用时硬用 Browser Use 进去「就变成对抗」；对愿意开放但没有技术能力的小商家，Browser Use 是好方式（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。

浏览器路径的控制，资料几乎没有写到。灵光有一台带浏览器的云电脑（见[运行环境]({{< relref "/docs/lingguang/analysis/runtime" >}})），但截至 12-12 的资料里，没有网站允许或屏蔽列表、访问网站前的询问设置或按网站设只读，也没有说明用户能否观看或接管云端浏览器。能看到的约束是动作一层的：林怿称对指令和执行动作分级、不同等级触发不同权限，实测中发消息、付款等最后一步交回用户确认（见[安全]({{< relref "/docs/lingguang/analysis/security" >}})）；以及上面林怿说的公司取向，不愿开放的平台不硬用 Browser Use 去闯。对照其他产品，Dots 的管理员可以按域名放行或屏蔽，Grok Bot 有网络控制和管站内操作的 Auto-review 规则，Muse 有网页访问的询问档与按网站放行（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})、[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})、[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。推断：灵光的主路径是支付宝内置能力、授权连接和小程序直连，浏览器只是兜底，所以缺少浏览器设置的影响比 Instinct 这类以浏览器为主的产品小；去不去某个网站，目前更多是蚂蚁自己的取舍，而不是交给用户的设置。

新一轮实测中的接入体验：霞光AI实验室想连微博做超话签到，发现不能直接授权，还要开发者认证、服务开通等步骤（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）；银杏科技把米家空气净化器接进灵光时，灵光在社区找到开源接入方案，自建通道生成可用米家 App 扫描的二维码，两次后连上；TCL 设备需走涂鸦生态的官方 MCP，海尔需要的插件已久未更新（[银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}})）。

## 读得到，写不进去

| 动作 | 结果 | 资料 |
| --- | --- | --- |
| 支付宝账单梳理、找自动续费 | 可以；看不到签约状态 | [极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})、[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}}) |
| 读钉钉群聊与通讯录、飞书新建云文档 | 可以 | [极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}}) |
| 钉钉发群消息、飞书回复联系人 | 点了「确认发送」仍失败，灵光自述是执行环境的安全策略拦截 | [极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}}) |
| 亲情号转账 | 提示没有执行转账的权限 | [AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}}) |
| 点瑞幸咖啡 | 无法调用支付宝 AI付，只给出跳转支付宝团购券的链接 | [极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}}) |
| 读淘宝购物车 | 云端网页版被风控拦截；千问可以直接列出 | [极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}}) |
| 查医保余额 | 未接入 | [AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}}) |
| 米家扫拖机器人「打扫客厅」 | 只能看状态（蓝牙通道） | [AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}}) |
| 米家空调、小米汽车 | 可远程调温、开关车窗 | [AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}}) |
| 米家自动化 | 只能教用户在米家 App 里建 | [AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}}) |
| ETC、充电 App 订单 | 不能登录拉取，需用户给截图或金额 | [品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}}) |
| 电影、机票 | 推进到选座或给出携程链接，付款交给用户 | [Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}}) |
| 飞猪搜酒店、美团跑腿 | 返回真实套餐和预订链接；可代取号 | [AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}}) |

Z Finance（11 月 1 日）称外卖、网购、打车、淘宝跨店比价、取消订单、退货、联系客服都尚未覆盖，售后只能查快递（[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})）。其中打车在 11 月 4 日新增了哈啰打车连接器，但资料中没有新连接器的实测。AI故事计划在 11 月 5 日仍称灵光无法直接完成支付宝付款和淘宝购物（[AI故事计划：二线厂]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})）。

AI故事计划的总结是，灵光「已经能把散落在不同 App 里的信息搬到同一对话框，却还没把这些 App 变成自己的工具」（[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})）。Z Finance 认为交易能力停留在辅助决策与跳转引导，能力半径「基本仍以支付宝生态为边界」（[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})）。
新一轮资料（11-03 至 12-02）中的「写不进去」：

| 动作 | 结果 | 资料 |
| --- | --- | --- |
| 飞书回复 | 能搜消息、辅助回复，发送前仍需确认 | [霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}}) |
| 发短信 | 要在对话框里多确认一轮 | [光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}}) |
| 比价 | 不能调用淘宝、京东、拼多多的实时到手价，只搜网页，抓到的多是过时帖子 | [光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}}) |
| 淘宝购物车、阿里邮箱 | 仍接不上；比价要手动发链接 | [21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}}) |
| 点瑞幸咖啡 | 下单后仍要用户自己去取 | [21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}}) |
| 淘宝闪购店铺数据、蚂蚁森林收能量 | 用户反馈没有接口或操作权限 | [数智奔流]({{< relref "/docs/lingguang/sources/media/2026-11-04-shuzhibenliu-lingguang-pa-push" >}}) |
| 支付宝近三个月账单 | 可以：做出整体收支与分类统计；查询参数出错时没有中断，也没有反复确认 | [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| 买瑞幸咖啡 | 跳出「安全凭证储存」，要求填写密钥，作者未能下单；同题中千问GO、小微走到输密码一步 | [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| 护肤品比价 | 没连购物平台，需登录、没有底层数据，按网页预估做价格对比图，跳转链接要登录 | [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| 已连高德，查 682 路发车时间 | 拿不到实时车辆定位，只给线路现状；小微经实时公交小程序给出到站时间 | [鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}}) |
| 订房、买音乐会门票 | 备好入口，称要本人支付、不能代付 | [科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}}) |
| 查自动续费 | 读取近一年支付宝自动扣款 374 笔，列出疑似订阅待用户确认；自述只覆盖支付宝渠道，看不到微信、App Store | [科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}}) |

OFweek 在 11-11 仍把微信、京东、拼多多、滴滴、抖音列为缺席的高频应用（[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})）；霞光AI实验室称微信、抖音、小红书、美团等「基本都没有开放授权」，据此认为灵光更像工作助理而非衣食住行的管家（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）。新增的 23 项连接器中，12-04 之前的资料没有任何一项的实测。鲸选AI 12-04 发表的同题实测（未写测试日期）涉及瑞幸与高德：瑞幸 11-12 起是新增连接器，高德在内测期已有官方 MCP、12-03 列入新增，文中没有说明连接方式，无法确定测的是哪一种（[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})）。

## 相互矛盾的实测

- 米家：AI沃茨扫码后找到 18 台设备、在线 9 台（[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})）；极客公园授权成功后小米接口连续两次触发限流，设备列表拉取失败（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。账号和时间不同，可能是接口稳定性问题。
- 支付宝：AI沃茨先称个人转账付款、看账单没有通用接口，后文又称测试过程中灵光「原生打通了支付宝全生态」，能梳理三个月账单（[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})）。前后变化说明内测期接入方式在快速迭代；「打通」指读取账单，付款至今各家实测都没有做到。
- 连接范围：光锥智能称灵光设置里能深度绑定的本土国民级应用「只比 Today AI 多一个支付宝」（[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})），而霞光AI实验室、APPSO 列出的可授权应用有钉钉、飞书、邮箱、百度网盘、米家等（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})、[APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}})）。光锥的说法强调的是「国民级」超级 App，两者统计范围不同。

## 蚂蚁与阿里之间的墙

极客公园解释了淘宝失败的原因：蚂蚁与阿里是两个独立运营的主体，「数据与接口有着严格的合规隔离」；灵光与淘宝之间没有打通底层接口，而千问可以进淘宝购物车、可在 App 内完成点单（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。AI故事计划称「蚂蚁和阿里生态之间的那堵墙，还没有被拆掉」（[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})）。小象AI 说灵光「背后站着整个阿里生态」（[小象AI]({{< relref "/docs/lingguang/sources/community/2026-10-28-xiaoxiang-lingguang-2-hands-on" >}})），与上述实测不符。

比价时这道墙反而成了中立性的例子：同一问题千问只查淘宝，灵光比对京东和淘宝后建议在京东下单（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。

## 国内超级 App 对外部智能体的态度

- 新眸称豆包手机助手曾被包括微信、淘宝在内的 155 款应用拒绝接入，外部智能体在国内的核心约束从「集成」变成「授权与准入」（[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})）。极客公园称 10 月 14 日公示期结束后仍有 155 款主流 App 明确拒绝（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）；AI故事计划称微信、淘宝、支付宝、美团等明确拒绝了豆包手机助手的自动化操作（[AI故事计划：二线厂]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})）。
- 亿邦把路线分为平台型助手（自有生态闭环）和独立助手（跨生态整合），称灵光走「平台底子+跨生态连接」的中间路线（[亿邦]({{< relref "/docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks" >}})）。
- 奈势AI 的说法是「Agent 能做什么，最终取决于平台愿不愿意开门」（[奈势AI]({{< relref "/docs/industry/sources/community/2026-10-15-naishi-what-can-it-do" >}})），其例子针对 Dots，不是灵光。

蚂蚁一侧的基础设施：36氪称支付宝 5 月披露 AI 支付已支持 95% 的通用智能体框架、累计完成 3 亿笔智能体支付（[36氪]({{< relref "/docs/lingguang/sources/media/2026-10-27-36kr-lingguang-2-china-muse" >}})）；新眸的表述是「覆盖超 95% 的通用智能体场景」（[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})）。两文都是转述，口径不同。这些支付能力截至 2026-11-10 的实测中还没有向灵光开放，12-09 官方称已接入（见上文「小程序直连与 AI付」；[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。

林怿认为灵光在蚂蚁、阿里生态内协作比对外方便很多，但不会取代淘宝等平台，利益博弈会长期持续，「没有增量，就是零和博弈」（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。21世纪经济报道把淘宝、阿里邮箱、瑞幸三处打不通归因于数据权限、商业主体和利益分配的壁垒（[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})）。晚点聊节目时间轴列有「留存超预期，但被吐槽『打不透部门墙』」一节，资料页只有标题（[晚点聊：蔡伟]({{< relref "/docs/lingguang/sources/media/2026-11-23-latetalk-190-caiwei" >}})）。

推断：灵光的连接面在数量上增长很快（内测期十几个，11 月初 40 项，12-03 63 项），新增的多是腾讯系办公、知识管理、内容和出行信息类服务，偏「读」和「通知」；每个连接的写权限仍很窄。差别不在接了多少，而在支付宝 AI付、淘宝这些近在咫尺的能力是否开放给它。12-08、12-09 的两步正落在这一点上：先把支付宝内的商家小程序、再把 AI付 接给灵光；淘宝仍未打通。

## 资料缺口

- 79 项连接的完整清单，以及每项的读写范围；11-20、12-03 两批中未点名的服务；63 项到 79 项之间新增的是否就是首批 16 项小程序。
- 11 月以来新增连接器（哈啰打车、瑞幸、微信 ClawBot、Notion 等）的实测，能否完成下单和付款；瑞幸只有一篇实测（卡在填密钥），且未写测试日期。
- 小程序直连与 AI付 的独立实测：能否在灵光内完成付款，首批五家之外何时扩展，订票、订房能否支付；蚂蚁对「发消息被拦截」的官方说明。
- 是否向第三方开发者开放接入、是否有审核与分成机制；A2A 在灵光中的实际使用。
- 授权失效（如米家限流、令牌过期）时的处理和提示。
- 云端浏览器有没有网站层面的设置，用户能否观看或接管。

## 主要资料

- 官方：[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})、[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})，内置服务与连接范围。
- 媒体：[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})，权限实测与蚂蚁、阿里隔离；[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})，做得到与做不到的清单；[亿邦]({{< relref "/docs/lingguang/sources/media/2026-11-05-ebrun-lingguang-weekly-tasks" >}})，40 项连接器与路线判断；[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})、[智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})，连接范围；[品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}})，ETC 与充电订单。
- 社区：[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})，接入方式最全的实测；[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})，交易场景覆盖；[小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}})，连接入口。
- 新增（2026-12-14）：[AIbase：63 项]({{< relref "/docs/lingguang/sources/media/2026-12-03-aibase-lingguang-63-connectors" >}})，12-03 新增连接的能力细节；[中金在线：小程序直连]({{< relref "/docs/lingguang/sources/media/2026-12-08-lingguang-miniprogram-direct-access" >}})、[IT之家：接入 AI付]({{< relref "/docs/lingguang/sources/media/2026-12-09-ithome-lingguang-alipay-ai-pay" >}})，小程序直连、79 项与 AI付；[科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}})，订房购票不能代付与自动续费摸底。
- 新增（2026-12-05）：[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})，五款国内产品同题实测（账单、买咖啡、比价、高德公交）与「连接过程麻烦」的评价。
- 新增（2026-12-04）：[雷峰网：300 万]({{< relref "/docs/lingguang/sources/media/2026-11-11-leiphone-3-million-tasks" >}})、[雷峰网：什么值得买]({{< relref "/docs/lingguang/sources/media/2026-11-10-leiphone-smzdm-connector" >}})、[雷峰网：六项连接器]({{< relref "/docs/lingguang/sources/media/2026-11-12-leiphone-six-connectors" >}})、[雷峰网：54 项]({{< relref "/docs/lingguang/sources/media/2026-11-20-leiphone-seven-connectors" >}})、[新浪新闻：63 项]({{< relref "/docs/lingguang/sources/media/2026-12-03-sina-lingguang-63-connectors" >}})，连接器扩容的官方消息；[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})，林怿谈 MCP、A2A 与 Browser Use；[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})，App 内 25 项应用与三处打不通；[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})，连接分属不同阵营；[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})，与 Today AI 对照的授权与比价实测；[银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}})，米家空气净化器接入；[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})、[数智奔流]({{< relref "/docs/lingguang/sources/media/2026-11-04-shuzhibenliu-lingguang-pa-push" >}})，缺席的高频应用与用户吐槽；[APPSO]({{< relref "/docs/lingguang/sources/media/2026-10-27-appso-lingguang-2-manages-things" >}})，支付宝内置服务清单。
