---
title: "Cue 帮助：Memory、Dream 与 Instructions 如何运作"
linkTitle: "帮助：记忆三层机制"
date: 2026-12-01
originalTitle: "How do Memory, Dream and Instructions work in Cue?"
sourceUrl: "https://help.cue.im/en/articles/18457316-how-do-memory-dream-and-instructions-work-in-cue"
author: "未署名"
publisher: "Cue（Butterfly Effect）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-13
updatedAt: 2026-12-01
dateNote: "帮助文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-12-01T10:35:44Z）"
tags: [记忆与上下文]
products: [manus-cue]
---

{{< source-info >}}

**收录说明**：Cue 独立帮助中心 help.cue.im 的文章，上轮发现该站已上线（共 39 篇），本轮逐篇判读后补收机制页；截图已下载到 images/，文末相关问题清单照录。原文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：Memory 是跨智能体共享的用户上下文，Instructions 是单个智能体的角色、风格与持续指令，Dream 是每 12 小时回顾对话上下文并更新 Memory 的后台过程。可直接要求记住或纠正，不必等 Dream 周期；一次性要求写在当次对话即可。新建智能体不会产生独立的私有记忆空间。

**保留理由**：官方首次成文区分 Memory、Dream、Instructions 三层。

---

## 三者的区别是什么？

|  |  |
| --- | --- |
| 功能 | 运作方式 |
| **记忆（Memory）** | 在你的 Cue 账号下各个智能体之间共享的有用事实与偏好。再创建一个智能体，并不会产生一个独立的私有记忆空间。 |
| **指令（Instructions）** | 你为某个特定智能体维护的角色、回复风格与持续指示。当你希望不同智能体遵循不同指示时，请编辑每个智能体的指令。 |
| **梦境（Dream）** | 一个后台过程，每 **12 小时**回顾你的对话上下文并更新记忆。它不会取代你为某个智能体维护的指令。 |

## 选择把一项指示放在哪里

如果你希望 Cue 跨智能体记住某些上下文，请使用**记忆**。例如：「记住我更喜欢上午开会。」

某个智能体的角色或回复风格需要长期保持时，请使用该智能体的**指令**。例如：「你是我的写作助手。先给出一份简洁的初稿，然后列出需要我回答的问题。」

[![选择你的智能体，打开 Profile，选择 Instructions 以查看该智能体的持续指示。](images/img-01-803e9e.png)](https://downloads.intercomcdn.com/i/o/b4ba7oqb/2846639397/55458fcef03f314712482f555df8/33cc147b-29f1-4afa-8028-79d1ee5d8666?expires=1797220800&signature=f2721c6b51d2dce3d75a5f4f2e21950a02ba417494e89b9c830ac2554d25c1ff&req=digjEM99lIJWXvMW1HO4zewxmKffuSHYm%2B8IOg10mU5zapg8GvMul%2BQyUiO0%0AIexVINnKEkiOqizp14g%3D%0A)

*选择你的智能体，打开 Profile，选择 Instructions，即可查看该智能体的持续指示。*

如果是**一次性要求**，请把这条指示写进当前对话。例如：「这次摘要请用三个要点。」你不需要为每一个单独的任务都更改智能体的持续指示。

## 让 Cue 记住或更正某些内容

你可以要求智能体**明确记住某件事**。Cue 可以从该请求更新记忆，因此不必等一个梦境周期之后，才能提出直接的记住请求。

如果它记住的某件事已经过时，请**明确说出更正**，而不要把推断留给智能体。例如：「我的开会偏好变了。记住我现在更喜欢下午开会，而不是上午。」

对于应当指导当前任务的改动，也要直接告诉智能体现在该做什么。请对照更新后的信息检查它的下一次回复。

## 常见相关问题

- Cue 中记忆、梦境与指令有什么区别？
- 记忆会在我所有的 Cue 智能体之间共享吗？
- 我如何要求 Cue 记住某项偏好？
- Cue 要记住某件事，我需要等梦境运行吗？
- 梦境多久更新一次记忆？
- 梦境会取代我智能体的指令吗？
- 什么时候该用指令而不是记忆？
- 我如何给不同智能体不同的持续指示？
- 只对单个任务适用的指示应该放在哪里？
- 我如何更正 Cue 记住的过时内容？
- 我如何确保更正在当前任务中被采用？
