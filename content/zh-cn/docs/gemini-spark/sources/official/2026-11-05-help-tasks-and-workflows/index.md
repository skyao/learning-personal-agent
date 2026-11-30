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
collectedAt: 2026-11-30
updatedAt: 2026-11-30
dateNote: "帮助页不标日期，结构化数据中也没有；日期取收集日期（美东时间）。2026-10 Spark 改名为 Task 后，帮助页的用词已改为 tasks / task mode；2026-11-10 发现原文更新：「What you need」删去了「选择加入 Personal Intelligence」一条，原文存档与译文同步删除，其余未变；2026-11-28 发现原文更新：不再要求 Google AI Pro 或 Ultra 订阅，地区改为免费六国与其他地区的订阅用户两层；新增邮件创建任务的提示、用 Google Password Manager 登录、可用服务加入 Google Pay 与 Google Wallet；需要确认的动作中「修改数据」改为「分享敏感信息」；远程计算机数据的删除步骤改为链接到单独的帮助页；「Keep Activity」改称「History」；删去「取消或降级订阅」一节。原文存档已覆盖，旧译文删除，已重新翻译；2026-11-30 发现原文更新：新增「Memory in Gemini tasks」一节，说明开启记忆后 Gemini 会保存任务相关信息以个性化后续回复，并链接到新的记忆管理帮助页。原文存档已覆盖，旧译文删除，已重新翻译"
tags: [持续执行, 运行环境, 安全, 开放与价格]
products: [gemini-spark]
---

{{< source-info >}}

**收录说明**：官方帮助页，取英文版的默认（Computer）视图；页面中的界面小图标已下载。旧笔记 learning-ai-agent 的 Gemini Spark 资料索引引用过这篇。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：使用任务须年满 18 岁、个人 Google 账号、开启 History，不再要求订阅：无订阅可用于澳大利亚、加拿大、印度、日本、韩国、美国，其他地区（欧洲经济区、尼日利亚、瑞士、英国除外）需要 Google AI Pro 或 Ultra。Gemini 可以在本地或远程浏览器中操作，用户可随时接管；遇到登录页时会请求确认使用「Sign in with Google」或 Google Password Manager 中的凭据，否则请用户接管；也可以通过邮件创建任务。最多同时运行 15 个任务。需要逐次确认的动作包括发送消息、删除数据、分享敏感信息、购物、金融交易、提交网页表单，以及用 Sign in with Google 或 Password Manager 登录；可用服务中新增 Google Pay 与 Google Wallet。新增「Memory in Gemini tasks」一节：开启记忆后，Gemini 会保存任务相关信息以个性化后续回复。

**保留理由**：Task 功能最完整的官方说明，包括准入条件、本地与远程浏览器、并发上限和确认机制。

---

现在，您可以在开始聊天的地方开始任务。指派任务给 Gemini，以自动执行复杂的工作流并管理持续任务的日程安排。Gemini 可以利用来自互联应用（Connected Apps）、技能、聊天记录、您已登录的网站、个性化智能（Personal Intelligence）、位置等来源的信息，帮您处理任务。只需告诉 Gemini 您的具体目标以及希望任务何时完成。

例如，您可以创建任务，请 Gemini 帮您：

- **节省时间：**Gemini 可以通过汇总或归档简报来整理您的收件箱，在度假后创建紧急待办事项列表，并取消订阅邮件列表。
- **节省开支：**Gemini 可以监控航班和酒店价格，并在价格降至您的预算范围内时提醒您。
- **深入研究主题并创建文件：**Gemini 可以检索带引用来源的研究资料，并将结果打包成可下载的文件，例如 PDF、文档、电子表格和演示文稿。

**提示：**任务中的日程安排与聊天中的日程安排不同。[了解聊天中的日程安排如何运作](https://support.google.com/gemini/answer/16316416)。

## 需要什么

要给 Gemini 指派任务，您必须：

- **年满 18 岁**。
- **使用个人 Google 账号登录 Gemini 应用。**目前，如果您使用工作或学校 Google 账号登录，则无法使用此功能。[了解如何登录 Gemini 应用](https://support.google.com/gemini/answer/13278668)。
- **开启[历史记录（History）](https://myactivity.google.com/product/gemini)。**

**重要提示：**目前，Gemini 中的任务：

- 在澳大利亚、加拿大、印度、日本、韩国和美国，无需 Google AI 订阅即可使用。
- 在 Gemini 应用支持的其他所有地区（欧洲经济区、尼日利亚、瑞士和英国除外），需要 Google AI Pro 或 Ultra 订阅。
- 仅在 Gemini 移动应用、Mac 上的 Gemini 应用，以及 gemini.google.com 上的 Gemini 网页应用中提供。

## 在将任务指派给 Gemini 之前

直接在任务对话中输入信息时请小心

请勿直接在任务对话中输入登录信息、付款详情或您认为敏感的信息。如有需要，请接管 Gemini 的浏览器或本地浏览器，然后直接在网页上输入相关详情。

避免安排您认为敏感的任务

Gemini 仍在学习中，可能会犯错。为了保护您的信息安全并防止意外操作，请避免安排使用您认为敏感的信息或执行您认为敏感的操作的任务或日程安排。这些任务可能需要您的监督和参与。

如果日程安排在您离线时运行，您可能无法阻止 Gemini 完成意外操作。某些任务在 Gemini 完成之前可能需要您的确认。[了解有关任务和日程安排的更多信息](https://support.google.com/gemini/answer/17094710)。

Gemini 中的任务如何与浏览器配合工作

您可以请 Gemini 完成涉及与网站互动的任务，例如购物、预订旅行或预订晚餐。为了处理您的任务，Gemini 会使用来自互联应用、技能、聊天记录、任务、您已登录的网站、个性化智能、位置等来源的信息，[以及更多来源](https://support.google.com/gemini?p=lm_agent_sources)。

为了与网站互动，Gemini 可以连接您桌面上的本地 Chrome 浏览器，或使用云端单独的远程浏览器。目前，Chrome 自动浏览（Chrome auto browse）仅在桌面设备上可用。

**如果您使用本地浏览器：**Gemini 可以访问与您相同的所有网站，包括您已登录的网站。在代表您行事时，Gemini 会与第三方分享必要的信息。这可能包括您的姓名、联系信息、文件、偏好设置，以及您可能认为敏感的信息。经您许可，它还可以使用您保存在 Password Manager 中的登录信息，登录会员计划和在线账号。

要让 Gemini 使用本地浏览器处理任务，您需要让设备和 Google Chrome 保持唤醒和运行状态。如果在任务完成前关闭设备，或设备不可用，Gemini 可能会使用远程浏览器来完成任务。

**如果您使用远程浏览器：**即使您关闭设备，Gemini 也会继续处理您的任务；在移动设备上只使用远程浏览器。对于某些步骤（例如登录网站），任务会暂停，直到您接管并完成该步骤。

**注意：**

- Gemini 首次需要在某台设备上为您浏览网页时，Chrome 会请求您允许将 Chrome 自动浏览连接到 Gemini。
- 此后，对于每项涉及网页浏览的任务，Gemini 都会先请求确认。
- 您可以关闭 Gemini 在某台设备上自动浏览的功能。点击「更多」![](images/img-01-53995d.png) ![然后](images/img-02-bfcdbc.png)**设置**![然后](images/img-02-bfcdbc.png)**AI 创新**![然后](images/img-02-bfcdbc.png)**Gemini in Chrome**。

#### 跟踪任务

您可以打开任务对话，查看 Gemini 是否正在为该任务使用浏览器。您可以随时停止 Gemini 进行网页浏览。在 Gemini in Chrome 侧边栏中，点击「停止」![](images/img-03-440b63.png)。如果这样做，Gemini 会尝试确定继续执行任务的后续步骤。这可能涉及使用远程浏览器进行网页浏览，或启用其他工具。也可能意味着 Gemini 会放弃该任务。

如果您想自行完全取消某项任务，请在 Gemini 文本框中点击「停止」![](images/img-03-440b63.png)。

## 开始使用 Gemini 中的任务

您可以通过对话获得帮助，设置您的首批技能和任务。只需在任务中输入「设置」「开始」或「采访我」。

[了解 Gemini 可以为您的任务使用哪些内容](#sources)。

## 创建任务

1. 在电脑上，前往 [gemini.google.com](https://gemini.google.com)。
   - 在 Mac 上，您也可以打开 Gemini 应用![](images/img-04-4a5c21.png)。
2. 在文本框下方，点击**任务**。
3. 在文本框中，描述您希望 Gemini 管理的任务。
   - 您可以告诉 Gemini 何时运行任务，例如在特定时间前后或某个事件之后。[了解有关日程安排的更多信息](https://support.google.com/gemini/answer/17094710)。
   - 要指定要使用的现有技能，请输入 `@`，然后选择该技能。[了解有关技能的更多信息](https://support.google.com/gemini/answer/17094296)。
   - 您可以请 Gemini 生成文件，例如 PDF、文档和演示文稿。[了解 Gemini 可以创建的文件](#created_files)。
   - 在某些 Gemini 应用中，您还可以告诉 Gemini 使用自定义互联应用。[了解如何连接自定义应用](https://support.google.com/gemini/answer/17209137)。
   - 要更改 Gemini 模型或思考级别，请点击顶部的模型菜单。[了解模型和思考级别](https://support.google.com/gemini/answer/18648722)。
4. 要向任务添加文件，请点击「上传和工具」![](images/img-05-72d6a4.png)，然后选择以下选项之一：
   - **上传文件**![](images/img-06-0940a6.png)
   - **从云端硬盘添加**![](images/img-07-196795.png)
   - **添加笔记本**![笔记本](images/img-08-cd71d2.png)
5. 点击「提交」![](images/img-09-c4d89f.png)。
6. 要在任务运行时更改 Gemini 的处理方式，只需在文本框中输入更多指示。
   - Gemini 会在不丢失进度的情况下更新其工作。
   - 如果 Gemini 在处理您的任务时使用了某项功能或互联应用，可能需要几秒钟才能完全停止。
7. 请定期查看您的任务，了解 Gemini 是否需要您提供任何输入。例如，如果 Gemini 需要您在其浏览器中执行某些操作，它会请您接管任务。

**提示：**在 Mac 上的 Gemini 应用中，如果已设置任务，您可以从另一台设备请 Gemini 在您的 Mac 上执行操作。[了解如何远程控制 Mac 上的 Gemini 应用](https://support.google.com/gemini/answer/17208717#remote_control)。

**提示：**您还可以使用 Gemini 设置邮件，从收件箱创建任务。[了解如何设置 Gemini 邮件](https://support.google.com/gemini/answer/18745518)。

### 任务示例

- 整理收件箱：汇总或归档简报，并取消订阅邮件列表。
- 获取定制新闻摘要：深入了解您关心的新闻，并跟踪其发展

## 查看和管理任务

要查看和管理任务（包括相关的权限和日程安排），请打开任务对话及其工作面板。

打开任务对话并查看任务进度

1. 在电脑上，前往 [gemini.google.com](https://gemini.google.com)。
   - 在 Mac 上，您也可以打开 Gemini 应用![](images/img-04-4a5c21.png)。
2. 在侧边栏中，点击要查看或管理的任务所在的对话。
3. 要向 Gemini 提供更多指示或更改指示，请在任务对话中告诉 Gemini。
4. 要显示该任务对话的工作面板，请在对话顶部点击进度标记（progress chip）。您可以在此处查看对话中任务的步骤和进度。

   |  |  |
   | --- | --- |
   |  | 已完成步骤  当前步骤  计划步骤 |

查看 Gemini 读取或更新的文件

在任务对话的工作面板中，「文件」下方会列出 Gemini 为对话中的任务读取或更新的文件。您可以点击文件将其打开。

在对话中暂停和恢复日程安排

1. 在任务对话中，点击日程任务标记（scheduled task chip）。
2. 在顶部，点击「更多选项」![](images/img-01-53995d.png) ![然后](images/img-02-bfcdbc.png)**暂停**![](images/img-10-ba979f.png)或**恢复**![](images/img-11-1de8b2.png)。

**提示：**在 Gemini 网页应用中，您还可以从「已安排」页面暂停和恢复日程安排。[了解如何管理日程安排](https://support.google.com/gemini/answer/17094710)。

查看、编辑或下载 Gemini 创建的文件

当 Gemini 在执行任务的过程中创建文件时，您可以直接在任务对话中访问这些文件。

- 对于 Markdown 和纯文本文件，Gemini 会在画布（Canvas）中显示这些文件，您可以直接在其中编辑。
- 对于其他文件，Gemini 会提供文件链接，您可以打开这些链接并通过对话进行编辑。

#### 从画布导出文件

1. 在任务对话中，找到包含该文件的画布编辑器。
2. 在顶部，点击**导出**![然后](images/img-02-bfcdbc.png)**.txt**、**.md** 或 **Drive**。

#### 打开并下载链接文件

1. 在任务对话中，找到该文件。
2. 在文件旁边，点击**打开**。
3. 要下载文件，请在顶部点击「下载」![](images/img-12-cd655c.png)。

#### 编辑生成的文件

在任务对话中：

- 告诉 Gemini 您想在生成的文件中更新什么内容。
- 对于某些文件类型，您可以直接在任务对话中编辑。

#### Gemini 可以创建的文件

在执行任务的过程中，Gemini 可以生成以下格式的文件：

- **文本与标记：**.json、.md、.tex、.txt
- **文档：**.pdf、.docx
- **电子表格与表格数据：**.csv、.tsv、.xlsx
- **演示文稿：**.pptx
- **代码：**.py、.js、.ts、.cpp、.cc、.c、.h、.java、.go、.rs、.cs、.php、.rb、.swift、.kt、.dart、.sql、.sv、.sh
- **网页与界面：**.html、.jsx、.tsx（React）、Angular
- **图片与图形：**.png、.jpg 或 .jpeg、.svg
- **音频与视频：**.mp3、.mp4、
- **压缩包：**.tar、.tar.gz、.gz、.zip

**提示：**Gemini 还可以创建 Google 文档、演示文稿和电子表格。[了解有关 Google Workspace 操作的更多信息](#workspace_actions)。

## 监控和接管任务

Gemini 可以在本地或远程浏览器中完成您的部分任务。例如，它可以访问网站并与页面互动，例如将商品加入购物车。您可以随时接管浏览器。对于某些操作，Gemini 会请您接管任务。

登录网站

当 Gemini 到达登录页面时，它会请您确认使用「Sign in with Google」（如可用）或 Google Password Manager 中保存的凭据登录。如果您不同意，它会请您接管并手动登录。

接管远程浏览器任务

1. 在任务对话中，在「Gemini 正在使用 Chrome」旁边，点击**查看实时画面**。这会打开远程计算机上的 Gemini 浏览器。
2. 将鼠标悬停在 Gemini 的浏览器上。
3. 点击**接管任务**![](images/img-13-f3ad3c.png) ![然后](images/img-02-bfcdbc.png)**接管任务**。
4. 完成您的步骤。
5. 要将控制权交还给 Gemini，请在顶部点击**返回 Gemini**。

接管本地浏览器任务

[了解如何管理使用 Chrome 自动浏览完成的任务](https://support.google.com/gemini/answer/16821166)。

## 删除远程浏览器和计算机数据

删除本地浏览器数据

您可以随时删除设备上 Chrome 浏览器中的数据。[了解如何在 Chrome 中删除本地浏览器数据](https://support.google.com/chrome/answer/2392709)。

删除远程浏览器数据

当 Gemini 使用远程浏览器完成任务时，浏览器数据（例如包含您的网站身份验证信息（登录详情）的 Cookie）会被保存下来，以便在今后的会话中使用。您可以随时删除过去会话中保存的所有浏览器数据。在一段时间不活动后，或在您手动删除之前，Gemini 会自动代您删除已保存的浏览器数据，此后您可能需要重新登录网站。

1. 在电脑上，前往 [gemini.google.com](https://gemini.google.com)。
2. 在底部，点击「设置」![](images/img-14-bbb6bc.png) ![然后](images/img-02-bfcdbc.png)「浏览器」![](images/img-15-23186a.png)。
3. 在「删除远程浏览器数据」旁边，点击「删除」![](images/img-16-23ae4d.png)。

删除远程代码执行数据

当 Gemini 在远程计算机上运行代码或执行复杂任务时，它会保存数据以供今后会话使用，您可以随时在任务设置中删除这些数据。[了解如何删除远程代码执行数据](https://support.google.com/gemini/answer/18789153#delete_code_data)。

## 关闭任务模式

**重要提示：**关闭任务模式后：

- 您的远程浏览器数据和远程代码执行数据将被删除。
- 您的 Chrome 浏览数据不会被清除。[了解如何在 Chrome 中删除本地浏览器数据](https://support.google.com/chrome/answer/2392709)。
- 只要任务模式处于关闭状态，或您的设备处于关闭状态，日程安排就不会运行。
- 您的任务、对话、日程安排，以及 Gemini 更新或创建的任何相关文件都不会被删除。

在 Gemini 网页应用中

1. 在电脑上，前往 [gemini.google.com](https://gemini.google.com)。
2. 在底部，点击「设置」![](images/img-14-bbb6bc.png) ![然后](images/img-02-bfcdbc.png)「任务设置」![](images/img-17-57eb08.png)。
3. 在「使用任务模式来交办工作」下方，点击**关闭**。

在 Mac 上的 Gemini 应用中

1. 在 Mac 上，打开 Gemini 应用![](images/img-04-4a5c21.png)。
2. 在屏幕顶部，点击**Gemini** ![然后](images/img-02-bfcdbc.png)**设置**![然后](images/img-02-bfcdbc.png)**任务**![](images/img-17-57eb08.png)。
3. 关闭**使用任务模式来交办工作**。

**提示：**

- 关闭任务模式不会删除日程安排、任务、对话或 Gemini 更新或创建的文件中的任何过往记录。
- 您的日程安排和任务会被暂停，而不会被删除。
- 您的聊天记录不会被删除，您可以随时在 Gemini 历史记录中管理它们。

### 重新开启任务模式

1. 在电脑上，前往 [gemini.google.com](https://gemini.google.com)。
   - 在 Mac 上，您也可以打开 Gemini 应用![](images/img-04-4a5c21.png)。
2. 在文本框下方，点击**任务**。
3. 按照屏幕上的说明操作。

## Gemini 任务中的记忆

开启记忆后，Gemini 可以保存任务中的相关信息，以个性化后续回复。[了解如何管理 Gemini 任务中的记忆](https://support.google.com/gemini/answer/18920874)。

## Gemini 处理任务时可以使用哪些内容

当您让 Gemini 处理任务时，它会使用可用来源的信息，例如下面列出的功能，以及它所互动的网站的信息，包括您已登录的网站。

技能与日程安排

Gemini 可以使用：

- **技能：**包含附加上下文的可复用指示。[了解如何创建和管理技能](https://support.google.com/gemini/answer/17094296)。
- **日程安排：**任务的自动触发器，告诉 Gemini 何时执行您的指示。[了解如何创建和管理日程安排](https://support.google.com/gemini/answer/17094710)。

互联应用与其他 Google 服务

Gemini 可以在任务中使用部分互联应用和某些 Google 服务，包括：

- 自定义应用。[了解如何连接自定义应用](https://support.google.com/gemini/answer/17209137)。
- 以下 Google 互联应用和服务：
  - 通讯录，包括 Google 通讯录和您已登录设备上的联系信息。
  - Gemini Notebook。
  - Google Pay 和 Google Wallet。
  - Google Photos。[了解 Gemini 中的 Google Photos 任务](https://support.google.com/gemini/answer/18116629)。
  - Google Workspace，包括日历、文档、云端硬盘、Gmail、Keep、表格、幻灯片和任务。[了解支持哪些操作](#workspace_actions)。
  - Google 搜索服务，包括搜索、财经、航班、酒店和地图。
  - YouTube。
- 多个第三方应用。
- 「Sign in with Google」或 Google Password Manager（需经您确认）。

要查看哪些互联应用可用于任务，请[查看互联应用列表](https://support.google.com/gemini/table/17434654)。

远程浏览器与计算机

Gemini 可以在任务中使用自动保存信息的远程浏览器，以及保存代码执行数据的远程计算机。[了解如何删除远程浏览器和计算机数据](#delete_data)。

个性化智能

Gemini 可以在任务中使用个性化智能，其中包括：

- [您过往 Gemini 聊天的记忆](https://support.google.com/gemini/answer/16598469)
- [给 Gemini 的指示](https://support.google.com/gemini/answer/16598625)
- [可与个性化智能配合使用的 Google 互联应用](https://support.google.com/gemini/answer/16598406)

其他 Gemini 功能

以下是 Gemini 在处理任务时可以使用的其他一些 Gemini 功能。

**适用于 Google 文档的画布（Canvas）面板：**

- 在 gemini.google.com 上的 Gemini 网页应用中，您可以在画布面板中编辑 Gemini 为您的任务创建的 Google 文档。[了解有关 Canvas 的更多信息](https://support.google.com/gemini/answer/16047321)。
- 当 Gemini 在任务中使用画布时，画布中的「创建」菜单和某些快速编辑选项不可用。

**Nano Banana：**Gemini 可以使用 Nano Banana 模型为您的任务生成和编辑图片。[了解有关 Nano Banana 的更多信息](https://support.google.com/gemini/answer/14286560)。

## 您指派给 Gemini 的任务的用量限制

Gemini 应用设有基于计算量的用量限制，决定了您可以使用 Gemini 工具和功能的程度。这些用量限制会随着 Google AI 订阅级别的提高而提高。您指派给 Gemini 的任务会消耗多少用量，取决于您每天指派的任务数量以及每项任务的复杂程度。如果您接近用量上限，Gemini 会通知您。[了解有关 Gemini 应用中用量限制的更多信息](https://support.google.com/gemini/answer/16275805)。

您一次最多可以运行 15 个任务。在提出新的请求之前，您需要等待任务完成。此外，如果已有 15 个任务正在运行，日程安排将不会运行。

## Gemini 如何与您协作，保障您与您的信息安全

Gemini 处理任务的能力尚处于实验阶段。在我们不断改进的过程中，您的监督对于防止意外和潜在有害的操作非常重要。

关于使用智能体 AI 的可能风险

智能体 AI 技术为 Gemini 的部分功能提供支持，是有用且强大的工具，但了解一些可能的风险很重要。请记住，Gemini 可能会犯错，也可能会做出意料之外的事情。

#### 关于提示词注入（prompt injection）

提示词注入是指试图诱使 Gemini 等 AI 工具做出意外或有害回应的行为。当网站、电子邮件、文档、.md 文件或多媒体等内容包含恶意指示或代码，而这些内容可能对您不可见，但 AI 智能体却能看到时，就会发生这种情况。

如果 AI 智能体在执行任务时读取了这些指示，可能会被误导去做意料之外的事情。例如，恶意指示可能告诉智能体：

- 从您的电子邮件或文档中获取您的私人信息，并将其发布到公开网站上。
- 在您不知情的情况下，将您的 Gmail 电子邮件发送到外部服务。
- 根据您在互联应用中的数据，泄露关于您的洞察信息。
- 运行可能有害的命令，或安装已被攻破的软件，以通过任意代码执行实现持续的数据窃取。为了防范这种情况，您可以删除远程浏览器数据，并在任务设置中清除代码执行历史记录和文件。

#### Gemini 可以与网站分享您的信息

当您给 Gemini 指派任务时，Gemini 在使用本地或远程浏览器期间，可以与网站分享来自您的聊天记录和其他可用来源（例如互联应用和个性化智能）的信息。这可能包括您的姓名、联系信息、文件、偏好设置，以及您可能认为敏感的信息。这可能会带来隐私风险，例如当 Gemini 使用 Google Workspace 等互联应用时，Gemini 可以访问您的私人信息。Gemini 可以自行选择要访问的网站，以满足您的请求。

#### Gemini 可以访问您的本地浏览状态

使用本地浏览器 Chrome 时，Gemini 可以访问与您相同的所有网站，包括您已登录的网站。

Gemini 如何帮助您保护信息安全

为了帮助降低[与使用 AI 智能体相关的可能风险](#agentic_risks)，Gemini 提供了旨在支持更安全使用、并降低意外或潜在有害操作可能性的功能。虽然这些功能并不能保证防范所有风险，但其中包括：

- **请求用户确认：**即使您更新了权限偏好设置，非常敏感的操作每次仍需要您的许可。Gemini 在完成某些操作之前，始终会请您审核并确认，例如：
  - 发送消息、删除您的数据、分享敏感信息、购物、完成金融交易，以及填写和提交网页表单。
  - 使用「Sign in with Google」或 Google Password Manager 登录网站。
- **敏感信息的内置安全检查：**即使您将某项操作或浏览器权限设置为「始终允许」，Gemini 也会使用内置安全检查来帮助保护您的隐私。在与网站或互联应用分享您可能认为敏感的信息（例如您的健康信息、财务详情或政府证件号码）之前，Gemini 会暂停并请求您的许可。
- **违规任务识别：**Gemini 设有保障措施，旨在帮助它识别某些可能有害或超出其预期用途的请求类型，并拒绝执行，包括某些可能违反[《生成式 AI 禁止使用政策》](https://policies.google.com/terms/generative-ai/use-policy)的任务。
- **「接管」（Take control）模式：**Gemini 可能会暂停并请您「接管」浏览器，以完成特定操作，包括输入特定类型的信息（例如密码或付款详情）。
- **规划信息：**Gemini 会在您提交提示后向您展示它的计划、执行任务时的进度，以及使用的相关技能、互联应用和文件。
- **网站与操作限制：**Gemini 将其浏览活动限制在与您的任务相关的网站和操作上。这有助于保护您在其他无关网站上的数据，并防止与您的任务不一致的操作。这只是我们防范提示词注入的一些方式。

为什么您的监督很重要，以及如何停止 Gemini

上述 Gemini 的保障措施并不能保证防范所有风险。

#### 监督重要和敏感的任务

当您给 Gemini 指派任务时，积极监督是防范风险的最重要方式。请仔细查看确认请求和澄清问题。谨慎、安全地给 Gemini 指派任务，只交给它您感到放心的任务。当 Gemini 出现以下情况时，请格外留意：

- 处理重要任务
- 登录了具有敏感访问权限或您认为敏感的信息的网站
- 做任何出错可能造成问题的事
- 使用互联应用，例如 Google Workspace
- 需要分享您认为敏感的数据。

#### 由您掌控

- **停止任务或接管任务：**如果 Gemini 正在做您不喜欢的事，您可以在聊天中选择「停止回复」![](images/img-18-34a5d7.png)，或在 Gemini 的浏览器上选择「接管」![](images/img-13-f3ad3c.png)来停止它。
- **拒绝或不允许某项操作：**如果您在任务对话中拒绝某项操作，Gemini 会停止，并且不会尝试用其他方式来完成它。
- **删除已保存的浏览器数据：**Gemini 的保障措施并非要取代您的积极监督。您也可以在敏感会话结束后删除本地或远程浏览器数据和远程计算机数据，以帮助保护您的信息安全。

## 常见问题

任务、日程安排和技能有什么区别？

为了充分利用任务，了解支撑其逻辑的三个组成部分会很有帮助：任务、日程安排和技能。可以把它们理解为「做什么」「何时做」和「如何做」。

**任务是您的高层级目标。**它代表您希望 Gemini 为您管理的一个完整项目或目标。

- **示例：**「规划并管理我去伦敦的商务旅行。」

**日程安排让您可以把任务交给 Gemini**，使其在后台自动运行。您告诉 Gemini 要做什么、何时做。任务可以安排在特定日期和时间运行，也可以响应某个事件运行。

- **示例：**「每天早上 8 点（条件），向我汇报 AI 新闻动态（任务）」
- **示例：**「航班延误时（条件），通知我并提议更新我的行程（任务）。」

**提示：**任务的日程安排与 Gemini 聊天中的定时操作不同。[了解如何在 Gemini 应用中安排操作](https://support.google.com/gemini/answer/16316416)。

**技能是一组可复用的指示和附加上下文。**它教 Gemini 如何完成特定任务以及使用哪些工具。您可以指定 Gemini 在执行任务或日程安排的操作时应使用哪项技能。当某项技能与任务相关时，Gemini 也可以自动使用它。

- **示例：**同时使用「旅行预订」技能和「Gmail 写作」技能，重新预订房间并发送确认信息。

总之，您定义任务（想要什么）、设置日程安排（何时执行），并提供技能（如何完成），从而完成工作。

Spark 去哪了？我找不到了。

自 5 月起，我们一直在与订阅用户一起对 Spark 进行 Beta 测试。（译注：原文未写明年份。）在使用过程中，大家真的希望 Gemini 能直接帮他们完成「任务」。「任务」这个词被反复提到，因此我们将其更名为 Task，以便于理解。您可以在提示框旁边的「聊天」和「任务」切换开关中找到它。您现有的任务和日程安排都在，您可以在侧边栏中找到它们。

Gemini 可以为任务执行哪些 Workspace 操作？

**重要提示：**

- 要让 Gemini 连接您在 Google Workspace 服务中的数据，需要先将 Google Workspace 连接到 Gemini 应用。[了解如何在 Gemini 中使用和管理互联应用](https://support.google.com/gemini/answer/13695044)。
- 要撤销 Gemini 的操作，请点击 Gemini 确认信息中的链接，并在 Workspace 服务中进行更改。

Gemini 可以为您的任务在 Workspace 中执行以下操作：

#### 日历

- **管理您的日程：**查看日历、回复邀请，并安排新活动。
- **重新安排与清理：**更新会议时间、更改地点，或取消活动。
- **智能安排：**查看您的日历，并推荐适合所有人时间的空闲时段。

#### Gmail

- **搜索与汇总邮件：**在您的邮件对话中搜索特定主题，或汇总对话内容。
- **起草与回复：**撰写邮件草稿、转发邮件，或回复现有邮件对话。
- **使用标签：**用标签整理收件箱。

#### 文档、表格、幻灯片与云端硬盘

**重要提示：**要编辑共享的文档、电子表格和演示文稿，您需要审核并确认 Gemini 计划的编辑内容。

- **搜索和管理 Google 云端硬盘文件：**搜索文件、读取文件内容、重命名或删除文件、查看元数据，以及查看最近的文档。
- **撰写和编辑文档：**在 Google 文档中创建文档或编辑现有文档——添加摘要、备注，或编辑特定部分。
- **阅读评论：**阅读 Google 文档、电子表格和演示文稿中的评论。
- **创建和编辑电子表格：**在 Google 表格中创建、设置格式并编辑包含数据、表格和公式的自定义电子表格。
- **生成和编辑演示文稿：**根据提示在 Google 幻灯片中创建演示文稿，并编辑、添加和删除演示文稿中的幻灯片。
- **向文档和演示文稿添加图片：**在提示中添加图片，并请 Gemini 将其添加到文档或演示文稿中。
- **添加 Google 表格图表：**将电子表格中的图表添加到文档和演示文稿中。

#### Google Keep

- **查找笔记和列表：**在 Google Keep 中搜索并检索笔记和列表。
- **创建笔记和列表：**在 Google Keep 中创建私人列表和笔记。

#### Google Tasks

**重要提示：**Gemini 可以在未经您确认的情况下，对 Google Tasks 中的私人任务执行批量操作。请在提交请求前仔细检查，或直接在 Google Tasks 中管理。

- **查找提醒和任务：**在 Google Tasks 中搜索并检索提醒和任务。
- **管理提醒和任务：**在 Google Tasks 中添加、更新和删除提醒和任务。

## 相关资源

- [在 Gemini 应用中查找和管理任务](https://support.google.com/gemini/answer/17094196)
- [为 Gemini 应用创建和管理技能](https://support.google.com/gemini/answer/17094296)
- [为 Gemini 中的任务创建和管理日程安排](https://support.google.com/gemini/answer/17094710)
