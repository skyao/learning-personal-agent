---
title: "Copilot Autopilot 首发就该有浏览器，我的至今打不开网页"
linkTitle: "Autopilot 浏览器打不开"
date: 2026-12-11
originalTitle: "Copilot Autopilot should have had a browser on day one. Mine still cannot open a web page"
sourceUrl: "https://nz365guy.com/blog/copilot-autopilot-browser-access"
author: "Mark Smith"
publisher: "nz365guy.com"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
tags: [实测评测, 运行环境, 持续执行]
products: [microsoft-autopilot]
dateNote: "作者 Mark Smith 在新西兰，页面标 11 December 2026，JSON-LD 的 datePublished 为 2026-12-11T00:00:00+13:00（新西兰时间）；按网站所标日期记 2026-12-11，收集日期为美东 2026-12-10"
---

{{< source-info >}}

**收录说明**：作者 Mark Smith 为 Microsoft Copilot MVP，在新西兰；直接下载全文，依据 extract.py 抽取并对照原页核对；删去页首作者信息、分类标签、标题卡、截断的导语与 Share，以及文末作者卡片、评论区与相关文章；5 张截图已本地化至 images/；原文存档于 original.md，待翻译。

**内容摘要**：作者让自己的 Copilot Autopilot（Ray）用 Edge 打开 example.com 并报出页面标题与第一句，Ray 做不到，而同一 Edge 窗口、同一工作账号、相隔一分钟，Copilot Cowork 六秒就打开并给出答案；两处设置均已开启（Microsoft 365 管理中心「Browser use in Microsoft Copilot」对全部用户开启、Edge「Allow Copilot to use your Edge browser」在工作配置文件中开启），Edge 与 Copilot 同账号登录、Edge 为最新版、Ray 有支出策略。12 月 8 日首次问 Ray 即称无 Edge 连接，12 月 11 日并排复测 Cowork 工作区面板显示所用 Local browser 插件与已打开页面，Ray 搜索本地浏览器工具后回报被阻断（截图原文「Blocked: no Edge connection is available to me in this chat. Title and first sentence unverified. Nothing was opened, signed into or submitted.」），作者肯定它没有猜测内容、也没有改用其他方式抓取；作者又让 Cowork 去 cloverbase.com 找联系页列表单字段，Cowork 自行找到名为 Talk to us 的页面，列全 6 个字段的顺序、必填项与下拉框 3 个选项（含已选中的一项），对照线上页面核对无误且未按发送。作者判断 Autopilot 浏览器功能尚未推送到自己（官方称预览期间仍在滚动推出），并指出 12 月 10 日微软通知管理员 Cowork 浏览器使用将默认开启、Frontier 租户自 12 月 15 日起、其余自 1 月下旬起，该通知未提 Autopilot。作者列时间表对照：2025 年 8 月 Anthropic Claude for Chrome、2026 年 1 月 Claude Cowork 首发即可用浏览器、4 月 OpenAI Codex 内置浏览器与电脑操控、6 月微软 Copilot Cowork 在 Frontier 用本地 Edge、11 月 Copilot Autopilot 浏览器仍在滚动推出，并指出 Autopilot 基于 OpenClaw、OpenClaw 本有可开标签页读页点击输入的浏览器工具。作者还提醒开启后 Autopilot 只看该对话所用标签页、所读页面内容会送往云端模型、密码与 cookie 留在 Edge、付款改账号永久删除或向外部站点发送个人信息与消息前会先询问，且必须由用户本人在 Copilot 或 Teams 私聊中提出，routines（例行任务）不能用浏览器、无法按计划定时查门户，作者计划自 12 月 15 日起每天重试。

**保留理由**：同一租户、同一设置下 Cowork 与 Autopilot 浏览器能力的对照实测，证明差距不在管理员或 Edge 设置而在 Autopilot 侧推送进度，并记录 12 月 10 日管理员通知的时间表未覆盖 Autopilot、routines 不能用浏览器等已收资料未有的边界。

