---
title: "把 1Password 连接到 Claude Duet"
linkTitle: "1Password 接入"
date: 2026-11-05
originalTitle: "Connect 1Password to Claude Duet"
sourceUrl: "https://support.1password.com/1password-claude-duet/"
author: "未署名"
publisher: "1Password"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-29
tags: [连接器, 安全]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：上轮 ssdnodes 综述称 1Password 登录填充已可在 Duet 使用、未见官方出处，本轮经检索找到 1Password 官方支持文档；直接下载全文，删去文末反馈区块。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：1Password for Agents 让 Duet 在需要登录时请 1Password 填写账号密码，密码不交给智能体。使用条件为 1Password 个人或家庭账户、1Password 应用 8.12.42 或更高版本、Pro、Max 或 Ultra 的 Duet 权限，以及 Duet iOS 1.261107.0、Android 1.261103.17 或更高版本或网页版。连接路径为 Duet 设置中的 Connections（移动端）或 Credentials（网页端），再到 1Password.com 上授权。Duet 需要登录时会提示使用 1Password，由 1Password 弹出包含请求来源与推荐登录项的批准提示，用户批准后由 1Password 填写并提交，批准有效期 30 天。目前只支持 Personal 或 Private 保险库中 Login 项的用户名、密码与一次性密码，通行密钥、依赖第三方登录的账号与其他保险库暂不支持。

**保留理由**：1Password 官方对 Duet 集成的完整说明，确认登录填充已可用并给出版本、授权与 30 天有效期等细节；上轮待核查的 ssdnodes 说法至此有了官方出处。

---

将 1Password 连接到 Claude Duet

了解如何将 1Password 连接到 Claude Duet，以便它可以请求 1Password 进行登录。

借助 [1Password for Agents](/1password-for-agents/)，Claude Duet 可以在任务需要登录时使用 1Password 填写你的登录信息，这样你就不必把密码交给智能体。

#### 提示

进一步了解 [1Password 如何填写你的登录信息](/1password-for-agents/#how-1password-fills-your-logins)与 [1Password 与 Claude Duet 如何保护你的凭据](/1password-for-agents/#how-1password-and-the-agent-app-protect-your-credentials)。

## 开始之前

要将 1Password 与 [Claude Duet](https://claude.com/product/claude-duet) 配合使用，你需要：

- 1Password.com 上的个人账户或家庭账户。目前不支持团队账户、商业账户，以及 [1Password.ca 或 1Password.eu](/regions/) 上的账户。
- 与 Claude Duet 安装在同一台电脑或移动设备上的 1Password 应用（8.12.42 或更高版本）：
  - 如果你使用 Claude Duet iOS 应用，请安装 [1Password for iOS](https://1password.com/downloads/ios)。
  - 如果你使用 Claude Duet Android 应用，请安装 [1Password for Android](https://1password.com/downloads/android)。
  - 如果你在网页上使用 Claude Duet，请安装 [1Password for Mac](https://1password.com/downloads/mac)、[Windows](https://1password.com/downloads/windows) 或 [Linux](https://1password.com/downloads/linux)。
- 拥有 Claude Duet 使用权限的 Claude Pro、Max 或 Ultra 账户。
- 以下其中一项：
  - [iOS](https://apps.apple.com/us/app/claude-duet-by-anthropic/id6803276000) 版（1.261107.0 或更高版本）或 [Android](https://play.google.com/store/apps/details?id=com.anthropic.aibo&hl=en_US) 版（1.261103.17 或更高版本）的 Claude Duet。
  - 网页版 Claude Duet，网址为 [claude.ai/duet](https://claude.ai/duet)。

## 第 1 步：将 1Password 连接到 Claude Duet

1. 如果你使用 Claude Duet iOS 或 Android 应用，请前往**设置** > **连接**。如果你使用 Claude Duet 网页应用，请前往**设置** > **凭据**。
2. 在列表中找到 1Password，然后选择其旁边的**连接**，继续前往 1Password.com。
3. 登录你要与 Claude Duet 配合使用的 1Password 账户。
4. 选择**连接**以批准该连接。

## 第 2 步：请 Claude Duet 登录某个网站

请 Claude Duet 使用 1Password 完成需要登录网站的任务。例如：

- 预订旅行或度假，包括住宿、机票和租车。
- 根据你的 Google 日历空闲时间安排约会。
- 按照对你的家人重要的偏好与限制订购食品杂货。

当 Claude Duet 需要登录时，它会提示你使用 1Password。随后 1Password 会向你显示一个批准提示，其中包括：

- 该请求来自 Claude Duet。
- 为该任务推荐的一个登录项（Login item）。

查看推荐的登录信息，或搜索其他登录信息，然后批准该请求。1Password 填写已批准的登录信息并提交登录表单期间，你将返回 Claude Duet。

网站决定 Claude Duet 保持登录状态的时长，就像你正常登录时一样。如果你不希望 Claude Duet 在完成任务后仍保持登录状态，请让它退出该网站。

网站可能仍要求额外验证，例如多重身份验证（multi-factor authentication）。登录成功后，Claude Duet 可以继续操作。有些网站会阻止自动化访问。

你批准 Claude Duet 使用某项登录信息的有效期为 30 天。过期后，Claude Duet 需要再次请求，你也需要批准新的请求，1Password 才能填写该登录信息。

#### 提示

目前，1Password for Agents 可以填写存储在你的[个人（Personal）](/1password-glossary/#personal-vault)或[私人（Private）](/1password-glossary/#private-vault)保险库中的[登录项（Login items）](/1password-glossary/#login)的用户名、密码和一次性密码。

[通行密钥（Passkeys）](/save-use-passkeys/)、依赖[登录服务提供商（sign-in providers）](/sign-in-with-provider/)的登录项、其他项目类型以及共享保险库暂不受支持。如果某项目存储在其他保险库中，请了解如何[移动或复制项目](/move-copy-items/)。

## 获取帮助

### 如果你想断开 1Password 与 Claude Duet 的连接

要断开 1Password 与 Claude Duet 的连接，请执行以下操作：

1. [登录](https://start.1password.com/signin)你在 1Password.com 上的账户。
2. 选择[**集成**](https://start.1password.com/integrations)，然后前往「自动填充 AI（Autofill for AI）」。
3. 选择 **Claude Duet**，然后选择**断开 Claude Duet 的连接**。

断开连接会移除现有的已批准登录请求，并阻止 Claude Duet 继续使用该集成登录。

### 如果批准提示中没有显示推荐的登录信息

如果 1Password 的批准提示中没有显示推荐的登录信息：

- 确认你要使用的项目位于你的个人或私人保险库中。1Password for Agents 无法访问其他保险库中的项目。
- 在 1Password 中打开该项目，确认其网站与你要登录的网站一致。如果该项目保存的网站有误或未保存网站，请更新项目上的网站。
- 确保该项目是带有用户名和密码的登录项。通行密钥以及依赖 Google 或 Facebook 等登录服务提供商的登录项暂不受支持。

### 如果 Claude Duet 报告登录信息已不可用

批准在授予后 30 天过期。如果 Claude Duet 报告你的登录信息已不可用，请让 Claude Duet 重新登录，并批准新的使用该登录信息的请求。

### 如果你没有看到 1Password 连接器

如果你没有看到 1Password 连接器，请确保你使用的是最新版本的 Claude Duet。

## 了解更多

- [使用 1Password 通过 Claude 桌面应用登录网站](/1password-claude/)
- [使用 1Password 通过受支持的智能体登录网站](/1password-for-agents/)
- [关于 1Password for Agents 的安全性](/1password-for-agents-security/)
