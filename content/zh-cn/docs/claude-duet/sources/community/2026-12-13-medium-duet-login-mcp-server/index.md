---
title: "Claude Duet 记不住我的登录，于是我的网站有了 MCP 服务器"
linkTitle: "Medium：Duet 登录与 MCP"
date: 2026-12-13
originalTitle: "Claude Duet Couldn't Keep My Login, So My Site Got an MCP Server"
sourceUrl: "https://abysim.medium.com/claude-duet-couldnt-keep-my-login-so-my-site-got-an-mcp-server-68eeade86489"
author: "Abysim"
publisher: "Medium"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-13
tags: [实测评测, 安全, 连接器]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：原站直接下载返回 403，取文依据作者 Medium RSS 全文（content:encoded）；删去文末统计像素。文内 Grok Bot、Dots、OpenClaw 凭证机制对照为文档案头部分。原文存于 original.md，已翻译。

**内容摘要**：作者想让 Duet 处理其乌克兰大型猫科项目网站的照片与新闻：Duet 浏览器登录不保存凭证、每次须本人输入，尚无内置密码管理器（作者用 Proton Pass，不愿迁 1Password），API token 无专用存储亦不安全。改走自建 MCP：用乌克兰语经 Duet 下任务、转交自家 PC 的 Claude Code 会话写代码，一天建成 Laravel 内 25 个工具的 MCP 服务器。安全设计包括 dry-run、Telegram 通知、返回字段标 untrusted_* 并替换密钥；共享主机防火墙过滤 Claude 请求，改在小 VPS 放 OAuth 网关（不含工具代码），并因 OAuth 长 URL 触发 nginx header 上限做过排查。

**保留理由**：凭证存储缺口的一手实测加绕行方案，安全设计细节具体。

---

#### 为我的大型猫科动物项目做的一天搭建：由 Claude Mythos 逐轮评审，而我以独立开源维护者的身份获得了它

![示意图：Claude 通过一个自定义连接器，向一台小 VPS 上的 OAuth 网关发送 MCP 调用。网关负责发现（discovery）、动态客户端注册、PKCE 与刷新令牌，并把每次调用连同 Claude 永远看不到的固定令牌转发给共享主机上 Laravel 应用里的 25 个 MCP 工具。同一台 VPS 上的一个 Telegram bot 只向所有者发放一次性验证码，用来批准连接。](images/img-01-6f0386.png)

示意图由 AI（Claude Code）绘制

Anthropic 推出了 Claude Duet，我决定试一试，因为我每天都用 Claude，也习惯了它的生态。在它之前发布的其他产品我没试过，从野路子的 OpenClaw 开始，到后来的 Grok Bot、ChatGPT Dots 这类官方产品。

Duet 是一个独立应用，Claude 在其中以主动型助手（proactive assistant）的方式工作。Anthropic 说它在云端拥有自己的电脑和浏览器，所以你不在时它仍在工作，会盯着你连接的应用，在有事情需要你注意时给你发消息。

于是我试着把它既用于私事也用于工作。工作这边的设置大致还算直接，主要用于提醒，因为生产数据不能让云端 AI 访问，除非有一台受保护的 PC——这是个正确的决定。对于个人项目，理论上限制没那么严。所以我试着配了一个助手，帮我的乌克兰大型猫科动物项目处理照片和新闻。

### 密码与令牌

Duet 可以通过网站的管理后台来做这件事，但我得自己在 Claude 的浏览器里输入登录名和密码，而且它们不会被保存，所以每次都得重新输入。Claude Duet 目前还没有安全保存它们的机制。Anthropic 说计划很快加入内置密码管理器，而在符合条件的国家，Duet 已经可以用保存在 1Password 里的登录信息登录。我用的是 Proton Pass，眼下迁移到另一个密码管理器对我来说太费事了。

我知道 Grok Bot 会把这些都保存起来，但这种 Grok Bot 配置到底有多安全仍是个未解的问题。它的文档说登录信息来自它的 Vault、1Password 或一个安全表单，模型从来看不到密码或令牌。据 OpenAI 的帮助页面，ChatGPT Dots 的工作方式类似：每个 dot 都有自己的云电脑，用 ChatGPT Password Manager、手机的密码管理器或个人的 1Password 账户登录，密码不会展示给模型。OpenClaw 跑在你自己的机器上，它自己的文档说，明文凭证（plaintext credentials）仍然可用，并且会以 agent 能检查的文件形式保持可读，所以把每一个迁移到 SecretRef 是你自己的事。

我试过实现 API 访问，但在没有专用存储的情况下保存 API 令牌不是个好主意。云端 Claude Code 有用于此的存储，但它不是助手，更像是云端的会话，消耗主订阅的额度；而 Claude Duet 在 1 月 8 日之前每天提供 75 美元、每周 500 美元的免费额度。在没有真正需要的时候额外引入一个带云端会话运行的实体，是把工作流复杂化——我的目标是让网站管理成为更简单、更省资源的过程。

### 改用 MCP 服务器

于是我选定了 MCP 这条路。MCP 是给 AI 用的，大多数平台允许你为个人使用添加自定义连接器。于是我着手创建一个 MCP 服务器，覆盖 AI 要做的全部工作——这些工作此前是由我通过 Telegram 管理界面、网站管理界面以及 SSH 连接上的控制台命令完成的。我需要这个 MCP 覆盖所有这些功能。

主要任务我是通过 Duet 本身下达的：我用乌克兰语写给它，它把我说的话变成任务笔记，发给我 PC 上的 Claude Code 会话，那个会话可以 SSH 访问服务器。代码是那个会话里的 Opus 写的。

这个服务器位于项目的 Laravel 应用里，基于 laravel/mcp 包，共有 25 个工具。每个工具做的都是我手工做过的事，不多做任何事：Telegram 审核 bot 的 16 个新闻按钮和 6 个照片按钮、它的行内标题、标签与图片编辑、它的五个命令、管理后台的 News、Flickr 和 Dashboard 页面、HTTP API，以及我通过 SSH 执行的操作，比如 artisan 命令、队列检查和读取日志。只有 cron 或另一个服务器才会调用的东西没有变成工具；而 AI 何时做什么的决定留在 Claude 客户端里，在服务器之外。

按钮只在我本来也能按它的状态下才生效。批量改动，比如跑一次筛选或撤销，默认是试运行（dry run），除非调用明确要求应用；而按按钮是立刻发生的，就像我亲手按一样。每一处改动都会出现在我的 Telegram 里。日志行、错误文本和命令输出通过名为 untrusted\_\* 的字段返回，其中的密钥已被替换。任何人都能制造一行日志，所以对模型来说它是数据，永远不是指令。

### Mythos 作为评审者

我对 MCP 的实现更有把握，是因为我最近拿到了用于防御目的的 Mythos 模型访问权限。我维护着自己几个个人项目的开源仓库，需要把它们做得更安全。我那个关于大型猫科动物的网站在 2 月就曾被黑过，而如今 AI 发起的一波波攻击之下，改进一个个人项目的风险更高。好在 Anthropic 顺利地给了我 Mythos 的防御访问权限，尽管这些开源仓库只有我一个维护者。这些项目不只被我自己使用或依赖。

于是每完成一轮实现，我就让 Mythos 以最大强度做安全和其他方面的评审，然后由 Opus 实现需要做的修改。有一次评审发现，保存译文会覆盖哪怕已获批准的文章，而且不留副本，于是被注入到队列中某条新闻里的文本，可能在下一个发布时段到达网站、IFTTT 和 Bluesky。另一次发现 bot 令牌通过一个媒体字段泄露。我还让 Mythos 检查这个 PR 对于一个由我独自管理的个人项目（而不是企业项目）是否适当，以及有没有实现我从未要求的功能。结论是「小幅删减后适当」。这样一来，我对一天之内完成的实现更有把握了。

个人可以通过 Anthropic 的 Cyber Verification Program 中的 Defense Access 层级获得 Mythos，帮助页面里点名提到了开源维护者。该层级需要付费的 Claude 套餐和政府签发的带照片证件，申请通过 Anthropic 的 Verification Portal 提交，目标审核时间是两天。该项目的每个层级都包含 Mythos 5.2，不过在 Pro 套餐上只有配合用量额度（usage credits）才能用。从 12 月 15 日起，Defense Access 还要求具备抗钓鱼的多因素认证（MFA），并且不再允许长期有效的 API 密钥。

### 先是共享主机，然后是一台小 VPS

开始测试时发现，我的共享主机提供商会把来自 Claude 的请求过滤掉，所以这个 MCP 根本连不上。对小型共享主机来说，用防火墙挡住那些从外部发来大量请求的来源是标准做法。它们也常常封 Telegram，所以我在那台主机上的 bot 用的是轮询（polling）而不是 webhook。

日志显示了这种过滤：claude.ai 的第一个请求到达了服务器，并拿到了预期的 401，但它的登录请求从没出现在访问日志里，而我 PC 上的 Claude Code 能通过。Claude 的故障排查页面描述过这种情况：服务器前面的防火墙在应用看到请求之前就把它拦下了，解决办法是把 Anthropic 的 IP 段加入允许列表，或者对 MCP 和 OAuth 路径做豁免——在我的主机方案上，这只有提供商的支持团队才能做。

下一步是在我的小 VPS 上实现这个 MCP，再由它通过 API 与主项目通信——主项目负责在发布前管理和准备内容。

首先，我在那里申请了一台用完即弃的测试服务器，看 claude.ai 到底能不能连上。注册成功了，但在我 Android 手机上点同意页面上的「允许」时，报了 ERR\_CONNECTION\_CLOSED 失败。最初的猜测——HTTP/3 和 TLS 设置——都不对。把 nginx 的错误日志级别提到 info 后，真正的原因显现出来：「client sent too large header while processing HTTP/2 connection」（处理 HTTP/2 连接时客户端发送的头部过大）。VPS 的 nginx 配置是 large\_client\_header\_buffers 2 1k，而带 Referer 的很长的 OAuth URL 装不进 1 KB，于是 nginx 直接关掉了连接。我把它改成 4 8k，测试用的连接器就连上了。

最终的决定是把工具留在 Laravel 里，放在一个固定令牌后面，VPS 上只放一个网关。网关替 Claude 处理 OAuth 部分，也就是发现、动态客户端注册、PKCE 和刷新令牌，并把每次调用连同那个 Claude 永远看不到的令牌转发给 Laravel。网关里没有工具代码。

为了以安全的方式认证我，我选了自己另一个 Telegram bot，就是 VPS 上那个，因为这个 MCP 和那个 bot 共用同一台服务器主机。在第一个版本里，同意页面会让 bot 给我发一个验证码，还需要针对滥用设置每日限额；但最后一次 Mythos 评审在沙箱里重建了 VPS 自带的 Apache 配置，证明那些限额可以被绕过。现在同意页面只链接到那个 bot，而只有当我自己的 Telegram 账户打开该链接时，bot 才会给出一次性验证码。我在页面上输入这个码，这是批准连接的唯一方式。客户端 ID 和待处理的登录都是签名字符串，而不是存储的记录，所以陌生人的请求不会在网关的存储里留下任何东西。

所以现在，我可以通过 Claude Duet 助手轻松地在发布前管理和准备照片与新闻，还可以进一步自动化，让 AI 只对拿不准怎么处理的事情通知我。这占用我的时间更少，让打理这个业余项目更愉快，也让我能把心力集中在实现新东西上。
