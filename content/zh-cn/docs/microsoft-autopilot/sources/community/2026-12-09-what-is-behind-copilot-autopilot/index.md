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
translation: 待翻译
collectedAt: 2026-12-09
tags: [实测评测, 安全, 记忆与上下文]
products: [microsoft-autopilot]
dateNote: "JSON-LD 的 datePublished 与 dateModified 均为 2026-12-09T00:00:00+13:00（新西兰时间）；按网站所标日期记 2026-12-09"
---

{{< source-info >}}

**收录说明**：本轮检索新发现；作者 Mark Smith 为 Microsoft Copilot MVP，系前一篇上手记的续篇。直接下载全文，依据 extract.py 抽取并对照原页核对；删去页首作者信息、分类标签、标题卡、截断的导语，以及文末作者卡片、评论区与相关文章；9 张核查过程截图已本地化至 images/。文中提到的 workspace-export 工具地址为 GitHub 微软 autopilot-resources 仓库，原文如此。

**内容摘要**：作者在 2026 年 12 月 8 日开通 Autopilot（命名为 Ray）当天，追查它背后的构成：向主聊天问及 OpenClaw 的 SOUL.md 等配置文件，Ray 无法确认内部文件名；改在右侧「Manage Ray」面板的新对话中提问，得到 12 个文件的清单。清单包括 SOUL.md、AGENTS.md、USER.md、MEMORY.md、IDENTITY.md、TOOLS.md、HEARTBEAT.md 等，作者在面板中让 Ray 读出 USER.md，活动行显示路径为 ~/.openclaw/workspace/USER.md；他写入自己的出生日期后，换新对话读回确认已保存，但也说明尚未直接打开文件核实。Entra 中 Ray 有用户账号（无密码，重置密码按钮灰化）与智能体身份，显示所有者与赞助者均为作者、蓝图为 Project Lobster Blueprint、权限与角色均为 0；作者提醒「全部用户」条件访问策略不覆盖智能体账号，须单独覆盖。Microsoft 365 管理中心里 Ray 不在「全部智能体」中，而在 Autopilot（Frontier）→ 实例页，显示 0 风险、4 个会话；Purview 新版 AI 可观测页面统计租户有 517 个云端智能体，但搜不到 Ray，作者援引官方已知限制说明 eDiscovery、保留与法律保留不覆盖 Autopilot 对话。存储方面，Ray 的记忆与会话在作者 OneDrive 的 Documents/Copilot/lobster.repo 文件中，Windows 下显示为 0 字节，作者提醒不要删除、移动或重命名；微软另有 workspace-export 工具可导出可读副本，作者尚未运行。

**保留理由**：微软员工之外首篇对 Autopilot 内部构成的动手调查，首次揭示产品内仍保留 OpenClaw 工作区文件结构、管理中心实例页与 Purview 不可见等已收官方文档未披露的细节，并给出可复现的核查方法。
