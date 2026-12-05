---
title: "Microsoft Autopilot：隐私"
linkTitle: "隐私"
weight: 90
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-04
description: >
  截至 2026-12-04 收集的资料，Autopilot 只用于工作账户，默认由 OpenAI 作为微软子处理方处理提示词和数据，管理员须自行确认数据驻留与 EU Data Boundary，不符就关掉 OpenAI。记忆与会话存在用户 OneDrive，受租户已有的 OneDrive 驻留与 DLP 策略约束，本版本不能关闭；eDiscovery、保留、法律保留不覆盖 Autopilot 对话（12-03 已知问题页再次列出）。官方称不用于训练基础模型；Purview 即将让获特别授权的管理员看到智能体的互动文本。初期只在美国开放。
---

## 概要

- 适用范围：只支持组织的 Microsoft 365 工作或学校账户，不支持个人 Microsoft 账户；初期只向美国符合条件的客户开放，美国以外的租户即使完成激活也用不了。
- 默认开启 OpenAI 时，提示词和相关数据由 OpenAI 作为微软子处理方处理，处理位置和承诺可能与 Azure OpenAI 不同；官方要求管理员确认数据驻留与 EU Data Boundary，不符就关掉 OpenAI，改用 Azure OpenAI 的 GPT-5.6 Sol。
- 存放：记忆与会话存在用户 OneDrive 的 lobster.repo；BRK212 称组织对 OneDrive 的地理位置与 DLP 策略同样适用于为智能体创建的内容。
- 训练：应用卡转述 Microsoft Copilot 隐私指南，通过 Microsoft 365 服务访问的数据不用于训练基础模型。
- 合规缺口：记忆不能关闭；eDiscovery、保留、法律保留不覆盖 Autopilot 对话；管理员能导出用户数据，不能代用户删除。
- 管理员可见度在扩大：Purview 的 AI 活动视图可按智能体查看互动，输入与回应的文本「即将推出」，需特别授权。
- 他人信息：共享对话中 Autopilot 只用该会议、频道或群聊的上下文，官方称这能防止私人信息流入多人对话；首次设置读过去 30 天的内容，其中包括同事的信息，官方没有专门说明。

## 数据经 OpenAI 处理

管理员文档写明，开启 OpenAI 时 Autopilot 的提示词和相关数据由作为微软子处理方的 OpenAI 处理，处理位置与适用承诺可能与 Azure OpenAI 托管的模型不同；「请确认该提供方的处理符合你的数据驻留和欧盟数据边界」要求，不符合就在 Microsoft 365 管理中心 Copilot > 设置 >「作为 Microsoft 子处理方运营的 AI 提供方」中关闭 OpenAI，之后自动改用 Azure OpenAI 托管的 GPT-5.6 Sol（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})，见[模型]({{< relref "/docs/microsoft-autopilot/analysis/models" >}})）。应用卡说法一致（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。CIAOPS 的启用指南照此提醒全面铺开前核对（[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})）；Kesslernity 建议把这类硬约束「在试点之前从你的客户团队那里拿到书面答复，而不是从设置页面获取」（[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})）。

Edge 模式下，读到的页面内容送到云端模型处理，密码和 cookie 留在 Edge（[Edge 浏览器]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-edge" >}})）。

训练方面，应用卡转述 Microsoft Copilot 隐私指南：通过 Microsoft 365 服务访问的提示词、响应和组织数据不会被用于训练基础模型，并要求结合所启用模型的条款核对（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）。FAQ 在训练问题上只指向应用卡（[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})）。

早期的 Scout 桌面版走另一条路径：据 dSebastien 转引 Scout 的 Responsible AI FAQ，模型调用经 GitHub Copilot 时，数据驻留、保留、敏感度标签执行、eDiscovery「不适用于这部分处理」，管理员开启前须签声明；作者 11-04 时称 Autopilot 对应的驻留与保留条款「目前都还没有文档」（[dSebastien]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot" >}})）。11-17 之后的 Learn 文档补上了上面的 OpenAI 子处理说明。

推断：默认路径把数据交给 OpenAI 子处理，对数据驻留敏感的组织需要主动关掉 OpenAI；官方没有给出两种路径的具体差异，判断成本落在管理员身上。初期只对美国客户开放，这一问题在美国以外开放前可能不突出。

## 只在美国、只用工作账户

入门页写明需要组织关联的 Microsoft 365 工作或学校账户，「不支持个人 Microsoft 帐户」（[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})）。12-03 的已知问题页称初期仅向美国符合条件的客户提供、针对英语优化；租户位于美国以外时，用户看到「Autopilot 即将推出」，若管理员仍完成了激活步骤，用户可能看到「我们目前无法确认你的 Autopilot」——「即使管理中心的某些步骤看起来可以生效」（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。

## 存放、删除与导出

| 数据 | 位置与处理 | 来源 |
| --- | --- | --- |
| 记忆、会话 | 用户 OneDrive 中的 lobster.repo（Git 仓库，含历史） | [Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}}) |
| 交付物、个人工作 | 用户 OneDrive；任务临时文件完成后不保留 | [Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}}) |
| 用户导出 | JSON 存到 OneDrive，或用脚本下载完整副本；导出是快照，可能不带敏感度标签 | [Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}}) |
| 管理员导出 | 为已批准的合规或隐私请求导出用户 lobster.repo；用管理员自己的账户临时获取访问并记入审计日志，脚本「绝不会使用用户的凭据」 | [管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}}) |

BRK212 称记忆经 Work IQ 存在 OneDrive，「如果你的公司对 OneDrive 有策略，比如在世界各地地理上存放在哪里、你的数据丢失防护策略，它们对为这个智能体创建的内容同样适用」（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。

删除的口径（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})）：

- 删除会话后底层记录保留，直到用户让 Autopilot 永久删除。
- 报告「已移除」不证明受保留策略管理的记录、备份或所有副本都已抹除；正式的访问、保留、删除答复须走组织的数据管理流程。
- 管理员不能代用户删除；批量删除、离职用户删除和经核验的删除要联系微软支持。Holger Imbery 据此建议提前规划所有者离职时记忆与未完成任务的去向（[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。

## 合规覆盖的缺口

消息中心通告列出：记忆始终开启，Microsoft 365 Copilot 的个性化设置不适用；「Autopilot 对话尚未纳入 eDiscovery、保留或法律保留的覆盖范围」（[消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})）。12-03 的已知问题页把「记忆无法关闭」和「eDiscovery、保留与法律保留尚不覆盖 Autopilot 对话」都列为当前限制，截至 12-04 收集的资料，这一缺口没有变化（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。带标签的邮件和文件不被排除在可读范围外，新文件可能不继承标签；提示词 DLP 在预览期受限（[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})）。CuttingEdge DevOps 转引微软文章称 Frontier 预览不在 HIPAA 业务伙伴协议覆盖范围内，作者认为 GA 前不宜处理患者数据（[启用前核查]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-autopilot-what-to-check-first" >}})）。安全侧的对应内容见[安全]({{< relref "/docs/microsoft-autopilot/analysis/security" >}})。

## 管理员能看到什么

BRK212 演示 Purview 的 AI 活动视图：可看到某个智能体在 Copilot、Teams 和网页上的全部互动及活动详情；「即将推出的是，你将能够看到实际的互动文本，比如输入了什么、回应是什么」，但「你确实需要获得特别授权才能看到这种程度的细节」（[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})）。审计日志的拆分（代表所有者的读取记在所有者名下）见[安全]({{< relref "/docs/microsoft-autopilot/analysis/security" >}})。

推断：互动文本一旦可见，用户与自己 Autopilot 的私人对话在授权管理员面前不再是不透明的；资料没有说明用户会不会得到提示。

## 他人的信息

Inside Track 称在共享对话中，Autopilot 只使用该会议、频道或群聊的上下文和范围更窄的一组工具，「这种区隔有助于防止私人信息流入多人对话」（[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})）。12-03 的已知问题页同时说明群组场景尚未完全支持（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。Teams 群聊里 Autopilot 发的消息所有人可见，审批卡把外部收件人标为「外部」（[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})、[Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}})）。

首次设置读取过去 30 天用户可访问的邮件、会议、聊天和文件（[Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})），其中自然包括同事发来的内容；资料没有讨论对同事或外部联系人信息的专门处理。发布前的官方对谈已点出难点：「如果我把我的智能体派给你，它不应该告诉你关于我的一切」（[OpenClaw 进入企业]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-openclaw-goes-enterprise-scout" >}})）。Imbery 建议告诉 Autopilot 将要联系的同事和供应商，让他们知道消息来自智能体（[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})）。

## 资料缺口

- OpenAI 子处理时的数据保存期限、处理地点；与 Azure OpenAI 承诺的具体差异。
- 美国以外地区的开放计划与数据驻留说明。
- eDiscovery、保留、法律保留覆盖 Autopilot 的时间表；GA 时是否纳入 HIPAA BAA。
- Purview 互动文本可见后，用户是否被告知、授权条件是什么。
- 30 天初始熟悉中同事和外部联系人信息的处理。

## 主要资料

- 官方：[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})（OpenAI 子处理、EU Data Boundary、训练、管理员导出）；[Autopilot 记忆]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-memory" >}})（存放与删除）；[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})（地区、记忆、合规缺口）；[Ignite 专场：信任 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-18-trusting-autopilot-at-scale" >}})（OneDrive 策略适用、Purview 互动视图）；[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})（共享对话的区隔）；[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})（不支持个人账户）；[消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})；[Edge 浏览器]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-edge" >}})、[Autopilot 场景]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-scenarios" >}})、[Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})；[OpenClaw 进入企业]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-openclaw-goes-enterprise-scout" >}})。
- 社区：[dSebastien]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot" >}})（Scout 的 GitHub 路径）；[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})、[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})（数据驻留核对）；[启用前核查]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-autopilot-what-to-check-first" >}})（HIPAA）；[把 Autopilot 当新员工]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-26-autopilot-identity-manager-new-hire" >}})（离职与告知他人）。
