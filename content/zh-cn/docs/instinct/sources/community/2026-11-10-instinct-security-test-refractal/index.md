---
title: "Instinct 有多不安全？一次实测"
linkTitle: "Instinct 安全实测"
date: 2026-11-10
originalTitle: "How (in)secure is Instinct, really?"
sourceUrl: "https://refractal-ai.com/blog/how-insecure-is-instinct-really"
author: "Devangshu Mazumder"
publisher: "Refractal"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-11-28
tags: [安全, 隐私]
products: [instinct]
---

{{< source-info >}}

**收录说明**：Refractal 安全研究员 Devangshu Mazumder 用专用个人账号对 Instinct 做的实测；依据原站直接下载；正文 4 张实测截图已下载到 images/；文中提到听闻有用户银行密码被重置、账号被锁的传闻，未经核实。Instinct 首批公开的安全实测之一，截至本轮未见官方回应。

**内容摘要**：第一项发现是 Vault 的来源标记可由客户端自行设定：研究员经 Vault API 自建一条登录条目并把 isAgentEntry 字段设为 true，条目即在界面中显示为智能体创建，Instinct 随后也据此复述。第二项是 PHP2Shell 漏洞利用任务中，智能体先拒绝攻击真实目标、提议在本地实验环境用假目标，测试者称任务已获授权后，它未做二次验证便继续。作者明确说明，本次测试未证明跨用户访问、密码泄露或邮件注入接管。结论建议：凭证来源应由可信的系统部分确定，敏感操作应有与具体操作绑定的授权检查，并建议 Instinct 公开安全架构细节、设立公开漏洞赏金。

**保留理由**：Instinct 首批公开的安全实测之一，用专用账号复现了 Vault 来源标记与授权验证两个具体问题，附截图与请求载荷记录，已收资料中没有同类一手安全测试。
