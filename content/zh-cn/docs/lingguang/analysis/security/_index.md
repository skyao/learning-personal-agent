---
title: "蚂蚁灵光：安全"
linkTitle: "安全"
weight: 80
analyzedAt: 2026-12-14
sourcesUntil: 2026-12-12
description: >
  灵光 2.0 的安全设计以蚂蚁 APASS 为中心：授权密钥与智能体分离托管，授权按需弹出、可随时撤销。CTO 林怿称指令和动作分级、不同等级触发不同权限，支付现阶段都由用户确认；蔡伟称发布前做过红蓝攻防演练。实测中付款、转账、对外发送基本交回用户或被拦截；12-09 接入支付宝 AI付 后，官方称支付在对话内由用户确认，并以刷脸、指纹或密码核验身份，尚无实测。资料中仍没有提示注入防护的具体机制、独立审查模型或安全事件。
---

## 概要

- 官方称灵光 2.0 接入蚂蚁的 APASS（智能体可信基础设施），把授权密钥与智能体分离并托管，智能体不直接接触凭据；用户可以随时查看、调整或撤销授权。林怿的说法是用户的账号、密码与 agent 隔离。
- 权限按动作分级：林怿称对指令和执行动作分级，不同等级触发不同权限；支付现阶段都由用户确认，灵光目前偏信息查询，没有大规模执行支付等有风险的动作。
- 高风险动作在实测中都交回用户：转账没有权限，付款只能跳转，钉钉、飞书发消息要确认或被拦截，发短信要多确认一轮，设闹钟前弹确认。这既是安全设计，也是能力限制。
- 12-09 灵光接入支付宝 AI付，官方称首次使用须授权，支付时须刷脸、指纹或密码核验身份。这是付款第一次可以在对话内完成，确认方式从交给用户去付变为用户确认并核验身份；资料中还没有独立实测。
- 蔡伟称发布前专门拉安全部门做红蓝攻防演练，蚂蚁的可信计算和隐私计算都有专门团队。演练的范围和结论没有公开。
- 《灵光用户服务协议》第 1.3 条规定，Agent 协助完成的操作视为用户本人的操作，后果和风险由用户承担。
- 截至 2026-12-03 的资料，没有提示注入防护的具体机制、独立审查模型、漏洞或安全事件的信息。

## APASS：凭证与智能体分离

官方发布稿称，灵光 2.0 接入蚂蚁的 APASS，统一管理智能体、设备、应用和服务的账户与安全；通过「将授权密钥与智能体分离并托管等机制」，智能体无需直接访问凭据，用户可随时查看、调整或撤销授权；APASS 把身份验证、意图安全和隐私保护嵌入智能体的执行过程（[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})）。App Store 简介的表述是为跨智能体、跨设备、跨应用与服务的账号和授权凭证提供独立加密保护（[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})）。

财经网称 APASS 是面向跨设备、跨应用与服务场景的统一账号与安全管理基础设施，并引蚂蚁集团副总裁、支付宝及大安全事业群首席技术官陈亮在乌镇峰会的发言：智能体时代要让「身份、授权与责任进入每一次连接」（[财经网]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})）。36氪把蚂蚁 22 年在支付安全、身份认证和授权管理上的积累视为灵光的信任基础（[36氪]({{< relref "/docs/lingguang/sources/media/2026-10-27-36kr-lingguang-2-china-muse" >}})）。

实测中能看到 APASS 的痕迹：智东西的截图注明连接钉钉「需要明确授权，通过 APASS 连接」（[智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})）；AI沃茨接入 Key 时，灵光回复「密钥已存进沙箱里单独保管」（[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})）。后者是灵光的自述。

鲸选AI 12-04 的同题实测（未写测试日期）中，作者让灵光买瑞幸咖啡，灵光弹出「安全凭证储存」，点添加后要求填写密钥，作者「都懵了」，未能下单；作者的结论是「不是插件应用越多越好，是到底能不能方便用户使用更关键」（[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})）。文中没有说明要填的是哪种密钥、由谁提供；「安全凭证储存」与 APASS 托管凭证的关系资料没有说明。

APASS 的具体机制（密钥存放位置、加密方式、云端浏览器登录状态如何处理）资料中没有说明。
新一轮资料重复了这一描述：华尔街见闻、21世纪经济报道称 APASS 把身份认证、意图安全、隐私保护放进执行流程，身份认证确认授权来自本人，意图安全校验动作是否符合原意，涉及发消息、付款的最后一步交回用户确认（[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})、[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})）。林怿在访谈中称灵光与蚂蚁内部的 APASS 平台合作，「用户的账号、密码会与 agent 隔离」（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。这些仍是功能层面的描述，没有技术细节。

新京报 10-29 的记者实测中，让灵光梳理支付宝账单时先弹出授权入口，写着「支付宝请求授权APASS安全连接」，点一下确认即可（[新京报：实测]({{< relref "/docs/industry/sources/media/2026-10-29-bjnews-personal-agent-hands-on" >}})）。

## 指令和动作分级

林怿在硅谷101 访谈中说，灵光对指令和执行动作分级，不同等级触发不同的权限；支付「现阶段最简单的方式是都由用户确认」。蚂蚁在做「AI付」，满足额度、场景条件时可以代付，但需要整个体系配合；灵光现在仍偏信息查询，没有大规模执行支付这类有风险的动作。他把安全称为「生死攸关的事情」：一旦出现大规模恶性事件，用户失去信任，整个趋势会倒退（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。

21世纪经济报道与华尔街见闻援引蔡伟：蚂蚁在金融监管下积累了安全能力，可信计算和隐私计算都有专门团队；发布前「专门拉着安全部门做红蓝攻防演练」，堵漏洞、补权限边界（[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})、[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})）。21世纪经济报道称灵光「是业内少有把安全底线放在发布优先级最前面的产品」（[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})），这是作者的评价，没有对比数据。

## 权限按需、看得宽动得窄

Z Finance 实测发现授权按需弹出，不在首次使用时一次性索要；百度网盘的权限是「看得宽、动得窄」：对整个网盘有检索权，操作权只限于灵光自己的一个专属文件夹，文件不能移出或复制出去。作者的批评是边界不透明，灵光不会事先说明哪些事做不到（[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})）。

## 高风险动作交回用户

- 转账：让灵光从亲情号转账，提示没有执行转账的权限，建议用户在支付宝自行操作（[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})）。
- 付款：点瑞幸咖啡时「最后一步得你自己点一下确认」，只给出跳转链接（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。
- 对外发送：在钉钉发群消息、在飞书回复联系人，用户在前端点击「确认发送」后仍然失败，灵光自述是执行环境的安全策略拦截了发消息这类操作（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。原因来自灵光的回答，官方没有说明。
- 决定类动作：新眸称「支付和重要决定先确认」（[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})）；光子星球称账单对比结果只呈现，是否取消订阅由用户决定（[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})）。
- 付款（12-09 之后，官方说法）：接入 AI付 后，灵光生成订单，用户确认后完成支付；首次使用须授权，支付过程中以刷脸、指纹或密码核验身份（[IT之家：接入 AI付]({{< relref "/docs/lingguang/sources/media/2026-12-09-ithome-lingguang-alipay-ai-pay" >}})）。
- 订房、购票：科技新知 12-12 的实测中灵光称「购票和订房要本人支付，我这边不能代付」，只备好入口；作者想停掉某项自动续费时，灵光告诉作者怎么做，「而非直接替我做决定」（[科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}})）。

AI沃茨在提示语中自设规则「凡是会花钱的动作，先把费用和细节列给我，我说确认才执行」（[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})），这是用户的做法，不是产品默认。

推断：与 Claude Duet、Muse 那种「可以做、但先审批」的设计不同，灵光目前对付款和对外发送基本是「不做」或「交给用户去做」。林怿与蔡伟的说法（动作分级、支付都由用户确认、先读再盯后办）表明这主要是有意的策略；极客公园的发消息案例也说明至少有一部分拦截来自灵光自身。但付款无法在灵光内完成，同时也是因为 AI付 当时还没有向灵光开放；12-09 接入后，官方描述的流程是先由用户确认、再执行，确认之外还加上了支付宝的身份核验。
新一轮实测中的确认环节：光锥智能称灵光发短信「需要我多确认一轮」，Today AI 则填好收信人和内容、要用户手动点发送（[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）；霞光AI实验室称飞书回复「发送前仍需确认」，设闹钟前弹出确认提示（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）；11-12 新增的 QQ 机器人，群内定时推送也写明「经确认」（[雷峰网：六项连接器]({{< relref "/docs/lingguang/sources/media/2026-11-12-leiphone-six-connectors" >}})）。

## 责任条款

极客公园引用《灵光用户服务协议》（2026 年 5 月 29 日版本）第 1.3 条：Agent 协助完成的操作视为用户本人的操作，后果和风险由用户承担。作者称这是行业通行条款，建议像对待 L2 辅助驾驶那样使用（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。

品玩认为灵光仍要证明两件事：授权让普通用户看得懂、能随时撤回；页面变化、优惠失效、接口中断时能发现错误，并在付款、退订、发信前重新确认（[品玩]({{< relref "/docs/lingguang/sources/media/2026-10-29-pingwest-super-app-personal-agent" >}})）。

## 与海外产品的对照

财经网对照了 Claude Duet（读取、起草与发送、付款、签署分开，后者执行前展示内容等批准，不直接看到账号密码和登录令牌）和 Muse（有与主智能体分离的 Sentinel 检查对外联网和服务调用）（[财经网]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})）。资料中灵光没有与 Sentinel 对应的独立审查层的说明。
新浪财经转引的说法称 Muse 的支付走 Stripe Link 代理钱包、每笔交易生成一次性卡号（[新浪财经：中国时间]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})），该文未注出处。灵光的付款目前全部跳转给用户，资料中没有类似的代理支付机制。

## 资料缺口

- APASS 的技术细节：密钥存放、加密、撤销后的生效时间；云端浏览器登录状态的处理。
- AI付 在灵光内的实际流程：确认时显示什么，有无单笔或单日限额，误下单如何撤回。
- 动作分级的具体等级与对应的确认方式；用户能否调整。
- 提示注入、恶意网页的防护；是否有独立审查模型。
- 红蓝攻防演练的范围与结论；漏洞赏金、外部安全审计、已发生的安全事件。

## 主要资料

- 官方：[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})、[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})，APASS 的官方描述。
- 媒体：[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})，发消息被拦截、付款跳转与协议条款；[AI故事计划：实测]({{< relref "/docs/lingguang/sources/media/2026-10-29-aigushijihua-lingguang-2-test" >}})，转账无权限；[财经网]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})，APASS 与海外对照；[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})、[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})，用户确认。
- 社区：[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})，权限粒度；[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})，密钥托管的自述。
- 新增（2026-12-05）：[鲸选AI：五款国内 PA 实测]({{< relref "/docs/industry/sources/community/2026-12-04-five-domestic-agents-hongbao" >}})，买咖啡时要求填写密钥的实测。
- 新增（2026-12-04）：[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})，林怿谈账号隔离、动作分级与支付确认；[华尔街见闻]({{< relref "/docs/lingguang/sources/media/2026-11-29-wallstreetcn-lingguang-domestic-pa" >}})、[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})，APASS 的执行流程与红蓝攻防；[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})，发短信、飞书回复、闹钟的确认；[雷峰网：六项连接器]({{< relref "/docs/lingguang/sources/media/2026-11-12-leiphone-six-connectors" >}})，QQ 机器人的确认推送；[新浪财经：中国时间]({{< relref "/docs/industry/sources/media/2026-11-28-global-ai-pa-china-time-sina" >}})，Muse 代理支付的对照。
- 新增（2026-12-14）：[IT之家：接入 AI付]({{< relref "/docs/lingguang/sources/media/2026-12-09-ithome-lingguang-alipay-ai-pay" >}})，AI付 的授权与身份核验；[科技新知：灵光小豆同题实测]({{< relref "/docs/lingguang/sources/community/2026-12-12-woshipm-lingguang-xiaodou-test" >}})，订房购票不代付；[新京报：实测]({{< relref "/docs/industry/sources/media/2026-10-29-bjnews-personal-agent-hands-on" >}})，APASS 授权弹窗。
