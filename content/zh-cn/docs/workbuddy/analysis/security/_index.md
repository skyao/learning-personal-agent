---
title: "WorkBuddy：安全"
linkTitle: "安全"
weight: 80
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  WorkBuddy 的安全设计是本机沙箱加分级审批：默认权限下删除、执行脚本、敏感路径写入、越界联网要确认，另有删除保护、自动备份、凭证检测。AI 审查与提示注入防护默认关闭；日志披露过沙箱逃逸、审批被绕过等修复。11 月公测的电脑操控与 10 月的远程控制插件把操作面扩大到整台电脑，官方建议敏感操作时「保持在场」；社区实测显示它另有禁止操作的应用列表、内置的禁止与确认分级，并受命令白名单约束。12 月回归的远程控制新增防窥模式；5.13.0 修复了卸载插件时连接器授权实际未撤销等问题。
---

## 概要

- 两种权限模式：默认权限下高风险动作逐项确认；完全访问权限关闭全部二次确认，是对整个客户端生效的全局开关。权限页建议只在隔离环境短时使用，定时任务页却把它标为「推荐」。
- 本机防护层次多：沙箱规则（路径、命令、域名三类，各分允许、询问、拒绝）、删除保护与批量删除审批、修改前自动备份、凭证类敏感信息检测与加密流转、网络规则。
- 针对模型本身的防护（模型行为审查、工具内容注入防护、AI 智能审批）三个开关默认全部关闭，完全访问模式下也不启用。
- 远程指令做多层来源校验，高风险操作在已绑定的聊天平台上确认；12-08 版接入指南写明沙箱设置与操作审批规则同样适用于远程发起的会话。邮件内容只作参考输入，不能覆盖安全规则。
- 程序员鱼皮 12-04 的实测记录了两处具体行为：默认权限下删除相邻目录的普通文件，没命中规则时直接移进回收站、不弹窗；读取含密码的 `.env` 文件会弹出拦截卡，可选加密访问。
- 技能是主要风险点：官方明说非官方 Skill 可能有提示注入、越权、后门，安装前自动扫描。
- 新的操作面：电脑操控（11-20 公测）直接操作任意软件界面，官方建议登录、授权、支付、提交、删除等操作时保持在场、实时监控；用户可以列出禁止它操作的应用，据社区作者解读，技能内置支付转账、改密码、代发群聊与朋友圈等「绝对禁止」项；远程控制插件要求屏幕录制与辅助功能权限，手机可以操作整台电脑，被控端显示共享状态；据社区文章，远程控制在 5.13.0 灰测版回归时新增防窥模式，远程操作时电脑本地屏幕黑屏或显示屏保。
- 企业侧靠隔离和授权：企业微信里聊天记录由独立 Agent 保护，发消息前须确认；有企业为 WorkBuddy 单独建数据环境、不开放核心数据库。5.13.0（12-09，灰度中）新增高级用量策略、套件强制下发，以及移动端登录与远程连接的独立开关。
- 更新日志记录了沙箱逃逸攻击链、通配符绕过规则、子 Agent 与 plan 模式绕过审批等修复；12 月又修了命令确认弹窗不显示命令、卸载插件未真正撤销连接器授权、关闭锁屏运行后定时任务仍在锁屏时执行。资料中没有外部披露的漏洞、安全事件或漏洞赏金。

## 默认权限与完全访问

权限模式的入口是输入框底部的常驻按钮，日常建议用默认权限（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。默认权限下需要确认的操作（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）：

- 写入受保护或敏感路径；
- 删除受保护文件、重要目录，或批量删除；
- 执行脚本命令或外部程序；
- 命中安全中心规则的网络访问或敏感能力。

取消确认则跳过该步，5.4.4 起拒绝单步权限只跳过当前步骤（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

完全访问权限关闭上述确认，对当前客户端所有已有和新建任务生效；开启时弹窗列出放开的能力：文件操作、终端命令、访问互联网，文件可访问「计算机上任意位置」（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。权限页写明它「并非更安全，只是把确认环节交给 AI 自动通过」，建议只在 Docker、虚拟机、临时目录等隔离环境中短时使用（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。但定时任务页把「完全访问权限」标为推荐，理由是任务可以无人值守（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。两页口径相反，矛盾见[持续执行]({{< relref "/docs/workbuddy/analysis/continuous-execution" >}})。5.12.1（11-27）起命令执行选「单次允许」后不再重复弹出相同确认，5.12.3（12-04）修复命令确认弹窗不显示将要执行的命令、确认后才出现在对话中（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。5.9.1 起，视频生成等高积分工具在完全访问模式下也要先征得同意（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

该设置不跨设备生效，每台客户端独立管理（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。

程序员鱼皮 12-04 的教程把权限模式、删除保护、自动备份、敏感保护概括为「四重安全护栏」，建议平时保持默认权限（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。他实测发现，默认权限下让它删相邻目录的普通文件，「只要没命中黑名单规则，它可能会直接移进回收站，不会每次弹窗」，建议把存放核心合同或财务数据的目录在「安全中心 → 文件安全」里加保护规则（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。这与权限页的写法一致：需确认的是受保护文件、重要目录和批量删除，普通文件不在其列（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。

## 沙箱、删除保护与备份

安全中心的「沙箱安全」是总开关，规则分文件路径、命令前缀、域名或 URL 三类，每类可设允许、询问、拒绝（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。其他防护（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）：

- **删除保护**：开启后优先移到回收站；批量删除审批在一次删除达到设定数量（默认 50）时触发，须先开启删除保护。
- **自动备份**：修改已有文件前生成快照，默认开启；所有会话共享备份空间，默认上限 3000 MB，不足时清理最早的备份。页面明说默认权限「不能替代备份」，建议为任务新建文件夹、只放副本。
- **网络规则**：远程 HTTP 请求默认询问，本地 HTTP 请求默认放行，白名单域名不受限；2026-11-09 新增 HTTP 类 MCP 连接同样受域名规则管控，每次重定向后重新判定，规则服务不可用时阻止连接、「不会自动降级放行」。macOS 可开网络严格模式。
- **工具管控**：可按工具、MCP 服务及单个工具启用或禁用，禁用后调用前即被拦截。
- **审计中心**：记录拦截与放行日志，可导出。

## 凭证与敏感信息

敏感保护默认开启，内置规则库覆盖常见凭证类型，用关键词、正则、熵值检测（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。输入侧可选允许访问、允许加密访问（推荐）、禁止访问；选择加密时，明文以密文参与上下文流转，输出时自动还原；执行命令、联网搜索、抓取网页等对外动作前做输出检测（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。程序员鱼皮用一个含虚构密码的 `.env` 文件测试，读取时立即弹出拦截卡，选「允许加密访问」后，作者称敏感内容在本地加密成密文再送模型分析、结果返回时还原，「明文全程不出网」（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）；这是作者的描述，没有抓包验证。

连接器凭据（OAuth Token、API 密钥）由 WorkBuddy 维护（[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})）；自定义模型的 API Key 只存在本地 `workbuddy/models.json`、不上传云端（12-08 版模型页仍如此写，[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）；同页的安全提示要求不要分享 API Key，接入第三方模型前阅读其协议与隐私政策，接入存在违法违规风险时 WorkBuddy 可依用户协议 §8.3.2 中止、限制或禁止该模型（[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})）；飞书、钉钉、QQ 机器人的凭证要用户自己保管，QQ 的 AppSecret 不明文保存、二次查看强制重置（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。

## 针对模型的防护：默认关闭

「AI 安全防护」分组有三个开关，默认全部关闭（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）：

| 开关 | 作用 |
| --- | --- |
| 模型行为智能审查 | 执行前用 AI 识别高风险操作 |
| 工具内容注入防护 | 识别工具返回内容中的诱导指令，疑似风险时先经用户确认再进入模型上下文 |
| AI 智能审批 | 由 AI 代为审批，可选仅风险提示或自动审批 |

「允许完全访问」模式下不启用 AI 安全防护（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。

推断：WorkBuddy 的默认防线是规则与人工确认，而不是独立的审查模型。提示注入防护需要用户自己打开，而最容易需要它的无人值守场景（完全访问）恰好不启用它。

## 远程、邮件与技能

- **远程指令**：12-08 版助理页新增「远程控制安全边界」一节：绑定身份（可换绑不同移动端平台）、对每条远程指令执行多层来源校验、涉及文件删除、系统配置修改、批准命令执行等操作须确认后方可执行；敏感操作的确认在已绑定平台上发起，用户可查看操作内容再决定（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）。同日版本的接入指南写明「沙箱设置、操作审批规则仍然适用于远程发起的会话」；QQ 机器人遇到删除文件、执行脚本等高风险操作先在 QQ 中确认，拒绝则不执行；企微机器人可用「可见范围」限定哪些员工、部门可以使用；私有化企业微信的自定义地址只接受 `ws://` 或 `wss://`（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。5.13.0（12-09，灰度中）新增移动端登录与远程连接的独立开关，可按渠道配置生效范围（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。4.9.1 起可在即时通讯中用文字回复审批，同版修复企微机器人把「跳过」高危指令当作「拒绝」处理（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。
- **邮件**：WorkBuddy 以独立助手身份收信，邮件内容仅作参考输入，「不会覆盖 WorkBuddy 的安全规则」，附件经安全扫描；但官方也声明不代为判断邮件内容是否适合发送（[帮助：我的邮箱]({{< relref "/docs/workbuddy/sources/official/2026-07-27-help-mailbox" >}})）。
- **技能**：官方提示 Skill 可能把输入发往第三方，非官方 Skill「可能存在恶意提示词注入、越权访问、后门程序等隐患」，Skill 以用户本人身份执行，删除、批量写入、资金类操作建议先小范围验证（[帮助：技能]({{< relref "/docs/workbuddy/sources/official/2026-10-16-help-skills" >}})）。4.7.5（03-30）起安装 Skill 前自动扫描恶意脚本与风险行为（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。
- **项目**：公共授权连接器的调用日志只有管理员可见，用于审计；项目权限按角色管控（[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。
- **连接器授权**：天工开智称每个连接器单独授权、连哪个开哪个，范围不超过用户本人权限，可随时解绑；授权邮箱时作者因为有私人邮件犹豫了几秒（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。据 IT之家，iWork 连接器连接时有授权弹窗；用户也可以先让它只读取内容、列出修改建议，确认后再修改（[WorkBuddy 接入苹果三件套]({{< relref "/docs/workbuddy/sources/media/2026-12-08-ithome-workbuddy-apple-iwork" >}})）。

## 电脑操控、远程控制与云电脑

- **电脑操控**：据 IT之家报道，11-20 公测的电脑操控能识别界面并点击、输入、滚动，不需要目标软件开放接口；须在客户端开启并完成授权。官方建议涉及登录、授权、支付、提交、删除等敏感操作时「保持在场，实时监控」（[IT之家：电脑操控公测]({{< relref "/docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta" >}})）。报道没有说明这些操作是否经过沙箱规则或审批，社区实测补充了一部分：
  - 页面提示可以随时停止，使用中可能截屏或读取窗口内容，权限可在系统设置中收回；设置中可以添加「禁止操作的应用」，作者把微信、密码管理、照片设为禁止；涉及积分消耗的操作会先征求同意（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})）。
  - 它受安全中心的命令白名单约束：小虎在 Windows 上首次使用时一执行就报「schtasks.exe 操作被拒绝」，卡了几天，删掉命令安全里的 schtasks.exe 条目并重启后才恢复（[掘金：电脑操控踩坑实测]({{< relref "/docs/workbuddy/sources/community/2026-11-22-workbuddy-computer-control" >}})）。
  - cxuanAI 据本地技能文件转述了三档规则：支付转账与金融应用、改密码或换绑核心账号、游戏挂机、代替用户在群聊、朋友圈、公开频道发消息「绝对禁止」；发私信或邮件、删数据、改非核心设置、分享导出文件先确认；只读检查不需确认；另有系统内置的合规拒绝名单（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）。
  - 另两篇实测记录到确认环节：路人甲TM 称碰到登录、授权、支付这类操作，它把前面的准备做完，「最后一步由我确认」，不会一路点到底（[电脑操控 Blender 实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-lurenjia-computer-use-blender" >}})）；微笑哥让它转发 QQ 邮箱里的一封邮件，弹出的确认框列出发件邮箱、收件邮箱和主题，可选「确认发送」或取消；首次试发微信时它先停下，说系统权限还没开（[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})）。微笑哥的做法是先让它只读、提示词里写明「只读，不发、不删、不转发」、收起无关窗口、把保密群和客户资料留在任务范围外（[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})）。
  - 早先两篇实测对确认环节的描述不一致：三哥在未禁止微信时让它代发私聊消息，文中没有提到发送前的确认（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})）；cxuanAI 称私聊发消息「正规流程下需要经过你的确认」（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）。
- **远程控制插件**：电脑端须授予屏幕录制与系统录音、辅助功能两项系统权限；控制期间电脑显示屏幕共享状态，可以随时关闭共享、暂停远程（[产品笔记：远程控制]({{< relref "/docs/workbuddy/sources/community/2026-10-27-chanpinbiji-remote-control" >}})）。手机控制的是整台电脑，资料没有说明连接如何认证、是否加密。据产品笔记作者三哥 12-11 的文章，该功能 10 月上线后曾无说明下线，在 5.13.0 灰测版以 Beta 回归，WorkBuddy Remote 插件升到 V1.1.0.97，「设置」里新增多显示屏管理和防窥模式：手机远程操作时，电脑本地屏幕黑屏或显示屏保，避免旁人看到操作画面（[WorkBuddy 远程控制回归]({{< relref "/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns" >}})）。防窥模式不见于更新日志；同版日志有一条「修复远程桌面远端程序被误关闭」（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。
- **云电脑**：把本地技能上传到云端前，提示用户确认不含敏感信息，检测到 Token、API Key 时要再确认风险（[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})）。

推断：WorkBuddy 原有的防线（沙箱规则、逐项审批）建立在「模型调用工具」的路径上。电脑操控以模拟点击操作任意软件，按路径、命令、域名设的规则管不到它在界面上点了什么；从社区实测看，它的约束是另加的一层：应用黑名单、技能内置的禁止与确认分级，加上它启动辅助程序时仍要过命令白名单。这一层的规则目前只见于社区作者的解读，官方文档没有写。远程控制则把键鼠直接交给手机，没有类似的分级。

## 企业环境：独立 Agent 与数据隔离

企业微信接入中，发送文本、链接、文件前须手动确认接收对象和内容，建群时弹出确认框；调用受企业认证与授权范围限制（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})）。据全天候科技，企业微信用独立的聊天记录 Agent 保护隐私，WorkBuddy 不能直接访问其他员工的聊天内容；中顺洁柔为 WorkBuddy 建了独立数据环境，只开放筛选后的数据、按员工身份设权限，仍未开放核心数据库；企业版的安全、可观测、管理能力是腾讯收费的依据，苏宁易购借可观测中心分析任务轨迹（[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})）。5.13.0（12-09，灰度中）又加了几项企业管控：高级用量策略（在总用量限额上叠加单个模型的最高限额）、套件强制下发、企业版意见反馈弹窗智能诊断入口可管控（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。人人都是产品经理作者「拆个产品」比较三家办公 Agent 的治理时称，WorkBuddy 的可观测中心解决的是「看得见消耗」，豆包工作沿用飞书权限体系，千问办公试图把「数字员工」纳入 HR 与 IT 双重治理（[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})）。智东西认为，权限怎么划分、敏感操作谁来审批，决定了 AI 能接手多少工作（[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})）。

## 更新日志披露的安全修复

日志中与安全直接相关的修复（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：

| 版本 | 修复 |
| --- | --- |
| 5.1.0（06-13） | `~/.workbuddy/binaries` 写保护缺失导致的沙箱逃逸攻击链；沙箱通配符 `*` 跨目录边界绕过安全规则；完全访问权限会话仍走沙箱；plan 模式下代理调用跳过审批 |
| 5.1.1（06-14） | binaries 目录加写保护阻断逃逸攻击链 |
| 5.2.6 | 文件下载接口缺少安全响应头带来的潜在 XSS 风险 |
| 5.3.3（07-21） | 子 Agent 编辑文件未走沙箱审批 |
| 4.21.0（04-28） | 新增连接器代理的 DNS Rebinding 防护与 Bearer 强校验 |
| 5.12.3（12-04） | 命令确认弹窗不显示将要执行的命令、确认后才出现在对话中；升级后首次点击桌面快捷方式反复弹出「无法安全启动」；后台任务运行期间切换权限模式后下一轮任务无法继续 |
| 5.13.0（12-09，灰度中） | 卸载插件时勾选同时取消连接器授权、实际未撤销；付费模型使用内置音频转写时未弹出计费确认 |
| 5.13.1（12-10，灰度中） | 关闭锁屏运行后定时任务仍在锁屏状态下执行 |

这些都是厂商自述的修复，没有披露发现者、影响范围或是否被利用。

推断：12 月的几条与上半年的沙箱逃逸不同，不是攻击面上的漏洞，而是用户的控制没有按预期生效：确认时看不到命令、取消授权没有撤销、关掉锁屏运行仍会执行。用户以为已经收回的权限，在修复前其实还在。资料中没有 WorkBuddy 的外部漏洞报告、安全事件或漏洞赏金计划。

## 社区的使用习惯：隔离目录、先备份、先只读

几篇实测的安全做法相近：

- 天工开智让它动文件前先备份原文件夹、完成后自行核对（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。
- 掘金作者鹿邑网爬解读官方课程时给的「三条上手红线」之一是做沙盒隔离：工作空间别放系统盘，单独建一个 `WB_Workspace` 目录，只拷入要处理的文件再授权，不要开放整个磁盘根目录或核心隐私文件夹（[免费官方课解读]({{< relref "/docs/workbuddy/sources/community/2026-12-08-juejin-opc-course" >}})）；这一条是文章作者的建议，没有说明是否出自课程原文。
- 安装第三方技能前先让 WorkBuddy 检查安全性（[一句话做短视频]({{< relref "/docs/workbuddy/sources/community/2026-12-03-beike-bb-video-shorts" >}})）；可编辑海报技能的安装提示词要求「新增依赖、修改系统设置或接入收费服务」前先说明并等用户确认（[可编辑海报技能]({{< relref "/docs/workbuddy/sources/community/2026-12-07-juzi-editable-design-poster" >}})）。

第三方只有泛指的观点：阿言er 强调「权限由软件执行，而不是由模型自行宣布」（[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）；易论AI 对谈嘉宾称提示注入「次数一多，总会有一次中招」（[易论AI 对谈]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})）。

## 资料缺口

- 外部安全审计、渗透测试、漏洞赏金；5.1.0 沙箱逃逸问题的发现经过与影响。
- 微信支付插件的支付确认与限额设计。
- 云电脑的隔离方式。
- 电脑操控安全规则的官方说明（禁止与确认分级目前只见于社区作者对本地文件的解读）；远程控制插件的认证与加密方式。
- 三个 AI 安全防护开关实际使用的模型与误报率。
- 远程控制防窥模式的官方说明；远程控制下线与回归的原因。
- 敏感保护「加密访问」的加密方式，以及模型如何处理密文（目前只有社区作者「明文全程不出网」的描述）。

## 主要资料

- 官方：[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})（权限模式、沙箱、备份、敏感保护、AI 安全防护）、[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})（技能上传的敏感信息提示）、[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})（定时任务对完全访问的推荐）、[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})、[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})（远程安全边界、远程会话沿用审批规则、凭证保管）、[帮助：我的邮箱]({{< relref "/docs/workbuddy/sources/official/2026-07-27-help-mailbox" >}})（邮件防操控）、[帮助：技能]({{< relref "/docs/workbuddy/sources/official/2026-10-16-help-skills" >}})（技能风险）、[帮助：连接器]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-connector" >}})、[帮助：模型配置]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-model" >}})（凭据存放、第三方模型的安全提示）、[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})（审计）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（安全修复、5.13.0 企业管控与远程连接开关）
- 媒体：[IT之家：电脑操控公测]({{< relref "/docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta" >}})（电脑操控的官方建议）、[智东西企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-zhidx-wecom-hands-on" >}})、[爱范儿企微实测]({{< relref "/docs/workbuddy/sources/media/2026-10-14-ifanr-appso-wecom-hands-on" >}})（企业微信中的确认）、[全天候科技]({{< relref "/docs/workbuddy/sources/media/2026-10-30-quantianhoukeji-buddy-one-integration" >}})（独立 Agent、企业数据隔离）、[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})（先备份、连接器授权）、[WorkBuddy 接入苹果三件套]({{< relref "/docs/workbuddy/sources/media/2026-12-08-ithome-workbuddy-apple-iwork" >}})（iWork 连接器先只读）
- 社区：[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[掘金：电脑操控踩坑实测]({{< relref "/docs/workbuddy/sources/community/2026-11-22-workbuddy-computer-control" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})（电脑操控的禁止列表、命令白名单与分级规则）、[电脑操控 Blender 实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-lurenjia-computer-use-blender" >}})、[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})（电脑操控的敏感操作确认、邮件确认框与只读用法）、[产品笔记：远程控制]({{< relref "/docs/workbuddy/sources/community/2026-10-27-chanpinbiji-remote-control" >}})（远程控制的系统权限）、[WorkBuddy 远程控制回归]({{< relref "/docs/workbuddy/sources/community/2026-12-11-workbuddy-remote-control-returns" >}})（远程控制回归与防窥模式）、[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})（四重护栏、删除不弹窗、敏感保护拦截）、[免费官方课解读]({{< relref "/docs/workbuddy/sources/community/2026-12-08-juejin-opc-course" >}})、[一句话做短视频]({{< relref "/docs/workbuddy/sources/community/2026-12-03-beike-bb-video-shorts" >}})、[可编辑海报技能]({{< relref "/docs/workbuddy/sources/community/2026-12-07-juzi-editable-design-poster" >}})（隔离目录与技能安装前检查）、[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})（三家治理方式对比）、[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})、[易论AI 对谈]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})（通用观点）
