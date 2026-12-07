---
title: "Manus Projects 接入连接器，变得更聪明"
linkTitle: "Manus Projects 连接器"
date: 2025-12-19
originalTitle: "Manus Projects Just Got Smarter with Connectors"
sourceUrl: "https://manus.im/blog/projects-connectors"
author: "未署名"
publisher: "Manus"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-06
dateNote: "取自页面内嵌数据的 createdAt（2025-12-19，UTC）"
tags: [概念与演进, 连接器, 功能更新]
products: []
---

{{< source-info >}}

**收录说明**：用户 2026-12-06 决定为「概念与演进」主题（第三阶段总览篇的前置任务）收录；旧仓库 learning-ai-agent 总览篇的演进与定义部分引用过此文。直接下载。页面是 Next.js，正文取自页面内嵌的 RSC 数据（Markdown），5 张插图已下载。这是 Manus 本体（早于 Cue）的功能发布文，不提 Cue，放 industry，`products` 留空。

**内容摘要**：Manus 在 Projects 基础上加入 Connectors，可把 My Browser、Gmail、Google Calendar、Google Drive、Notion、GitHub 等应用以及自定义 API 接入项目。连接后，Manus 可按 Projects 指令自动取数据、更新应用、执行工作流；连接在该 Project 的所有新会话中生效。团队项目里成员共享管理员（owner 和 editors）设定的 SOP，但各自连接自己的 Connectors，任务内容和应用数据在共享前保持私有；管理员可推荐 Connectors。功能当日向所有用户开放。

**保留理由**：官方对「持久项目上下文加外部应用连接」组合的说明，涉及连接器的账号归属与隐私边界。

---

想象一下，你的常规工作流自动运行。不用手动切换上下文。没有重复的步骤。

最近，[Manus Projects](https://manus.im/blog/manus-projects) 让用户把可重复的任务转化为持久、可复用的工作区，方法是保存核心指令、参考文件和相关的对话，让每个会话都从正确的上下文开始。

现在，Projects 通过 **Connectors**（连接器）更进一步。你可以直接把你的重要应用，比如 [My Browser](https://manus.im/blog/manus-browser-operator)、Gmail、Google Calendar、[Google Drive](https://manus.im/blog/manus-google-drive-connector)、Notion、GitHub 等，连接到你的工作区。也支持自定义 API。

连接之后，Manus 可以自动遵循你的 Projects 指令，取数据、更新应用、执行工作流，无需手动操作。

---

## 个人层面：你的工作区配上你的工具

在个人层面，一个 Project 是围绕你自己的 SOP（标准作业程序）、指令和可复用上下文建立的个人工作区。Connectors 让你把预设的工具清单直接接入这个工作区，这样你每次都能执行你理想的工作流。

### 在 Projects 中启用 Connectors

![启用 Connectors](images/img-01-738a0d.webp)

1. 创建一个新 Project

1. 点击 Connectors，选择要连接的应用

1. 连接完成后，该集成对该 Project 中的所有新会话生效。

自动化变得切实可行、毫不费力且可重复。例如，你可以指示 Manus：

![示例指令](images/img-02-ecf0d4.webp)

一旦连接了 Connectors，Manus 就可以在每次客户会议之前自动执行这些步骤。

你还可以把过去的任务迁移到一个 Project 中，把之前分散在多个会话中的工作集中起来。这些迁移的任务只有你自己可见，除非你选择分享，让你完全掌控哪些保持个人、哪些变为协作。

### 把现有任务迁移到 Project 中

![迁移任务](images/img-03-cc3e79.webp)

1. 在 **All tasks** 中找到要整理的任务

1. 悬停在其上，点击三个点（**More options**），选择 **Move to project**。该任务继承 Project 的指令和文件上下文，并出现在它的历史记录中（只有你自己可见）。

### 从 Project 中移除任务

![移除任务](images/img-04-e11086.webp)

1. 点击三个点（**More options**）并打开任务菜单

1. 选择 **Remove from [project name]**。

---

## 团队层面：共享 SOP，兼顾个人隐私与控制

在团队 Project 中，成员按 Project 管理员（owner 和 editors）创建的同一套标准作业程序和指令工作，确保每个人每次开始任务时都从相同的上下文出发。

每位团队成员连接自己的 Connectors。任务内容和应用数据在共享之前保持私有，既能无缝协作，又保留个人账号的控制权。

项目管理员还可以推荐 Connectors，突出解锁完整工作流潜力所需的重要工具。这有助于团队快速了解 Project 所需的设置，保持一致，无需额外指导。

### 推荐 Connectors

![推荐 Connectors](images/img-05-dc2cc4.webp)

1. 打开 **Instructions** 框

1. 选择 **Add Connectors**

1. 选择你想为这个 Project 推荐的应用，点击 **Save**。

1. 推荐的 Connectors 出现后，点击 **Save**。最新版本成为当前生效的配置。

---

## 可用性

Connectors 从今天开始在 Projects 中陆续推出，面向所有用户开放。

---

Projects 提供持久的上下文。Connectors 给 Manus 提供按你的指令行动所需的工具。两者结合，把你的工作流变成自动、可复用、一致的系统，无论你是独自工作还是团队协作。
