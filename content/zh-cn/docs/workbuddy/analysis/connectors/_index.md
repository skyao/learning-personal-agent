---
title: "WorkBuddy：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-04
description: >
  WorkBuddy 的连接器以腾讯自家办公服务为主，海外版另有 Gmail、Outlook；用户可以接自定义 MCP。外围是技能市场、插件市场和专家等扩展生态，并兼容 OpenClaw 生态的 Skill；据全天候科技，开放平台上架 Skills 超过 20 万个。5.12.0（11-23）起连接器、技能、专家统一称「插件」。
---

## 概要

- 连接器有两种实现：MCP + CLI 与 Skill + CLI。内置的以腾讯系为主：QQ 邮箱、腾讯文档、腾讯乐享、腾讯会议、TAPD、腾讯网盘；海外版 10 月加入 Outlook、Gmail。用户可以安装自定义 MCP。
- 授权规则：每个连接器单独授权，不主动定时抓取，不超出用户已有权限；凭据由 WorkBuddy 保管以便代为调用。只有连接器明确返回授权失效时才提示重新连接，重连后同一步只自动重试一次。
- 项目里分公共授权（管理员配一次、全员共用）和个人授权（票据只存在成员本地）；协作任务中只能用公共授权。
- 连接器之外是技能（Skill）市场、插件市场、专家和行业 Buddy 应用，兼容 Vercel、OpenClaw 生态的 Skill，企业可以自建市场。
- 支付走微信支付内置插件，在对话里直接发起 AI 支付；7 月上线的 SkillPay 让开发者做按次收费的技能。
- 企业微信接入分两路：聊天消息由企业微信助手「大圆」处理，文档、日程、会议、待办、邮件走 wecom-unified（CLI）；审批暂无技能。
- 5.12.0 新增插件市场，把连接器、技能、专家统一为「插件」，在会话的「+」号里统一安装、开关、授权。
- 没有接口的桌面软件可以改用电脑操控；社区作者建议能用 MCP 或 API 的仍优先用它们。跨设备迁移不带 MCP 配置，换电脑要重新配。
- 云电脑下只能用支持云端的连接器。实测中企查查等外部数据源接得上，但 WorkBuddy 混入了错误的网络信息。

## 插件：连接器、技能、专家合一

5.12.0（2026-11-23）新增插件市场，「将连接器、技能、专家统一整合为『插件』概念」，在会话「+」号中统一管理安装、开关和授权；旧版本已连接的连接器升级后自动安装对应插件（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。5.12.1（11-27）在「发现」入口加了插件引导，并修复引用腾讯文档、资料库、ima 文档时列表为空，连接器名称含特殊字符或不同服务工具重名导致对话失败，以及命令执行时意外安装连接器或为未启用的连接器发起授权（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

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

光锥智能 8 月的实测提到，WorkBuddy、Trae Work、Kimi Work 先后接入东方财富、Wind 等金融信息源（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）。云电脑（BETA）下，连接器市场只显示支持云端使用的连接器（[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})）。

腾讯官网面向国际用户的文章则称，WorkBuddy 通过内置连接器或 MCP 访问共享盘、团队笔记和消息，支持的服务「包括 Canva、GitHub、Morningstar、Notion 等」（[腾讯官网文章]({{< relref "/docs/workbuddy/sources/official/2026-10-12-tencent-six-apps" >}})）。这份清单与国内帮助中心的清单没有重合。

## 授权粒度与失效处理

权限边界（[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})）：

- 每个连接器独立授权，不主动定时抓取，不超出用户已有权限；自定义连接器的访问范围由用户配置决定。
- 收集 OAuth Access/Refresh Token 或用户手填的 API 密钥，「凭据由 WorkBuddy 维护以便代您调用」。
- 连接器自身的读写不消耗积分，对外部数据的理解和汇总才消耗。

以 QQ 邮箱为例，扫码授权后申请的权限是账号信息、读取收件箱近一个月的邮件、发送邮件，以及可选的删除邮件（移入「已删除」）（[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})）。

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

光锥智能称 WorkBuddy 的技能与 MCP 积累在同类产品中最全，另有「专家」层，围绕场景封装角色定义和行业背景（如小红书、公众号写作），作者称之为介于 Skill 与数字员工之间的「中间态」（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）。同文的企查查 MCP 对比中，Trae Work 准确取回了企查查的全部信息；WorkBuddy 的技能在企查查数据之外加了网络检索验证，结果更丰富，但混入了错误信息，答案需要人工鉴别（[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})）。

电脑操控（11-20 公测）把没有接口的桌面软件也纳入可操作范围：三哥称它「不需要你建立任何MCP连接」就能跨应用操作（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})）；cxuanAI 把它定位为对付没有 API、没有 MCP、没有网页版的闭源桌面软件（微信、企业微信、WPS、企业本地客户端）的办法，并建议「能用 MCP / API 解决的，绝对别用 Computer Use」，能用浏览器操控的也不要用桌面 GUI（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）。

跨设备迁移不带 MCP 配置，换电脑后连接器要重新配（[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})、[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})、[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})）。

推断：WorkBuddy 的扩展面主要靠技能和 MCP，而不是官方逐个对接的连接器。官方连接器几乎都是腾讯自家服务，第三方服务要靠用户或开发者通过 MCP、Skill 接入。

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

阿言er 把 WorkBuddy 和千问办公列为把文件、通信、工作流接进既有入口的办公向产品，并提醒「装了技能，也不等于扩大了权限」（[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。黑咖啡全景解读认为国内产品的关键问题是生态围墙，缺少真实连接器和操作权限就难把事情办完（[黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})），该判断泛指国内产品，未特指 WorkBuddy。

## 资料缺口

- 国际版的连接器清单（Canva、GitHub、Morningstar、Notion 的出处与上线时间）。
- 微信支付插件的支付限额、确认流程；美团助手的形态。
- 连接器的数量；技能数（目前只有全天候科技的「超过 20 万」）与第三方开发者上架的审核规则；SkillPay 的分成。
- 支持云端使用的连接器清单；插件市场的上架与审核规则。
- 微信（非企业微信）本身能否作为数据源被读取。

## 主要资料

- 官方：[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})（连接器机制、授权与失效）、[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})（公共与个人授权）、[帮助：技能]({{< relref "/docs/workbuddy/sources/official/2026-10-16-help-skills" >}})（技能市场）、[腾讯官网文章]({{< relref "/docs/workbuddy/sources/official/2026-10-12-tencent-six-apps" >}})（国际版服务清单）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（连接器与生态的时间线）、[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})（云电脑下的连接器）
- 媒体：[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})（企业微信接入实测）、[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})（开放平台规模、SkillPay、腾讯地图、中顺洁柔）、[光锥实测]({{< relref "/docs/workbuddy/sources/media/2026-08-07-guangzhui-hands-on" >}})（金融信息源、专家、企查查对比）、[品玩]({{< relref "/docs/workbuddy/sources/media/2026-08-14-pingwest-beyond-office" >}})（HTML 与 CSV）
- 社区：[掘金：DPE 数字样机实测]({{< relref "/docs/workbuddy/sources/community/2026-12-03-juejin-dpe-digital-twin" >}})（第三方插件接入）、[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})（电脑操控与 MCP 的取舍）、[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})、[郭震：多电脑任务迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-30-guozhen-cross-device-migration" >}})、[gdplay：换电脑任务迁移]({{< relref "/docs/workbuddy/sources/community/2026-11-15-gdplay-cross-device-migration" >}})（迁移不带 MCP）、[数智奔流企业微信实测]({{< relref "/docs/workbuddy/sources/community/2026-10-19-shuzhibenliu-wecom-hands-on" >}})（企业微信深度融合）、[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[黑咖啡全景解读]({{< relref "/docs/industry/sources/community/2026-11-01-heikafei-personal-agent-panorama" >}})
