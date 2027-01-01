---
title: "试用 Claude Duet 后弄清楚的事"
linkTitle: "Duet 与 Claude Code 搭配"
date: 2026-12-07
originalTitle: "Claude Duetを触ってみて分かったこと"
sourceUrl: "https://zenn.dev/acntechjp/articles/934874cbf09c6f"
author: "shinya.hara"
publisher: "Accenture Japan（有志，Zenn）"
language: ja
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-31
tags: [实测评测, 连接器, 持续执行, 安全]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取；删去页首标签、招聘链接、作者名片与目录。作者为埃森哲日本员工，以个人名义发表。原文逐条标注「官方」「试过」「Duet 的说明」，区分了依据来源。写于研究预览期（12 月 10 日结束预览之前）。窗口外补收。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：作者测试 Claude Duet 与 Claude Code、技能、连接器搭配时的能力与限制。Duet 的预约由 Duet 自己执行，与 Claude Code 的定期任务是两回事，关闭应用后仍按时运行。Duet 可以给已有的 Claude Code 会话发指令并读取结果，但不能指定带 API 密钥的环境来启动新会话；首次发消息时需授权，授权后该频道只接受受信任设备的指令，且不能恢复。Duet 没有存放自有 API 密钥的设置；写入 Google Drive 文件时没有要求批准。作者据此提出两种分工方案，并列出尚未弄清的问题。

**保留理由**：逐条区分官方说法与实测结果的机制类记录，写明 Duet 调度 Claude Code 会话的边界、密钥存放限制与不经批准的写入，这些官方页面没有写。

---

Claude Duet 现在在日本也能用了，于是我稍微试了一下。以下整理了我试过的范围内，将 Claude Code 与技能（skill）、连接器（connector）搭配使用时能做什么、有哪些限制。

!

这是截至 2026 年 12 月，在反复尝试中了解到的情况汇总。可能有些地方有误，而且 Duet 仍处于研究预览（research preview）阶段，规格预计还会变化。请作为当前时点的参考信息来阅读。

以下按项目分别说明。

- **官方**：Anthropic 官方页面上写明的内容
- **试过**：实际动手确认过的内容
- **Duet 的说明**：向 Duet 询问后它这样回答、但尚未试过的内容

## 什么是 Claude Duet

以下是在官方发布与帮助页面中确认到的范围（日本的上线日期来自 ITmedia AI+ 的文章）。

- 与 Claude 本体分开的独立应用（iOS / Android 与 claude.ai）。2026 年 10 月 21 日（美国时间）作为研究预览发布
- 从 11 月 26 日（日本时间）起在日本也能使用。对象为 Pro / Max / Ultra，采用候补名单制（waitlist）
- 因为它运行在 Claude 专用的虚拟机（virtual machine）和浏览器中，所以不需要让 PC 或手机保持开机
- 可以直接使用 Claude 账号中的记忆（memory）、技能、连接器
- 用量从 Claude 其他功能的同一额度中扣除。后台执行的检查也包含在内

## Duet 主动行动

![Duet 的行动方式：主动行动、受托后行动、等待批准、请求也不执行](images/img-01-67a22d.png)

补充一些图中没有提到的内容。

- **官方**：检查按固定间隔进行，因此两次检查之间到来的紧急事项，可能不会立刻被察觉
- **官方**：没有写明「发生 X 时执行 Y」这样的正式机制。需要一直遵守的规则，是通过在聊天中告知的形式来设定
- **试过**：只需在聊天中请求即可创建预约，它会排列在画面右侧的「已排程任务」中。即使关闭应用，也会在预约的时间运行

## Duet 的预约与 Claude Code 的定期任务（scheduled task）是两回事

名称相近，容易混淆的地方就在这里。Duet 也有预约，但到该时间运行的是 Duet 自身，不会启动 Claude Code。

|  | Duet 的预约 | Claude Code 的定期任务 |
| --- | --- | --- |
| 创建方式 | 在 Duet 的聊天中请求 | claude.ai/code、桌面应用、CLI 中的 `/schedule` |
| 运行主体 | Duet | Claude Code（每次都是新的工作区，即 workspace） |
| 可使用的内容 | 连接器、Duet 的浏览器、记忆、技能 | 仓库（repository）、存放在环境（environment）中的 API 密钥、脚本 |
| 启动触发 | 指定时间 | 指定时间、API、GitHub 的事件 |

## 从 Duet 操作 Claude Code 的会话

官方页面上没有找到，但我可以从 Duet 的频道（channel）操作 Claude Code 的会话（session）。

![从 Duet 操作 Claude Code 的会话：列表、消息、启动卡片](images/img-02-91e094.png)

- **试过**：首次向会话发送消息时，会被要求授予「让 Claude 从此聊天向你电脑上的 Claude 发消息吗？」的权限。一旦允许，该频道将只接受来自受信任设备的指令，且无法恢复原状
- **试过**：启动卡片中的仓库，如果只按名称请求，会留空。以 `owner/repo` 的形式告知后就能填入
- **试过**：请求指定存放了 API 密钥的环境来启动时，被拒绝了。按照 Duet 的说明，它只能在该频道自身的环境中创建会话
- **试过**：启动卡片的「位置」只能选择云端
- **Duet 的说明**：向 PC 上的会话发送消息时，每次都要经过确认卡片。要在 PC 上新启动会话，需要事先在 PC 的 Claude 应用中打开 Remote Control
- **官方**：帮助页面写着「可以查看 Claude 中的工作，但无法更改」，这与能够发送消息的结果不一致

目前看来，很难从 Duet 的启动卡片开始需要 API 密钥的工作。需要用密钥的工作，在 claude.ai/code 中选择环境开始，或交给定期任务；Duet 则作为查看会话列表和状态的窗口，看来会形成这样的分工。

## 技能可用的范围

![按技能的存放位置，看是否能到达 Duet、Web 版 Claude Code 和本地 Claude Code](images/img-03-81d432.png)

- **试过**：在 Duet 的输入框中输入 `/`，登记到 claude.ai 的技能会出现在候选中，可以直接调用。即使请求时不提技能名称，只要内容吻合也会被使用
- **Duet 的说明**：新登记的技能有时要等聊天切换后才会反映出来
- **官方・试过**：图中的「Web 版 Claude Code」和「本地 PC 上的 Claude Code」的 ○×，是按照官方文档的说明填写的。运行 Web 版的定期任务时，也确认到了 claude.ai 的技能会被加载。
- **官方**：向本地 PC 的同步是从 claude.ai 单向进行的，会送达用 claude.ai 账号登录的 Claude Code

## 使用连接器时的限制

### 在 Duet 中看到的情况

- **试过**：Duet 中找不到存放自己 API 密钥的设置。外部服务通过 Claude 的连接器或 Duet 的浏览器来使用
- **官方**：连接器的开关与 Claude 共用，一边关闭另一边也会关闭
- **官方・试过**：等待批准的是发送、支付、签名、删除之前。初始设置的「连接应用」画面上写着「无需确认即可在连接器内执行操作」，实际上向 Google Drive 写入文件时也未经批准就执行了
- **试过**：已读取文件中的 URL 不会出现在频道中。即使在技能中写明「不要省略链接」，也没有变化
- **试过**：Duet 自己从 Drive 获取的文件，其链接可以输出。不过 Google Docs 的链接无法输出，PDF 等文件则可以
- **官方**：Slack 等部分连接器在 Duet 中以受限的形式运行
- **官方未记载**：能否在 Duet 中使用自建的远程 MCP 服务器（自定义连接器）

### Google Drive 连接器的行为

在 Duet 与 Claude Code 之间传递文件时会起作用。这一部分是从 Claude Code 一侧确认的。

- **试过**：读取内容的 `read_file_content` 会转换成 Markdown 返回。在 YAML 中 `job_id` 会变成 `job\_id`，因此需要原样内容时使用 `download_file_content`
- **试过**：非通过连接器创建的文件（例如在浏览器中上传的）在移动或移入回收站时被拒绝了

## 把 API 密钥和技能放到 Claude Code 一侧

Duet 没有存放自己 API 密钥的地方。另一方面，Web 版 Claude Code（claude.ai/code）有名为「环境」的设置，把密钥和技能集中到这里会更好处理。

| 环境中的设置 | 内容 |
| --- | --- |
| 设置脚本（setup script） | 安装必要的软件包等 |
| 环境变量（environment variable） | 非秘密的值 |
| 通信目标的允许列表（allowlist） | 可以向外访问的主机 |
| 网络密钥（network secret） | API 密钥等秘密值 |

### 把 API 密钥放在网络密钥中

![网络密钥中的密钥不会进入工作区，而是在通信出口按目标地址附加](images/img-04-45cfee.png)

密钥不会进入工作区，也不会出现在 Claude、文件或日志中。除图之外，以下是通过试用了解到的情况。

- **试过**：在密钥类型中，没有找到附加到 URL 查询参数（query）的形式。有些平时通过查询参数传递密钥的 API，也支持用与密钥同名的请求头（header）接收
- **试过**：Web 搜索（Web search）可用。Web 获取（Web fetch）以及从 Bash 发起的通信，如果是不在允许列表中的主机就会被拦截
- **试过**：创建定期任务时，最初会把在 claude.ai 中连接的所有连接器都包含进去。最好只保留需要的那些

### 技能是登记到 claude.ai，还是在仓库中管理

Web 版 Claude Code 每次启动都会拉取仓库。仓库中的 `.claude/skills/` 和操作手册，只要修改后合入 main，就会从下次启动起生效。定期任务的指示文本如果简短到「阅读操作手册并照做」的程度，需要修改的地方就只剩仓库了。

登记到 claude.ai 的技能也会传达到 Claude Code，所以会犹豫放在哪边。比较起来如下。

![把技能登记到 claude.ai 与在 GitHub 仓库中管理时，可到达的范围及修改、管理方式](images/img-05-827fc7.png)

| 要点 | 登记到 claude.ai | 在 GitHub 仓库中管理 |
| --- | --- | --- |
| 修改方式 | 重新制作 zip，从画面重新上传 | 修改文件并合入 main |
| 变更历史 | 是否保留，官方未写明 | 保留在 Git 中 |
| 与脚本的版本 | 技能单独放在别处，可能产生偏差 | 与操作手册、脚本保持同一版本 |
| 可见范围 | 包括 Duet 在内，账号下的所有位置 | 仅在该仓库中运行的会话 |

技能可见范围的差异也会影响如何区分使用。这里说的不是官方写明的内容，而是在真机上操作时看起来是这样运作的情况。

- **试过**：在 Duet 的输入框中输入 `/`，登记到 claude.ai 的技能会全部排在候选中。与请求内容无关的技能也会出现，因此根据请求方式，有可能使用了其他用途的技能
- **试过**：在 Web 版 Claude Code 中，也加载了登记到 claude.ai 的技能（名称前带有 `anthropic-skills:`）
- **官方**：放在仓库 `.claude/skills/` 中的技能，只会被在该仓库中运行的会话加载
- **官方未记载**：按会话或定期任务排除 claude.ai 技能的设置

通常会在 claude.ai 中集中登记平时想用的技能，所以最好把 Duet 能看到全部技能当成前提来考虑。只在特定工作中使用的技能（例如 Claude Code 的操作步骤等），如果不放在 claude.ai 而放在仓库中，就不会被 Duet 或其他工作使用。想让 Duet 使用特定技能时，可以用 `/` 指定名称来调用。

不过，claude.ai 的技能对 Claude Code 也可见，因此无法把 Claude Code 一侧完全限定为只有仓库中的技能。

## 与 Duet 组合的架构方案

放在仓库中的技能和存放在环境中的 API 密钥，无法从 Duet 直接使用。尽管如此，只要从 Duet 把工作交给 Claude Code，似乎就能继续以 Duet 作为窗口来使用。根据试用后了解到的情况，可以想到两种方案。

### 方案 1：先创建选好环境的会话，再从 Duet 发送指令

![人先在 Web 版 Claude Code 中选择环境和仓库创建会话，Duet 再向该会话发送指令并读取结果](images/img-06-47ccb6.png)

无法从 Duet 启动指定了环境的新会话。因此，先由人在 Web 版 Claude Code 中选好环境和仓库创建会话。之后只要让 Duet 向该会话发送指令，就能从 Duet 的频道推进使用密钥和仓库技能的工作。

- **试过**：向事先创建好的会话，可以从 Duet 发送指令。结果也能在 Duet 中读取
- **Duet 的说明**：发送时有时会出现确认卡片，那时由人批准

请求继续时是否仍以相同环境（API 密钥）运行，列在下面的「尚未弄清的事」中。

### 方案 2：通过 Google Drive 交接，由定期任务处理

![Claude Code 的定期任务拾取 Duet 放在 Drive 中的请求并处理，再把结果放回 Drive 供 Duet 读取](images/img-07-8d1afa.png)

把 Duet 创建的请求或成果物放在 Drive 中，Claude Code 的定期任务在指定时间拾取它，并使用环境中的 API 密钥和仓库中的技能进行处理。只要把结果放回 Drive，Duet 就能读取并判断，向人报告或发出下一个请求。

- **试过**：Duet 把请求文件写入 Drive。Duet 的预约在指定时间运行
- **试过**：定期任务在指定时间启动，读取 Drive 中的请求并处理，再把结果写入 Drive
- **试过**：Claude Code 放在 Drive 中的文件，由 Duet 带链接发到频道中
- **未确认**：从 Duet 发出请求开始，到 Duet 读取结果为止，完整跑通整个流程

## 尚未弄清的事

- 从启动卡片开始的会话在哪个环境中运行
- 向曾在存放了 API 密钥的环境中运行过的会话，从 Duet 请求继续时，是否仍在同一环境中运行
- 向云端会话发送消息是否每次都需要确认
- 能否从 Duet 列出 Claude Code 的定期任务或立即执行
- 不在批准范围内的写入（如部署等），会在多大程度上不经确认就执行

## 总结

试用之后，把 Duet 当作**主动察觉并来打招呼的窗口**来使用，感觉很合适。费事的工作和需要 API 密钥的工作交给 Claude Code，密钥放在环境中，步骤和技能放在仓库中。Duet 则用来看这些工作的状态，或请求继续，就是这样的分工。

官方页面没有写的联动，实际操作时也发现了。在研究预览期间，似乎最好一边看官方说明，一边结合真机来使用。

## 参考

- [Introducing Claude Duet](https://claude.com/blog/claude-duet)
- [Get started with Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)
- [Use Claude Duet（Claude Academy）](https://academy.claude.com/tutorials/use-claude-duet)
- [Claude Duet Safety, Privacy, and Security](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)
- [「Claude Duet」日本でも開始（ITmedia AI+）](https://www.itmedia.co.jp/aiplus/article/2611/26/2000003483/)
- [Claude Code: Cloud environments](https://code.claude.com/docs/en/cloud-environments)
- [Claude Code: Routines / cloud scheduled tasks](https://code.claude.com/docs/en/routines)
- [Claude Code: Skills](https://code.claude.com/docs/en/skills)
- [Claude Code: Remote Control](https://code.claude.com/docs/en/remote-control)
