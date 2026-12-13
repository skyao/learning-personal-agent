---
title: "WorkBuddy：隐私"
linkTitle: "隐私"
weight: 90
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  WorkBuddy 的隐私说明散在各功能页：记忆仅本人可见、不与第三方共享；自定义模型与本地模型可让数据不经 WorkBuddy 或不出本机。是否用于训练、保存多久、能否导出，资料都没有回答。Buddy One 让 WorkBuddy 检索腾讯文档、会议、ima 中已授权的内容，云电脑的任务与产物存在云端；电脑操控会截屏、读取任意窗口的内容；12 月回归的远程控制新增防窥模式。
---

## 概要

- 记忆默认开启，官方称仅本人可见、不涉及第三方共享、只用于个性化服务；关闭或删除后停止用于后续对话，但已生成的输出不追溯撤回。
- 数据流向因功能而异：内置模型经 WorkBuddy；自定义模型的内容直达第三方，WorkBuddy 称除必要情形外不读取、不存储；本地 Ollama 模型则不出本机。
- 每个功能页都列了收集项（邮箱、定时任务、连接器），并写明调用外部模型、MCP、连接器、通知通道时「发生数据共享」。
- 涉及他人信息时，官方把责任交给用户：提交前须确认已获授权。
- 数据范围在扩大：Buddy One 跨产品检索只覆盖已授权、已同步的内容；云电脑任务的产物存在云端，可以生成公开链接；企业微信中的聊天记录由独立 Agent 保护，WorkBuddy 不能直接读其他员工的聊天。
- 敏感信息有本地一层处理：社区实测中，读取含密码的文件会被拦截，选加密访问后作者称明文不出网。远程控制 12 月回归时新增防窥模式，远程操作时电脑本地黑屏或显示屏保。
- 资料中没有训练用途、保存期限、导出与账号删除的说明；数据管理页只有分享链接和归档任务的管理。

## 记忆数据

记忆页写明（[帮助：记忆]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-memory" >}})）：记忆默认开启，仅用户本人可见，遵循隐私政策，「记忆功能不涉及第三方共享」，数据只用于产品内部的个性化服务；提取由 WorkBuddy 自费完成。关闭记忆后停止提取新记忆；关闭或删除条目后，相应数据停止用于后续对话，但「已生成的输出不会因此追溯撤回」（[帮助：记忆]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-memory" >}})）。页面没有说明已提取的数据是否从服务器删除。机制见[记忆与上下文]({{< relref "/docs/workbuddy/analysis/memory" >}})。

## 数据经过谁：内置、自定义、本地模型

- **自定义模型**：API Key 只存本地 `workbuddy/models.json`、不上传云端（12-08 版模型页仍如此写）；输入直达第三方模型，按用户与第三方的协议处理；WorkBuddy 除完成请求、必要传输、安全审计、故障排查、依法留存外「不读取、不存储相关内容」。接入存在违法违规风险时，WorkBuddy 可依用户协议中止或限制该模型（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。
- **本地模型**：Ollama 让「代码与对话内容不出本机」，官方称适合金融、政企、敏感项目（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）。
- **产物**：4.7.5 起有产物回传开关，可以控制是否把产物回传到云端（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。
- **敏感内容**：安全中心的敏感保护可选「允许加密访问」（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。程序员鱼皮用含虚构密码的 `.env` 文件测试，称敏感内容在本地加密成密文再送模型、结果返回时还原，「明文全程不出网」；他也提到公司要求数据完全不出本机时，可以用设置里内置的「本地模型」引擎（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。这些是作者的描述，没有抓包验证。

内置模型的数据如何处理、是否用于训练，资料没有说明。

## 各功能的收集项

| 功能 | 收集什么 | 资料 |
| --- | --- | --- |
| 我的邮箱 | 必要：邮箱地址、手机号；非必要：邮件正文与附件、收件人地址、邮箱别名；邮件数据由 WorkBuddy 维护，用于代为处理 | [帮助：我的邮箱]({{< relref "/docs/workbuddy/sources/official/2026-07-27-help-mailbox" >}}) |
| 定时任务 | 账户身份、任务提示词与规则、使用行为日志（创建、启停、触发、结果与耗时）；调用外部模型、MCP、连接器、OAuth 平台或通知通道时发生数据共享 | [帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}}) |
| 连接器 | 第三方账号标识、授权凭据、按需读取的第三方业务数据 | [帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}}) |

邮箱数据绑定账号实例，个人版与企业版相互隔离（[帮助：我的邮箱]({{< relref "/docs/workbuddy/sources/official/2026-07-27-help-mailbox" >}})）。项目中转交任务时，原任务的完整对话、调用记录和中间产物会复制给接收方（[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})）。

## Buddy One 与云电脑：数据存放范围扩大

- **跨产品检索**：Buddy One 打通后，WorkBuddy 可以检索腾讯文档、ima 和关联的腾讯会议中的内容；检索范围以各产品实际可访问的内容为准，未授权或未同步的内容检索不到；积分使用资格按产品分别判断，须关联对应账号（[帮助：Buddy One 功能]({{< relref "/docs/workbuddy/sources/official/2026-11-11-help-buddy-one-features" >}})、[帮助：Buddy One 积分]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-buddy-one-credits" >}})）。
- **云电脑**：任务和产物存在云端，任务可以生成公开链接分享；本地技能上传前有敏感信息提示（[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})）。页面没有写云端数据的保存期限。

## 电脑操控：截屏与读取窗口

电脑操控的页面提示，使用中可能截屏或读取窗口内容，相关权限可以在系统设置中收回，也可以把应用列入禁止操作名单（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})）。社区实测中，它读取了同事的微信聊天窗口来整理待办（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）、读取了朋友圈内容（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})）；资料没有说明截图是否上传、保存多久，也没有讨论聊天对象的知情问题。

远程控制的防窥针对的是另一类旁观者：据产品笔记作者三哥 12-11 的文章，5.13.0 灰测版回归的远程控制新增防窥模式，手机远程操作电脑时，电脑本地屏幕黑屏或显示屏保，避免旁人看到操作画面（[WorkBuddy 远程控制回归]({{< relref "/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns" >}})）。

海外版 5.12.0（11-23）起 PC 端可以通过邮箱验证注销个人账号（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})），这是资料中第一次出现注销功能；国内版资料仍没有。

## 他人的信息

记忆页要求，会话中涉及他人个人信息时，用户「请在提交前确认已获得相关授权」（[帮助：记忆]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-memory" >}})）。企业微信中，据全天候科技，聊天记录由独立的聊天记录 Agent 保护，「避免WorkBuddy直接访问其他员工的聊天内容」（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）；聊天消息的读取、检索由企业微信助手「大圆」按授权范围承接（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）。资料仍没有说明群成员的信息被 WorkBuddy 读取后如何保存。阿言er 的通用建议是，接入飞书或微信前，先要解释谁能看到资料（[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

## 删除与管理

12-08 版助理页写明，解绑某个即时通讯平台后，该平台的接入配置从本地删除，已执行任务的历史记录保留在本地、不因解绑清除（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）；页面没有说明手机端平台上的聊天记录如何处理。

数据管理页（[帮助：数据管理]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-data" >}})）只有两项：「我分享的文件」可复制链接、下载、取消分享，取消后他人无法再通过链接访问；「已归档任务」可删除（删除后不可查看和继续对话）或取消归档。各功能页的声明区写明这些说明是服务协议和隐私保护指引的组成部分，与协议原文不一致时以原文为准（[帮助：记忆]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-memory" >}})、[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）。

12-11 的国际版签到积分页是海外版资料中少有的数据处理说明：为判断签到资格和发放奖励，可能处理账户状态、订阅状态、签到与奖励记录，「仅用于资格校验、奖励计算、风控审核、排障与合规留存」，按 WorkBuddy AI 隐私政策和适用的数据保护法处理（[国际版签到积分]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-check-in-credits" >}})）。

## 资料缺口

- WorkBuddy 隐私政策与服务协议原文。
- 对话、文件、记忆是否用于模型训练，默认设置与退出方式。
- 各类数据的保存期限；导出与注销账号（只有海外版 PC 端可注销，国内版资料中没有）。
- 企业微信群聊中第三方成员信息被读取后的保存；企业版的数据归属。
- 云电脑数据的保存期限与存储地区；电脑操控截图是否上传、保存多久。
- 海外版的数据存储地区与适用法规。

## 主要资料

- 官方：[帮助：记忆]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-memory" >}})（记忆数据）、[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})（自定义与本地模型的数据流向）、[帮助：我的邮箱]({{< relref "/docs/workbuddy/sources/official/2026-07-27-help-mailbox" >}})、[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})、[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})（收集项）、[帮助：数据管理]({{< relref "/docs/workbuddy/sources/official/2026-07-08-help-data" >}})（数据管理）、[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})（转交）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（产物回传开关、海外版注销）、[帮助：Buddy One 功能]({{< relref "/docs/workbuddy/sources/official/2026-11-11-help-buddy-one-features" >}})、[帮助：Buddy One 积分]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-buddy-one-credits" >}})（跨产品检索的授权范围）、[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})（云端产物）、[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})（解绑后历史记录留在本地）、[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})（敏感保护）、[国际版签到积分]({{< relref "/docs/workbuddy/sources/official/2026-12-11-intl-check-in-credits" >}})（国际版签到的数据处理）
- 媒体：[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})（企业微信聊天记录的保护）、[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})（「大圆」承接聊天消息）
- 社区：[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})（电脑操控读取的内容）、[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})（敏感保护的加密访问、本地模型）、[WorkBuddy 远程控制回归]({{< relref "/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns" >}})（远程控制的防窥模式）、[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})
