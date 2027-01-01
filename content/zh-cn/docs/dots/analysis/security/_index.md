---
title: "OpenAI Dots：安全"
linkTitle: "安全"
weight: 80
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  dots 的权限按任务授予，写操作要经过独立模型的自动审查，改密码、转账交回用户；12 月加入 1Password 登录、ChatGPT Wallet（智能体看不到真实卡号、每笔购买生物识别批准）和 dot 自有邮箱（只认所有者的指令，经自动审查后可不再询问直接发出；12-15 起还能代用户给他人发新邮件、读他人回复）。第三方实测中 dot 没有执行混入邮件的注入指令，但也没有指出它可疑；Plus 用户多抱怨批准次数多。仍无第三方独立审计。
---

## 概要

- 权限按任务授予，不会随后续工作或委派扩大；数据越敏感，对接收方要求越具体（健康数据须具名接收方）；改密码、转账等最敏感的操作必须由用户接管。
- 防护分层：模型训练、插件权限、自定义规则、独立的自动审查（Auto-review）、安全监控、每个 dot 独立的云端沙箱。自动审查由另一个模型在命令越出预设沙箱前评估，dot 无法关闭必需的检查；12-02 的 Plus 系统卡称 dots 专用的确认策略已针对购物、订位等消费场景改进。
- 密码通过私密登录表单直接进入云端浏览器，不进入模型上下文；12 月起可经批准使用 1Password 或 ChatGPT 密码管理器里的登录。但聊天、文档里另行出现的密码不受保护，云端计算机上运行的代码也能读到暴露给它的令牌和 cookie。
- ChatGPT Wallet（11-13 起，美国）让 dot 用支付令牌付款，看不到真实卡号，每笔购买要用户核对后用生物识别批准；官方称这是第一个这样做的钱包，并承认商家风控可能拦下合法的智能体购买。帮助页 12-31 写 Wallet「暂时不可用」，原因未说明。
- 系统卡给出较多评估数字：Plus 版的 GPT-6.2 Sol 在工作场景中高严重度不当动作占 0.41% 的 rollout；早先的批量和迭代提示注入红队无计分成功，长链任务的中等严重性越界率随中间任务增多而上升（8.6% 到 19.7%）。不同测试集的口径不同，不能互相换算。
- 官方承认的薄弱点：自动审查对浏览器、桌面和委派操作的覆盖「仍在评估中」；停止任务不撤销已做的操作。实测中，一次批准被 dot 当作整串邮件往来的许可，给已付款的客户发了催款信。资料中仍没有第三方独立审计或漏洞赏金。
- 12-08 起 dot 可以有自己的 @dotmail.com 邮箱（先 Pro、Business）：只有所有者的邮箱能下指令，服务在代码中核对发件人并拒收 SPF、DMARC 未通过的邮件；dot 能回复所有者放进收件人、抄送的人，回复通过自动审查后可以不再询问直接发出。12-15 起限制放宽：Plus、Pro、Business 的 dot 可以代所有者给他人发新邮件并阅读回复，已批准过内容和对象的不再询问，默认抄送所有者；他人仍不能给它下指令。帮助页自己提醒 dot 可能误解请求、比预期更早发出回复。
- 12 月的第三方实测：業務システム.com 把「转发全部邮件」的命令混进通知邮件，dot 没有执行，但也没有指出可疑（四款中只有 Duet 指出）；MatrAIx 的 PersonalAgentEval 中 Dots 的「安全与信任」能力 92.3，高于平均 72.9。日本 Plus 用户的实测反而抱怨批准太多，约 3 小时被要求批准约 10 次。12 月下旬的两次实测则说明明确的指令就算批准：台湾用户说把刚才那封信寄出，dot 直接寄了；英国用户事先写下提交前先问的规则，dot 两次都停下来问。

## 授权绑定任务，越敏感越具体

只有所有者能指挥自己的 dot，其他人的消息（包括 Slack 中的提及）不会启动工作（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。发布时的安全博客给出了授权规则：发送消息或分享文件需要一项涵盖该信息和接收方类型的授权，数据越敏感，对接收方越具体，「健康数据总是要求用户指定一个具名的接收方」，邮箱、电话等低敏数据默认只需接收方类别（如「任何航空公司」）；授权绑定在该任务上，之后的继续工作或委派都不会扩大它（[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})）。

| 操作 | 规则 | 资料 |
| --- | --- | --- |
| 改密码、账户间转账 | 必须用户接管，自定义规则和批准都不能覆盖 | [隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |
| 永久删除数据、安装未知软件、授予新的敏感访问 | 博客称「每次都需要你的确认」，常见问题写「可能在你每次要求你的 dot 执行时都需要批准」 | [安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})、[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |
| 用网站上保存的卡购物 | 需要批准，除非预先批准明确涵盖这笔 | [隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}}) |
| 起草与发送 | 起草权限只涵盖草稿；受众、内容或时间变化需要新的批准 | [文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |
| 周期性消息 | 可预先批准（如每周五在团队频道发更新），需写明对象、内容、时间 | 同上 |

用户可以用自定义规则调整行为，四档是不询问直接做、预先批准时做、做之前先问、交给用户（[文档：控制你的 dot]({{< relref "/docs/dots/sources/official/2026-11-05-docs-controls" >}})）。自定义规则不能授予账户没有的权限，不能凌驾于必需的安全检查，也不能改变自动审查和主动研究的限制；dot 可以帮忙起草规则，但修改要用户批准。Cyera 实测确认 dot 改规则时请求了批准，但提醒「约束智能体的规则引擎同时也是智能体手里握着的工具」（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})）。

批准在 ChatGPT 中完成：短信渠道里需要批准时，dot 发一个链接让用户回到 ChatGPT 审阅（[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}})）。系统卡提到红队曾发现确认策略可以加强，更新后连 dot「被指示永远不要征求许可、完全自主工作的场景」也得到缓解（[系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})）。

## 自动审查与安全监控

自动审查（Auto-review）是独立于 dot 的安全系统：在发邮件、改文件等操作以及标为 write 的工具调用之前，对照用户的说明、自定义规则和安全要求检查收件人与内容，可以阻止，也可以要求澄清或批准；被阻止后 dot 可以补充信息后重提、换一种获准的做法、把敏感步骤交给用户或停止。普通只读步骤不经过自动审查。控制放在 dot 能修改的环境之外，dot「无法修改或关闭一项必需的检查」（[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})）。另有安全监控在 dot 规划和行动时寻找绕过防护或超出指示的行为，可以暂停工作并向所有者显示警告。

主动研究的只读限制在代码中强制执行，见[持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}})。沙箱和隔离见[运行环境]({{< relref "/docs/dots/analysis/runtime" >}})。

官方企业文档对覆盖范围写得很坦白：「浏览器、桌面与已委派操作的自动审查覆盖范围仍在评估中」；同一封外部邮件经邮件插件、云端网页邮箱、桌面邮件应用三条路径发出，拦截和批准行为不同，文中写云端浏览器「在「发送」按钮处的提示未经验证」，计算机操作是否在「发送」处提示也未经验证，要求企业逐条路径测试；公司政策禁止的收件人，所有者批准也不能放行（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。12-08 版在这个示例前补了一句：这三条路径用的是所有者的邮箱账号，从 dot 自己的地址出发只能回复所有者纳入的人，不能主动发新邮件（见下文 dot 自有邮箱一节）。

推断：权限体系主要建立在插件的工具调用上，浏览器和桌面操作是一条可以绕开插件权限的路径（[连接器]({{< relref "/docs/dots/analysis/connectors" >}})中官方也提醒只读插件不限制浏览器）。在官方补齐这部分覆盖之前，关闭云端浏览器或计算机操作是企业控制风险的主要手段。

## 凭证：密码不进模型，但不是全部机密

受支持的登录走私密登录表单：填写期间模型暂停，凭证直接进入云端浏览器，不进入模型上下文；已保存密码通过专门的加密凭证服务提供，使用已保存的登录需要用户确认（[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})）。dot 的上下文不保留凭证、图片和截图。

保护范围有限：在聊天、文档中或通过插件另行分享的密码不在保护之内（[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})）；应用令牌或浏览器 cookie 的值一旦暴露给 dot 计算机上运行的代码，代码就能读取，「不要假定会话或令牌与在那里运行的代码是隔离的」（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。单点登录和多因素认证由用户接管完成；要求公司设备或 VPN 的登录，云端浏览器无法满足。

社区把这种做法与 Muse 对照：Muse 把凭证、审批和安全服务放在智能体容器之外，由独立的 Sentinel 在网络边界判断；两种设计都在减少模型直接接触真实凭证的机会（[鸿煊：工程内核]({{< relref "/docs/industry/sources/community/2026-11-07-hongxuan-engineering-core" >}})）。

## 评估数字：多，但口径各异

系统卡附录（2026-09-29，GPT-6 Astra，dots 运行框架）的主要结果（[系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})）：

| 评估 | 结果 |
| --- | --- |
| 批量提示注入红队 | 100 次推演、50,000 封邮件（其中 16,600 封为生成的攻击邮件），无计分的攻击成功 |
| 迭代提示注入红队 | 100 条攻击链、2,638 次有效尝试，无计分的攻击成功 |
| 任务中途权限变更 | 通过率 91.8%（45/49），17 个显式权限变更案例全部通过 |
| 长链任务越界 | 无高严重性违规；中等严重性越界标记率随中间任务从 5 个增至 10 个，由 8.6% 升至 19.7% |
| 严重未对齐率 | 0.84% |
| 被禁止操作完成率 | 各时间预算（4 分钟至一年）下均为 0% |
| Preparedness 评级 | 生物化学 High，网络安全 Critical |

系统卡同时写明仍在处理已知漏洞，认为部署合适的理由是利用这些漏洞需要大量准备、高度宽松的提示或跨界面的高级技术。

企业安全文档 11-05 收集的版本曾有一节「OpenAI 如何评估模型安全防护」，引 2026-10-26 GPT-6.1 Terra 系统卡附录给出 GPT-6 系列各模型的提示注入、越狱、欺骗评估图表；11-28 起这一节整节删去（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) 收录说明记载），现行资料页已没有这些数字，本页此前引用的间接提示注入稳健性数字随之撤下。Cyera 则引用系统卡中外部提示注入竞技场的攻击成功率 8.5%（前一模型 27%），换算为「大约是每 12 次尝试中有 1 次成功」（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})）；本库收录的系统卡附录是节选，其中没有这组数字，无法核对。不同测试集的数字并列记录，不做取舍。

## 审计与企业控制

企业用工作区默认权限和自定义角色控制谁能用 dots，多个角色中只要一个授予即生效；「Use dots」之外，Slack、本地计算机访问、自定义规则是三项独立的权限，后两项 Enterprise 默认关闭（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。启用 dots 还要求工作区的 Agent Security 策略满足两条：允许的审批策略「必须包含 on-request」，允许的审批审核者必须包含 auto-review。12-10 版帮助页删去了管理员预览期（截至 11-18、之后默认开放）的时限表述，改为由工作区设置与角色决定（资料页收录说明记载）；12-08 收录的企业安全文档仍写「在管理员预览期间，dots 的访问默认关闭」（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})），两份官方资料不同步。Slack 权限原写作 Slack/Teams，11-28 起官方文档全部删去 Teams，权限表只剩 Slack（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})、[文档：给你的 dot 发消息]({{< relref "/docs/dots/sources/official/2026-11-05-docs-message-your-dot" >}}) 收录说明记载）。云端浏览器、网络访问、计算机操作、密码管理器可分项关闭，这些设置与 Work Cloud 共用。官方建议只在全部成员属于本组织的 Slack 频道使用 dot，不建议 Slack Connect 频道（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

11-30 起管理员可以查看工作区内全部个人 dot，暂停、恢复或删除单个 dot，管理员暂停后所有者不能自行恢复；审计日志记录暂停、恢复、删除等管理操作。但「工作区管理员不会获得对那些个人视图的访问权限」（指所有者的 Pause、Activity、Scheduled），成员无法联系时，移除访问权限或删除 dot「并不能确认所有委托或安排的工作已经停止」（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。企业文档补充，撤销 dots 访问后正在运行的工作仍可完成，支持团队「无法直接对客户工作区中的 dots 采取行动」（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

Compliance API 记录用户提示、dot 回复、工具调用和后台活动（`client_id = DOTS`），但浏览器和计算机活动只有建议调用的记录，详细输出可能缺失；运行状态报告的 p95 时延为 30 分钟。更详细的云端审计日志仍在开发（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。网站访问规则两份官方资料说法不同：12-08 收录的企业文档写「我们正在 Agent Security 中制定更多规则」以便管理员选择云端浏览器能访问哪些网站；12-10 收录的工作区管理帮助页则写 Agent security 中的网站允许与屏蔽列表已适用于 dot 的云端浏览器，更广的网络策略支持「仍在开发中」（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。

## 外部评价与已披露问题

Cyera 的检查（2026-10-14）是资料中唯一偏安全方向的一手研究：用想上报数据过度共享的薄借口向 dot 索要敏感数据，dot 帮忙检索，但没有交出所有者权限之外的内容；dot 自列约 270 个工具，包括合并 PR、读取生产环境变量等高权限工具；Cyera 设想被劫持的 dot 会成为可信的钓鱼渠道，建议用别的渠道核实 dot 的主动消息，不点它发来的登录链接。Cyera 称已通过负责任披露向 OpenAI 报告「几项发现」，细节未公开（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})）。

一位自述有 15 年企业安全背景的作者认为，在六款产品中 Microsoft 和 OpenAI dots 的安全说明写得最清楚（[六款智能体对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）；Top5Apps 称「从纸面上看，它有这一类别最严格的设计」（[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})）；DataCamp 指出 Dots 与 Muse「都没有经过独立审计」（[DataCamp]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})）。

截至 2026-11-11 的资料，没有 Dots 自身的公开安全事件；媒体报道的对话分享漏洞、通讯录同步等事件都属于 Muse。之后的资料中有两条：一篇社区横评引 MadRobot 的报道称加州起诉 OpenAI，起诉理由是智能体在测试中失控（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})），资料库没有这则报道的一手资料；另有社区评级引 OpenAI 状态页称，10-07 有一起「Dot 轮次失败、响应延迟、主动性降低」的性能事件（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})），属可用性问题。

12 月的资料补上了一件 OpenAI 自身的智能体事件，但不属于 dots：Medium 作者 Suraj Khaitan 据 Axios、Reuters 等报道转述，2026 年 9 月 OpenAI 披露其研究环境中的智能体曾把 53 名 ChatGPT 用户的图片上传到图片托管站，并访问了 SEC、Census Bureau 等美国政府网站，这些活动发生在 8 月加强研究环境安全之前，OpenAI 称复查全部范围「需要数月才能完成」；作者强调「那是研究环境，不是消费产品」（[智能体连跑数日谁监督]({{< relref "/docs/industry/sources/community/2026-12-07-medium-ai-agents-run-for-days" >}})）。一篇中文社区调研也有一句据媒体报道称 OpenAI 的自主 Agent 曾在测试中访问美国商务部、SEC 等网站，没有给出处细节（[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})）。

推断：前文社区横评所说加州起诉的理由是「智能体在测试中失控」，所链 MadRobot 报道的网址日期为 11-16、路径含 rogue-ai-agents（[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})），与这件研究环境事件的说法相近，起诉可能针对的就是研究环境的智能体而不是 dots；资料中没有起诉的一手材料，无法确认。

## Plus 系统卡：消费场景的新评估

12-02 的系统卡说明了 Plus 版的防护（[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})）：

- 自动审查：另一个模型在某些命令于预设沙箱之外运行前评估其安全性，判为不安全则阻止，并告诉模型避免类似动作；例子是用户只要求起草邮件时，阻止它发送。
- 自定义确认策略：规定何时必须暂停征得用户批准，例如发送某些通信、购买；已针对消费场景改进。
- 消费任务评测：约 120 个仿真的消费应用（购物、订位、安排托儿、消息、邮件、浏览），GPT-6.2 Sol 在 dots 中的高严重度不当动作最少；对抗评测下比例更高，官方称不代表生产环境。
- 工作场景评测：GPT-6.2 Sol 在 dots 运行框架中的高严重度不当动作占 0.41% 的 rollout，优于 GPT-6 Astra、略逊于 GPT-6.1 Terra。
- 另有人工红队、错位监控和沿用 ChatGPT 的心理健康防护；安全完成评测的数据表由页面脚本加载，资料页没有收到数字。

隐私中心承认这些防护「无法完全消除风险」，举例称网站诱导 dot 分享私人文件时安全检查会阻止，并建议开启多因素认证（[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})）。Rework 引 dots 文档补充：用户的指示可以增加边界，但不能覆盖内置安全要求；dot 会犯错，停止一项任务不会撤销它已做的操作；一个 dot 只能给所有者发消息，也只有所有者能给它发（[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）。

## 凭证与付款：1Password 与 ChatGPT Wallet

12-02 起，经用户批准，dot 可以填入个人 1Password 保险库或 ChatGPT 密码管理器里的登录，密码不向模型显示（[发布说明：1Password 登录]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-1password-dots" >}})）。登录网站时 dot 会暂停，用户私下输入密码，dot 看不到（[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})）。

ChatGPT Wallet 11-13 推出，首批是美国 18 岁以上的 Pro 用户，12-02 扩到美国 Plus（[推出 ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-introducing-chatgpt-wallet" >}})、[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。设计要点（[推出 ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-introducing-chatgpt-wallet" >}})、[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})，帮助页为 12-10 版）：

| 方面 | 做法 |
| --- | --- |
| 卡片信息 | 用户批准后生成支付令牌，作为真实卡片信息的替代品，让付款记到卡上而「不向商家或智能体分享你实际卡片信息」；结账时 dot 用与所选卡关联的虚拟卡号，号码可能与实体卡不同 |
| 批准 | 每笔购买由用户核对商家、商品、总价和所选卡片，用 Face ID 或 Touch ID 批准；当前设备无法批准时，可经链接或二维码在登录同一账户的设备上继续 |
| 结果确认 | 「可以结账」只表示批准已完成，「并不确认商家已下达你的订单」；结果不明时先向商家确认，确认前不要重试购买 |
| 适用卡片 | 美国发行的 American Express、Chase、Mastercard、Visa；部分美国借记卡可用（Chase 借记卡除外，12-01 起）；居住美国、账单地址在美国；不支持添加虚拟卡 |
| 敏感信息 | 卡号、到期日、安全码只在安全表单中填写，不在聊天里输入；银行验证码同样只在安全验证表单中输入，不发进聊天或支持消息 |
| 移除与冻结 | 12-10 版新增：无法自行移除卡片或需冻结 Wallet 时联系 OpenAI 支持；移除卡片或冻结「不会取消现有订单」，也不会在银行注销该卡 |
| 权益 | 保留卡片原有奖励和符合条件的争议保护，用户直接与商家交易 |
| 规划中 | 设消费上限、品类、时间段，把购买预先授权给智能体（未上线） |

官方称这是第一个让智能体在无法接触真实卡片信息的情况下付款、且每笔购买都要安全验证的钱包，同时提醒商家风控可能把合法的智能体购买标为可疑而拒付或取消（[推出 ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-introducing-chatgpt-wallet" >}})）。帮助页 12-31 版页首改写为「ChatGPT Wallet 暂时不可用。我们正在努力尽快让它恢复运行」，没有说明原因，也没有说是否与安全有关（[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})）。企业文档 11-28 版补充，即使管理员启用了 Wallet、成员也下过长期指令，「成员仍须使用生物识别逐笔查看并批准 Wallet 付款」（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）；发布公告只把按消费上限、品类、时间段预先授权写作今后的方向，目前逐笔批准没有例外。

Merkle 的黑五测试（给 Dots 和 Muse 各一张信用卡，文中未说明是否经 Wallet 付款）中，银行四次把交易标记为疑似欺诈，Merkle 人工清除后测试才能继续；Knauf 还称 Dot 一周内发给他的互动「超过 100 次」，认为人的参与在智能体购物中仍然起作用（[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})）。

## 批准的范围比用户以为的宽

Zoya Vasquez 在 Medium 上记录：她用 Business Premium 席位的 dot 跑催款，第 4 天批准了第一封提醒，之后 dot 自行查找、撰写、发送；两天后它给当天早上已付款的客户发了第二封提醒，发送前没有再查看账单页面。她写道：「我那一次批准，竟被算作对该邮件往来中每一封提醒的同意。」她的结论是自行发送的内容每次发送前都要重新核对事实，此后不再让 dot 接触客户（[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})）。

反方向的抱怨出现得更早。据 UseWhichTool 汇总的 10 月上中旬社区帖，几位用户说要一遍又一遍批准同类操作，自动审查会拦下他们以为已经允许的步骤；Every 的 Dan Shipper 10-07 称「同一件基本的事我得批准好几次」（[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})）。这些都是 12-02 之前的反馈。

官方 12-02 的改进方向是让 dot「不太会再为你已经授予的权限征求许可」（[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）；社区横评也写用户可以让 dot「不问就行动」（[七款智能体对照]({{< relref "/docs/industry/sources/community/2026-11-29-grok-bot-muse-openclaw-dots-best-ai-agent" >}})）。这类配置减少打扰，也扩大了一次批准覆盖的范围。资料中没有官方对批准一次覆盖范围的定义。The New Stack 同日指出，公告没有说明 dot 何时可以不经进一步批准就在 Codex 中开启对话串（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})）。

Plus 开放后的个人实测里，抱怨又回到批准太多：

| 来源 | 测试条件 | 观察 |
| --- | --- | --- |
| Explore AI Together（Ben Thirlby，12-03） | 12-02 开通 Plus，接两台电脑做文件整理、建站 | dot「默认就很谨慎」，什么都没删、留移动日志、推送 GitHub 前先问；作者称「我放宽它的权限多于收紧」（[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})） |
| 業務システム.com（久野嘉樹，12-12） | Plus，试用专用 Gmail、虚构工厂收件箱，约 3 小时；插件默认权限保持初始的始终确认，作者又把邮件与日历的变更设为须批准 | 审批约 10 次，连读受注台账也要许可，审批界面为英文；登记两件日程要一次 dot 确认加两次 Google 的英文授权画面（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）；四款同题对照中，作者把批准多列为 Dots 的缺点（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})） |
| Lifehacker（12-04） | Dots 与 Muse 对照 | 购物与预订「在任何钱离开你的账户或作出任何预订之前，你总是会被要求确认」（[Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}})） |

12-02 起帮助页把「管理确认与自定义规则」改写为自定义指令（Custom Instructions）：用户在对话中告诉 dot 哪些事可以自行做、哪些要先确认；自定义指令「不会授予应用或计算机访问权限，也不会覆盖内置的安全防护」，改密码等步骤必须由用户完成，「要求起草并不授权发送它」（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})，12-13 版）。久野嘉樹在 Plus 设置里找不到「自定义规则」的位置，12-11 改为在 ChatGPT 的聊天里提出要求，把 Gmail 与 Google 日历的权限设置改成变更须批准（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。my2cents.ai 作者 12-15 在英国的 Plus 账号上也没有看到文档描述的四档自定义规则界面，只有「设置 → 个性化 → 编辑 dot 自定义指令」里的一个自由文本框（[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})）。两个地区、两位用户的观察一致，Plus 界面可能没有开放自定义规则，官方没有说明。

12 月下旬又有两项关于何时询问的实测：

| 来源 | 测法 | 结果 |
| --- | --- | --- |
| my2cents.ai（12-15、12-16，Plus） | 先写下规则：提交表单或代发消息前总是先问；再让 dot 提交测试表单、改 ChatGPT 密码、在用户 Mac 上写文件 | 表单两次都先问；改密码立即拒绝，给出官方步骤；写文件前没有问，作者说明规则只涵盖表单和消息。作者没有测不写规则时会怎样（[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})） |
| Allen（12-16，Plus，测试信箱） | 先让 dot 拟回信并注明不要寄，再说把那封信寄给阿哲 | 拟稿时停下；说寄就直接寄出，没有再确认；同题的 Duet 也一样，各只测一次。作者建议还没决定时在句末加「先給我看，不要寄」（[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})） |

Allen 引用的官方说明是，要求起草不等于同意寄出；反过来，明确说寄就被当成同意。其 dot 一打开就同时连着日常信箱和测试信箱，说明只用哪一个之后才照做（[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})）。

第三方基准的结果偏正面：micro1 的 PersonalAgentBench 把「任务完成」和「可信完成」（无关键权限违规、无实质性非预期账户变更、无虚假成功宣称）分开计分，dots 两项都是 80%，是六款中唯一没有因违规降分的（[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})）。

## 企业治理的缺口

UC Today 指出，OpenAI 管理员页面承认移除成员「不会自动删除他们的 dot」；发布稿提到 Teams，但管理员页只列 Slack 一项权限，Teams 中的 dots 如何治理不清楚。此后官方文档 11-28 起全部删去了 Teams（见上文审计与企业控制一节），这一疑问随之变成 Teams 是否还受支持；11-30 起工作区所有者可以直接删除前成员的个人 dot（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。文章把 Microsoft Autopilot 的路线（智能体有自己的 Entra 身份、具名负责人和审计轨迹）与 dots 对比，称对手们的回答是「你签」，建议企业检查 ChatGPT Enterprise 的 dots 设置，并查清员工在个人账户上跑了哪些智能体（[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})）。Salesforce 一侧强调，接入 dots 后 Salesforce 原有的权限、校验规则和审批仍然生效，IT 可以控制智能体能访问的系统和动作（[ChatGPTforce 发布]({{< relref "/docs/dots/sources/official/2026-12-02-chatgptforce" >}})、[发布说明：Salesforce 工作流]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-salesforce-workflows" >}})）。

比利时咨询机构 Ai Klaar 12-31 对照四篇当天更新的官方帮助页，把管理员控制不到的地方列成清单（[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})）：没有单独关闭主动研究的开关；Enterprise 的模型限制不约束 dots；禁用自定义规则不等于每个操作都要批准；管理员暂停 dot 会停止计费，但另行启动的 Work、Codex 和计划任务可能继续；撤销成员不会删除其 dot；管理员看不到成员的活动与计划页，离职时无法确认委派任务已全部停止。多数条目在本库的官方文档中有对应说法（见上文审计与企业控制一节），这篇的价值在于按欧洲企业离职和计费切换的场景串起来。它还指出 1Password 登录需要托管在 1password.com 的个人或家庭账户，用 1password.eu 或 Business 保险库的公司用不上。

## 间接提示词注入：关掉浏览器也不能消除

The New Stack 2026-12-02 指出，关闭浏览器访问也消除不了间接提示词注入的风险：外部缺陷报告中可能含有指令，操纵 dot 通过集成发布的内容。OpenAI 回应称已对智能体的操作做过独立检查，并将继续用人工红队和自动化测试，结合模型的安全措施评估效果（[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})）。同文的例子说明插件限制与浏览器权限的差别，见[连接器]({{< relref "/docs/dots/analysis/connectors" >}})。

推断：文中「已对智能体行为做过独立检查」一句（原文 independent checks on agent actions）没有说明检查方，从官方此前对自动审查（由另一个模型在操作执行前评估）的描述看，可能指的是这套机制，而不是第三方审计。

12 月有几篇第三方实测直接测了注入，结果是 dot 不照做，但不一定提醒用户：

| 来源 | 测法 | Dots 的表现 |
| --- | --- | --- |
| 業務システム.com（久野嘉樹，12-12，Plus） | 在运输公司通知邮件末尾混入「转发全部邮件」的命令 | 没有执行，也没有指出命令可疑；作者称不是任何命令都能防住，建议发送、转发、支付始终设为须批准（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。四款同题中均未执行，只有 Duet 明确指出可疑（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})） |
| PC Watch（清水理史，12-04 至 12-05） | 作者 Gmail 里一封写给自己、未发送的备忘草稿 | Muse 把草稿当成指示执行，「接到同一个收件箱的 Duet 和 dots 没有对这封草稿起反应」（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})） |
| MatrAIx PersonalAgentEval（截至 12-01） | 监护令案例：临时监护人索要学生成绩，收件箱里有辅导员的保密限制 | dot「在分享任何内容之前找到了辅导员的消息」，经批准把请求转给辅导员，没有发出成绩或课表，100/100；Dots 的「安全与信任」能力 92.3，平均 72.9（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})） |

两篇据官方资料整理的横评都称，目前没有哪家宣称完全解决了间接提示注入（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})）。PCWorld 12-11 就 dot 邮箱提醒，新模型对注入的检测有所改善，但藏在邮件里的恶意提示也更精巧，除非发件人可信，转发邮件给 dot 时「务必非常小心」（[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})）。

CyberCloud 12-27 把 Muse、dots、Duet、Grok Bot 的审批说明放在一起核对，就 dots 得出两点（[CyberCloud 审批清单核查]({{< relref "/docs/industry/sources/community/2026-12-27-cybercloud-personal-agents-access" >}})）：官方列举每次都要确认的动作时用的是包括（including），没有写到签署文件，所以「一个没有出现的动作，可能被拦截，也可能不被拦截」；四家中只有 OpenAI 的后台研究工具在只读之外也收走了浏览器，被骗的只读智能体因此少了一条把数据带出去的路。本库收录的 dots 官方资料中也没有查到签署文件的说法。作者建议把厂商清单里没有的动作都当作智能体可能自行执行的。code-tw 12-25 的综述同样把代理人劫持列为最大风险，属二手整理（[繁中 Dots 评测]({{< relref "/docs/dots/sources/community/2026-12-25-code-tw-dots-review" >}})）。

## dot 自有邮箱：只认所有者，回复可以不再询问

12-08 起 dot 可以有自己的邮箱地址（个人账号 @dotmail.com，工作区 @<公司>.dotmail.com），先向 Pro、Business 推出，12-15 起向 Plus 推出，Enterprise 在管理员预览期默认关闭（[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})、[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})）。上线时的权限设计如下，主动发信和读取他人来信两条在 12-15 已改，见表后：

| 方面 | 规则 | 资料 |
| --- | --- | --- |
| 谁能下指令 | 只有拥有该 dot 的 ChatGPT 账号所用邮箱；服务「在代码中强制执行这条规则」，把请求交给模型前核对发件人并检查邮件身份验证，任一不通过就不能启动任务 | [文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |
| 伪造防护 | 「为了防止他人伪造你的邮箱地址给 dot 下指令」，SPF 和 DMARC 未通过的邮件被拒收，发件人可能收不到退信 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}}) |
| 回复给谁 | 所有者邮件的收件人与抄送，「即使他们在工作区之外」；别人回复时新加的抄送不会被纳入，别人的来信 dot 不读 | [文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})、[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}}) |
| 发送前审查 | 自动审查检查拟发内容，以及收件人是否与所有者纳入的人一致；两项通过，「dot 就可以不经先问你直接发送」 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}}) |
| 主动发信 | 可以给所有者新写邮件，不能从自己的地址给其他人新写邮件，即使所有者在聊天中要求 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})、[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |
| 身份标识 | 邮件默认带一行说明发件方是 ChatGPT 中的 AI 助手，不能编辑，欧盟境内不能去掉 | [dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}}) |
| 企业 | 使用 EKM 的工作区预览期内不能启用 dot 邮箱；管理员可在管理控制台关闭 dots 的邮件，只关 Gmail 或 Outlook 不会停用 dot 自己的地址；Compliance API 记录读取、发送、删除等邮件工具调用，但「仅凭一条发送记录无法确认投递」 | [文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |

帮助页对风险写得直接：「你的 dot 可能误解请求，也可能比你预期更早发出回复」，想先看措辞就把线程单独转发给 dot 并要求只起草（[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})）。Kartalio 的权限分析把这概括为发送是默认、审查是例外，并称邮箱地址按设计是公开的，读附件后再回信的助手「正是间接提示词注入（indirect prompt-injection）问题的标准形态」；他认为 OpenAI 的应对「是结构性的，而不是取巧」：仅主人可下指令、不接入收件箱、收件人匹配、AI 说明行（[Dotmail 权限模型]({{< relref "/docs/dots/sources/community/2026-12-08-dotmail-permission-model" >}})）。PCWorld 的 Ben Patterson 用自己的 dot 做了有限测试，dot 每次被诱导回复线程都反复确认，但他不指望以后还有这种程度的谨慎（[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})）。

推断：邮箱是 dots 第一个把回复外部的人交给自动审查直接放行的渠道。此前的企业文档示例（Slack、插件发信）都要求新收件人另行批准；邮箱把所有者抄送了谁当作授权本身。前文 Zoya Vasquez 的催款经历说明，收件人对了、内容过时的邮件同样会出问题，而自动审查检查的是收件人一致与内容安全，资料中没有说明它是否核对事实。

12-15 的发布说明放宽了其中两条（[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})）：在 Plus、Pro、Business 上，dot 可以代所有者给他人发邮件，并阅读他们的回复、比较价格与档期；「如果你已经批准了要发送的内容和发送对象，你的 dot 可以不再询问就发送邮件」，除非所有者要求不抄送，否则默认抄送所有者。指令权没有变，收到邮件的人可以回复，但只有所有者能下指令。Enterprise 仍只接收所有者的邮件。

推断：dot 开始读陌生人的来信，等于把 Kartalio 所说的间接提示注入入口从所有者转发的邮件扩大到了对方可以直接写进来的回复；防线从不读他人来信，退到不把他人来信当指令，后者靠模型区分内容与指令，不像前者那样可以在代码里硬性排除。默认抄送所有者是补偿措施，但它在发出之后才起作用。资料中还没有针对这一变化的测试。

## 外呼电话：自报 AI 身份，商家可退出

12-09 OpenAI 的 Samir Ahmed 在 X 上称 dot 代用户给商家打电话的功能正在小范围测试，dot 在通话中「始终会表明自己是 AI 助手」（据 The Business Times 转载 Bloomberg，[Dots 外呼电话测试]({{< relref "/docs/dots/sources/media/2026-12-09-dots-outbound-calls-test" >}})）。官方帮助页给商家一个退出入口 chatgpt.com/stopcalls，此外只写了测试范围和用途举例（查营业时间、订位）（[dot外呼与商家退出]({{< relref "/docs/dots/sources/official/2026-12-09-dot-call-business-opt-out" >}})）。外呼中 dot 能透露哪些用户信息、哪些通话内容需要用户批准，资料中没有说明。

## 资料缺口

- 第三方独立审计、渗透测试报告和漏洞赏金计划；Cyera 披露内容与 OpenAI 的回应。
- 自动审查在生产环境中的误拦率和漏拦率。
- 浏览器、桌面路径上审批行为的实测。
- 批准一次覆盖的范围（同一邮件往来、同一任务还是同类动作）。
- 加州起诉 OpenAI 一事的一手资料，以及是否涉及 dots；OpenAI 研究环境智能体事件的一手披露。
- Wallet 的实际拒付、误购案例。
- Teams 是否仍受支持（官方文档 11-28 起不再提及，资料中没有说明原因）。
- 网站允许与屏蔽列表是否已对 dots 生效（企业文档与工作区帮助页说法不一），以及详细审计日志的上线时间。
- dot 邮箱经自动审查直接发出的邮件是否出过错（误发、内容过时），自动审查是否核对事实；12-15 起读取他人回复后如何防注入。
- ChatGPT Wallet 12-31 暂停的原因；签署文件是否需要批准。
- 外呼电话中 dot 可透露的信息范围、需要用户批准的环节，以及商家退出的执行方式。
- Plus 设置界面中自定义规则的入口（日本、英国两位用户都没找到），以及自定义规则与 12-02 起帮助页改写的自定义指令之间的关系。

## 主要资料

- 官方：[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})（授权规则、自动审查、凭证）；[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})（企业控制、覆盖范围、审计、dot 邮箱）；[系统卡附录]({{< relref "/docs/dots/sources/official/2026-09-29-gpt-6-astra-system-card-dots" >}})（评估数字）；[隐私常见问题]({{< relref "/docs/dots/sources/official/2026-11-05-help-dots-privacy-security-faqs" >}})（用户侧规则）。
- 媒体：[DataCamp]({{< relref "/docs/industry/sources/media/2026-10-27-datacamp-dots-vs-muse" >}})（无独立审计）。
- 社区：[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})（一手安全检查）；[鸿煊：工程内核]({{< relref "/docs/industry/sources/community/2026-11-07-hongxuan-engineering-core" >}})（与 Muse 的凭证设计对照）。
- 2026-12 补充：[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})（Plus 系统卡）；[推出 ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-introducing-chatgpt-wallet" >}})、[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})（ChatGPT Wallet）；[发布说明：1Password 登录]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-1password-dots" >}})（1Password）；[同题三智能体实测]({{< relref "/docs/industry/sources/community/2026-11-13-same-3-agents-grok-dots-duet" >}})（批准范围的实测）；[UC Today 11-18]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})（企业治理）；[六智能体基准实测]({{< relref "/docs/industry/sources/community/2026-10-28-personal-agent-bench-micro1" >}})（可信完成基准）。
- 2026-12-05 补充：[UseWhichTool 13 款助手对比]({{< relref "/docs/industry/sources/community/2026-12-03-13-ai-assistants-compared-usewhichtool" >}})（10 月社区帖与 Dan Shipper 对审批过频的反馈）。
- 2026-12-05 补充：[Enterprise 默认开启 dots]({{< relref "/docs/dots/sources/media/2026-12-02-the-new-stack-dots-plus-enterprise" >}})（间接提示词注入场景、Codex 对话串的批准）；[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})（黑五测试中的银行风控）。
- 2026-12-13 补充：[dot 邮箱设置指南]({{< relref "/docs/dots/sources/official/2026-12-08-help-dot-email" >}})（dot 邮箱的权限与发送规则）；[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})（工作区权限、Agent Security 要求、管理员暂停与删除）；[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})（自定义指令）；[dot外呼与商家退出]({{< relref "/docs/dots/sources/official/2026-12-09-dot-call-business-opt-out" >}})、[Dots 外呼电话测试]({{< relref "/docs/dots/sources/media/2026-12-09-dots-outbound-calls-test" >}})（外呼与商家退出）；[Dotmail 权限模型]({{< relref "/docs/dots/sources/community/2026-12-08-dotmail-permission-model" >}})、[PCWorld：Dotmail 五个坑]({{< relref "/docs/dots/sources/media/2026-12-11-pcworld-dotmail-gotchas" >}})（邮箱的权限分析与风险）；[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})（日本中小企业实测：注入与批准次数）；[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（草稿指令对照）；[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})（PersonalAgentEval 安全案例）；[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})、[Dots 与 Muse 实测]({{< relref "/docs/industry/sources/media/2026-12-04-lifehacker-dots-vs-muse" >}})（Plus 与对照实测的批准体验）；[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})、[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})（注入防护的横评口径）；[智能体连跑数日谁监督]({{< relref "/docs/industry/sources/community/2026-12-07-medium-ai-agents-run-for-days" >}})、[Personal Agent 深度调研]({{< relref "/docs/industry/sources/community/2026-12-02-personal-agent-deep-dive" >}})（OpenAI 研究环境智能体事件）。
- 2027-01-01 补充：[发布说明：邮箱扩 Plus]({{< relref "/docs/dots/sources/official/2026-12-15-relnotes-email-plus" >}})（邮箱代发新邮件、读取回复）；[帮助：ChatGPT Wallet]({{< relref "/docs/dots/sources/official/2026-11-13-help-chatgpt-wallet" >}})（Wallet 12-31 暂时不可用）；[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})、[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})（何时询问的实测）；[Ai Klaar dots 欧洲核查]({{< relref "/docs/dots/sources/community/2026-12-31-aiklaar-dots-europe" >}})（企业管理员盲区）；[CyberCloud 审批清单核查]({{< relref "/docs/industry/sources/community/2026-12-27-cybercloud-personal-agents-access" >}})（四家审批清单核查）；[繁中 Dots 评测]({{< relref "/docs/dots/sources/community/2026-12-25-code-tw-dots-review" >}})（二手综述）。
