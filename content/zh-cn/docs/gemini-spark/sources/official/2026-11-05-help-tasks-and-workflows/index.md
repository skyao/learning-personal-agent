---
title: "在 Gemini 应用中管理任务与工作流"
linkTitle: "帮助：任务总览"
date: 2026-11-05
originalTitle: "Manage your tasks & workflows in Gemini Apps"
sourceUrl: "https://support.google.com/gemini/answer/17094507?hl=en"
altUrls: ["https://support.google.com/gemini/answer/17094507?hl=zh-Hans"]
author: "未署名"
publisher: "Google（Gemini Apps 帮助中心）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-02
updatedAt: 2026-11-30
dateNote: "帮助页不标日期，结构化数据中也没有；日期取收集日期（美东时间）。2026-10 Spark 改名为 Task 后，帮助页的用词已改为 tasks / task mode；2026-11-10 发现原文更新：「What you need」删去了「选择加入 Personal Intelligence」一条，原文存档与译文同步删除，其余未变；2026-11-28 发现原文更新：不再要求 Google AI Pro 或 Ultra 订阅，地区改为免费六国与其他地区的订阅用户两层；新增邮件创建任务的提示、用 Google Password Manager 登录、可用服务加入 Google Pay 与 Google Wallet；需要确认的动作中「修改数据」改为「分享敏感信息」；远程计算机数据的删除步骤改为链接到单独的帮助页；「Keep Activity」改称「History」；删去「取消或降级订阅」一节。原文存档已覆盖，旧译文删除，已重新翻译；2026-11-30 发现原文更新：新增「Memory in Gemini tasks」一节，说明开启记忆后 Gemini 会保存任务相关信息以个性化后续回复，并链接到新的记忆管理帮助页。原文存档已覆盖，旧译文删除，已重新翻译；2026-12-02 发现原文更新：「What you need」可用地区改为 Gemini 应用支持的所有地区（欧洲经济区、尼日利亚、瑞士、英国除外），不再分免费六国与订阅地区两层；其余章节与 11-30 存档比对无实质变化。原文存档已覆盖，旧译文删除，已重新翻译"
tags: [持续执行, 运行环境, 安全, 开放与价格]
products: [gemini-spark]
---

{{< source-info >}}

**收录说明**：官方帮助页，取英文版的默认（Computer）视图；页面中的界面小图标已下载。旧笔记 learning-ai-agent 的 Gemini Spark 资料索引引用过这篇。原文存于本目录的 original.md，网站上不显示。2026-12-02 更新：可用地区条款已按新版覆盖，旧译文删除，已翻译；本次取文为浏览器抓取全文，部分折叠内容在抓取文本中未显示（Notes 三条、上传文件三选项、暂停/恢复步骤、接管任务步骤、删除远程数据步骤、「You’re in control」三条），存档保留 11-30 版原样。

**内容摘要**：使用任务须年满 18 岁、个人 Google 账号、开启 History，不再要求订阅：Gemini 应用支持的所有地区均可免费使用，欧洲经济区、尼日利亚、瑞士、英国除外。Gemini 可以在本地或远程浏览器中操作，用户可随时接管；遇到登录页时会请求确认使用「Sign in with Google」或 Google Password Manager 中的凭据，否则请用户接管；也可以通过邮件创建任务。最多同时运行 15 个任务。需要逐次确认的动作包括发送消息、删除数据、分享敏感信息、购物、金融交易、提交网页表单，以及用 Sign in with Google 或 Password Manager 登录；可用服务中新增 Google Pay 与 Google Wallet。新增「Memory in Gemini tasks」一节：开启记忆后，Gemini 会保存任务相关信息以个性化后续回复。

**保留理由**：Task 功能最完整的官方说明，包括准入条件、本地与远程浏览器、并发上限和确认机制。


---

现在，你可以在开始聊天的同一位置开始任务。向 Gemini 交办任务，以自动执行复杂的工作流并管理持续性任务的日程（schedules）。Gemini 可以利用互联应用（Connected Apps）、技能（skills）、聊天记录、你已登录的网站、Personal Intelligence、位置等来源的信息来协助处理任务。只需告诉 Gemini 你的具体目标，以及你希望任务何时完成。

例如，你可以创建以下任务，让 Gemini 协助：

- **节省时间：** Gemini 可以通过汇总或归档简报来整理你的收件箱，在度假后创建紧急待办事项列表，并取消订阅邮件列表。
- **节省开支：** Gemini 可以监控机票和酒店价格，在价格降至你的预算范围内时提醒你。
- **深入研究主题并创建文件：** Gemini 可以拉取附有引用来源的研究资料，并将结果打包成可下载的文件，例如 PDF、文档、电子表格和演示文稿。

**提示：** 任务中的日程与聊天中的日程不同。[了解聊天中的日程如何运作](https://support.google.com/gemini/answer/16316416)。

## 使用条件

要向 Gemini 交办任务，你必须：

- **年满 18 岁**。
- **使用个人 Google 账号登录 Gemini 应用。** 目前，如果你使用工作或学校 Google 账号登录，则无法使用此功能。[了解如何登录 Gemini 应用](https://support.google.com/gemini/answer/13278668)。
- **开启[历史记录（History）](https://myactivity.google.com/product/gemini)。**

**重要提示：** 目前，Gemini 中的任务：

- 在 Gemini 应用支持的所有地区均可使用，欧洲经济区、尼日利亚、瑞士和英国除外。
- 仅在 Gemini 移动应用、Mac 版 Gemini 应用以及 [gemini.google.com](https://gemini.google.com) 上的 Gemini 网页应用中提供。

## 向 Gemini 交办任务之前

在任务对话（task thread）中直接输入信息时要小心

请勿直接在任务对话中输入登录信息、付款详情或你可能认为敏感的信息。如有需要，请接管 Gemini 的浏览器或本地浏览器（local browser），然后直接在网页上输入相关详情。

避免安排你认为敏感的任务

Gemini 仍在学习，可能会犯错。为保护你的信息安全并防止意外操作，请避免使用你认为敏感的信息或执行你认为敏感的操作的任务或日程。这些任务可能需要你的监督和输入。

如果日程在你离线时运行，你可能无法阻止 Gemini 完成意外操作。某些任务在 Gemini 完成之前可能需要你确认。[了解有关任务和日程的更多信息](https://support.google.com/gemini/answer/17094710)。

Gemini 任务如何与浏览器配合工作

你可以请 Gemini 完成需要与网站互动的任务，例如购物、预订旅行或预订晚餐。为处理你的任务，Gemini 会使用来自互联应用、技能、聊天记录、任务、你已登录的网站、Personal Intelligence、位置等来源的信息，以及[更多来源](https://support.google.com/gemini?p=lm_agent_sources)。

要与网站互动，Gemini 可以连接你桌面上的本地 Chrome 浏览器，或使用云端单独的远程浏览器（remote browser）。目前，Chrome 自动浏览（Chrome auto browse）仅在桌面版提供。

**如果你使用本地浏览器：** Gemini 可以访问与你相同的所有网站，包括你已登录的网站。在代表你行事时，Gemini 会与第三方分享必要的信息。这可能包括你的姓名、联系信息、文件、偏好设置，以及你可能认为敏感的信息。经你许可，它还可以使用你保存在 Password Manager 中的登录信息，登录会员计划和在线账号。

要让 Gemini 使用本地浏览器处理任务，你需要保持设备和 Google Chrome 处于唤醒和运行状态。如果你在任务完成前关闭设备，或设备不可用，Gemini 可能会使用远程浏览器来完成任务。

**如果你使用远程浏览器：** 即使你关闭设备，Gemini 也会继续处理你的任务；在移动设备上，Gemini 仅使用远程浏览器（译注：原文为 "Gemini continues to work on your task even if you close your device, and only uses the remote browser on mobile devices."，其中 "only" 的限定范围按字面理解为仅在移动设备上使用远程浏览器）。对于某些步骤（例如登录网站），任务会暂停，直到你接管并完成该步骤。

**注意事项：**

- Gemini 首次需要在某台设备上为你浏览网页时，Chrome 会请求你授权将 Chrome 自动浏览连接到 Gemini。
- 此后，对于每项涉及网页浏览的任务，Gemini 会先请求确认。
- 你可以在某台设备上关闭 Gemini 的自动浏览功能。点击 更多 ![](images/img-01-53995d.png) ![然后](images/img-02-bfcdbc.png) **设置** ![然后](images/img-02-bfcdbc.png) **AI 创新** ![然后](images/img-02-bfcdbc.png) **Gemini in Chrome**。

#### 跟踪任务

你可以打开任务对话，查看 Gemini 是否正在为该任务使用浏览器。你可以随时停止 Gemini 进行网页浏览。在 Gemini in Chrome 侧边栏中，点击「停止」![](images/img-03-440b63.png)。如果这样做，Gemini 会尝试找出继续执行任务的下一步。这可能包括使用远程浏览器进行网页浏览，或启用其他工具。也可能意味着 Gemini 会放弃该任务。

如果你想自行完全取消某项任务，在 Gemini 文本框中点击「停止」![](images/img-03-440b63.png)。

## 开始使用 Gemini 任务

你可以通过对话获得帮助，设置你的首批技能和任务。只需在任务中输入 "set up"、"get started" 或 "interview me"。

[了解 Gemini 可以使用哪些内容来处理你的任务](#sources)。

## 创建任务

1. 在电脑上，前往 [gemini.google.com](https://gemini.google.com)。
   - 在 Mac 上，你也可以打开 Gemini 应用 ![](images/img-04-4a5c21.png)。
2. 在文本框下方，点击 **任务**。
3. 在文本框中，描述你希望 Gemini 管理的任务。
   - 你可以告诉 Gemini 何时运行任务，例如在某个具体时间前后，或在某个事件之后。[了解有关日程的更多信息](https://support.google.com/gemini/answer/17094710)。
   - 要指定要使用的现有技能，输入 `@`，然后选择该技能。[了解有关技能的更多信息](https://support.google.com/gemini/answer/17094296)。
   - 你可以请 Gemini 生成文件，例如 PDF、文档和演示文稿。[了解 Gemini 可以创建的文件](#created_files)。
   - 在某些 Gemini 应用中，你还可以告诉 Gemini 使用自定义互联应用。[了解如何连接自定义应用](https://support.google.com/gemini/answer/17209137)。
   - 要更改 Gemini 模型或思考级别，点击顶部的模型菜单。[了解有关模型和思考级别的更多信息](https://support.google.com/gemini/answer/18648722)。
4. 要向任务添加文件，点击「上传与工具」![](images/img-05-72d6a4.png)，然后选择以下选项之一：
   - **上传文件** ![](images/img-06-0940a6.png)
   - **从云端硬盘添加** ![](images/img-07-196795.png)
   - **添加笔记本** ![笔记本](images/img-08-cd71d2.png)
5. 点击「提交」![](images/img-09-c4d89f.png)。
6. 要在任务运行期间更改 Gemini 的处理方式，只需在文本框中输入其他指示。
   - Gemini 会在不丢失进度的情况下更新其工作。
   - 如果 Gemini 在执行你的任务时正在使用某项功能或某个互联应用，可能需要几秒钟才能完全停止。
7. 定期查看你的任务，留意 Gemini 是否需要你提供任何输入。例如，如果 Gemini 需要你在其浏览器中执行某些操作，它会请你接管任务。

**提示：** 在 Mac 版 Gemini 应用中，如果已设置任务，你可以让 Gemini 从另一台设备对你的 Mac 执行操作。[了解如何远程控制 Mac 版 Gemini 应用](https://support.google.com/gemini/answer/17208717#remote_control)。

**提示：** 你也可以使用 Gemini 设置电子邮件，从收件箱创建任务。[了解如何使用 Gemini 设置电子邮件](https://support.google.com/gemini/answer/18745518)。

### 任务示例

- 整理收件箱：汇总或归档简报，并取消订阅邮件列表。
- 获取定制新闻摘要：深入了解你关心的报道，并跟踪其发展。

## 查看与管理任务

要查看和管理任务（包括相关的权限和日程），打开任务对话及其工作面板（work panel）。

打开任务对话并查看任务进度

1. 在电脑上，前往 [gemini.google.com](https://gemini.google.com)。
   - 在 Mac 上，你也可以打开 Gemini 应用 ![](images/img-04-4a5c21.png)。
2. 在侧边栏中，点击要查看或管理的任务对应的对话。
3. 要向 Gemini 提供更多指示或更改指示，在任务对话中告诉 Gemini。
4. 要显示该任务对话的工作面板，在对话顶部点击进度芯片（progress chip）。在这里可以查看对话中任务的步骤和进度。

   |  |  |
   | --- | --- |
   |  | 已完成步骤  当前步骤  计划步骤 |

查看 Gemini 读取或更新的文件

在任务对话的工作面板中，「文件」下方可以查看 Gemini 为该对话中的任务读取或更新的文件。点击文件即可打开。

在对话中暂停与恢复日程

1. 在任务对话中，点击计划任务芯片（scheduled task chip）。
2. 在顶部，点击「更多选项」![](images/img-01-53995d.png) ![然后](images/img-02-bfcdbc.png) **暂停** ![](images/img-10-ba979f.png) 或 **恢复** ![](images/img-11-1de8b2.png)。

**提示：** 在 Gemini 网页应用中，你也可以在「已安排」页面暂停和恢复日程。[了解如何管理你的日程](https://support.google.com/gemini/answer/17094710)。

查看、编辑或下载 Gemini 创建的文件

当 Gemini 在执行任务的过程中创建文件时，你可以直接在任务对话中访问这些文件。

- 对于 Markdown 和纯文本文件，Gemini 会在 Canvas 中显示这些文件，你可以直接在其中编辑。
- 对于其他文件，Gemini 会提供文件链接，你可以打开这些链接并通过对话进行编辑。

#### 从 Canvas 导出文件

1. 在任务对话中，找到带有该文件的 Canvas 编辑器。
2. 在顶部，点击 **导出** ![然后](images/img-02-bfcdbc.png) **.txt**、**.md** 或 **Drive**。

#### 打开并下载链接文件

1. 在任务对话中，找到该文件。
2. 在文件旁边，点击 **打开**。
3. 要下载文件，在顶部点击「下载」![](images/img-12-cd655c.png)。

#### 编辑生成的文件

在任务对话中：

- 告诉 Gemini 你希望在生成的文件中更新什么内容。
- 对于某些文件类型，可以直接在任务对话中编辑。

#### Gemini 可以创建的文件

Gemini 可以在执行任务的过程中生成以下格式的文件：

- **文本与标记：** .json、.md、.tex、.txt
- **文档：** .pdf、.docx
- **电子表格与表格数据：** .csv、.tsv、.xlsx
- **演示文稿：** .pptx
- **代码：** .py、.js、.ts、.cpp、.cc、.c、.h、.java、.go、.rs、.cs、.php、.rb、.swift、.kt、.dart、.sql、.sv、.sh
- **网页与界面：** .html、.jsx、.tsx（React）、Angular
- **图片与图形：** .png、.jpg 或 .jpeg、.svg
- **音频与视频：** .mp3、.mp4、
- **压缩包与压缩文件：** .tar、.tar.gz、.gz、.zip

**提示：** Gemini 还可以创建 Google 文档、演示文稿和电子表格。[了解有关 Google Workspace 操作的更多信息](#workspace_actions)。

## 监控与接管任务

Gemini 可以在本地或远程浏览器中完成你的部分任务。例如，它可以访问网站并与页面互动，例如将商品加入购物车。你可以随时接管浏览器。对于某些操作，Gemini 会请你接管任务。

登录网站

当 Gemini 到达登录页面时，它会请你确认使用「使用 Google 账号登录（Sign in with Google）」（如可用）或使用保存在 Google Password Manager 中的凭据。如果你不同意，它会请你接管并手动登录。

接管远程浏览器任务

1. 在任务对话中，在「Gemini 正在使用 Chrome」旁边，点击 **实时查看**。这会在远程计算机上打开 Gemini 的浏览器。
2. 将鼠标悬停在 Gemini 的浏览器上。
3. 点击 **接管任务** ![](images/img-13-f3ad3c.png) ![然后](images/img-02-bfcdbc.png) **接管任务**。
4. 完成你的步骤。
5. 要把控制权交还给 Gemini，在顶部点击 **返回 Gemini**。

接管本地浏览器任务

[了解如何管理通过 Chrome 自动浏览完成的任务](https://support.google.com/gemini/answer/16821166)。

## 删除远程浏览器与计算机数据

删除本地浏览器数据

你可以随时删除设备上 Chrome 浏览器中的数据。[了解如何在 Chrome 中删除本地浏览器数据](https://support.google.com/chrome/answer/2392709)。

删除远程浏览器数据

当 Gemini 使用远程浏览器完成任务时，浏览器数据（例如包含你的网站身份验证信息即登录详情的 Cookie）会被保存下来，以便在今后的会话中使用。你可以随时删除以往会话中保存的全部浏览器数据。Gemini 会在一段不活动期后自动代你删除保存的浏览器数据，或在你手动删除之前一直保留；之后你可能需要重新登录网站。

1. 在电脑上，前往 [gemini.google.com](https://gemini.google.com)。
2. 在底部，点击「设置」![](images/img-14-bbb6bc.png) ![然后](images/img-02-bfcdbc.png) **浏览器** ![](images/img-15-23186a.png)。
3. 在「删除远程浏览器数据」旁边，点击 **删除** ![](images/img-16-23ae4d.png)。

删除远程代码执行数据

当 Gemini 在远程计算机上运行代码或复杂任务时，它会保存数据以供今后会话使用，你可以随时在任务设置中删除这些数据。[了解如何删除远程代码执行数据](https://support.google.com/gemini/answer/18789153#delete_code_data)。

## 关闭任务模式

**重要提示：** 关闭任务模式（task mode）后：

- 你的远程浏览器数据和远程代码执行数据将被删除。
- 你的 Chrome 浏览数据不会被清除。[了解如何在 Chrome 中删除本地浏览器数据](https://support.google.com/chrome/answer/2392709)。
- 只要任务模式处于关闭状态，或你的设备处于关闭状态，日程就不会运行。
- 你的任务、对话、日程，以及 Gemini 更新或创建的任何相关文件都不会被删除。

在 Gemini 网页应用中

1. 在电脑上，前往 [gemini.google.com](https://gemini.google.com)。
2. 在底部，点击「设置」![](images/img-14-bbb6bc.png) ![然后](images/img-02-bfcdbc.png) **任务设置** ![](images/img-17-57eb08.png)。
3. 在「使用任务模式交办工作」下方，点击 **关闭**。

在 Mac 版 Gemini 应用中

1. 在 Mac 上，打开 Gemini 应用 ![](images/img-04-4a5c21.png)。
2. 在屏幕顶部，点击 **Gemini** ![然后](images/img-02-bfcdbc.png) **设置** ![然后](images/img-02-bfcdbc.png) **任务** ![](images/img-17-57eb08.png)。
3. 关闭 **使用任务模式交办工作**。

**提示：**

- 关闭任务模式不会删除日程、任务、对话或 Gemini 更新或创建的文件中的任何过往记录。
- 你的日程和任务会被暂停，但不会被删除。
- 你的聊天记录不会被删除，但你可以随时在 Gemini 历史记录中管理它们。

### 重新开启任务模式

1. 在电脑上，前往 [gemini.google.com](https://gemini.google.com)。
   - 在 Mac 上，你也可以打开 Gemini 应用 ![](images/img-04-4a5c21.png)。
2. 在文本框下方，点击 **任务**。
3. 按照屏幕上的指示操作。

## Gemini 任务中的记忆

开启记忆（memory）后，Gemini 可以保存任务中的相关信息，以个性化后续回复。[了解如何在 Gemini 任务中管理记忆](https://support.google.com/gemini/answer/18920874)。

## Gemini 处理任务时可以使用哪些内容

当你让 Gemini 处理任务时，它会使用可用来源的信息（例如下面列出的功能），以及它所互动的网站的信息，包括你已登录的网站。

技能与日程

Gemini 可以使用：

- **技能：** 可重复使用的指示及附加上下文。[了解如何创建和管理技能](https://support.google.com/gemini/answer/17094296)。
- **日程：** 任务的自动触发器，告诉 Gemini 何时执行你的指示。[了解如何创建和管理日程](https://support.google.com/gemini/answer/17094710)。

互联应用与其他 Google 服务

Gemini 可以在任务中使用部分互联应用和某些 Google 服务，包括：

- 自定义应用。[了解如何连接自定义应用](https://support.google.com/gemini/answer/17209137)。
- 以下 Google 互联应用和服务：
  - 通讯录，包括 Google 通讯录以及来自你已登录设备的联系信息。
  - Gemini Notebook。
  - Google Pay 和 Google Wallet。
  - Google Photos。[了解 Gemini 中的 Google Photos 任务](https://support.google.com/gemini/answer/18116629)。
  - Google Workspace，包括日历、文档、云端硬盘、Gmail、Keep、表格、幻灯片和任务。[了解支持哪些操作](#workspace_actions)。
  - Google 搜索服务，包括搜索、财经、航班、酒店和地图。
  - YouTube。
- 若干第三方应用。
- 使用 Google 账号登录或 Google Password Manager（需你确认）。

要查看哪些互联应用可用于任务，请[查看互联应用列表](https://support.google.com/gemini/table/17434654)。

远程浏览器与计算机

Gemini 可以为你的任务使用带有自动保存信息的远程浏览器，以及带有代码执行数据的远程计算机。[了解如何删除远程浏览器与计算机数据](#delete_data)。

Personal Intelligence

Gemini 可以为你的任务使用 Personal Intelligence，其中包括：

- [你过去与 Gemini 的聊天记忆](https://support.google.com/gemini/answer/16598469)
- [给 Gemini 的指示](https://support.google.com/gemini/answer/16598625)
- [与 Personal Intelligence 配合使用的 Google 互联应用](https://support.google.com/gemini/answer/16598406)

其他 Gemini 功能

以下是 Gemini 可以用来处理任务的其他一些功能。

**用于 Google 文档的 Canvas 面板：**

- 在 [gemini.google.com](https://gemini.google.com) 上的 Gemini 网页应用中，你可以在 Canvas 面板中编辑 Gemini 为你的任务创建的 Google 文档。[了解有关 Canvas 的更多信息](https://support.google.com/gemini/answer/16047321)。
- 当 Gemini 为你的任务使用 Canvas 时，Canvas 中的「创建」菜单和某些快速编辑选项不可用。

**Nano Banana：** Gemini 可以使用 Nano Banana 模型为你的任务生成和编辑图片。[了解有关 Nano Banana 的更多信息](https://support.google.com/gemini/answer/14286560)。

## 你交办给 Gemini 的任务的限制

Gemini 应用设有基于计算量的使用限制，决定了你可以使用 Gemini 工具和功能的程度。这些使用限制会随着更高级别的 Google AI 订阅而提高。你交办给 Gemini 的任务会消耗多少用量，取决于你每天交办多少任务以及每项任务的复杂程度。如果你接近用量上限，Gemini 会通知你。[了解有关 Gemini 应用中限制的更多信息](https://support.google.com/gemini/answer/16275805)。

你一次最多可以同时运行 15 个任务。在发出下一个请求之前，你需要等待任务完成。此外，如果已有 15 个任务在运行，日程将不会运行。

## Gemini 如何与你一起保护你和你的信息安全

Gemini 处理任务的能力仍处于实验阶段。随着我们不断改进它，你的监督对于防止意外和可能有害的操作非常重要。

关于使用智能体 AI（agentic AI）可能存在的风险

智能体 AI 技术为 Gemini 的部分功能提供支持，是有用且强大的工具，但了解一些可能存在的风险很重要。请记住，Gemini 可能会犯错，也可能做出意想不到的事情。

#### 关于提示词注入（prompt injection）

提示词注入是指试图诱使 Gemini 等 AI 工具做出意外或有害回应的行为。当网站、电子邮件、文档、.md 文件或多媒体等内容中含有恶意指令或代码，而这些内容可能对你隐藏、却对 AI 智能体可见时，就会发生这种情况。

如果 AI 智能体在执行任务时读取了这些指令，可能会被误导去做意外的事情。例如，恶意指令可能会指示智能体：

- 从你的电子邮件或文档中获取你的私人信息，并发布到公开网站上。
- 在你不知情的情况下，将你的 Gmail 电子邮件发送到外部服务。
- 根据你在互联应用中的数据，泄露关于你的洞察。
- 运行可能有害的命令，或安装已被入侵的软件，以通过任意代码执行实现持久性数据外泄。为帮助防范这种情况，你可以在任务设置中删除远程浏览器数据，并清除代码执行历史记录和文件。

#### Gemini 可能会与网站分享你的信息

当你向 Gemini 交办任务时，Gemini 在使用本地或远程浏览器的过程中，可以将来自你的聊天记录和其他可用来源（如互联应用和 Personal Intelligence）的信息与网站分享。这可能包括你的姓名、联系信息、文件、偏好设置，以及你可能认为敏感的信息。这可能带来隐私风险，例如当 Gemini 使用 Google Workspace 等互联应用时，这些应用允许 Gemini 访问你的私人信息。Gemini 可以自行选择要访问的网站来满足你的请求。

#### Gemini 可以访问你的本地浏览状态

使用本地浏览器 Chrome 时，Gemini 可以访问与你相同的所有网站，包括你已登录的网站。

Gemini 如何帮助你保护信息安全

为帮助降低[与使用 AI 智能体相关的可能风险](#agentic_risks)，Gemini 包含旨在支持更安全使用、并降低意外或可能有害操作发生可能性的功能。虽然这些功能并不能保证防范所有风险，但其中包括：

- **请求用户确认：** 即使你更新了权限偏好设置，非常敏感的操作每次仍需要你的许可。Gemini 旨在在完成某些操作之前，始终请求你审阅和确认，例如：
  - 发送消息、删除你的数据、分享敏感信息、购物、完成金融交易，以及填写并提交网络表单。
  - 使用「使用 Google 账号登录」或 Google Password Manager 登录网站。
- **敏感信息内置安全检查：** 即使你将某项操作或浏览器权限设置为「始终允许」，Gemini 也会使用内置安全检查来帮助保护你的隐私。在与网站或互联应用分享你可能认为敏感的信息（例如你的健康信息、财务详情或政府身份证件号码）之前，Gemini 会暂停并请求你的许可。
- **违规任务识别：** Gemini 设有保障措施，旨在帮助它识别某些可能有害或超出其预期用途的请求，并不予执行，包括某些可能违反[《生成式 AI 禁止使用政策》](https://policies.google.com/terms/generative-ai/use-policy)的任务。
- 「**接管**」模式：Gemini 可能会暂停，并请你「接管」浏览器以完成特定操作，包括输入特定类型的信息（例如密码或付款详情）。
- **计划信息：** Gemini 旨在在你提交提示词后向你展示它计划做什么、处理任务时的进度，以及使用的或创建的任何相关技能、互联应用和文件。
- **网站与操作限制：** Gemini 会将其浏览活动限制在与你的任务相关的网站和操作范围内。这有助于保护你在其他不相关网站上的数据，并有助于防止与你的任务不一致的操作。这些只是我们防范提示词注入的部分方式。

为什么你的监督很重要，以及如何停止 Gemini

上述 Gemini 的保障措施并不能保证防范所有风险。

#### 监督重要和敏感的任务

当你向 Gemini 交办任务时，你的主动监督是防范风险的最重要方式。仔细审阅确认请求和澄清问题。谨慎、安全地向 Gemini 交办任务，只交办你感到放心的任务。当 Gemini 出现以下情况时，要格外留意：

- 处理重要任务
- 登录了具有敏感访问权限或你认为敏感的信息的网站
- 做任何出错可能造成问题的事
- 使用互联应用，例如 Google Workspace
- 需要分享你认为敏感的数据。

#### 一切由你掌控

- **停止或接管任务：** 如果 Gemini 正在做你不喜欢的事，你可以在聊天中选择「停止回复」![](images/img-18-34a5d7.png)，或**接管**![](images/img-13-f3ad3c.png) Gemini 的浏览器来阻止它。
- **拒绝或不允许某项操作：** 如果你在任务对话中拒绝某项操作，Gemini 会停止，并且不会尝试用其他方式来完成它。
- **删除已保存的浏览器数据：** Gemini 的保障措施无意取代你的主动监督。你还可以在敏感会话后删除本地或远程浏览器数据以及远程计算机数据，以帮助保护你的信息安全。

## 常见问题

任务、日程和技能有什么区别？

为了帮助你充分利用任务，了解支撑其逻辑的三个基本要素会很有帮助：任务、日程和技能。可以把它们理解为做什么、何时做、怎么做。

**任务是你的高层目标。** 它代表你希望 Gemini 为你管理的一个完整项目或目标。

- **示例：**「计划并管理我去伦敦的商务旅行。」

**日程让你把任务交给 Gemini**，使其在后台自动运行。你告诉 Gemini 要做什么、何时做。任务可以安排在特定日期和时间运行，或响应某个事件运行。

- **示例：**「每天早上 8 点（条件），给我一份 AI 新闻更新（任务）」
- **示例：**「当我的航班延误时（条件），通知我并提议更新我的行程（任务）。」

**提示：** 任务的日程与 Gemini 聊天中的计划操作不同。[了解如何在 Gemini 应用中安排操作](https://support.google.com/gemini/answer/16316416)。

**技能是一组可重复使用的指示和附加上下文。** 它教 Gemini 如何完成特定任务以及使用哪些工具。你可以指定 Gemini 在执行任务或日程操作时应使用的技能。当某项技能与任务相关时，Gemini 也可以自动使用它。

- **示例：** 同时使用「旅行预订」技能和「Gmail 撰写」技能，重新预订房间并发送确认信息。

总之，你定义任务（你想要什么）、设置日程（何时发生），并提供技能（如何完成）来完成这项工作。

Spark 去哪了？我找不到它。

自 5 月以来，我们一直在与订阅用户一起测试 Spark 的 Beta 版。随着人们使用它，他们真的很希望 Gemini 只是帮他们完成「任务」。人们反复提到的就是「任务」这个词，因此我们把它改名为 Task，以便于理解。你可以在提示词文本框旁边的聊天与任务切换开关中找到它。你现有的任务和日程都还在，可以在侧边栏中找到它们。

Gemini 可以为任务执行哪些 Workspace 操作？

**重要提示：**

- 要让 Gemini 连接你在 Google Workspace 服务中的数据，需要将 Google Workspace 连接到 Gemini 应用。[了解如何在 Gemini 中使用和管理互联应用](https://support.google.com/gemini/answer/13695044)。
- 要撤销 Gemini 的操作，点击 Gemini 确认信息中的链接，然后在 Workspace 服务中进行修改。

Gemini 可以为你的任务在 Workspace 中执行以下操作：

#### 日历

- **管理你的日程：** 查看日历、回复邀请，并安排新活动。
- **重新安排与清理：** 更新会议时间、更改地点或取消活动。
- **智能安排：** 查看你的日历，并推荐符合所有人空闲时间的空闲时段。

#### Gmail

- **搜索与汇总电子邮件：** 在你的电子邮件对话中搜索特定主题，或汇总对话内容。
- **起草与回复：** 撰写电子邮件草稿、转发电子邮件，或回复现有的电子邮件对话。
- **使用标签：** 用标签整理你的收件箱。

#### 文档、表格、幻灯片与云端硬盘

**重要提示：** 要编辑共享文档、电子表格和演示文稿，你需要审阅并确认 Gemini 计划的编辑内容。

- **搜索与管理你的 Google 云端硬盘文件：** 搜索文件、读取文件内容、重命名或删除文件、查看元数据，以及查看最近的文档。
- **编写与编辑文档：** 在 Google 文档中创建文档或编辑现有文档——添加摘要、注释，或编辑特定部分。
- **阅读评论：** 阅读 Google 文档、电子表格和演示文稿中的评论。
- **创建与编辑电子表格：** 在 Google 表格中使用数据、表格和公式构建、设置格式并编辑自定义电子表格。
- **生成与编辑演示文稿：** 根据提示词在 Google 幻灯片中创建演示文稿，并编辑、添加和删除演示文稿中的幻灯片。
- **向文档和演示文稿添加图片：** 在提示词中添加一张图片，并请 Gemini 将其添加到文档或演示文稿中。
- **添加 Google 表格图表：** 将电子表格中的图表添加到文档和演示文稿中。

#### Google Keep

- **查找笔记与列表：** 在 Google Keep 中搜索并检索笔记和列表。
- **创建笔记与列表：** 在 Google Keep 中创建私人列表和笔记。

#### Google Tasks

**重要提示：** Gemini 可以在未经你确认的情况下对 Google Tasks 中的私人任务执行批量操作。请在提交之前仔细检查你的请求，或直接在 Google Tasks 中管理。

- **查找提醒与任务：** 在 Google Tasks 中搜索并检索提醒与任务。
- **管理提醒与任务：** 在 Google Tasks 中添加、更新和删除提醒与任务。

## 相关资源

- [在 Gemini 应用中查找和管理任务](https://support.google.com/gemini/answer/17094196)
- [为 Gemini 应用创建和管理技能](https://support.google.com/gemini/answer/17094296)
- [为 Gemini 中的任务创建和管理日程](https://support.google.com/gemini/answer/17094710)
