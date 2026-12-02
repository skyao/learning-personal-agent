---
title: "在 Mac 上的 Gemini 应用中分配任务"
linkTitle: "帮助：Mac 上的任务"
date: 2026-11-05
originalTitle: "Assign tasks in the Gemini app on Mac"
sourceUrl: "https://support.google.com/gemini/answer/17208717?hl=en"
author: "未署名"
publisher: "Google（Gemini Apps 帮助中心）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-01
dateNote: "帮助页不标日期，结构化数据中也没有；日期取收集日期（美东时间）。2026-10 Spark 改名为 Task 后，帮助页的用词已改为 tasks / task mode；2026-12-01 发现原文更新：「远程控制 Mac 上的 Gemini 应用」一节新增一句，远程也可让 Gemini 操作 Mac 上的桌面应用，需先开启相应权限。原文存档已覆盖，已重新翻译"
tags: [设备, 运行环境, 安全]
products: [gemini-spark]
---

{{< source-info >}}

**收录说明**：官方帮助页，取英文版的默认（Computer）视图；页面中的界面小图标已下载。旧笔记 learning-ai-agent 的 Gemini Spark 资料索引引用过这篇。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：在 Mac 上，Gemini 可以把桌面上的文件夹当作工作对象：经授权后能查看和编辑下载、桌面、文稿、照片等大多数文件夹，进行分析、编辑、重命名、整理，或找到文件后发邮件。处理本地文件时会创建临时备份，用户可在开始下一个任务前恢复，开始新的请求或任务后备份即被删除。页面还说明了远程控制：用同一账号从手机等设备给 Mac 上的 Gemini 派任务、用语音或文字下指令、查看历史对话、控制媒体播放；远程还可以让 Gemini 操作 Mac 上的桌面应用，需先开启相应权限。

**保留理由**：说明了本地执行路线（Mac 文件权限、临时备份、远程派任务），与云端任务互为补充。

---

你可将 Gemini 用作搭档，直接在 Mac 桌面上管理和修改文件。Gemini 可以在你的 Mac 和已连接应用（Connected Apps）之间执行多步骤任务。Gemini 只能查看你专门添加到「已连接文件夹」工具栏的文件或目录。[了解有关 Gemini 中的任务（Tasks）的更多信息](https://support.google.com/gemini/answer/17094507)。

**重要提示：**你可以在 Mac 上的 Gemini 应用中分配任务，[仅限任务功能可用的地区](https://support.google.com/gemini/answer/17094507#reqs)。

## 可以做什么

在 Mac 上，你可以让 Gemini 执行各种任务，例如：

- **添加 Mac 文件夹**：从桌面添加文件夹，供 Gemini 分析、编辑、重命名或重新整理。
- **编辑文件**：例如打开一份 Google 文档，把审阅日期改为今天，然后保存到桌面。
- **查找并发送文件**：把桌面上的文件通过电子邮件发给联系人中的某个人。
- 执行[其他任务](https://support.google.com/gemini/answer/17094507)。

Gemini 处理你电脑上的文件时，会创建临时备份文件。你可以在开始下一个任务之前选择恢复这些备份文件。开始新的查询或任务后，或 24 小时后，备份文件会被删除。

### Gemini 可以访问哪些内容

如果你授予权限，Gemini 可以查看和编辑 Mac 上的大多数文件夹，包括下载内容、桌面上的文件、文稿和照片。

## 在 Mac 上给 Gemini 分配任务

1. 在 Mac 上打开 Gemini 应用 ![](images/img-01-4a5c21.png)。
2. 在文本框下方，点击**任务（Task）**。
3. （可选）要添加供 Gemini 查看的文件或文件夹，在**已连接文件夹（Connected folders）**下，点击「添加 Mac 文件夹」![](images/img-02-72d6a4.png)。
   - 你可能需要先授予权限。
   - 如果不小心添加了某项，在该项旁边点击「断开连接」![](images/img-03-b97d78.png)。
4. 在文本框中输入提示词，点击「发送」![](images/img-04-c4d89f.png)。

### 给 Gemini 分配任务时请注意

- Gemini 仍在学习中，可能会犯错。为帮助保护你的信息安全、防止意外操作，请避免使用你认为敏感的信息或执行敏感操作的任务或日程安排。这些任务可能需要你的监督和参与。
- Gemini 会对已连接文件夹中的电脑文件以及个人智能（Personal Intelligence）已连接应用中的信息执行操作。如果被要求，它默认会对这些文件进行更改。
- 不要加入你不想让 Gemini 处理的文件，也不要加入过于敏感、一旦丢失无法承受的文件。一旦 Gemini 完成了针对这些文件的任务，或接到删除它们的指令，你可能无法恢复这些文件。
- Gemini 可用于永久删除文件（Workspace 文件或电脑文件），也可用于向第三方发送或共享文件。Gemini 在执行这些操作之前会先征求你的许可。在允许 Gemini 与他人共享文件之前，请务必仔细检查文件内容，并确认你信任预期的接收者。
- 将公共云端硬盘添加到**已连接文件夹**时请小心。Gemini 将能够访问、编辑、共享和删除其中的文件。Gemini 还能够将你的数据共享到这个云端硬盘，包括来自以下来源的信息：其他已连接文件夹中的电脑文件、已连接应用、个人智能、你已登录的网站、你的位置，以及[更多信息](https://support.google.com/gemini/answer/17094507#sources)。共享的任何数据对有权访问该公共云端硬盘的其他人都是可见的。
- 不要在任务对话中直接输入登录信息、付款详情或你认为敏感的信息。

了解更多信息：[给 Gemini 分配任务之前要做什么](https://support.google.com/gemini/answer/17094507#sensitive_info)、[如何查看和管理任务](https://support.google.com/gemini/answer/17094507#work_panel)，以及 [Gemini 如何与你一起保护你和你的信息安全](https://support.google.com/gemini/answer/17094507#agentic_risks)。

远程控制 Mac 上的 Gemini 应用

你可以从另一台设备（如手机）让 Gemini 应用在你的 Mac 上执行操作。这样你无需触碰 Mac 即可使用 Gemini，并能无缝融入你的工作流程。在为 Gemini 开启操作相应应用的权限后，你还可以远程让 Gemini 操作 Mac 上的桌面应用。

#### 需要满足的条件

- Mac 上必须已设置并正在运行 Gemini 应用。
- 在 macOS 应用中接受将任务移交给 Gemini 的使用条款。
- 另一台设备使用与 Mac 上的 Gemini 应用相同的账号登录 Gemini。
- Mac 和另一台设备使用同一 Wi-Fi 网络，或在两台设备上都开启蓝牙并完成配对（译注：原文为 "have Bluetooth turned on and linked"，此处 "linked" 按「配对」译出）。

#### 如何连接到你的 Mac

1. 在另一台设备上打开 Gemini ![](images/img-01-4a5c21.png)。
   - 确保在你要用于远程控制的各台设备上，都使用同一账号登录 Gemini。
2. 在文本框上方或下方，点击**任务**。
3. 点按「添加」![](images/img-02-72d6a4.png)![然后](images/img-05-bfcdbc.png)「电脑」![](images/img-06-c80816.png)。
4. 选择你的 Mac。

#### 可以做什么

- **给 Gemini 分配任务**：从另一台设备（如手机）在 Mac 上启动任务。例如，让 Gemini 整理你的「下载」文件夹。
- **语音命令**：使用远程设备的麦克风向 Mac 上的 Gemini 说出命令。
- **输入文字**：在远程设备上输入问题和消息。你将在 Mac 上看到 Gemini 的回答。
- **查看过往对话**：使用另一台设备轻松浏览过往的 Gemini 对话。
- **快捷操作**：启动常用的 Gemini 操作，例如「删除对话」或「开始对话」。
- **媒体控制**：如果 Gemini 正在播放音乐或视频，你可以使用另一台设备播放、暂停或跳过。

## 相关资源

- [在 Mac 上使用 Gemini 应用](https://support.google.com/gemini/answer/17011627)
- [在 Gemini 应用中管理任务和工作流](https://support.google.com/gemini/answer/17094507)
- [在 Gemini 应用中查找和管理任务](https://support.google.com/gemini/answer/17094196)
- [在 Gemini 中为任务创建和管理日程安排](https://support.google.com/gemini/answer/17094710)
