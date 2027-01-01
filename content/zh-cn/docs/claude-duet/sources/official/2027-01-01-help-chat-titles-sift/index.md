---
title: "聊天标题与位置数据被误发给反欺诈供应商"
linkTitle: "帮助：标题误发 Sift"
date: 2027-01-01
originalTitle: "Chat titles and location data erroneously shared with our fraud prevention provider"
sourceUrl: "https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider"
author: "Anthropic"
publisher: "Claude 帮助中心"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [安全, 隐私]
products: [claude-duet]
dateNote: "页面显示 January 1, 2027，结构化数据 dateModified 为 2027-01-01T02:04:16Z，无 datePublished，date 取页面显示日期"
---

{{< source-info >}}

**收录说明**：直接下载全文。已翻译。

**内容摘要**：Anthropic 称无意把聊天、项目与 artifact 标题发给反欺诈供应商 Sift，少数情况下还共享了移动端位置数据；完整对话未共享，但标题可逐字引用提示词，预填提示的页面地址也可能含提示词。受影响面包括 Claude Duet 网页与 Claude Desktop（2026 年 9 至 12 月），另有 Claude 网页与 Desktop（2024 年 6 月至 2026 年 12 月）等。官方称正在修复、Sift 配合删除相关数据、Sift 保证不用标题训练模型，并要求移动端升至 1.260709 或更高版本、网页刷新、Desktop 重启，且仍在审计其他供应商。

**保留理由**：官方首次确认 Duet 标题数据曾外发给第三方，是 Duet 隐私面的一手记录。

---

## 聊天标题与位置数据被误发给我们的反欺诈供应商

我们最近发现，我们无意中将聊天、项目和 artifact（产物）的标题发送给了 Sift，这是我们用来检测假账号和欺诈的一家供应商。在少数有限的情况下，我们还共享了移动位置数据。Sift 不需要所有这些数据，我们本不该发送。我们正在为所有用户修复该问题，Sift 正与我们合作，以及时从其系统中删除相关数据。

#### **与 Sift 共享的内容包括：**

- **聊天标题。** 在大多数情况下这些是由 Claude 自动生成的简短摘要，但它们也可能逐字引用提示词，并可由用户直接编辑。Sift 已向我们保证不会使用这些标题数据训练其模型。完整对话未被共享。以下来源的标题**未被共享**：Claude API、Amazon Bedrock、Google Vertex AI、Microsoft Foundry、终端中的 Claude Code（CLI）、第三方（3P）模式下的 Claude Desktop 或 Claude for Government。受影响的界面有：

  - Claude 网页版和 Claude Desktop，所有套餐：2024 年 6 月至 2026 年 12 月
  - 网页版 Claude Code：2026 年 1 月至 5 月
  - Claude Desktop 上的 Claude Code：2026 年 1 月至 12 月
  - 网页版与 Claude Desktop 中的 Claude Duet：2026 年 9 月至 12 月
- **页面地址。** 如果你通过带有预填提示词的链接打开 Claude，地址中可能包含该提示词。在 Claude Console 上，页面地址可能包含搜索文本、用量筛选器，或来自共享 Playground 链接的提示词开头。API 请求和响应未被共享。
- **位置，在有限情况下。** 如果用户曾授予 Claude 移动应用位置权限，Sift 可能在 2025 年 9 月至 2026 年 7 月之间发布的应用中收集了你设备的位置。

我们正在继续调查，如果发现任何进一步与 Sift 的错误数据共享，将更新本页面。

#### **接下来会发生什么**

如果你在 iOS 或 Android 上使用 Claude，请确保你的应用是 1.260709 或更高版本。如果你在网页版或 Claude Desktop 中使用 Claude 或 Claude Duet，请刷新任何打开的标签页并重启 Claude Desktop。我们正在审计我们与所有其他供应商共享的数据，并将分享任何进一步的更新。
