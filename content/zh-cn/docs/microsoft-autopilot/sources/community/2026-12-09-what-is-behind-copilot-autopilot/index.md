---
title: "我的 Copilot Autopilot 说不清自己有哪些文件，侧栏却列出了 12 个"
linkTitle: "Autopilot 背后有什么"
date: 2026-12-09
originalTitle: "My Copilot Autopilot could not tell me what files it has. Its side panel listed 12"
sourceUrl: "https://nz365guy.com/blog/what-is-behind-copilot-autopilot"
author: "Mark Smith"
publisher: "nz365guy.com"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-09
tags: [实测评测, 安全, 记忆与上下文]
products: [microsoft-autopilot]
dateNote: "JSON-LD 的 datePublished 与 dateModified 均为 2026-12-09T00:00:00+13:00（新西兰时间）；按网站所标日期记 2026-12-09"
---

{{< source-info >}}

**收录说明**：本轮检索新发现；作者 Mark Smith 为 Microsoft Copilot MVP，系前一篇上手记的续篇。直接下载全文，依据 extract.py 抽取并对照原页核对；删去页首作者信息、分类标签、标题卡、截断的导语，以及文末作者卡片、评论区与相关文章；9 张核查过程截图已本地化至 images/。文中提到的 workspace-export 工具地址为 GitHub 微软 autopilot-resources 仓库，原文如此。

**内容摘要**：作者在 2026 年 12 月 8 日开通 Autopilot（命名为 Ray）当天，追查它背后的构成：向主聊天问及 OpenClaw 的 SOUL.md 等配置文件，Ray 无法确认内部文件名；改在右侧「Manage Ray」面板的新对话中提问，得到 12 个文件的清单。清单包括 SOUL.md、AGENTS.md、USER.md、MEMORY.md、IDENTITY.md、TOOLS.md、HEARTBEAT.md 等，作者在面板中让 Ray 读出 USER.md，活动行显示路径为 ~/.openclaw/workspace/USER.md；他写入自己的出生日期后，换新对话读回确认已保存，但也说明尚未直接打开文件核实。Entra 中 Ray 有用户账号（无密码，重置密码按钮灰化）与智能体身份，显示所有者与赞助者均为作者、蓝图为 Project Lobster Blueprint、权限与角色均为 0；作者提醒「全部用户」条件访问策略不覆盖智能体账号，须单独覆盖。Microsoft 365 管理中心里 Ray 不在「全部智能体」中，而在 Autopilot（Frontier）→ 实例页，显示 0 风险、4 个会话；Purview 新版 AI 可观测页面统计租户有 517 个云端智能体，但搜不到 Ray，作者援引官方已知限制说明 eDiscovery、保留与法律保留不覆盖 Autopilot 对话。存储方面，Ray 的记忆与会话在作者 OneDrive 的 Documents/Copilot/lobster.repo 文件中，Windows 下显示为 0 字节，作者提醒不要删除、移动或重命名；微软另有 workspace-export 工具可导出可读副本，作者尚未运行。

**保留理由**：微软员工之外首篇对 Autopilot 内部构成的动手调查，首次揭示产品内仍保留 OpenClaw 工作区文件结构、管理中心实例页与 Purview 不可见等已收官方文档未披露的细节，并给出可复现的核查方法。

---

我的 Copilot Autopilot 说不出自己有哪些文件。它的侧栏列出了 12 个

我问我的 Copilot Autopilot——Ray——它有没有人格文件（personality file）。Ray 无法确认。

于是我就在同一个页面右侧的面板里，和 Ray 开了第二个聊天。那个聊天列出了 12 个文件。

我在 12 月 8 日[把 Ray 设置好了](https://nz365guy.com/blog/set-up-copilot-autopilot)。同一天，我就去查它背后是什么：决定它行为的那些文件、它的账号、它的存储，以及管理员能看到什么。

## Ray 的指令

我希望 Ray 是一个主动的得力助手，同时也能把细节打理得井井有条。

当我有一个决定要做时，我希望 Ray 先研究各种选项，再带着建议回来。我不想在它问我之前，还得先告诉它去查清楚它能查到什么。

这些指令要放在哪里？

在 Autopilot [所基于的](https://openclaw.ai/blog/microsoft-autopilot-openclaw/) OpenClaw 里，我知道答案。一个 OpenClaw 智能体读取一组纯文本文件，这些文件说明它是谁、它如何工作、它为谁工作。改这些文件，就是改这个智能体。

我想知道 Ray 是不是也有同样的文件。

## Ray 的回答

我在主聊天里输入「do you have a SOUL.md」（译注：意为「你有 SOUL.md 吗」）。那是 OpenClaw 的人格文件。

Ray 说它的人格与语气可以自定义，它也可以保存关于它该如何表现的指引。但它无法确认其内部文件的名称。

接着我转到右侧的面板，它在我这里叫 **Manage Ray**，在你那里会是你 Autopilot 的名字。我选择 **New chat（新建聊天）**，然后要求列出它实际能打开的文件。

![在 Copilot 中打开的 Ray。主聊天里，Ray 说它无法确认内部配置文件的名称。右侧面板里，另一个聊天确认存在 12 个文件，并开始列出它们。](images/img-01-ffcef0.webp)

我回到主聊天又问了一次。Ray 说它无法给我它的指令文件清单、这些文件在哪里，以及它们如何加载。

我在面板里又开了一个新聊天。它再次列出了同样的七个核心文件。

我不知道为什么回答会不一样。这两个聊天可能拥有不同的工具或不同的指令，而屏幕上没有任何说明。如果你的 Autopilot 告诉你它做不到某件事，就在面板里开一个新聊天再问一次。

## 这些文件

![Ray 在面板里的回答。一张表格把 SOUL.md、AGENTS.md、USER.md、IDENTITY.md、MEMORY.md、TOOLS.md 和 HEARTBEAT.md 列为存在，把 BOOTSTRAP.md 列为不存在。](images/img-02-c749af.webp)

[OpenClaw](https://docs.openclaw.ai/concepts/agent-workspace) 是这样使用其中几个主要文件的：

| 文件 | OpenClaw 在里面存什么 | OpenClaw 何时加载它 |
| --- | --- | --- |
| `SOUL.md` | 人格、语气与边界 | 每个会话 |
| `AGENTS.md` | 操作指令 | 每个会话 |
| `USER.md` | 你是谁，你喜欢怎样工作 | 每个会话 |
| `MEMORY.md` | 长期记忆 | 仅主私聊会话 |

Ray 还列出了 `IDENTITY.md`、`TOOLS.md`、`HEARTBEAT.md`、一份入门简报、一份人物索引、两条每日笔记，以及回收站里一个旧的设置文件。

其中一条每日笔记的日期是 12 月 7 日，也就是我设置 Ray 的前一天。Ray 的账号创建于新西兰时间 12 月 8 日上午 7:39，而当时协调世界时（Coordinated Universal Time）还是 12 月 7 日。我猜 Ray 的日记是按那个时钟走的。

我还不能说微软加载这些文件的方式和 OpenClaw 一样。Ray 在这一点上也很坦率。它告诉我 `MEMORY.md` 里写着自己是在「每个主会话开始时」加载的，随后又说它并未核实这一点。

![Ray 对自己能核实什么的解释。它在这次检查期间读过这些文件，MEMORY.md 说自己是在每个主会话开始时加载的，而 Ray 并未独立核实这个时间。](images/img-03-8c1ef6.webp)

想看自己的，就在面板里开一个新聊天，粘贴下面这段。它会告诉你的 Autopilot 不要改动任何东西：

输出

```
List the personality, operating-instruction and user-context files you can actually access in your workspace. For each, say what you checked and what you can verify about when it is loaded. Do not create, edit or delete files. Distinguish what you observed from what you cannot verify.
```

## 修改一个文件

我请面板里的聊天给我看 `USER.md`。活动行显示 `Read ~/.openclaw/workspace/USER.md`。那是 OpenClaw 的文件夹，就叫这个名字，出现在 Microsoft Copilot 里面。

文件里没有我的出生日期。我把它给了 Ray，并要求加进去。Ray 说它加了一行，其余部分没动。

然后我在面板里开了一个新聊天，让它读这个文件。日期在里面。

所以一个聊天可以保存东西，另一个聊天可以读回来。我目前仍然只能采信 Ray 的说法，因为我没有自己打开过这些文件。

一条保存下来的指令，在 Ray 照着做之前也没什么用。我打算这样测试，你也可以照做：

1. 在面板里，要求保存一条指令。我的是「When you need a decision from me, research the options first and give me a recommendation.」（译注：意为「当你需要我做决定时，先研究各种选项，然后给我一个建议。」）
2. 在面板里开一个新聊天，让它一字不差地把保存的指令给你看。
3. 回到主聊天，拿一个真实的决定去问它。不要提那条指令。
4. 看下一次运行的例程（routine），看它在那里是否照做。

还有一种办法可以查看你的 Autopilot 记住了你什么。在面板里，依次进入 **Settings（设置）**、**Memory（记忆）**，然后打开[查看 Ray 知道什么](https://learn.microsoft.com/en-us/copilot/autopilot/memory)，把 Ray 换成你的 Autopilot 的名字。你可以在那里更正或删除内容。

## Microsoft Entra 中的 Ray

Microsoft Entra 是组织管理其账号与登录的地方。Ray 在那里有一个用户账号和一个智能体身份（agent identity）。

这个用户账号用的是设置过程中给 Ray 的电子邮件地址。重置密码是灰的，因为智能体的账号[没有密码](https://learn.microsoft.com/en-us/entra/agent-id/agent-users)。

![Ray 在 Microsoft Entra 管理中心里的用户账号。它被标为「智能体的用户账号」，状态为已启用，「重置密码」按钮是灰的。](images/img-04-c104eb.webp)

智能体身份与该账号关联。我是它的所有者和赞助者。它是由一个叫 Project Lobster Blueprint 的东西创建的。

![Ray 在 Microsoft Entra 里的智能体身份。它是活动的，Mark Smith 是赞助者和所有者，蓝图是 Project Lobster Blueprint，显示 0 项权限和 0 个 Entra 角色。](images/img-05-80a6e3.webp)

它显示 0 项权限和 0 个角色。不要把这理解为没有访问权。Ray 也可以[代表我](https://learn.microsoft.com/en-us/copilot/autopilot/faq)工作，用我对自己邮件、日历和文件的访问权。

如果你负责条件访问（Conditional Access），也就是规定谁能以何种方式登录的那些规则，那就在打开 Autopilot 之前先检查它们。针对「All users（所有用户）」的策略[并不包括](https://learn.microsoft.com/en-us/copilot/autopilot/admin-configure)智能体账号。你必须显式地覆盖它们。

## Microsoft 365 管理中心里的 Ray

我依次进入 **Agents（智能体）**、**All agents（全部智能体）**，搜索 Ray。没有结果。

Ray 在下一层。打开 **Autopilot (Frontier)**，选择 **Instances（实例）**。它就在那里，所有者是我，四个会话，零风险。

![Microsoft 365 管理中心里 Autopilot (Frontier) 的「实例」选项卡。Ray 被列为可用，0 风险，4 个会话，Mark Smith 为所有者。](images/img-06-b66128.webp)

接着我试了 **Data & tools（数据与工具）**，想看看 Ray 用什么、把东西存在哪里。里面是空的。

![Autopilot (Frontier) 的「数据与工具」选项卡。只有一条提示：「此产品的信息尚未在注册表中提供。」](images/img-07-12e3eb.webp)

## Ray 的存储

Ray 的账号[有自己的 OneDrive](https://learn.microsoft.com/en-us/copilot/autopilot/known-issues)。我在 SharePoint 管理中心的活动站点里搜了 Ray 的名字和电子邮件地址，没有匹配项。我还没找到它。

Ray 的记忆与会话在我的 OneDrive 里，在一个名为 [lobster.repo](https://learn.microsoft.com/en-us/copilot/autopilot/memory) 的文件中。我在这里找到了它：

输出

```
Documents/Copilot/lobster.repo
```

Windows 把它显示为零字节，所以看起来像是垃圾文件。别管它。不要删除、移动或重命名它。

微软有一个面向 Windows 的[导出工具](https://github.com/microsoft/autopilot-resources/blob/main/workspace-export/README.md)，可以下载其中内容的一份可读副本，连同完整的历史记录。我还没运行过它。

## Microsoft Purview 中的 Ray

Microsoft Purview 是组织照管数据安全与合规的地方。我打开了经典版的「面向 AI 的数据安全态势管理（Data Security Posture Management for AI）」。

顶部的通知说它将于 2026 年 11 月 30 日退役。当时是 12 月 8 日，它打开得很正常。

![Microsoft Purview 里经典版的「面向 AI 的数据安全态势管理」页面，带有一条它将于 2026 年 11 月 30 日退役的通知。](images/img-08-09f778.webp)

在迁到新版本之前，请读一读那条通知。我这里的通知说，这次迁移会开启数据丢失防护（data loss prevention）与内部风险管理（Insider Risk Management）分析。

新版本在我的租户里数出 517 个云端智能体。我在里面搜索 Ray，什么也没搜到。

![Microsoft Purview 里的 AI 可观测性页面。它数出 517 个云端智能体，在「名称」筛选器里搜索 Ray 没有匹配项。](images/img-09-9c91bb.webp)

Autopilot 仍处于预览阶段。如果你负责合规，这些是[当前的限制](https://learn.microsoft.com/en-us/copilot/autopilot/admin-configure)：

- Autopilot 不会出现在「面向 AI 的数据安全态势管理」或「活动浏览器（Activity explorer）」中。
- eDiscovery、保留（retention）与法律保留（legal hold）不覆盖 Autopilot 的对话。
- Autopilot 的活动在统一审计日志（unified audit log）里。当它代表你读取一个文件或一封邮件时，这条记录记在你的账号下，没有智能体标识符。

如果你组织里有人正处于法律保留之下，在给他一个 Autopilot 之前要好好想一想。

## Ray 的下一步

我打算走一遍 20 个问题的访谈。答案会成为 Ray 的人格、它的操作指令，以及一段关于我是谁、我如何工作的简短说明。

我的品牌声音会单独放进去，作为 Ray 替我写作时使用的一项[技能（skill）](https://learn.microsoft.com/en-us/copilot/autopilot/plugins)。

然后我会运行导出，拿文件与 Ray 告诉我的内容对照。
