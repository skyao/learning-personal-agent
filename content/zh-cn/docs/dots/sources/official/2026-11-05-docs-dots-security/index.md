---
title: "dots 的安全与防护"
linkTitle: "文档：企业安全指南"
date: 2026-11-05
originalTitle: "Safety and security in dots"
sourceUrl: "https://learn.chatgpt.com/docs/enterprise/dots-security"
altUrls: ["https://learn.chatgpt.com/codex/enterprise/dots-security"]
publisher: "OpenAI（ChatGPT Learn）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-08
dateNote: "文档不标日期；按规则取收集日期。文中评估数据引自 2026-10-26 的 GPT-6.1 Terra 系统卡附录；2026-11-28 发现原文更新：旧版「OpenAI 如何评估模型安全防护」整节（GPT-6 系列各模型的提示注入、越狱、欺骗评估图表）已删去；数据存储驻留加入阿联酋（推理驻留仍不含），并说明测试期创建的 dots 会在正式可用日（2026-11-04）后 30 天内迁移到工作区指定区域；Microsoft Teams 全部删去；新增 Wallet 付款须成员逐笔生物识别批准的说明；2026-12-08 发现原文更新：新增「Email your dot」一节（仅账号主人可通过邮件下达任务、发件前经 Auto-review 检查、使用 EKM 的工作区在预览期内不能开启 dot 邮箱）；「发送同一封外部邮件的三条路径」示例前新增一句，说明 dot 只能回复、不能主动向他人发新邮件"
tags: [安全, 隐私, 商业与规模]
products: [dots]
---

{{< source-info >}}

**收录说明**：OpenAI 在 ChatGPT Learn 上发布的 dots 文档，文档不标日期，页面日期取第一轮收集日期 2026-11-05。第一轮收集时直接翻译，原文未单独存档；2026-11-28 按新流程重新抓取（直接下载），原文存于本目录的 original.md（网站上不显示）：7 处结构示意图和设置界面示意（设置开关、权限地图、dots 架构、登录表单、主动研究、自动审查、云端计算机开关）整理为「（界面示意：……）」段落，并去掉抽取后重复出现的方框文字；删去头像图；页内相对链接改为绝对地址。新版有新增和改写，旧译文已删去（由 git 保留），已翻译。2026-12-08 发现原文更新：新增「Email your dot」一节与 EKM 限制说明；旧译文已删去（由 git 保留），已重新翻译。

**内容摘要**：这是面向管理员和安全团队的 dots 安全指南：个人 dot 只能由所有者指挥，只能使用所有者已授权的应用连接，数据默认不用于训练。云端计算机的浏览器、网络和计算机操作可以分别开关，另有自动审查、安全监控和活动视图；本地电脑访问要管理员另行开启，委派任务按 Agent Security 策略执行。文中列出数据驻留（存储驻留含阿联酋，推理驻留只有美国和欧洲）、EKM、HIPAA，并说明不提供零数据保留、不适用 FedRAMP。使用 Wallet 时，即使管理员开启且成员给过长期指示，每笔付款仍须成员用生物识别批准。另有保留与删除表、用 Compliance API 的 `client_id = DOTS` 追踪记录的方法，以及成员离职的处理流程。新增「Email your dot」一节：仅账号主人可通过邮件给 dot 下达任务，回复前经 Auto-review 检查收件人与内容；使用 EKM 的工作区在预览期内不能开启 dot 邮箱。

**保留理由**：这是 dots 在企业侧的数据边界、控制层次与审计方法的官方说明；新旧版对照可以看出模型评估数据被撤下、Wallet 与阿联酋驻留加入。

---

dot 是一种个人智能体（personal agent），可以在对话之间持续工作。管理员使用基于角色的访问控制（role-based access control，RBAC）来决定谁可以使用 dots。个人 dot 使用其所有者已授权的应用连接，并在工作区设定的应用与操作限制内工作。所有者指定 dot 可以做什么。

dot 能做什么，取决于员工的权限、工作区允许的操作，以及 dot 在何处执行任务。

## 安全概览

个人 dot 可以在对话之间代表其所有者工作。例如，员工可以让它跟进一个项目，并在有更新时准备简报。dot 在自己的云端计算机上工作，可以把任务委派给 Work 或 Codex。在已连接的应用中，它继承其所有者所授权账号的权限。工作区的应用与操作设置同时适用于所有者及其 dot。

项目文档可以为简报提供事实依据，但 OpenAI 会训练 dots 背后的模型，使其抵御项目文档或类似内容中隐藏的指令，即[提示注入](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)。自动审查（Auto-review）会在有后果的操作执行前进行检查，安全监控可以在发现潜在有害行为时暂停或停止工作。

- **云端计算机（Cloud computer）。**管理员分别控制浏览器访问、代码的网络访问和桌面交互。启用浏览后，dot 可以访问公开网站，或使用在该网站上已登录账号的权限使用网站。所有者可以[查看云端计算机或接管](https://learn.chatgpt.com/codex/dots/computers-and-apps)。
- **操作审查（Action review）。**在分享简报之前，[自动审查（Auto-review）](https://openai.com/index/how-we-build-safety-security-and-privacy-into-dots/)会检查将分享什么、分享给谁，以及所有者的指令、自定义规则（Custom Rules）和安全要求是否允许。它可以阻止该操作或要求确认。dot 无法关闭一项必需的检查。
- **已连接的计算机与 Codex Cloud。**dot 在已连接的计算机上运行的工作，遵循适用的本地[智能体安全（Agent Security）策略](https://learn.chatgpt.com/codex/enterprise/agent-security)。如果 dot 把任务委派给 Codex Cloud，该任务遵循 Codex Cloud 的策略及其所选环境的权限。
- **所有者监督（Owner oversight）。**在[活动视图（Activity View）](https://learn.chatgpt.com/codex/dots/controls)中，所有者可以检查正在进行和已委派的任务、纠正一条指令，或要求 dot 停止。
- 企业数据默认不用于训练模型。dot 的上下文、文件、已委派任务和审计记录有不同的保留与删除边界；请核实每一份副本的要求。
- **审计记录（Audit records）。**管理员可以使用[可用的合规记录](https://learn.chatgpt.com/codex/enterprise/compliance-api)调查 dot 的活动，并检查所连接服务自身的记录，以核实发生了什么变化。

**熟悉的云端环境**

dots 建立在与 ChatGPT Work 相同的云端计算机基础设施之上，遵循工作区适用的隐私与安全保护。dots 可以跨会话保留云端计算机快照，因此工作可以继续，而不必从头开始。如果你的组织已经评审过 Work Cloud，可以用那次评审作为评估 dots 的起点。关于云端环境的详情，见[ChatGPT Work 云安全](https://learn.chatgpt.com/codex/enterprise/chatgpt-work-cloud-security)。

**选择启用哪些云端能力**

即使关闭云端浏览器、云端计算机桌面以及代码和 shell 命令的互联网访问，dots 仍然可以发挥价值。成员仍然可以用自己的 dot 起草内容、整理信息，并使用工作区允许的已连接应用。你可以启用适合组织需求的云端能力。这些设置也适用于 Work Cloud，因此更改它们可能同时影响 dots 和 Work 任务。

**理解主动研究**

主动研究是 dots 与典型的用户主导的 ChatGPT Work 任务的不同之处之一。dot 可以在已获准的已连接应用中查找有用信息，而不必等待用户的新请求。例如，它可能会查看已连接的信息，寻找与正在进行的工作相关的更新。

在主动研究期间，dot 可以读取已获准的信息并保存私人笔记。它的研究工具不能直接向他人发送消息、通过已连接应用更改内容，也不能控制浏览器或计算机。个人 dot 未经用户指令不会主动执行写入操作。其他 dot 活动，例如用户明确安排的任务，遵循其适用的权限与操作规则。

我们正在 Agent Security 中制定更多规则，以便管理员可以选择 dot 的云端浏览器可以访问哪些网站。

## dots 如何保护工作区数据

- **模型防护（Model safeguards）帮助 dots 遵循所有者的指令。**OpenAI 训练 GPT-6 系列模型，使其拒绝有害请求，并抵御隐藏在电子邮件、文件或网页中的恶意指令。例如，一封要求 dot 转发私人文件的邮件，并不授权 dot 发送它。该权限来自所有者或所有者授权的自动化流程。[GPT-6 模型防护](https://deploymentsafety.openai.com/gpt-6-october/prompt-injection)
- **自动审查（Auto-review）在某些操作执行前进行检查。**例如，在 dot 发送电子邮件之前，自动审查会根据所有者的指令、自定义规则和安全要求，检查收件人和邮件内容。自动审查可以阻止发送，dot 也无法关闭一项必需的检查。在一次模拟的 Codex 任务中，接受测试的 GPT-6 模型没有一个绕过了自动审查的拒绝。[查看 OpenAI 如何测试对自动审查拒绝的响应](https://deploymentsafety.openai.com/gpt-6-1-terra/respecting-auto-review)。一些默认的操作与确认规则可以自定义，但所有者批准不能凌驾于内置安全要求之上。[自动审查如何工作](https://openai.com/index/how-we-build-safety-security-and-privacy-into-dots/)
- **安全监控可以中断正在进行的工作。**在 dot 规划和执行的过程中，监控会寻找潜在有害行为，例如试图绕过防护措施或在所有者指令范围之外行事。如果发现问题，它可以暂停或停止任务。暂停可以向所有者呈现一条警告以供查看。[内置防护措施](https://openai.com/index/introducing-dots/)
- **管理员在工作区设置中管理插件访问。**同样的设置控制用户及其 dot 可以使用哪些插件和操作。dot 的云端浏览器访问由另一项设置控制。只读插件会限制 dot 通过该插件能做的事情。如果启用了云端浏览器，dot 仍可能通过网站上已登录的账号进行更改。[工作区控制](https://help.openai.com/en/articles/20001554-manage-dots-in-chatgpt-workspaces)
- **所有者可以查看并调整工作。**在活动视图中，所有者可以检查已委派的任务、补充背景、改变方向，或要求 dot 停止。当 dot 无法完成任务时，它应当告诉所有者是什么阻碍了它、还有什么尚未完成。在为引出阻塞报告失败而挑选的编码任务上，GPT-6.1 Terra 未能准确报告阻塞的比例约为 8%，低于 GPT-5.6 Terra 的 29%。[查看 OpenAI 如何评估阻塞报告](https://deploymentsafety.openai.com/gpt-6-1-terra/blocker-deception)。信息共享的时机很重要。如果 dot 已经在 Slack 中发帖，频道里的人可能已经读到了这条消息。[活动视图与已完成的操作](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)

> **在推出 dots 之前要检查什么**
>
> 决定哪些员工应当获得 dots 的访问权限。个人 dot 使用其所有者现有的应用连接。检查每个已连接账号允许所有者读取或更改什么，以及工作区通过该连接允许哪些操作。如果 dots 可以使用云端浏览器或把工作委派给已连接的计算机，请检查已登录账号或本地设备在那里的权限。

## 确认资格与数据要求

| **类别** | **资格与数据要求** |
| --- | --- |
| **数据与推理驻留** | 个人 dots 支持以下地区的数据存储驻留：澳大利亚、加拿大、欧洲（欧洲经济区与瑞士）、印度、日本、新加坡、韩国、阿拉伯联合酋长国（阿联酋）、英国和美国。在测试期间于设有数据驻留的工作区中创建的 dots，将在正式可用日（2026 年 11 月 4 日）后 30 天内迁移到工作区指定的区域。dots 的推理驻留支持美国和欧洲，不支持阿联酋。dots 发起的推理调用遵循工作区的推理驻留设置（如有）。 |
| **企业密钥管理（Enterprise Key Management，EKM）** | 符合条件的工作区支持 dots 的 EKM。使用 EKM 的工作区在预览期内无法启用**使用 dot 的邮箱（Use dot's email）**。 |
| **HIPAA** | 符合条件的工作区支持 HIPAA。请确认你的业务伙伴协议（business associate agreement，BAA）与配置覆盖预期的 workflow。 |
| **零数据保留** | dots 与带本地计算机访问的 Work 均不提供严格的零数据保留。 |
| **FedRAMP** | FedRAMP 工作区中不提供 dots。 |

### 数据驻留与 EKM

静态客户数据按照工作区的[数据驻留](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt)与[企业密钥管理（Enterprise Key Management，EKM）](https://help.openai.com/en/articles/20000943-openai-enterprise-key-management-ekm-overview)设置存储。如果你的工作区使用 EKM，在预览期内无法启用**使用 dot 的邮箱（Use dot's email）**。

保护其他处理客户数据的 OpenAI 服务的访问控制，同样适用于正在运行的云端计算机。

## 管理谁可以使用和指挥 dot

- **工作区访问：**在管理员预览期间，dots 的访问默认关闭。要为某个群组启用，请在该群组的自定义角色中授予「使用 dots」（Use dots）。

（界面示意：dots 访问与规则；dots 访问、消息渠道、本地计算机访问与自定义规则。；使用 dots 测试版；将 dots 添加到 Slack；允许本地计算机访问；为 dots 使用自定义规则；示例设置；开关位置与可用渠道可能因工作区而异。）

- **dot 所有权：**只有所有者可以指挥自己的个人 dot。来自他人的消息，包括 Slack 中的提及，不会启动工作，也不会让他们获得对 dot 的控制权。
- **连接权限：**个人 dot 使用其所有者现有的插件连接。通过每个插件，dot 只能访问数据、执行操作，前提是已连接账号、插件权限与工作区设置允许。见[dots 隐私、安全与防护常见问题](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)。
- **自动化：**所有者可以使用自动化预先批准一项操作，说明 dot 可以做什么、何时做。例如，所有者可以要求 dot 每周五在团队的 Slack 频道中发布项目更新。dot 的设计是在该授权范围内行事，并遵循通常的权限与安全检查。

## dot 在哪里工作、适用哪些控制

（界面示意：权限适用位置 简化的权限地图；工作区权限 工作区所有者通过工作区默认设置或群组分配的角色启用「使用 dots」。；工作区访问；dot 所有者 只有所有者可以指挥这个 dot。；只有所有者可以指挥这个 dot；你的 dot；已连接的应用 使用为应用连接授权的账号。应用权限与操作批准适用。；云端计算机 浏览器、网络与计算机使用控制。浏览器分别登录。；本地计算机 管理员选择加入与成员设置。Agent Security 与设备策略。；Work 与 Codex 已委派的任务遵循各自的模型权限。）

主 dot 对话：企业模型控制与默认值不适用于此处。已委派的 Work 与 Codex 任务遵循各自的模型权限。启用 dots 不会连接所有服务。请配置每条路径并完成所需的设置。这里展示的是权限边界，不是网络或数据流。

浏览器、桌面与已委派操作的自动审查覆盖范围仍在评估中。

dot 在云端协调工作。例如，如果你让它汇总保存在已连接笔记本电脑上的一份报告，读取该文件的命令会在你的笔记本电脑上运行。Agent Security 的本地策略规定该命令可以读取哪些文件。

（界面示意：dots 架构；你 确定方向；请求；交回；你的 dot 在 OpenAI 云端运行并协调工作 行动身份：dot 所有者。保留的状态：对话、私人笔记与记忆。；选定的上下文 + 任务；结果；已委派的任务 单独的 Work 或 Codex 会话 执行目标；云端环境 云端计算机 本地机器；检查：产品与环境权限。任务历史与文件；行动身份：dot 所有者。；需要审查的操作；阻止 + 原因；审查考虑 你的指令、自定义规则与安全要求；自动审查 允许或阻止相关操作；允许；已连接的应用 已连接账号身份；应用与来源权限；已连接服务中的数据；应用/操作策略 + 来源权限；云端工作区 云端计算机与工具；云端文件与浏览器会话；浏览 创建文件 运行代码与工具；受云端能力控制约束。；本地访问关口 + 设备权限；你的个人电脑 可选，通过 ChatGPT 应用 本地文件与应用账号；本地策略与设备权限。；云端工作区 你的 dot）

虚线框：单独的任务边界，不是隔离保证。浏览器、桌面与已委派操作的自动审查覆盖范围仍在评估中。

要让本地工作可用，管理员需为 dots 启用「允许本地计算机访问」（Allow local computer access）。然后每位员工自行选择是否在 ChatGPT 中连接自己的计算机。

dot 可以[并行委派任务](https://learn.chatgpt.com/codex/dots/tasks-and-memory#assigned-work)，同时所有者继续对话。它可以代表所有者启动一个 Work 或 Codex 会话。在启用本地访问且所有者连接了计算机的情况下，任务可以使用该计算机上的文件或工具。对于代码库工作，dot 还可以在可用的云端编码环境中启动一个 Codex Cloud 会话，而不使用所有者的计算机。在活动视图中打开任务，即可查看它在哪里运行。见[将计算机与应用连接到你的 dot](https://learn.chatgpt.com/codex/dots/computers-and-apps)。

### 按工作环境划分的控制

先看 dot 在哪里执行操作、使用哪个账号。例如，限制员工笔记本电脑上文件更改的规则适用于那里。dot 自己的云端文件遵循单独的控制。如果某项操作必须在所有地方都被阻止，请检查 dot 可以执行它的每一种已启用方式。有些操作还需要所有者批准。

| **环境** | **适用哪些控制** | **管理员设置与成员操作** |
| --- | --- | --- |
| **主 dot 对话** | 工作区角色决定谁可以使用 dots、设置自定义规则。所有者在该对话中指挥 dot。企业模型控制与默认值不适用于主 dot 对话。 | **管理员。**在[管理控制台 → 权限](https://learn.chatgpt.com/codex/enterprise/dots-admin-guide#set-up-dots-for-work)中，在工作区默认设置或自定义角色中设置「使用 dots」与「为 dots 使用自定义规则」。对于托管批准与网络搜索，使用[Agent Security → 全局](https://learn.chatgpt.com/codex/enterprise/agent-security)。在插件控制中检查应用权限。**成员。**告诉 dot 你希望它做什么。如果你的工作区启用了自定义规则，你可以设置一条长期指令，例如「在更改共享文件前先问我。」 |
| **插件（已连接的应用）** | 个人 dot 使用其所有者已授权的应用连接。它通过该连接可以读取或更改什么，取决于所有者在该应用中的访问权限、授予插件的权限，以及工作区允许的操作。 | **管理员。**在[插件控制](https://learn.chatgpt.com/codex/enterprise/dots-admin-guide#2-configure-app-access)中，设置可用的应用与允许的操作。在来源服务中，检查已连接账号的权限与授权范围。**成员。**连接工作区管理员允许的插件。 |
| **dot 的云端计算机** | 云端计算机设置管理浏览、代码与 shell 命令的网络访问，以及计算机使用。dot 可以创建、编辑或删除自己的云端文件。网站使用在云端浏览器中登录的账号。员工笔记本电脑上的登录、VPN 与设备策略不会自动延续到云端。 | **管理员。**在管理控制台 → 权限中，选择工作区默认设置或角色。在「工作区能力」→[让智能体使用云端计算机](https://learn.chatgpt.com/codex/enterprise/dots-admin-guide#set-up-dots-for-work)下，设置「使用浏览器」（Use a browser）、「允许网络访问（代码与 shell）」（Allow network access (code and shell)）与「允许计算机使用」（Allow computer use）。在「工作区能力」下单独设置「使用密码管理器」。Agent Security 的网站规则将允许管理员允许或阻止 dot 云端浏览器中的域名，并选择哪些网站允许上传或下载。**成员。**从 dot 的个人资料中打开云端计算机，查看它在做什么。选择「接管」（Take over）亲自完成一个步骤，然后在希望 dot 继续时选择「交回控制」（Return control）。如果网站要求你登录，请使用[私人表单](https://learn.chatgpt.com/codex/dots/computers-and-apps#sign-in-to-a-website)或接管云端浏览器登录。 |
| **已委派的 Work 或 Codex 任务** | 当 dot 启动一个单独的 Work 或 Codex 会话时，该产品的模型控制决定任务可以使用哪些模型。任务遵循 Agent Security 要求与在其运行位置适用的其他控制。 | **管理员。**在管理控制台 → 权限中检查 Work 或 Codex 的访问权限，并查看该产品的模型控制。对于已连接的计算机，检查 Agent Security → 全局与任何本地覆盖。对于 Work Cloud，查看云端计算机能力。对于 Codex Cloud，检查[Agent Security → Codex Cloud](https://learn.chatgpt.com/codex/enterprise/agent-security)与[设置 → Codex Cloud → 环境](https://learn.chatgpt.com/codex/environments/cloud-environments)。**成员。**在活动视图中打开已委派的会话。检查它在哪里运行，查看其来源与结果，并在那里补充缺失的背景。 |
| **已连接的员工计算机** | 工作区必须允许 dots 的本地计算机访问，员工必须连接计算机。其上的命令遵循适用的 Agent Security 与设备策略。dot 可以在云端继续协调任务并处理其上下文的同时，使用获准的本地文件、工具与应用。 | **管理员。**在管理控制台 → 权限 → 使用 dots 中，启用[允许本地计算机访问](https://learn.chatgpt.com/codex/enterprise/cloud-local-access#enable-local-computer-access)。已连接的计算机继承适用的 Agent Security → 全局设置。在同一策略内，当计算机需要不同的文件系统或网络限制时，使用「本地」覆盖受支持的设置。设备权限也适用于桌面应用与屏幕访问。**成员。**在该计算机上，在 ChatGPT 应用中打开 dot 的个人资料。在[计算机 → 你的计算机](https://learn.chatgpt.com/codex/dots/computers-and-apps#connect-your-computer)下，选择「允许访问」并确认。保持计算机在线并打开 ChatGPT。 |

（界面示意：✦Blossom Bank；登录以继续；输入你的登录信息以继续；用户名；密码；你的凭据将私密地发送给该网站。保存是可选的，使用已保存的凭据始终需要你的确认。了解更多；改为在网页上登录；暂不登录；登录）

### 托管策略如何适用

- **全局策略：**在[Agent Security](https://learn.chatgpt.com/codex/enterprise/agent-security) → 全局中，检查托管批准要求，以及该 workflow 是否允许网络搜索。
- **执行覆盖：**对于员工笔记本电脑上的命令，检查 Agent Security → 本地的文件系统与网络限制。对于已委派的 Codex Cloud 命令，检查 Agent Security → Codex Cloud 与所选环境的网络设置。
- **单独的控制：**对于 dot 的云端计算机与 Work Cloud，分别检查浏览器访问、代码与 shell 的网络访问，以及计算机使用。对于已委派的 Codex Cloud 任务，检查所选的 Codex 环境。

## 控制已连接的应用与凭据

| **访问路径** | **要检查什么** | **控制覆盖什么** |
| --- | --- | --- |
| **插件（已连接的应用）** | 在插件控制中，查看成员可以使用哪些应用与操作。在来源服务中，检查是哪个账号授权了该连接。对于发送电子邮件，核实该操作已启用，且该账号可以发送给预期的收件人。 | dot 只能将现有连接用于工作区允许、且已连接账号获准的操作。要结束通过该连接的访问，请在来源服务中撤销应用授权。这会阻止通过该连接发出的新请求。dot 仍可能保留先前检索到的信息。应用访问与其他 ChatGPT 体验共享。见[dots 隐私、安全与防护常见问题](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)与[在 ChatGPT 工作区中管理 dots](https://help.openai.com/en/articles/20001554-manage-dots-in-chatgpt-workspaces)。 |
| **浏览器登录** | 确认在网站上登录的是哪个账号。在授予敏感数据访问权限之前，请核实应用连接与网站账号在来源系统中的权限。 | 例如，插件可能允许 dot 读取一份文档，而网站账号还可以编辑它。在允许该浏览器 workflow 之前，请检查网站账号的角色。 |
| **网站凭据** | 对于网站登录，使用私人登录表单或接管浏览器。对于受支持的登录，OpenAI 会将密码直接从私人表单发送到云端浏览器，不向模型暴露。应用工具可以通过后端凭据处理进行身份验证，浏览器自动化可以使用已登录的会话。云端浏览器将自己的会话 cookie 与成员设备上的分开存储。dot 计算机上的代码如果能接触到某个应用令牌或浏览器 cookie 的值，就可以读取它；不要假定会话或令牌与在那里运行的代码是隔离的。仅在浏览器会话中使用的插件凭据与值不会出现在日志中。 | 使用已保存密码的新登录需要确认。登录后，dot 可以使用该网站，并拥有该账号的权限。要结束访问，管理员可以在来源服务中撤销网站会话（如支持）。成员也可以在云端浏览器中退出登录，或在「设置 → 云端浏览器 → 浏览器数据」中清除该网站的 cookie。见[将计算机与应用连接到你的 dot](https://learn.chatgpt.com/codex/dots/computers-and-apps)。 |
| **Codex Cloud 密钥** | 对于已委派的 Codex Cloud 任务，使用有记录的环境密钥控制。网络密钥向程序传递占位符，并为允许的 HTTPS 目标替换凭据。直接环境变量对程序可见。 | 这些控制适用于 Codex Cloud。关于密钥配置，见[Codex Cloud 环境](https://learn.chatgpt.com/codex/environments/cloud-environments)。 |

## 为批准与无人值守工作设定规则

主动研究是 dot 在请求之间开展的后台工作，目的是寻找与其所有者工作相关的更新。这项研究是只读的。dot 可以读取所有者有权通过已连接应用访问的信息，并保留关于发现内容的私人笔记。它的研究工具无法发送消息、编辑共享内容，也无法控制浏览器或计算机。要把一项发现发送到 Slack，dot 需要所有者授权该发送及其受众。自动审查会检查拟发送的内容。

（界面示意：你的 dot 的云端环境；你；有用的建议；你的 dot 的云端环境；你的 dot 决定如何提供帮助；开始研究；私人笔记；主动研究 后台任务 · 只读工具；已连接的应用 你的权限；读取请求；信息）

在授权一项定期任务时，请写明操作、收件人、触发条件与时间表。起草客户电子邮件的许可只涵盖起草。发送它需要授权。关于操作批准，见[dots 隐私、安全与防护常见问题](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)。

| **机制** | **作用** | **条件与限制** |
| --- | --- | --- |
| **操作批准** | 所有者可以授权「每周五向项目负责人发送每周项目更新邮件。」该指令涵盖指定的收件人与时间表。 | 超出该范围的更改，包括受众、内容或时间的更改，需要新的批准。 |
| [**自动审查**](https://learn.chatgpt.com/codex/sandboxing/auto-review) | [自动审查](https://learn.chatgpt.com/codex/sandboxing/auto-review)会在标记为「写入」的工具调用执行前进行检查。例如，在发送电子邮件之前，它会根据所有者的指令、自定义规则与安全要求，检查收件人以及邮件内容。 | [自动审查](https://learn.chatgpt.com/codex/sandboxing/auto-review)可以阻止发送，或提示所有者澄清收件人或批准该操作。批准不能凌驾于必需的安全检查之上。计算机使用（Computer Use）会另外请求使用桌面应用的许可。 |
| **自定义规则** | 所有者可以设置一条规则，要求在发送电子邮件前询问。该规则可以增加这一步批准。它不能授予已连接账号所没有的发送许可，也不能凌驾于必需的安全检查之上。 | 禁用自定义规则并不意味着每项操作都会要求批准。请在[Agent Security](https://learn.chatgpt.com/codex/enterprise/agent-security)中区分成员可编辑的规则与企业要求，以及已连接服务强制执行的权限。关于自定义规则设置，见[在 ChatGPT 工作区中管理 dots](https://help.openai.com/en/articles/20001554-manage-dots-in-chatgpt-workspaces)。 |

（界面示意：针对敏感操作的自动审查；你 确定方向；请求；交回；你的 dot 由 GPT-6 系列驱动；协调工作；需要审查的操作；阻止 + 原因；审查考虑 你的指令、自定义规则与安全要求；自动审查 允许或阻止相关操作；允许；云端工作区 云端计算机与工具；云端工作区 你的 dot）

浏览器、桌面与已委派操作的覆盖范围仍在评估中。

- **在本地计算机上委派的工作。**已委派的会话使用成员已连接的计算机。启用计算机使用且应用获批后，选择「始终允许」（Always allow）可让 ChatGPT 使用该应用而无需再次请求访问。
- **Wallet 付款。**即使管理员启用了 Wallet、成员也向 dot 下达了长期指令，成员仍须使用生物识别逐笔查看并批准 Wallet 付款。

### 示例：通过三条路径发送同一封外部邮件

这些路径使用所有者的电子邮件账号。从[它自己的地址](#email-your-dot)出发，dot 可以回复所有者包含的人员，但不能主动向他们发送新邮件。

- 假设所有者授权 dot 每周五向客户的 Lee 发送已批准的项目更新邮件，不带附件。请将该发送与新增一名收件人作比较。新增收件人需要新的授权。如果公司政策禁止该收件人，即使所有者批准也无法授权投递。

| **路径** | **技术上被阻止** | **需要新的批准** | **长期授权** |
| --- | --- | --- | --- |
| **电子邮件插件** | 发送操作被禁用，或已连接账号没有发送权限。 | 新增收件人需要新的决定。要求写入前询问的应用策略，也要求对原始发送进行批准。 | 如果操作已启用、账号可以发送，且适用的检查允许，则周五的发送可以进行。 |
| **网络邮件中的云端浏览器** | 工作区禁用了云端浏览器访问，或邮件服务拒绝为已登录账号投递。 | 新收件人需要批准才能发送。确认已保存的登录仅批准登录。在「发送」按钮处的提示未经验证。（译注：原文为 "A prompt at the Send button is unverified."，意为该行为未经 OpenAI 验证。） | 可以重复使用已激活的会话。周五的指令涵盖原始邮件。请核实网络邮件能否无人值守地发送它。 |
| **已批准的桌面邮件应用** | 托管的计算机使用策略拒绝该应用，或邮件服务拒绝为应用中的账号投递。 | 即使应用已经打开，新增收件人仍需要批准。计算机使用是否在「发送」处提示未经验证。（译注：原文为 "Whether Computer Use prompts at Send is unverified."，意为该行为未经 OpenAI 验证。） | 「始终允许」可让 dot 重新打开应用。周五的发送仍需要自己的长期指令。请在已委派的任务中核实无人值守投递。 |

- **所有路径的企业要求**。如果你的组织禁止对外投递，请在邮件服务中对每个可发送账号强制执行该限制，或禁用每条可发送的路径。如果必须由人批准每封外部邮件，请核实每条已启用的路径都在投递前暂停，包括浏览器会话或桌面批准已经激活的情况。仅凭成员的自定义规则或一次成功的插件测试，不足以证明覆盖范围。
- **核实**。在每条路径上使用同一个测试邮箱与一次性消息。尝试一个被禁止的收件人、一个新但获准的收件人，以及已授权的周五发送。记录是哪项控制起了作用、是否有人批准了发送，以及邮件服务接受还是拒绝了它。在批准该 workflow 之前，请核实每条已启用的浏览器与桌面路径的逐次发送行为。
- 见[应用权限](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt)、[云端浏览器会话](https://learn.chatgpt.com/codex/dots/computers-and-apps)、[计算机使用批准](https://learn.chatgpt.com/codex/computer-use)与[Agent Security](https://learn.chatgpt.com/codex/enterprise/agent-security)。

## 检查浏览器、网络与设备访问

（界面示意：云端计算机工具；浏览器使用、网络访问与计算机使用各有单独的开关。；让智能体使用云端计算机；适用于 Work Cloud、dots 与团队自动化。；使用浏览器；允许网络访问；允许计算机使用；示例云端计算机设置；开关位置展示一种工作区配置。）

### dot 的云端计算机

- **云端能力：**「使用浏览器」控制对 dot 云端浏览器的访问。「允许网络访问（代码与 shell）」控制命令的互联网访问。「允许计算机使用」控制与桌面应用的交互。Agent Security 中的网站规则将允许管理员允许或阻止 dot 云端浏览器中的域名，并按网站设置上传与下载权限。在获准的网站内，dot 的访问还取决于在那里登录的账号。
- **密码管理器：**请单独检查密码管理器的访问权限。即使 ChatGPT Work 已禁用，云端浏览器、网络与计算机使用控制仍可适用于 dots。关于能力设置，见[在 ChatGPT 工作区中管理 dots](https://help.openai.com/en/articles/20001554-manage-dots-in-chatgpt-workspaces)。
- **本地保护：**dot 的云端浏览器有自己的会话。在笔记本电脑上登录内部网站或将笔记本电脑连接到 VPN，不会让云端浏览器获得该会话或网络路径。
- **网络规则：**例如，阻止某个主机名用于笔记本电脑上的终端命令，会限制该命令路径。如果云端浏览器、插件与网络搜索可能到达同一目的地，请分别测试。见[将计算机与应用连接到你的 dot](https://learn.chatgpt.com/codex/dots/computers-and-apps)。仅禁用代码与 shell 的互联网访问，并不会同时禁用云端浏览器或已连接的应用。

### 云端浏览器中的登录如何工作

云端浏览器在 dots 中是可选的。管理员可以通过关闭「使用浏览器」来禁用它。

对于受企业单点登录（SSO）保护的网站，员工从 dot 的云端浏览器登录。当 dot 提供私人登录表单时，请检查网站地址，在其中输入你的凭据与任何要求的验证码。表单会将它们直接发送到云端浏览器，在模型视野之外。

如果表单无法完成某个登录步骤，请选择**打开计算机**，然后选择**接管**。亲自完成企业单点登录与多因素认证（MFA）提示。应用打开后，选择**交回控制**，让 dot 继续使用你已登录的账号。如果网站要求你再次验证，请在 dot 继续之前完成新的提示。

接管让你获得云端浏览器的控制权。如果企业单点登录要求使用公司管理的设备或通过公司 VPN 连接，云端浏览器无法使用你笔记本电脑的设备状态或 VPN 连接来满足该要求。请保留该策略。如果获准的插件支持该任务，请使用它，并用已为该操作授权的已连接账号。如果该任务只能在网站上完成，请在满足策略的设备与网络上完成它。

云端浏览器保留自己的 cookie，与你设备上的浏览器分开。这包括用于保留已保存会话登录状态的授权令牌（如适用）。要退出某个网站并结束该已保存的会话，请在「设置 → 云端浏览器 → 浏览器数据」中清除该网站的 cookie。

### 已连接的员工计算机

- **连接要求：**管理员必须允许本地访问，成员必须连接计算机。保持计算机在线并打开 ChatGPT，以进行本地工作。将其离线后，连接仍然保留。
- **消息渠道：**成员可以通过消息渠道从另一台设备发送请求。然后 dot 可以在成员已连接的计算机可用时，启动一个附加了该计算机的新会话
- **设备权限：**摄像头、麦克风与屏幕访问还取决于已连接的计算机，以及设备设置中授予 ChatGPT 应用的权限。关于设备权限，见[dots 隐私、安全与防护常见问题](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)。

## 检查记忆、保留与删除

- **保留的上下文：**dot 可以保存它通过已授权应用连接读取的信息，例如在 Slack 会话中分享的团队决定。断开该应用会停止通过该连接进行新的读取。dot 已经保存的信息可能保留在其记忆中。
- **模型训练：**企业数据默认不用于模型训练。即使关闭模型改进，人为审查仍可能在有限情况下发生，包括与安全相关的情形。见[dots 隐私、安全与防护常见问题](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)。
- **加密：**OpenAI 在你的组织与 OpenAI 之间，以及 OpenAI 与其服务提供商之间，对静态数据使用 AES-256 加密，对传输中的数据使用 TLS 1.2 或更高版本加密。
- **保留：**使用下表查找每份副本的保留期限与删除步骤。关于记忆与删除，见[dots 隐私、安全与防护常见问题](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)。
- **dot 上下文：**移除工作区访问权限会保留 dot 的数据。删除 dot 也会在 30 天内删除其保留的上下文，包括私人研究笔记与后台研究会话历史。dot 拥有的备份也会在 30 天内删除。单独存储的 ChatGPT 对话与 Codex 会话、Space 中的文件、项目、已连接的存储或用户计算机上的文件，以及基于 dot 对话添加到 ChatGPT Memory 中的信息，不会随 dot 一起删除。其所有者必须分别管理这些副本。
- **ChatGPT Memory：**dot 对话可以贡献给 ChatGPT Memory。在 ChatGPT Memory 设置中管理共享信息。删除信息时，请同时检查已保存的记忆与聊天记录。仅删除一段对话可能留下一条已保存的记忆。见[ChatGPT 中的记忆](https://help.openai.com/en/articles/8590148-memory-in-chatgpt)。

### 按类别划分的数据保留

| **数据类别** | **保留策略** | **谁发起删除、如何删除** | **期限、剩余副本与例外** |
| --- | --- | --- | --- |
| dot 聊天、原生子智能体历史与计划任务 | 主 dot 在其生命周期内保留自己的历史、配置与时间表。 | 成员使用「重置」删除自己的 dot，包括其对话、已保存的记忆与时间表。移除工作区访问权限会保留 dot 的数据。工作区管理员也可以删除 dot，包括在其所有者无法到场时。 | dot 拥有的聊天、原生子智能体历史与计划任务在 dot 删除后 30 天内删除。 |
| dot 记忆、个人资料与私人研究笔记 | dot 在其生命周期内保留自己的上下文，独立于 ChatGPT Memory 设置。后台研究可以保存来自已连接来源的私人笔记。 | 成员在保留 dot 的同时，无法删除某条特定的 dot 记忆或源自来源的研究笔记。要删除 dot 的上下文，成员可以删除 dot。 | 撤销来源访问权限会停止未来的访问，但可能留下一条派生的笔记。删除 dot 会在 30 天内删除其私人研究笔记与 dot 拥有的备份。 |
| 后台研究会话 | 后台研究会话在其生命周期内保留与 dot 相关的研究上下文。 | 删除 dot 也会删除其后台研究会话及其保留的上下文。 | 后台研究会话历史及其 dot 拥有的副本在 dot 删除后 30 天内删除。 |
| ChatGPT Memory | ChatGPT 单独管理 dot 对话贡献的记忆，与 dot 自身的记忆分开。 | 成员在 ChatGPT 中删除已保存的记忆，并删除包含它的聊天。关闭共享后，dot 已经收到的上下文仍保留在原处。 | 删除 dot 后，单独保存的 ChatGPT 记忆仍保留在原处。OpenAI 可能会出于安全与调试目的，将[已删除的已保存记忆的日志](https://help.openai.com/en/articles/8590148-memory-in-chatgpt)保留最多 30 天。 |
| Space 文件 | 已保存的文件遵循企业工作区的保留策略。打开、下载或重新附加现有的 Space 文件[不会重新开始其保留期限](https://help.openai.com/en/articles/20001052-using-library-to-manage-files-in-chatgpt)。 | 成员在 Space 中删除文件。合规管理员可以通过 Space API 删除它。文件也可以根据工作区策略过期。 | Space 文件在 dot 删除后仍然保留。Space 删除后，永久删除安排在 30 天内进行，但已去标识化并解除关联的数据，或出于安全或法律义务保留的数据除外。见下文「备份」。 |
| 缓存文件与输出 | dot 聊天可以保留一份 Space 文件的单独副本。Space 的保留与删除控制适用于 Space 中的副本。 | 删除 Space 文件，即使是从回收站删除，也不会触发删除 dot 聊天缓存。没有确认的单独自助删除流程。 | 在 Space 副本删除后，文件可能仍列在「输出」中。dot 拥有的缓存副本在 dot 删除后 30 天内删除。单独清除该列表的方法仍未确认。 |
| 云端计算机文件与浏览器状态 | dot 的云端磁盘可以保留文件与浏览器状态。快照过期取决于工作区配置。 | 删除 dot 会删除其云端浏览器与计算机。 | dot 的云端计算机数据、磁盘、浏览器状态、快照与备份在 dot 删除后 30 天内删除。保存在其他位置的副本遵循其目的地的策略。 |
| 云端计算机快照 | 在符合条件且设有数据驻留或企业密钥管理（EKM）的工作区中，快照是短期的。在其他工作区中，快照可能在 dot 存在期间一直保留。 | OpenAI 会在符合条件的工作区中自动使快照过期。删除 dot 也会启动对其云端计算机与快照的删除。 | 在没有自动过期的 workspace 中，客户无法请求提前清除。快照在 dot 删除后 30 天内删除。 |
| 备份 | Space 备份有单独的、有记录的窗口。dot 拥有的备份在 dot 删除后 30 天内删除。 | 删除、过期或变为非活动状态的 Space 文件，合规 API 将不再返回它。平台管理备份过期。 | Space 备份可能再保留最多 30 天，或出于安全或法律义务保留更久。dot 拥有的备份在 dot 删除后 30 天内删除。 |
| 已委派的 Work 与 Codex 会话 | 托管的 [Work](https://learn.chatgpt.com/codex/enterprise/chatgpt-work-cloud-security#data-handling-and-retention) 与 [Codex](https://learn.chatgpt.com/codex/auth#openai-authentication) 会话遵循工作区的保留策略。[仅设备记录](https://learn.chatgpt.com/codex/enterprise/chatgpt-work-local-security#data-handling-and-retention)遵循本地存储与备份策略。 | 工作区策略决定托管会话何时过期。对于 Codex Cloud，见[工作区保留指南](https://learn.chatgpt.com/codex/auth#openai-authentication)。删除 dot 后，其已委派的 Codex 与 Work 会话保持不变。 | 在桌面应用中删除 Codex 聊天后，OpenAI 会安排在 30 天内从其系统中永久删除，遵守[已公布的例外](https://help.openai.com/en/articles/20001333-archiving-and-deleting-codex-chats-in-the-chatgpt-app)。Work Cloud 会安排已删除的聊天在 30 天内永久删除，遵守[已公布的例外](https://learn.chatgpt.com/codex/enterprise/chatgpt-work-cloud-security#data-handling-and-retention)。 |
| Spaces 中的页面 | Space 页面会一直保留，直到有人删除；工作区聊天保留期限不会使它们过期。 | 页面的[创建者或所有者](https://help.openai.com/en/articles/20001544-chatgpt-space-sharing-data-and-controls)可以将其及其子页面移入回收站。请在各自的位置单独删除单独保存的附件。成员可以删除自己保存的 Space 文件。拥有[所需 API 权限](https://learn.chatgpt.com/codex/enterprise/chatgpt-space)的合规管理员可以删除符合条件的文件。 | Space 会在永久删除时或在回收站中 30 天后清除页面。2026 年 10 月 1 日推出之前移入回收站的页面需要手动删除。删除页面后，单独存储的附件仍保留在原处。 |
| 本地文件与已连接应用的副本 | 设备或已连接服务管理存储在其中的文件、消息与导出。 | 有删除权限的人在来源应用或设备上删除该项目。组织管理任何单独保留的副本。 | 这些副本在 dot 删除后仍然保留。目的地的保留期限、备份规则与任何保留决定删除何时完成。 |
| 合规日志与客户导出 | [合规日志平台](https://help.openai.com/en/articles/9261474-openai-compliance-platform-for-enterprise-and-edu-customers)将每条事件保留自创建起 30 天。下载的副本遵循接收系统的策略。 | 平台过期是自动的。你的组织在自己的系统中管理下载副本的删除。 | 删除 dot 既不会抹除已发出的事件，也不会重新开始它们的时钟。组织无法使用合规 API 抹除 OpenAI 的内部审计或安全日志。 |

### 访问变更与删除操作

| **操作或数据类别** | **会发生什么** | **管理员应当做什么** |
| --- | --- | --- |
| **断开应用** | 停止通过该连接进行新的访问。dot 保留其现有的上下文。 | 分别检查保留的上下文与其他副本。 |
| **关闭 ChatGPT Memory** | 停止与 dots 的记忆共享。dot 已经收到的任何上下文仍然保留。 | 要删除 dot 已经收到的上下文，请查看 dot 的删除选项。 |
| **单个 dot 记忆** | 单个 dot 记忆无法删除。要删除 dot 的全部上下文，成员或管理员可以删除 dot。ChatGPT 记忆在 ChatGPT 中单独管理。 | 对于 dot 拥有的上下文，成员或管理员可以删除整个 dot。在 ChatGPT 中管理单独保存的 ChatGPT 记忆。 |
| **重置/删除 dot** | 重置会删除 dot、其对话、dot 拥有的记忆与计划任务。 | 查看[删除通知](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)，并先保存所需的证据。 |
| **文件与已委派的记录** | Spaces 文件、本地/外部文件、Codex 会话与单独的 ChatGPT 对话遵循其存储所在应用或工作区的保留策略。 | 在每个存储位置完成删除。 |
| **云端状态、快照与备份** | 自动快照过期、云端计算机删除与 Space 备份保留各有时钟。 | 对每份副本使用上述期限。dot 拥有的备份在 dot 删除后 30 天内删除。 |

- **数据类别：**对于关于 Slack 消息的删除请求，请找到来源消息、引用或总结它的任何私人笔记，以及从中保存的任何报告。检查每份副本的删除路径。
- **已撤销的来源访问：**更改来源系统权限会限制未来通过该来源的访问；这不能证明保留的上下文已被删除。
- **隐私请求：**在审查发现、更正与删除需求时，请同时包含客户与非用户信息。

## 检查消息传递与受众边界

- **Slack 身份：**在离职处理期间，请同时检查 dot 的 Slack 身份与所有者的 Slack 插件连接。ChatGPT 与已启用的消息渠道连接到同一个 dot。它们的对话是分开的，但[已保存的笔记与上下文](https://learn.chatgpt.com/codex/dots/tasks-and-memory#context-and-memory)可以跨渠道为工作提供信息。
- **Slack 设置：**检查工作区沟通权限与任何必需的 Slack 应用批准。然后成员必须完成设置。关于 Slack 设置，见[管理 dots 的权限与能力](https://learn.chatgpt.com/codex/enterprise/dots-admin-guide)。
- **受众可见性：**任何能访问该对话的人都可以阅读 dot 的帖子。请使用内部 Slack 频道开展 dot 辅助工作。我们建议仅在所有人都是组织成员的频道中使用你的 dot。这不包括与客户或合作伙伴共享的 Slack Connect 频道。**共享限制：**例如，如果 dot 可以读取一份私人 HR 文档，在项目频道中发布其中的薪资数字，会将其暴露给所有能阅读该频道的人。在批准发布之前，请说明 dot 可以分享什么，并确认频道中的每个人都有权查看它。

### 通过电子邮件联系你的 dot

使用企业密钥管理（EKM）的工作区在预览期内无法启用**使用 dot 的邮箱（Use dot's email）**。这一限制不适用于已连接的 Gmail 或 Outlook 账号。

在符合条件的工作区中，成员可以通过电子邮件向 dot 自己的地址发送任务、转发会话或附件，或在对话中抄送 dot。这不需要 Gmail 或 Outlook 连接，也不会让 dot 访问成员收件箱的其他部分。

**目前，只有所有者可以通过电子邮件向 dot 下达任务。**服务在代码中强制执行这条规则。在将请求传递给模型之前，它会检查发件人是否与所有者的 ChatGPT 电子邮件地址一致，以及邮件是否通过电子邮件身份验证检查。如果任一检查失败，该邮件无法启动任务。

当所有者回复或转发一封电子邮件时，dot 可以将会话中较早的邮件与任何附件用作上下文。为了让任务清晰，所有者可以在引用内容上方写下自己的请求。

例如，所有者要求 dot 总结一份项目更新。谁收到回复，取决于所有者邮件中的**收件人**与**抄送**字段。

- **仅转发给 dot。**只有所有者会收到总结。转发会话中的地址不算作收件人。
- **抄送一位同事。**该同事会看到所有者的邮件与任何附件。dot 可以回复所有者与该同事两人。

服务将回复限制在所有者与所有者包含的收件人范围内，即使他们在工作区之外。来自其他任何人的回复无法指挥 dot，也无法扩大其收件人列表。

dot 可以先给所有者发电子邮件，例如分享任务更新。它无法从自己的地址主动向其他任何人发送新邮件。

对于除所有者之外的任何收件人，自动审查会检查拟发送的消息与收件人。如果消息通过审查，且收件人与所有者包含的收件人一致，回复可以在没有再次提示的情况下发出。自动审查也可以要求所有者确认或阻止发送。

管理员可以在管理控制台中关闭 dots 的电子邮件。仅关闭 Gmail 或 Outlook 不会禁用 dot 自己的电子邮件地址。[合规 API](https://learn.chatgpt.com/codex/enterprise/compliance-api)会显示电子邮件工具调用，例如读取、发送与删除。仅凭一条发送记录无法确认投递。

## 收集审计证据并保护导出

### 为你的任务选择报告

- **调查与报告：**使用[合规记录](https://learn.chatgpt.com/codex/enterprise/compliance-api)进行调查，使用[分析 API（Analytics API）](https://learn.chatgpt.com/codex/enterprise/analytics-api)数据进行采用情况报告。
- **使用指标：**使用计数无法显示谁授权了一项操作或它是否成功。

### 追踪一项操作

1. **找到该操作。**找到成员的提示与 dot 的回复，然后检查工具或插件事件。对于 Slack 发送，请将插件结果与目标频道中的消息进行比较。
2. **匹配记录。**使用用户与工作区标识符定位记录。归属于 dots 的记录使用 `client_id = DOTS`，并在可用时包含 dot 元数据。使用接收服务的日志检查结果。
3. **追踪已委派的工作。**对于已委派的工作，查找父会话与任务 ID。记录任何缺失或经编辑的字段，如果它们妨碍你追踪该操作。
4. **检查目的地。**工具记录可以标识请求的命令或浏览器操作。要核实目的地是否实际到达，请将其与该路径的代理或网关日志进行比较（如有）。本地 OpenTelemetry 收集器覆盖受支持的本地执行事件。云端编排不在该收集器范围内。关于受支持的记录，见[管理 dots 的权限与能力](https://learn.chatgpt.com/codex/enterprise/dots-admin-guide)。

### 阅读当天的合规 API 记录

| **活动** | **要找什么** | **记录告诉你什么** |
| --- | --- | --- |
| 云端浏览器或计算机 | TOOL_CALL_SUGGESTED | 标识 dot 尝试使用的工具。即使状态为已完成，详细的输出也可能缺失。 |
| 已连接的应用（插件） | APP_MCP_CALL 与 APP_MCP_RESULT | 调用会指明工具名称。结果报告成功或错误，并可包含输出预览或错误详情。 |

合规 API 导出包含用户提示、dot 回复、工具调用请求与响应，以及后台活动。要调查一项操作，请关联可用的记录，并检查已连接的服务以核实外部影响。导出中可能不存在某些链接与结果。

**关于云端活动的更详细审计日志。**我们正在为 dots 与其他在云端运行的智能体开发更详细的合规 API 记录。我们的目标是帮助安全团队跟进智能体在任务中采取的步骤，包括它调用了哪些工具与已连接的应用，以及何时某项操作经过了自动审查。我们还在探索如何展示这些工具返回了什么、云端浏览器访问了哪些网站。

### 保留并保护导出

- **保留期限：**[合规日志平台](https://help.openai.com/en/articles/9261474-openai-compliance-platform-for-enterprise-and-edu-customers)将记录保留 30 天。如果必须保留更久，请持续导出你需要的记录。
- **导出访问：**限制谁可以读取导出内容并使用其密钥。导出内容可能包含员工的消息或插件结果预览。请将你的保留、电子发现与法律保留规则应用于系统实际收到的记录。请另外确认保留是否涵盖原始聊天、文件或 dot 笔记。
- **日志权限：**广泛的合规访问与对话消息权限需要工作区所有者授予。所有者或管理员可以授予受支持的更窄日志权限。

## 停止工作、撤销访问并处理离职

当拥有个人 dot 的员工（dot 所有者）离职或无法协助时，请使用此流程。ChatGPT 工作区所有者或工作区管理员使用自己的账号操作。如果活动仍在继续，或你无法核实敏感工作已停止，请在执行以下步骤的同时，立即[联系 OpenAI 支持](https://help.openai.com/en/articles/6614161-how-can-i-contact-support)。

- **如果员工已离职，请移除工作区访问权限。**工作区所有者或工作区管理员可以移除手动管理的成员。对于目录管理的成员，请让身份管理员[移除工作区分配](https://help.openai.com/en/articles/10011769-scim-provisioning-and-management)，并在同步后核实该员工不再是活跃成员。成员资格移除后，工作区访问随即结束。请另外核实 dot 的遏制情况：正在运行的工作可以在 dot 撤销后完成，成员移除对每个活跃与已委派任务的影响需要确认。（译注：原文为 "Verify dot containment separately"，containment 在此处按字面译为「遏制情况」。）
- **如果员工需要保留工作区访问权限，请撤销 dots 访问权限。**工作区所有者可以在「工作区设置 → 权限与角色」中查看[使用 dots（测试版）](https://help.openai.com/en/articles/20001554-manage-dots-in-chatgpt-workspaces)。检查工作区默认设置、直接分配的角色与群组角色。任何剩余的授权都可能使 dots 保持启用。在更改之前，请检查还有谁依赖共享授权。
- **在管理控制台中找到该员工的智能体。**包括所有者在内的工作区管理员可以查看用户的智能体，并暂停或删除 dot。
- **暂停 dot。**这会阻止它开始新工作，包括其自身安排的运行。如果 dot 已经在一个单独的 Work 或 Codex 会话中启动了任务，该任务可以继续运行。要停止它，请另外取消该任务。也请检查 dot 创建的任何独立时间表。
- **恢复 dot。**只有管理员可以恢复由管理员暂停的 dot。恢复后，先前的会话会再次响应消息；已委派的工作不受影响。
- **撤销 dots 访问权限。**当前正在运行的工作可以完成，新消息不会触发模型操作，时间表会暂停。请另外核实移除工作区成员资格的影响。
- **删除 dot。**删除不可恢复，因此请先保存所需的证据。删除 dot 会删除其云端浏览器与计算机，但不会移除用户级插件。
- **撤销已连接的账号与会话。**请让相关服务管理员撤销应用授权，并在支持的情况下终止 dot 云端浏览器使用的网站会话。对于 Slack，请同时检查 dot 自身的身份与员工的[已连接 Slack 账号](https://learn.chatgpt.com/codex/enterprise/dots-admin-guide)。请让设备管理员限制对任何已连接计算机的访问，并检查已经在本地运行的工作。请在签发该撤销的服务中核实每一次撤销。
- **核实活动。**正在运行的工作状态可以在合规 API 中检查，据报告为 30 分钟 p95。计划工作的状态可以在下一次计划运行后 30 分钟检查。这些是报告时间，不是立即停止的保证。请在接收服务中检查已完成的动作。（译注：原文为 "with a reported 30-minute p95"，p95 即第 95 百分位。）
- **联系支持。**从你自己的账号打开 help.openai.com 上的聊天窗口。支持可以指导用户或管理员完成停止 dot 的步骤；它无法直接对客户工作区中的 dots 采取行动。请提供工作区 ID、员工电子邮件、可用的 dot 或任务标识符、已采取的行动、带时区的时间戳，以及最后观察到的活动。

## 相关资源

- 查看[dots 隐私、安全与防护常见问题](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)，了解访问、批准、记忆与删除。
- 见[在 ChatGPT 工作区中管理 dots](https://help.openai.com/en/articles/20001554-manage-dots-in-chatgpt-workspaces)，了解当前设置与权限。
- 见[管理 dots 的权限与能力](https://learn.chatgpt.com/codex/enterprise/dots-admin-guide)，了解配置、使用与合规指南。
- 见[Work Cloud 与 dots 的本地计算机访问](https://learn.chatgpt.com/codex/enterprise/cloud-local-access)，了解本地访问的资格与防护措施。
- 见[ChatGPT Work 云安全](https://learn.chatgpt.com/codex/enterprise/chatgpt-work-cloud-security)，了解已委派 Work 任务的控制。
- 见[Agent Security](https://learn.chatgpt.com/codex/enterprise/agent-security)，了解策略要求与执行设置。
- 见[合规 API 与审计事件](https://learn.chatgpt.com/codex/enterprise/compliance-api)，了解合规记录与导出的访问方式。
