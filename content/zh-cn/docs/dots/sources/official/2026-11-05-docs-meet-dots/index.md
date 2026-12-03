---
title: "认识 dots"
linkTitle: "文档：认识 dots"
date: 2026-11-05
originalTitle: "Meet dots"
sourceUrl: "https://learn.chatgpt.com/docs/dots"
altUrls: ["https://learn.chatgpt.com/codex/dots", "https://developers.openai.com/codex/dots"]
publisher: "OpenAI（ChatGPT Learn）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-03
dateNote: "文档不标日期，页面中也没有结构化日期；按规则取收集日期；2026-11-28 发现原文更新：Microsoft Teams 从全页删去，联系渠道只剩 Slack；短信测试版从美国扩到美国、加拿大、墨西哥；电脑从一次只能连一台改为可连多台；Access 一节加入 Plus（部分用户逐步推出）与 Business Standard（每位成员一个个人 dot），Enterprise、Edu、Healthcare 改为已正式可用、2026-11-18 起默认开启；删去发布首月延长限额的说明；2026-12-03 发现原文更新：开放范围一节改写——Pro 与 Plus 不再限于欧洲经济区、英国、瑞士以外，改为在受支持的 ChatGPT 地区提供、包括欧洲经济区、英国、瑞士；Plus 由「向部分用户逐步推出」改为「逐步推出，符合条件的账号可能尚未获得访问权限」；引言句删去「正在逐步向部分 Plus 用户和 Business Premium 账号推出」"
tags: [功能更新, 开放与价格, 持续执行, 记忆与上下文]
products: [dots]
---

{{< source-info >}}

**收录说明**：OpenAI 在 ChatGPT Learn 上发布的 dots 文档，文档不标日期，页面日期取第一轮收集日期 2026-11-05。第一轮收集时直接翻译，原文未单独存档；2026-11-28 按新流程重新抓取（直接下载），原文存于本目录的 original.md（网站上不显示）：删去占位图、界面图标和按钮文字残留；5 处界面示意组件（模拟的聊天窗口、浏览器窗口、登录表单）整理为「（界面示意：……）」段落，示例提示只保留一次；浏览器窗口示意里的 chromium、terminal、files 三张小图按界面元素删去；页内相对链接改为绝对地址。新版有新增和改写，旧译文已删去（由 git 保留），已翻译。2026-12-03 发现原文更新（开放范围一节改写：Pro 与 Plus 覆盖欧洲经济区、英国、瑞士），已按原文更新规则覆盖 original.md、删旧译文改回待翻译，现已重新翻译。

**内容摘要**：dot 是始终在线的智能体，在对话之间继续推进工作，可以把工作分给并行的后台智能体；驱动 dots 的前沿模型家族加入了 GPT-6.1 Terra，dot 会在不同工作部分调用不同模型。它在云端有自己的计算机和浏览器，还可以连接多台个人电脑、插件和 Slack，在 ChatGPT、Slack 或通话中联系到的是同一个 dot。页面给出 dots 与聊天、Work、Codex 的分工对照表。开放范围：Pro 100、Pro 200、Pro 500 与 Plus 面向受支持的 ChatGPT 地区（包括欧洲经济区、英国、瑞士）18 岁以上用户，Plus 正在逐步推出、符合条件的账号可能尚未获得访问权限，Business Premium 视工作区资格开放，Business Standard 每位成员可建一个个人 dot，Enterprise、Edu、Healthcare 在符合条件的工作区已正式可用、2026-11-18 起默认开启。Pro 与 Business Premium 用户与 dot 的对话不计入 ChatGPT 用量限额，dot 在 Work 或 Codex 中启动的任务照常计入。

**保留理由**：这是 dots 整体定位的官方主文档，含与聊天、Work、Codex 的分工表、开放范围和用量口径；新版记录了套餐扩大、Teams 渠道撤下和企业版默认开启。

---

你的 dot 是一个始终在线的智能体，能在你的各个工具和项目之间持续推进工作。你可以在它工作期间继续和它对话，它会在有了结果或需要你做决定时主动联系你。

刚开始把工作交给智能体？先看[与智能体协作（Working with agents）](https://learn.chatgpt.com/codex/working-with-agents)。

我们正在扩展驱动 dots 的前沿模型（frontier models）家族，加入 GPT-6.1 Terra。你的 dot 可以针对工作的不同部分调用不同的模型。GPT-6.1 Terra 以 GPT-6 系列的对齐改进为基础，并采用了为 GPT-6 Astra 开发的安全防护措施。

你的 dot 常驻云端，拥有自己的计算机和浏览器。即使你的电脑关机，你也能联系到它，它也能继续工作。它可以开展调研、分析数据、准备文档和开发软件，并利用以往对话中的相关上下文和你的偏好。

套餐、地区与工作区要求见[开放与访问](#access)。

## 打造你自己的 dot

在 ChatGPT 移动应用、桌面应用或桌面浏览器中创建你的 dot。在手机上，你可以给它起名字、自定义外观并连接插件（plugins）。在桌面应用中，你还可以连接自己的电脑。设置步骤见[入门指南（Getting started）](https://learn.chatgpt.com/codex/dots/getting-started#create-your-dot)。

你的 dot 会自我介绍，并利用它能获取的上下文建议可以帮你的方式。在它了解你的工作期间，你就可以开始和它对话。

给你的 dot 起个名字，选择它的造型、颜色、眼睛、眼镜和配饰。这些随时都可以更改。

你的 dot 最初会有一个类似 @yourname-dot 的用户名（handle）。给它起名后用户名会随之更新，例如，一个名为 Alfred 的 dot，用户名会变成 @tibo-alfred。

## 给你的 dot 发消息或打电话

在 ChatGPT 移动应用、桌面应用或桌面浏览器中创建你的 dot 并与它对话。你可以在其中任意一个设备上开始，再到另一个设备上继续与同一个 dot 对话。不支持移动网页版。

（界面示意：桌面端；今天 9:41 AM；比较我们团队团建的三个场地。；我来比较容量、交通和价格。）

（界面示意：移动应用内；今天 9:41 AM；我来比较容量、交通和价格。；总价控制在 5,000 美元以内。；我会在比较方案时以这个预算为准。）

你可以给你的 dot 发消息或打电话，讨论工作、调整优先级或做决定。在 ChatGPT 中，点击你与 dot 的对话里的电话按钮即可开始通话。通话时你也可以输入文字消息。通话结束后，你交办的工作可以继续进行。

无论在 ChatGPT、Slack 还是通话中，你联系到的都是同一个 dot。换个地方和它对话，不会开启一个新的 dot，也不会重置它的记忆。消息保留在各自的渠道中，而你的 dot 可以跨渠道使用相关上下文。在把私人对话中的信息分享给他人之前，你的 dot 会先确认你已允许。

告诉你的 dot 把不同类型的更新发到哪里。例如，让它把日常进展留在 ChatGPT，把需要做决定的事项发到 Slack。说明哪些变化需要你关注，比如有风险的截止日期。

打开你的 dot 的个人资料，选择**添加（Add）**即可连接一种可用的联系方式。短信功能正在以测试版形式向美国、加拿大和墨西哥的 ChatGPT Pro 用户逐步推出。如何用 iMessage 或 Android 上的 RCS 设置短信功能，见[短信设置（set up texting）](https://learn.chatgpt.com/codex/dots/channels#texting)。联系 dot 的其他方式见[给你的 dot 发消息（Message your dot）](https://learn.chatgpt.com/codex/dots/channels)。

在 Slack 中，你可以私信（DM）你的 dot，也可以在已添加它的频道中 @ 它。默认情况下，它只回复你；你可以指示它与其他人互动。现有的权限和安全防护措施对其分享和执行的内容仍然适用。告诉它要关注哪些频道和事件。仅把它添加到频道并不会开始监测。设置说明见[在 Slack 中给你的 dot 发消息（Message your dot in Slack）](https://learn.chatgpt.com/codex/dots/channels#slack)。

## dot 的工作原理

你的 dot 在对话之间持续工作。它跟踪进展，判断接下来需要做什么，并随着情况变化跟进到底。交办一件事之后，你可以带着新的信息或优先级回来，无需重新开始这项工作。你的 dot 会带回结果，并在需要你判断的决定上征求你的意见。

（界面示意：Alfred；今天 9:41 AM；你好，我是你的 dot。我会在我们的对话之间持续工作。；我不在的时候会发生什么？；我会跟踪进展，并随着情况变化跟进。有了结果我会带回来，需要你做决定时我会来问你。；告诉我要注意什么、什么时候向你汇报。）

你的 dot 可以自行决定何时暂停、何时恢复继续工作；每次跟进不一定需要固定的时间表。它可以使用后台智能体（background agents）同时处理多件事，而你仍可以继续和它对话。它还会调研已连接的信息，以建议有用的下一步。

例如，如果你的 dot 在帮忙组织团建，它可以在人员陆续确认时更新人数，并在发送修改报价的请求之前先征求你的意见。

### 记忆与上下文

你的 dot 会利用对话内容、相关的 ChatGPT 记忆（memory）以及它自己保存的关于你的偏好、决定和正在进行的工作的笔记。这些笔记会在对话和联系方式之间延续，因此它可以在你的工作发生变化时，基于你们已讨论过的内容继续推进。

它还可以调研已连接的信息，并保留私人笔记，以发现有用的下一步。这类调研是只读的；后续操作需要相应的权限。详见[任务与记忆（Tasks and memory）](https://learn.chatgpt.com/codex/dots/tasks-and-memory)。

### 它的电脑与你的电脑

你的 dot 在云端拥有自己的计算机和浏览器，用于调研、处理文件和运行软件。即使你的设备关机，云端工作也可以继续。当你需要查看浏览器或亲自完成某个步骤时，打开它的电脑并选择**接管（Take over）**。准备好让你的 dot 继续时，选择**交还控制权（Return control）**。连接详情见[电脑与应用（computers and apps）](https://learn.chatgpt.com/codex/dots/computers-and-apps)。

（界面示意：Alfred 的电脑；车辆登记续期；dmv.ca.gov/portal/vehicle-registration/vehicle-registration-renewal/；**Alfred** 正在控制）

![加州车管局（DMV）网站，显示车辆登记在线续期页面和「开始之前」清单。](images/california-dmv-registration.jpg)

通过你的 dot 的个人资料连接一次你的电脑，即可让它的本地文件、代码和应用供你的 dot 使用。你可以[连接多台电脑](https://learn.chatgpt.com/codex/dots/computers-and-apps#connect-your-computer)，并告诉你的 dot 某项任务用哪一台。连接在任务之间保持有效。你的电脑必须处于联网状态且打开了 ChatGPT 应用，你的 dot 才能使用它。这项权限与把电脑连接到 Codex 或启用 Work Sync 是分开的。

你的 dot 可以使用已为你的账号安装并启用的受支持的[插件](https://learn.chatgpt.com/codex/plugins)，并使用这些插件已连接的账号和现有权限。例如，用 Gmail 查找相关邮件，用 Google Drive 处理文档，用 GitHub 调查代码并准备修改。每个插件都必须已连接并获得执行你所请求操作的许可。本地技能（skills）需要连接一台电脑。连接消息渠道并不会自动授予访问你的应用或电脑的权限。

每种连接的用途各不相同：

| 连接 | 用途 |
| --- | --- |
| 消息渠道 | 在该渠道与你的 dot 对话并接收更新。 |
| 已连接的应用或插件 | 在其权限范围内使用该服务的信息和工具。 |
| 本地电脑 | 在该电脑可用时，使用它的文件、应用和任务。 |

连接消息渠道并不会同时连接你的收件箱、其他应用或本地电脑。你的 dot 的云端电脑与你的设备及其已登录的浏览器会话是分开的。

### 登录网站

你的 dot 使用与 ChatGPT Work 相同的私密浏览器登录流程。当某个网站需要登录时，它可以向你发送登录请求。打开该请求，在私密表单中输入你的凭据和要求的验证信息。你的凭据会直接交给对话之外的浏览器。你也可以选择**接管并登录（Take over to sign in）**，亲自在网站上完成这些步骤，完成后选择**完成（Done）**。

1. 打开登录请求

（界面示意：登录你的场地账号，以便我查看已保存的方案。；登录 venues.example.com）

2. 私密登录

（界面示意：https://venues.example.com；登录 venues.example.com；输入你的登录信息以继续。了解更多；电子邮件地址；密码；保存到密码（Save to Passwords））

云端浏览器有自己的会话，与你电脑上的浏览器分开。登录一次后，你的 dot 可以在后续工作中使用该会话，直到你退出登录或网站要求再次登录。如果提供**保存到密码（Save to Passwords）**选项，你可以选择保存此次登录信息。使用已保存的登录信息进行新的登录需要你的确认。详见[网站登录（website sign-in）](https://learn.chatgpt.com/codex/dots/computers-and-apps#sign-in-to-a-website)。

有些网站会屏蔽云端浏览器或要求额外验证。你可以让你的 dot 改用一台已连接的电脑。这可能会在那台电脑上创建一个单独的任务；它不会转移云端浏览器的会话。

### 任务与对话

你的 dot 可以使用后台智能体、开启新的云端会话（threads），并在已连接的电脑上创建 Work 或 Codex 任务。它还可以继续已有的本地 Codex 任务。对于需要你的代码库和配置的云端编码工作，它可以使用你创建的 Codex 云端环境。

云端会话会作为独立的对话出现在桌面应用、网页版和移动应用中，你可以在那里查看结果并给出进一步指示。本地 Codex 任务会出现在已连接的电脑上。在这些任务运行期间，你可以继续和你的 dot 对话。

在桌面应用中，打开你的 dot 的个人资料并选择**动态（Activity）**，然后打开一项任务，查看其进展、结果或需要你输入的请求。你的 dot 可以查看结果，并向它创建的任务发送后续指示。任务在哪里运行、如何继续，见[任务与记忆（Tasks and memory）](https://learn.chatgpt.com/codex/dots/tasks-and-memory#assigned-work)。

连接你的电脑可以让你的 dot 使用它的任务和文件，但并不会让你的 dot 访问每个应用中的每段对话。

### 权限与审批

内置的安全防护措施、你现有的 ChatGPT 应用权限以及自动审批检查从一开始就适用。在某项操作影响你的账号或分享信息之前，审核会决定你的 dot 可以继续、需要你的批准，还是必须把某个步骤交给你。

你可以添加关于希望你的 dot 如何工作的指示，例如要求它在发送之前先向你展示草稿。自定义规则（custom rules）是针对更具体的持续性边界的可选控制。无论是指示还是自定义规则，都不能凌驾于内置的安全要求之上。详见[控制你的 dot（Control your dot）](https://learn.chatgpt.com/codex/dots/controls)。

## dot 与 ChatGPT Work 和 Codex 的比较

下面是 dot 与 ChatGPT Work 和 Codex 的比较，以及它们如何协同工作。

| 体验 | 适用场景 |
| --- | --- |
| 聊天 | 当你想要一个答案、一番解释、一些想法，或在对话中起草内容时。 |
| ChatGPT Work | 当你有一项要交办的任务，如调研、分析或创建文件，无论是现在还是按计划进行。 |
| Codex | 当你想要构建、调试、测试或评审软件，并直接使用代码和开发者工具时。 |
| 你的 dot | 当你希望有一个智能体持续跟进一项长期责任，随着情况变化确定下一步，并在对话之间跟进。它可以在 ChatGPT 或 Slack 中让你随时了解最新情况，并把任务委派给 ChatGPT Work 或 Codex。 |

## 与你的 dot 协作

从你经常需要检查或更新的工作开始。描述这项责任并分享它需要的源材料，然后检查它的工作成果，说明哪些地方需要改。

### 交给它一项责任

以组织团建为例，分享计划和场地往来邮件，然后让你的 dot 找出即将到来的决定和截止日期。

要组织的团建

帮我盯紧我们的团建安排。阅读我分享的计划和场地往来邮件，列出决定事项、截止日期和正在等待的事项。重点关注影响预算或本周需要答复的事项。起草建议的回复供我审阅，但不要发送。

在扩大责任范围之前，先检查第一批结果，补正缺失的细节。

### 选择何时、何地收到它的消息

告诉你的 dot 要让哪些内容保持最新、哪些变化值得你关注。它可以自行决定何时跟进。如果你想在特定时间收到更新，请注明时区和持续时间或结束日期，并让它确认这个时间表。

定时检查

在接下来的四周里，每个工作日中部时间上午 9 点检查已连接的规划频道。有变化时更新我们的团建清单。如果某个截止日期有风险或需要我做决定，请在 ChatGPT 中给我发消息。把日常更新保留在清单里。请确认这个时间表。

### 检查与调整方向

当优先级发生变化时，告诉你的 dot 正在进行的工作中需要改什么。

问问你的 dot 它正在做什么、哪些事项需要你的输入。在桌面应用中，打开它的个人资料，使用**动态**查看已委派的任务。让它列出经常性工作，并确认已安排的内容。

使用**暂停（Pause）**可以停止你的 dot 当前的主要任务。已委派的任务在**动态**中停止，经常性任务在**定时任务（Scheduled）**中取消，两者分开操作。结束语音通话不一定会停止已交办的工作。详见[停止工作（Stop work）](https://learn.chatgpt.com/codex/dots/controls#stop-work)。

检查重要结果及其来源。你的 dot 也会出错，停止一项任务并不能撤销它已经完成的操作。

### 与你的 dot 协作的方式

让你的 dot 访问相关的资料来源，并告诉它要跟踪哪些内容。例如：

- **让销售方案保持最新。**分享方案和客户要求。随着所需席位数或条款的变化，让你的 dot 更新数字，跟踪尚未完成的安全和技术评审，并向你汇报接下来的决定。
- **根据每次采访准备内容。**分享采访素材和照片。让你的 dot 起草配文、节目说明（show notes）和剪辑思路，供你审阅。发布前，你可以在手机上调整标题或语气。
- **让发布材料与产品保持一致。**连接发布频道，分享简报、演示文稿和已批准的视觉素材。让你的 dot 标记影响本次推广活动的产品变化，并准备修订后的文案、幻灯片和演讲者备注，供你审阅。
- **随着结果陆续得出更新研究。**分享研究资料和新的测量数据。让你的 dot 更新对比图表，解释重复结果与第一批结果的差异，并起草结果摘要和拟议的下一步测试，供你审阅。
- **跟进软件反馈。**连接反馈来源和代码项目。让你的 dot 调查报告的问题，例如侧边栏中缺失的项目，并在合并前准备好修复方案供代码评审。

## 开放与访问

**致工作区管理员：**工作区的设置、权限以及安全与治理指导，见[为工作设置 dots（Set up dots for work）](https://learn.chatgpt.com/codex/enterprise/dots-admin-guide)。

开放范围取决于你的套餐、地区和工作区设置。

- **Pro 100、Pro 200 和 Pro 500：**面向受支持的 ChatGPT 地区（包括欧洲经济区、英国和瑞士）年满 18 岁的用户开放。
- **Plus：**正在向受支持的 ChatGPT 地区（包括欧洲经济区、英国和瑞士）年满 18 岁的用户逐步推出。符合条件的账号可能尚未获得访问权限。
- **Business Premium：**在受支持的 ChatGPT 地区开放，视工作区资格而定。
- **Business Standard：**符合条件的 ChatGPT Business Standard 成员可在受支持的地区使用 dots。每位成员可以在其 Business 工作区创建一个个人 dot。用量限制适用。
- **Enterprise、Edu 和 Healthcare：**在符合条件的工作区已正式可用。当前的工作区资格与地区开放情况，见[开始使用你的 dot（Getting started with your dot）](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)和[ChatGPT 的数据驻留与推理驻留（Data residency and inference residency for ChatGPT）](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt)。在管理员预览期间，你的管理员可以为你的角色启用访问权限。从 2026 年 11 月 18 日起，除非你的工作区选择退出，访问权限默认开启。

对于 Pro 和 Business Premium，与你的 dot 的对话不计入你的 ChatGPT 用量限额。你的 dot 在 Work 或 Codex 中启动或管理的任务照常计入这些产品的用量限额。你的套餐包含用于更深入工作的额度（译注：原文为 "Your plan includes an allowance for deeper work."，其中 "deeper work" 在文中未作界定，此处按字面译出）。Enterprise 的定价与委派任务收费，见[Enterprise 预览与计费（Enterprise preview and billing）](https://learn.chatgpt.com/codex/enterprise/dots-admin-guide#enterprise-preview-and-billing)。

你可以在 ChatGPT 移动应用、桌面应用或桌面浏览器中创建你的 dot。移动端设置请使用最新版本的移动应用。不支持移动网页版。

## 参考

| 指南 | 内容 |
| --- | --- |
| [入门指南（Getting started）](https://learn.chatgpt.com/codex/dots/getting-started) | 设置、第一次对话与交办工作。 |
| [消息（Messaging）](https://learn.chatgpt.com/codex/dots/channels) | ChatGPT、通话、短信与 Slack。 |
| [任务与记忆（Tasks and memory）](https://learn.chatgpt.com/codex/dots/tasks-and-memory) | 已交办的工作、经常性任务、上下文与主动调研。 |
| [电脑与应用（Computers and apps）](https://learn.chatgpt.com/codex/dots/computers-and-apps) | 云端工作、本地访问、插件与网站登录。 |
| [控制（Controls）](https://learn.chatgpt.com/codex/dots/controls) | 查看动态、管理权限与停止工作。 |
