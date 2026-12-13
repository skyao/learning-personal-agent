---
title: "安装和使用 Mac 版 Claude Duet"
linkTitle: "帮助：Mac 版安装使用"
date: 2026-12-10
originalTitle: "Install and use Claude Duet for Mac"
sourceUrl: "https://support.claude.com/en/articles/18942477-install-and-use-claude-duet-for-mac"
author: "未署名"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-10
dateNote: "帮助文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-12-10T17:48:44Z）"
tags: [功能更新, 设备, 运行环境, 隐私]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用仓库脚本 extract.py 抽取，无配图。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：Mac 版面向 Pro、Max、Ultra、Team 以及私有 beta 的 Enterprise，需要 Apple silicon 和 macOS 26.5 或更高版本，与手机和网页共用同一账号、聊天和任务；登录可用 Google、邮箱或组织单点登录，须年满 18 岁，Mac 应用不支持 Sign in with Apple，套餐与用量额度在网页购买。菜单栏状态（默认关闭）会检查最近输入、前台应用、其它应用的麦克风与通话、屏幕镜像与锁定等；语音通话用 Control-Command-T 启动，最长持续一小时，通话内容包括旁人所说可被保存在聊天中。日历与提醒事项仅限美国的 Pro、Max、Ultra，删除、一次改动超过五项、改带受邀者的活动或整个重复系列时即使设为 Always 也会先问；应用与文件夹访问为 beta 且默认关闭，逐个应用批准、Mac 锁定时也会截图并随对话保存，文件夹只读且不能加系统或源代码文件夹。从手机使用这台 Mac 须每 18 小时在 Mac 上确认一次，首次使用可能要求把聊天限定于受信任设备且不可撤销；组织管理方面，Duet 聊天（含截图和文件文本）尚不在 Compliance API 中，关闭 Cowork 或 auto mode 不影响 Duet，用 hooks 限制 computer use 或文件夹不受支持，并列出 com.anthropic.aibo.macOS 配置键。

**保留理由**：Mac 客户端的官方完整说明，首次系统披露本地应用与文件夹访问、锁屏截图、18 小时确认和组织配置等运行环境与隐私细节。

---

Mac 版 **[Claude Duet](https://claude.com/product/claude-duet)** 让 Claude Duet 拥有自己的窗口，使用与手机和网页上相同的账号、聊天和任务。本文说明如何安装、登录和更新应用，以及它能在你的 Mac 上使用什么。

Mac 版 Claude Duet 在 Pro、Max、Ultra 和 Team 套餐上可用，在私有 beta 的 Enterprise 套餐上也可用。

## 你需要什么

- 一台搭载 Apple 芯片（Apple silicon）且运行 macOS 26.5 或更高版本的 Mac
- 一个受支持的套餐。在 Team 和 Enterprise 套餐上，你的组织必须已开启 Claude Duet。
- 一个 Claude Duet 可用的国家。了解更多关于**[Claude Duet 入门](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)**的信息。

在其他 Mac 上，请在 **[claude.ai/duet](https://claude.ai/duet)** 使用 Claude Duet。

## 安装应用

要安装 Mac 版 Claude Duet：

1. 下载 **[Mac 版 Claude Duet](https://downloads.claude.ai/claude-duet/mac/latest/Claude-Duet.dmg)**。
2. 打开你下载的文件。
3. 把 Claude Duet 拖到**应用程序**（Applications）。
4. 从**应用程序**打开 Claude Duet 并登录。

如果应用要求你把它移到**应用程序**，说明它正从下载位置运行，在那里无法自我更新。移动方法：

1. 点击「退出并在访达中显示」（Quit and show in Finder）。
2. 把应用拖到**应用程序**。如果你的 Mac 要求管理员密码，就改为拖到你的个人文件夹。
3. 再次打开应用。

## 登录

用 Google、你的邮箱地址或组织的单点登录（single sign-on）登录。macOS 可能先要求共享你的年龄范围。你必须年满 18 岁。

要用邮箱登录，请点击我们发送的邮件里的「登录」（Sign in）。打开的页面会显示一个六位验证码。把它输入 Claude Duet。

如果登录遇到问题：

- 如果 Google 阻止用你的工作账号登录，改用邮箱登录。
- 「通过 Apple 登录」（Sign in with Apple）在 Mac 应用中不可用。如果你是用 Apple 创建的账号，请使用 Claude 账号设置里显示的邮箱地址。
- 如果你的 Mac 在 macOS 27 上使用「降低安全性」（Reduced Security）且无法登录，请使用 **[claude.ai/duet](https://claude.ai/duet)**。
- 如果你的组织要求单点登录使用特定浏览器，登录可能无法在应用内完成。目前请使用 **[claude.ai/duet](https://claude.ai/duet)**。

套餐和用量额度在网页上购买，不在应用内购买。应用会为你打开 claude.ai。

## 获取更新

应用会自行下载更新，通常在你退出时安装。要立即检查，请选择 **Claude Duet > 检查更新**（Check for Updates）。

如果你的 Mac 账号不是管理员，而应用在**应用程序**里：

1. 收到提示时点击「安装更新」（Install Update）。
2. 输入管理员密码。
3. 如果收到提示，点击「安装并重新启动」（Install and Relaunch）。

如果你看到**无法在此 Mac 上更新**（Can't update on this Mac），按弹窗中的提示操作。如果你的组织管理更新，问你的管理员。

## 选择应用可以使用什么

在应用发送通知或使用你的麦克风、摄像头、照片、位置、日历或提醒事项之前，macOS 会先询问你。可以在**系统设置 > 隐私与安全性**（Privacy & Security）和**系统设置 > 通知**（Notifications）中更改这些设置。

要分享文件，可以把它附加进去、拖放进去，或用应用打开它。

要附加另一个应用窗口的图片，点击「+」并选择「拍摄窗口截图」（Take Window Screenshot）。你选定窗口时图片就会上传，你发送时 Claude 就会看到它。

**在菜单栏显示你的状态**（Show your status in the menu bar）位于**设置 > 通用**（General）中，默认关闭。要使用它，先开启**在菜单栏显示 Claude Duet**（Show Claude Duet in the menu bar）。开启后，像「通话中」（In a call）这样的简短状态只会出现在你的菜单栏里。为此，应用会检查：

- 你上次输入、点击或滚动的时间
- 前台的应用
- 其他应用的麦克风使用和通话
- 屏幕镜像、屏幕锁定、睡眠、屏幕保护程序和用户切换
- 已连接的显示器、电源和时区

## 使用通话、日历、提醒事项、应用和文件夹

### 通话

选择「与 Claude 交谈」（Talk with Claude）或按 Control-Command-T 开始语音通话。

在你使用其他应用时，通话会继续收听，最长一小时，即使你最小化或关闭窗口、隐藏应用也是如此。如果没人说话，通话会更早结束。Claude 可能根据它听到的请求行动，而不等你点击「发送」。在 Enterprise 套餐和某些组织中，你在其他应用里时它听到的请求会等待「发送」。锁定 Mac 或让它进入睡眠会结束通话。

**注意：** 通话中说的话，包括附近的人说的话，可能会保存在聊天中，所以开始前先告诉他们。

### 日历与提醒事项

日历和提醒事项在美国的 Pro、Max 和 Ultra 套餐上可用。在你允许之后，Claude 可以读取、添加、更改和删除你 Mac 上的活动和提醒事项。

在**设置 > 这台 Mac**（This Mac）中选择它是否先询问。设为**始终**（Always）时，Claude 在删除、一次更改超过五项、更改带受邀者的活动，或更改整个重复系列之前仍会询问。当聊天不在屏幕上时，比如收到来自手机的消息，它也可能询问。

### 应用与文件夹

Claude 可以在你允许的应用中查看、点击和输入。你是逐个应用批准，而不是逐个步骤批准，而当 Claude 拥有完全控制时，它可以看见你的整个屏幕。此功能处于 beta，默认关闭。在 Team 和 Enterprise 套餐上，所有者必须先为你的组织开启 computer use。然后，要在你的 Mac 上使用它，请在**设置 > 这台 Mac**中开启它，并在**系统设置**中允许**辅助功能**（Accessibility）和**屏幕录制**（Screen Recording）。

Claude 在工作时会截图，即使你的 Mac 已锁定，并把截图与对话一起保存。它可以做你允许的应用能做的任何事，包括更改或删除你电脑上任何位置的文件。Claude 在屏幕上看到的内容可能包含意在误导它的指令。这被称为提示注入（prompt injection）。Claude 会犯错，没有完美的防护，有些动作无法撤销。

Claude 还可以搜索和读取你在**设置 > 这台 Mac**中添加的文件夹里的文件，即使你的 Mac 已锁定。除非「始终允许」（Always allow）已开启，它被设计为先询问。添加文件夹并不会让 Claude 更改其中的文件。你可以添加你的个人文件夹，但其 Library 和隐藏文件除外。你不能添加系统文件夹或源代码文件夹。Claude 使用的文件在 Anthropic 的服务器上处理，而它找到的内容会留在你的对话中，即使你移除该文件夹。在 Team 和 Enterprise 套餐上，你组织的 computer use 设置也覆盖文件夹。

要从手机使用应用和文件夹，请在**设置 > 这台 Mac**中开启「从你的其他设备使用这台 Mac」（Use this Mac from your other devices），并在那里允许 computer use。你一次只能使用一台 Mac。它必须处于唤醒状态、打开着 Claude Duet，并且解锁后才能使用应用。为了保持这台 Mac 可用，每 18 小时要在 Mac 上确认一次是你本人。在 Team 和 Enterprise 套餐上，你的组织还必须开启**远程控制**（Remote Control，一个默认关闭的 Claude Code 设置）和**计算机访问**（Computer access）。

你第一次从手机使用你的 Mac 时，Claude 会询问是否把该聊天限定在你的受信任设备上。此操作无法撤销。如有提示，请重新登录。要继续使用那个聊天，每 18 小时用你的面容、指纹或通行密钥（passkey）验证每台设备，或者重新登录。某些功能，比如例行任务（routines），在那个聊天中的工作方式不同。

## Mac 应用中还没有的功能

你暂时还不能在 Mac 的通讯录中查找联系人。

## 移除应用

要从你的 Mac 上移除 Claude Duet：

1. 登出每个账号。
2. 退出应用。
3. 把应用从**应用程序**移到废纸篓。

你的聊天会留在你的 Claude 账号中。

## 为你的组织管理应用

Mac 应用遵循你组织的 Claude Duet 设置。**[移动应用限制](https://support.claude.com/en/articles/18704443-restrict-access-to-claude-mobile-apps)** 设置对它不适用。

应用和文件夹遵循你组织对 Claude Desktop 的 **computer use** 设置，该设置默认关闭。所有者或主所有者（Primary Owner）可以在**组织设置 > 能力（Capabilities）> Claude Desktop > Computer use** 中开启它。拥有自定义角色的成员还需要 **Computer use** 权限。如果它已对 Claude Desktop 开启，那么对 Claude Duet 也已开启。每位成员仍可自行选择是否使用它。

你的**应用访问列表**（App access list）也适用于 Claude Duet，成员在通话中共享屏幕时除外。采用 HIPAA-ready 配置、对 Claude Code 启用零数据保留（ZDR）、使用客户管理的加密密钥（CMEK）、设置自定义数据保留期限，或采用 FERPA、K-12 设置的组织，无法使用 computer use 和文件夹。如果你在组织设置中限制了 Claude Desktop 的文件夹，Claude Duet 中也无法使用文件夹。如果你的组织禁止无人值守使用，computer use 和文件夹都不可用。

Claude Duet 的聊天，包括截图和文件中的文本，目前还不在 Compliance API 中。不要依赖 Cowork 监控来获得这些聊天的记录。为你的组织关闭 Cowork 或自动模式不会影响 Claude Duet。不支持用 hooks 限制 computer use 或文件夹。针对其他工具（如 Read）的规则也不适用于这两项功能。

computer use 和文件夹遵循 Claude Desktop 配置描述文件（configuration profile）中的 computer use、文件夹和组织限制，但不遵循其中的工具策略。要应用其他设置，请为偏好设置域 com.anthropic.aibo.macOS 部署第二个描述文件，键名相同。

了解更多关于 **[Claude Desktop 的企业配置](https://support.claude.com/en/articles/12622667-enterprise-configuration-for-claude-desktop)** 的信息。

你可以使用以下键：

- `forceLoginOrgUUID`：只有所列组织中的用户才能登录。
- `disableMultiAccount`：true 表示一次只允许一个账号，并把其他账号从 Mac 上移除。
- `disableAutoUpdates`：true 关闭自动更新。它也会关闭**检查更新**，所以你需要自己部署新版本。
- `computerUseEnabled`：false 关闭 computer use。它不会关闭文件夹。

要阻止所有 Claude 账号，请设置 `inferenceProvider` 或 `bootstrapUrl`，同时把 `deploymentMode` 设为 `3p`，或把 `disableDeploymentModeChooser` 设为 `true`。

当 `bootstrapEnabled` 为 `false` 时，`bootstrapUrl` 不计入；把 `deploymentMode` 设为 `1p` 会解除阻止。

只有描述文件强制执行时，这些值才生效。登录限制在应用下次打开时生效。Claude Duet 不读取 Claude Desktop 的其他键，比如它的代理设置。
