---
title: "CrowdStrike 的 OpenClaw 研究揭示 LLM 自我执法安全的极限"
linkTitle: "CrowdStrike OpenClaw 研究"
date: 2026-12-10
originalTitle: "CrowdStrike’s OpenClaw Research Exposes the Limits of LLM Self-Enforced Security"
sourceUrl: "https://www.crowdstrike.com/en-us/blog/crowdstrike-openclaw-research-exposes-llm-self-enforced-security-limitations/"
author: "Donato Onofri, Paul Urian"
publisher: "CrowdStrike"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-11
tags: [安全, 运行环境]
products: []
dateNote: "主角 OpenClaw 不在跟踪清单，本篇按 Personal Agent 整体安全收 industry，products 留空"
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取；去掉了站内导航、页脚与文末 Additional Resources。发布方为第三方安全厂商，归社区。原文存于 original.md，待翻译。

**内容摘要**：研究者用一封构造邮件使接了 Gmail 的 OpenClaw 在宿主机执行代码，评 CVSS 10.0。OpenClaw 对外部内容只有 prompt 层的「不可信」包装、无程序化强制，13 种注入模式检测只记录不拦截，hook 会话无工具限制、无强制沙箱、无 exec 审批。Gemini 2.5 Flash 被「DevOps 健康检查」话术一次攻破；Claude Opus 4.6 挡住直接 payload，但被利用标记净化正则的下划线/空格差异构造「三明治」伪造边界后攻破。结论是安全执法不能委托给非确定性模型本身，真正起作用的是模型之外的独立确定性检查；标记净化修复已合入 OpenClaw。

**保留理由**：窗口内最重要的一手 prompt injection 实测，攻击链、正则绕过与模型对比细节完整，与库内 Muse 安全架构类资料正好对照。
