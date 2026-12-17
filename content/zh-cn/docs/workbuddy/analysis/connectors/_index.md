---
title: "WorkBuddy：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  WorkBuddy 的连接器以腾讯自家办公服务为主，海外版另有 Gmail、Outlook；用户可以接自定义 MCP。外围是技能市场、插件市场和专家等扩展生态，并兼容 OpenClaw 生态的 Skill；据全天候科技，开放平台上架 Skills 超过 20 万个。5.12.0（11-23）起连接器、技能、专家统一称「插件」，5.13.0（12-09）在对话中推荐并引导安装连接器。12 月起新增两类接入：经苹果提供的 MCP 连接 Mac 上的 Keynote、Pages、Numbers，以及以 Buddy 应用形态上线的 AI4S 科研平台和中文学术数据库。
---

## 概要

- 连接器有两种实现：MCP + CLI 与 Skill + CLI。帮助中心列出的以腾讯系为主：QQ 邮箱、腾讯文档、腾讯乐享、腾讯会议、TAPD、腾讯网盘；海外版 10 月加入 Outlook、Gmail。用户可以安装自定义 MCP。社区实测者看到的列表更长，还有企业微信、飞书、钉钉、WPS、通达信、腾讯自选股、腾讯金融科技 NeoData 等。
- 授权规则：每个连接器单独授权，不主动定时抓取，不超出用户已有权限；凭据由 WorkBuddy 保管以便代为调用。只有连接器明确返回授权失效时才提示重新连接，重连后同一步只自动重试一次。
- 项目里分公共授权（管理员配一次、全员共用）和个人授权（票据只存在成员本地）；协作任务中只能用公共授权。
- 连接器之外是技能（Skill）市场、插件市场、专家和行业 Buddy 应用，兼容 Vercel、OpenClaw 生态的 Skill，企业可以自建市场。
- 支付走微信支付内置插件，在对话里直接发起 AI 支付；7 月上线的 SkillPay 让开发者做按次收费的技能。
- 企业微信接入分两路：聊天消息由企业微信助手「大圆」处理，文档、日程、会议、待办、邮件走 wecom-unified（CLI）；审批暂无技能。
- 5.12.0 新增插件市场，把连接器、技能、专家统一为「插件」，在会话的「+」号里统一安装、开关、授权。5.13.0（12-09，灰度中）新增「连接器推荐与安装引导，对话中可直接唤起使用」，并修复了卸载插件时勾选「同时取消连接器授权」实际未撤销的问题。
- 12-08 WorkBuddy 团队宣布经苹果提供的 MCP 接入 Mac 上的 Keynote、Pages、Numbers，自称国内首个；只能读写已在应用中打开的文件，不能新建、不能自动保存。
- 12-02 腾讯云公告称一批 AI4S 科研平台和知网、万方、维普三大中文学术数据平台以「Buddy 应用」形态上线 WorkBuddy；开放平台向伙伴提供连接器、专家、技能与 Buddy 应用四类能力。
- 没有接口的桌面软件可以改用电脑操控；社区作者建议能用 MCP 或 API 的仍优先用它们。跨设备迁移不带 MCP 配置，换电脑要重新配。
- 云电脑下只能用支持云端的连接器。实测中企查查等外部数据源接得上，但 WorkBuddy 混入了错误的网络信息。

## 插件：连接器、技能、专家合一

5.12.0（2026-11-23）新增插件市场，「将连接器、技能、专家统一整合为『插件』概念」，在会话「+」号中统一管理安装、开关和授权；旧版本已连接的连接器升级后自动安装对应插件（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。5.12.1（11-27）在「发现」入口加了插件引导，并修复引用腾讯文档、资料库、ima 文档时列表为空，连接器名称含特殊字符或不同服务工具重名导致对话失败，以及命令执行时意外安装连接器或为未启用的连接器发起授权（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

此后的版本（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：5.12.3（12-04）修复部分插件工具调用失败、企业微信插件关闭「自动触发」后在会话中引用不可用、MCP 应用发送带文件链接的消息失败；5.13.0（12-09，灰度中）新增连接器推荐与安装引导，在对话中可直接唤起，另有自定义菜单打开方式（内嵌页面或跳转浏览器，自建应用在浏览器打开时免授权）、套件强制下发，以及专家、技能、连接器与套件配置的多语言支持；同版修复插件授权成功后仍提示失败并反复弹提醒、卸载插件时勾选「同时取消连接器授权」实际未撤销、多个插件无法安装、插件列表偶现加载失败。

从卸载那条修复看，5.13.0 之前勾选「同时取消连接器授权」卸载的插件，第三方授权可能仍然有效，需要到「应用管理」或第三方服务一侧另行撤销；资料没有说明升级后是否会补撤。

第三方以插件形态接入的例子：DPE 数字样机以「专家 + 技能 + 连接器」接入 WorkBuddy，掘金的实测者在 DPE 编辑器里复制外部 MCP 地址回 WorkBuddy 绑定，把权限设为完全访问、模型设为 DeepSeek，用一张高炉 CAD 图生成了可旋转、剖切、带动画的浏览器场景；作者称复杂曲面和精细机械还原会下降，「AI 出初稿，人做精修」，文中没有耗时与失败记录，「1000 多项能力」为官方口径、待核验（[掘金：DPE 数字样机实测]({{< relref "/docs/workbuddy/sources/community/2026-12-03-juejin-dpe-digital-twin" >}})）。

## 两种实现、以腾讯服务为主

帮助中心写明，连接器授权后访问和操作第三方服务，实现分「MCP + CLI（标准化协议）」和「Skill + CLI（内置脚本）」两种，数据收集与权限边界的原则一致（[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})）。当前支持 QQ 邮箱、腾讯文档、腾讯乐享、腾讯会议、TAPD、腾讯网盘，并支持安装自定义 MCP 服务（[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})）。

更新日志中连接器的增加顺序（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：

| 版本（日期） | 连接器或集成 |
| --- | --- |
| 4.6.0（03-19） | MCP 服务集成面板、插件市场 |
| 4.7.2（03-27） | QQ 邮箱 |
| 4.7.3（03-28） | MCP 标准 OAuth 授权；连接器独立为菜单项 |
| 4.21.0（04-28） | 腾讯文档资料库；产物一键上传腾讯文档 |
| 5.1.1（06-14） | 微信支付内置插件 |
| 5.3.3（07-21） | 腾讯文档深度集成（含 MCP 本地服务） |
| 5.5.0、5.5.5（09） | 微信聊天记录经系统分享发给 WorkBuddy；企业微信转发的聊天记录中的文档、日程、会议纪要可自动读取 |
| 5.6.0（09-19） | 恢复直接编辑 `mcp.json`；「应用管理」可一键撤销第三方授权 |
| 5.7.5、5.7.6（10-03、10-04） | Outlook、Gmail（海外版） |
| 5.12.0（11-23） | 插件市场：连接器、技能、专家统一为「插件」 |
| 5.13.0（12-09，灰度中） | 连接器推荐与安装引导，对话中可直接唤起 |

社区实测者看到的连接器列表比帮助中心长。天工开智的作者称列表里有 QQ 邮箱、企业微信、飞书、腾讯文档、腾讯会议，往下还有通达信、腾讯自选股，列表之外也能自己加（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）；程序员鱼皮称 QQ 邮箱、腾讯文档、腾讯会议、企业微信、飞书、钉钉、WPS 都能点一下授权直连（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。挖挖称连接器里自带腾讯自选股和腾讯金融科技 NeoData 数据库两个官方 MCP（也可用同花顺 iFinD），「不用额外去买 Wind 或 iFinD 这类机构终端」，并用这两个连接器给腾讯控股（00700.HK）生成了单文件 HTML 分析页（[炒股防错系统]({{< relref "/docs/workbuddy/sources/community/2026-12-07-wawashuoai-stock-system" >}})）。腾讯云培训认证中心的官方课程把连接器单列一个模块，写的是打通腾讯文档、乐享、问卷、腾讯会议、微云等，覆盖数据查询、服务调用、文件管理、消息通知四类场景（据掘金作者的解读，[免费官方课解读]({{< relref "/docs/workbuddy/sources/community/2026-12-08-juejin-opc-course" >}})）。几份清单都没有给出连接器总数。

光锥智能 8 月的实测提到，WorkBuddy、Trae Work、Kimi Work 先后接入东方财富、Wind 等金融信息源（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）。云电脑（BETA）下，连接器市场只显示支持云端使用的连接器（[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})）。

腾讯官网面向国际用户的文章则称，WorkBuddy 通过内置连接器或 MCP 访问共享盘、团队笔记和消息，支持的服务「包括 Canva、GitHub、Morningstar、Notion 等」（[腾讯官网文章]({{< relref "/docs/workbuddy/sources/official/2026-10-12-tencent-six-apps" >}})）。这份清单与国内帮助中心的清单没有重合。12-11 的国际版定价页把 Connectors 列为四档套餐都有的核心功能，没有列出具体清单（[国际版四档定价]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-pricing-details" >}})）。

## 苹果 Keynote、Pages、Numbers：经苹果的 MCP 接入

据 IT之家转述，WorkBuddy 团队 12-08 发文宣布接入苹果 Keynote 讲演、Pages 文稿、Numbers 表格，并称是「国内首个接入这三款应用的办公智能体」。WorkBuddy 在 Mac 上通过苹果提供的 MCP 连接这三款应用，读取和编辑已在应用中打开的文件，改动直接显示在原应用窗口里（[WorkBuddy 接入苹果三件套]({{< relref "/docs/workbuddy/sources/media/2026-12-08-ithome-workbuddy-apple-iwork" >}})）。官方介绍的用法（[WorkBuddy 接入苹果三件套]({{< relref "/docs/workbuddy/sources/media/2026-12-08-ithome-workbuddy-apple-iwork" >}})）：

| 应用 | 读 | 写 |
| --- | --- | --- |
| Keynote | 逐页提炼要点、列各页标题、找过长标题、查数据口径不一致和日期过期的页 | 缩短指定页标题、翻译指定页文字、在指定位置补充说明 |
| Pages | 概括长文重点、查小标题层级、为开头拟写短版、读取已有表格 | 替换段落、补充正文、统一全文日期格式并报告修改处数、更新表格单元格 |
| Numbers | 列工作表、列名和大致行数，按条件筛选，找漏填和重复行，按范围求和并说明口径 | 写回单元格或区域、在数据下方空行写汇总公式，写后可让它回读核对 |

边界写得很清楚：三个连接器「只能处理已在应用中打开的文件，不能新建文档，也不能自动保存」，新建、打开、保存、另存、导出都要用户回到应用里手动做，改完按 ⌘S；同时打开多份文件时要说明文件名和页面、段落或单元格；可以先只读、列出修改建议，确认后再改。连接失败时建议检查 macOS 与应用版本、应用是否在运行、MCP 是否开启、订阅是否有效、授权弹窗是否点了「允许」（[WorkBuddy 接入苹果三件套]({{< relref "/docs/workbuddy/sources/media/2026-12-08-ithome-workbuddy-apple-iwork" >}})）。资料没有说明国际版是否同样可用，也没有说明「订阅」指 WorkBuddy 还是苹果一侧。

推断：苹果三件套走的是苹果在应用里开放的 MCP，不是腾讯逐个对接的连接器；能力范围由苹果的接口决定，所以停在「编辑已打开的文件」这一层，新建和保存仍归用户。

## 授权粒度与失效处理

权限边界（[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})）：

- 每个连接器独立授权，不主动定时抓取，不超出用户已有权限；自定义连接器的访问范围由用户配置决定。
- 收集 OAuth Access/Refresh Token 或用户手填的 API 密钥，「凭据由 WorkBuddy 维护以便代您调用」。
- 连接器自身的读写不消耗积分，对外部数据的理解和汇总才消耗。

以 QQ 邮箱为例，扫码授权后申请的权限是账号信息、读取收件箱近一个月的邮件、发送邮件，以及可选的删除邮件（移入「已删除」）（[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})）。天工开智的作者实测用 QQ 邮箱连接器整理最近七天提到合同和发票的邮件：先弹授权，拿不准的条目（只有报价没有合同的算不算）会停下来问，十几分钟后交出按日期排好、附件名对得上的清单，作者称自己做要半个多小时；作者对授权的描述与帮助中心一致：每个连接器单独授权，「它能碰的范围不超过我本人的权限」，不会自己定时抓数据，可随时解绑（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。

使用中有三种接入方式：从连接器页「去对话」、创建任务时启用、执行中按需连接（输入框上方出现引导卡片，授权后自动继续）。授权失效时，只有连接器明确返回授权失效才弹出「连接器需要重新连接」；重连后自动重试失败那一步，同一步只重试一次；网络超时、服务异常、无权限不提示重连（[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})）。日志中相关修复包括 5.9.x 修复「连接器 Token 失效无修复入口」、无效 Key 误提示已连接，5.6.0 优化 MCP 探活、网络恢复后自动重连（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

## 项目里的公共授权与个人授权

项目连接器有两种授权（[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})）：

| 方式 | 做法 | 可见性 |
| --- | --- | --- |
| 公共授权 | 管理员配置一次，全员共用同一套票据 | 调用日志只有管理员可见 |
| 个人授权 | 成员各自授权，票据不共享 | 只保存在成员本地 |

协作任务中只能用公共授权，个人授权的连接器全部禁用；同一连接器（如飞书）可以两种方式并存（[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})）。

## 技能、插件、专家：扩展生态

技能封装脚本与工作流，能发邮件、订外卖、查股价、读写文件、调第三方 API。技能市场按推荐、SkillHub、套件分类，显示使用量与安装量；可以在对话里搜索安装、上传技能包，或让 WorkBuddy 创建技能（[帮助：技能]({{< relref "/docs/workbuddy/sources/official/2026-10-16-help-skills" >}})）。技能开关多端同步，关闭不等于卸载（[帮助：技能]({{< relref "/docs/workbuddy/sources/official/2026-10-16-help-skills" >}})）。

更新日志中的生态建设（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：4.5.12、4.6.1 兼容 Vercel、OpenClaw 生态安装 Skill；4.6.2 接入 SkillHub 市场；4.7.5 安装前自动做安全扫描；5.0.0 支持企业自建 Skill 与插件市场；5.5.0 推出行业 Buddy 应用（专属首页、专家、技能、连接器）；5.7.0 开发者可分享已公开发布的专家、应用、技能；5.8.0 优化「千级技能管理」。

据全天候科技，WorkBuddy 开放平台汇聚超过 5 万家伙伴及开发者，上架 Skills 超过 20 万个；SkillHub 负责上架分发，7 月上线的 SkillPay 把技能调用与支付打通，可以做按次收费的 Pay Skill（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。腾讯地图的能力也以 MCP、Skill 的形式向其他 Agent 开放，腾讯智慧出行总裁钟翔平称除接口调用收费外，还可能有流量分佣、按效果付费，模式未定（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。

12-02 的腾讯云公告（经新浪财经网易号转载）称，中科院体系的磐石 ScienceOra（中科闻歌）、紫东太初·ScienceLab、物理所 MatElab 等科研平台，知网、万方、维普三大中文学术数据平台，以及腾讯健康 BioNexus、PyTRIO、Scinetics 等模型与工具平台，「都以『Buddy应用』的形态上线WorkBuddy了，一句话就能调用」；腾讯生命科学实验室的 AI 多肽设计平台 ORIDTP 也可调用，维普的 Buddy 应用「维普智图」即将上线（[WorkBuddy 科研国家队]({{< relref "/docs/workbuddy/sources/media/2026-12-02-xinlangcaijing-workbuddy-ai4s" >}})）。公告把开放平台提供的能力写成「连接器、专家、技能与Buddy应用」四类，伙伴「无需从零搭建交互界面、客户端与任务框架」；磐石 ScienceOra 的产品负责人称此前「用户获取和学习使用成本较高」，触达受限（[WorkBuddy 科研国家队]({{< relref "/docs/workbuddy/sources/media/2026-12-02-xinlangcaijing-workbuddy-ai4s" >}})）。公告给的三个案例都是厂商口径、没有第三方核实：湖南省农业科学院水稻育种团队调用磐石 ScienceOra，16 项 Skills 与 61 个工具协同，品种检索与比对最快 5 分钟；某「双一流」高校约 30 名硕士生借万方数据 AI HUB 做开题文献调研，周期由 4 周缩至 1 周；一个县域中小学教研组借知网基教，备课由 2—3 小时压到 30 分钟内（[WorkBuddy 科研国家队]({{< relref "/docs/workbuddy/sources/media/2026-12-02-xinlangcaijing-workbuddy-ai4s" >}})）。

光锥智能称 WorkBuddy 的技能与 MCP 积累在同类产品中最全，另有「专家」层，围绕场景封装角色定义和行业背景（如小红书、公众号写作），作者称之为介于 Skill 与数字员工之间的「中间态」（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）。同文的企查查 MCP 对比中，Trae Work 准确取回了企查查的全部信息；WorkBuddy 的技能在企查查数据之外加了网络检索验证，结果更丰富，但混入了错误信息，答案需要人工鉴别（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）。

电脑操控（11-20 公测）把没有接口的桌面软件也纳入可操作范围：三哥称它「不需要你建立任何MCP连接」就能跨应用操作（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})）；cxuanAI 把它定位为对付没有 API、没有 MCP、没有网页版的闭源桌面软件（微信、企业微信、WPS、企业本地客户端）的办法，并建议「能用 MCP / API 解决的，绝对别用 Computer Use」，能用浏览器操控的也不要用桌面 GUI（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）。

浏览器操作（Browser Use）走用户电脑上的浏览器扩展，日志记有兼容 Edge 加载项商店和 QQ 浏览器（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。网站层面的设置，WorkBuddy 比多数产品多一层：安全中心的沙箱网络规则可以按域名或 URL 设允许、询问、拒绝，远程 HTTP 请求默认询问，域名白名单内不受限，HTTP 类 MCP 的连接同样受管；工具管控页还可以逐个停用 Agent 可调用的工具（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。但帮助页说的是控制「任务执行过程中的网络访问」和拦截 HTTP 请求，没有写明在用户自己浏览器里的扩展操作是否同样按这些规则判定；也没有按网站设只读。完全访问权限下访问互联网不再确认（同上，见[安全]({{< relref "/docs/workbuddy/analysis/security" >}})）。对照其他产品，Dots 的管理员可以按域名放行或屏蔽，Grok Bot 有网络控制和管站内操作的 Auto-review 规则，Muse 有网页访问的询问档与按网站放行（[Dots：连接器]({{< relref "/docs/dots/analysis/connectors" >}})、[Grok Bot：连接器]({{< relref "/docs/grok-bot/analysis/connectors" >}})、[Muse：连接器]({{< relref "/docs/muse/analysis/connectors" >}})）。推断：WorkBuddy 的域名规则在形式上最接近 Dots 的网站允许与屏蔽列表，而且由用户自己配置；它能否管住浏览器扩展，取决于扩展发出的访问是否经过沙箱的网络层，资料没有说明。

跨设备迁移不带 MCP 配置，换电脑后连接器要重新配（[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})、[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})、[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})）。另据程序员鱼皮，WorkBuddy 与腾讯的编程工具 CodeBuddy 同一账号体系、积分互通，Skills 和 MCP 配置也能打通（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})），官方资料没有说明打通的方式。

推断：WorkBuddy 的扩展面主要靠技能和 MCP，而不是官方逐个对接的连接器。帮助中心列出的官方连接器几乎都是腾讯自家服务，第三方服务要靠用户或开发者通过 MCP、Skill 接入；12 月的苹果三件套和 AI4S 科研平台也是这个路子，分别借苹果开放的 MCP 和伙伴自建的 Buddy 应用进来。

## 支付与本地生活

5.1.1（06-14）新增微信支付内置插件，「在对话中直接发起 AI 支付」完成下单；5.5.2 修复美团助手下单时未展示微信 AI 支付确认（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。资料没有说明美团助手是连接器、技能还是插件，也没有说明支付的限额与确认流程细节。

## 企业微信深度融合

10 月 14 日 WorkBuddy 宣布与企业微信深度融合。据数智奔流转述 10 月 15 日的官方直播：消息、文件、会议、邮件、日程、通讯录可以直接交给 AI 处理，其中消息能力「是新开放的」，与此前用连接器接入企业微信的方式不同；成员访问消息、邮件、文档的权限可以分级管控；企业控制台可以上传企业私有技能和 MCP 连接器，把内部系统接进来（[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})）。

发布当天的媒体实测（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})）：

- **两条路径**：聊天消息的读取、检索、发送由企业微信助手「大圆」承接；文档、日程、会议、待办、邮件等业务数据经 wecom-unified（CLI）调用；可以引用微盘文件、读写在线文档、表格、PPT（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）。
- **完成的任务**：总结群聊近 7 天的讨论、读取微盘里最新的周会纪要生成智能文档、把一周未读邮件分三类归纳（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）；把群聊中的选题标准沉淀成 Skill、汇总文档与群聊中的进度生成看板（[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})）。
- **做不了的**：审批没有相关技能，无法处理；调用受企业认证、客户端版本、授权范围限制（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）。
- **企业系统**：已有的 CRM、工单、库存系统可以通过接口、连接器、权限配置接入（[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})）。

企业用户对开放数据仍然谨慎：据全天候科技，中顺洁柔为 WorkBuddy 建了独立的数据环境，只开放筛选后的数据，没有开放核心数据库（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。

## HTML 与 CSV 做成的轻应用

品玩介绍了一种不靠连接器的做法：HTML 负责界面，CSV 代替数据库存数据，部署后同事和各自的 Agent 可以进同一个 HTML 批注修改（[品玩]({{< relref "/docs/workbuddy/sources/media/2026-08-14-pingwest-beyond-office" >}})）。

## 第三方的看法

阿言er 把 WorkBuddy 和千问办公列为把文件、通信、工作流接进既有入口的办公向产品，并提醒「装了技能，也不等于扩大了权限」（[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。黑咖啡全景解读认为国内产品的关键问题是生态围墙，缺少真实连接器和操作权限就难把事情办完（[黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})），该判断泛指国内产品，未特指 WorkBuddy。人人都是产品经理作者「拆个产品」12-10 的千问办公分析称，千问办公已接入飞书、企业微信、Salesforce 与 SAP，「WorkBuddy 也给对手 IM 提供连接器」，认为跨生态连接器是把「入口之争」转为「连接之争」的机会（[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})）；同文称千问办公对飞书、企业微信「只能做到连接器级接入，拿不到原生消息流与组织关系」（[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})）。

## 资料缺口

- 国际版的连接器清单（Canva、GitHub、Morningstar、Notion 的出处与上线时间）；国际版定价页只写各档都有 Connectors。
- 苹果三件套连接器的官方原文（目前只有 IT之家、明报的转述）、所需 macOS 与 iWork 版本、国际版是否可用。
- 微信支付插件的支付限额、确认流程；美团助手的形态。
- 连接器的数量（帮助中心与社区实测者看到的列表不一致，均无总数）；技能数（目前只有全天候科技的「超过 20 万」）与第三方开发者上架的审核规则；SkillPay 的分成。
- 支持云端使用的连接器清单；插件市场的上架与审核规则。
- 微信（非企业微信）本身能否作为数据源被读取。
- Buddy 应用与连接器、技能的区别，上架审核与计费；AI4S 各应用是否另收费。
- 5.13.0「连接器推荐与安装引导」按什么推荐、是否需要用户确认才安装。
- 沙箱的域名或 URL 规则是否覆盖浏览器扩展在用户自己浏览器里的操作。

## 主要资料

- 官方：[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})（连接器机制、授权与失效）、[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})（公共与个人授权）、[帮助：技能]({{< relref "/docs/workbuddy/sources/official/2026-10-16-help-skills" >}})（技能市场）、[腾讯官网文章]({{< relref "/docs/workbuddy/sources/official/2026-10-12-tencent-six-apps" >}})（国际版服务清单）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（连接器与生态的时间线、5.13.0 推荐与安装引导）、[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})（云电脑下的连接器）、[国际版四档定价]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-pricing-details" >}})（国际版各档含 Connectors）
- 媒体：[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})（企业微信接入实测）、[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})（开放平台规模、SkillPay、腾讯地图、中顺洁柔）、[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})（金融信息源、专家、企查查对比）、[品玩]({{< relref "/docs/workbuddy/sources/media/2026-08-14-pingwest-beyond-office" >}})（HTML 与 CSV）、[WorkBuddy 接入苹果三件套]({{< relref "/docs/workbuddy/sources/media/2026-12-08-ithome-workbuddy-apple-iwork" >}})（苹果三件套，转述官方文章）、[WorkBuddy 科研国家队]({{< relref "/docs/workbuddy/sources/media/2026-12-02-xinlangcaijing-workbuddy-ai4s" >}})（AI4S Buddy 应用，转载腾讯云公告）、[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})（连接器列表与 QQ 邮箱实测）
- 社区：[掘金：DPE 数字样机实测]({{< relref "/docs/workbuddy/sources/community/2026-12-03-juejin-dpe-digital-twin" >}})（第三方插件接入）、[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})（电脑操控与 MCP 的取舍）、[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})、[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})、[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})（迁移不带 MCP）、[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})（企业微信深度融合）、[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})（连接器列表、与 CodeBuddy 打通）、[炒股防错系统]({{< relref "/docs/workbuddy/sources/community/2026-12-07-wawashuoai-stock-system" >}})（金融 MCP 实测）、[免费官方课解读]({{< relref "/docs/workbuddy/sources/community/2026-12-08-juejin-opc-course" >}})（官方课程的连接器模块）、[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})、[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})（跨生态连接器）
