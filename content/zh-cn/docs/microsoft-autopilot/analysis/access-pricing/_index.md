---
title: "Microsoft Autopilot：开放与价格"
linkTitle: "开放与价格"
weight: 100
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  截至 2026-12-04 的资料，Autopilot 以 Frontier 预览分阶段向美国部分合格客户推出（服务说明页所列公开预览日期为 2026-11-30），没有正式可用日期；需要 Microsoft 365 Copilot 许可证并启用按量计费。Copilot Credits 许可指南公布了收费结构：每个 Autopilot 每月固定 100 Copilot Credits，全部活动另按量计费，按量付费单价 0.01 美元/Credit；11 月版附的月用量估算（轻度 5,000–10,000 至重度 40,000 以上）在 12 月版中被删去。
---

## 概要

- 开放：2026-11-17 Ignite 起在 Frontier 分阶段推出，初期仅限美国部分合格客户、针对英语优化；服务说明页（12-01 修订）把 Autopilot 公开预览日期从 11-24 推到 11-30；没有 GA 日期。
- 前提：Microsoft 365 工作或学校账户、Microsoft 365 Copilot 许可证并启用消费计费、加入 Frontier、被含 Autopilot 的支出策略覆盖、管理员激活，12-03 起入门页另要求启用 OneDrive 创建（智能体身份所需）。
- 收费结构已公布：智能体账号、邮箱与 Exchange、OneDrive 工作区的持续访问，每个智能体每月固定 100 Copilot Credits；收发邮件、存储、保护措施和模型、上下文、运行时、工具用量全部另按量计费。按量付费单价 0.01 美元/Credit。
- 典型消耗仍不确定：11 月版许可指南给出每个 Autopilot 每月 5,000–10,000（轻度）、15,000–25,000（中度）、40,000 以上（重度）Credits 的规划估算，12 月版删去了这张表，只保留「仅为规划估算值」的说明。最终定价与打包方案官方仍称 GA 前公布。
- 官方口径不完全一致：Ignite 专场上 Shahine 称 Autopilot「不必在此之外再付月费」，服务说明页与许可指南则列有每月 100 Credits 的固定费。
- 用户一侧看不到余额，额度用完或不在支出策略内时 Autopilot 静默停止；有用户反映 token 消耗超出预期，需自建成本监控。
- 地区的口径与实际不完全一致：已知问题页写初期仅向美国合格客户提供，美国以外的租户即使激活也可能看到无法确认的提示；但新西兰一位 MVP 的租户 12-08 已经用上（[认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}})）。12-12 已知问题页新增一条前提：管理员账号自己也要加入 Frontier，否则在支出策略里看不到 Autopilot 复选框（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。

## 开放范围与节奏

| 日期 | 状态 | 资料 |
| --- | --- | --- |
| 2026-06-02 | 前身 Scout 以早期实验版向 Frontier 组织和一批私有预览客户提供 | [Scout 发布稿]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-introducing-microsoft-scout" >}})、[消息中心 MC1332811]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-mc1332811-introducing-scout" >}}) |
| 2026-09-25 | 更名 Autopilot；MC1479273 称 9 月 30 日扩大私有预览、Scout 桌面应用同日进入维护模式，目标年底前广泛可用 | [新版 Copilot 与 Autopilot 发布]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-new-copilot-home-code-autopilot" >}})、[消息中心 MC1479273]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-scout-desktop-maintenance-mode" >}}) |
| 2026-09-25 | Fortune：Autopilot 进入「限制更多的用户测试阶段」，能否广泛推出取决于测试者评价 | [Fortune]({{< relref "/docs/microsoft-autopilot/sources/media/2026-09-25-fortune-copilot-super-app" >}}) |
| 2026-10-30 | 十月汇总：Autopilot 11 月向 Frontier 推出 | [Copilot 十月新功能]({{< relref "/docs/microsoft-autopilot/sources/official/2026-10-30-whats-new-copilot-october-2026" >}}) |
| 2026-11-17 | Ignite：在 Frontier 分阶段推出，租户启用前给管理员 24 小时通知；无 GA 日期 | [消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})、[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})、[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}}) |
| 2026-11-28 | 产品页：经 Frontier 向拥有 Microsoft Copilot、Agent 365 和按用量计费策略的客户推出；最终定价 GA 前公布 | [Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}}) |
| 2026-12-01 | 服务说明页修订：Autopilot 公开预览日期由 11-24 改为 11-30，「仅面向 Frontier 客户」 | [智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}}) |
| 2026-12-03 | 已知问题页：初期仅向美国符合条件的客户提供，针对英语优化 | [文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}}) |
| 2026-12-08 | 新西兰一位 MVP 的租户拿到 Autopilot；作者 12-06 还写新西兰多数人用不上 | [认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}}) |
| 2026-12-10 | 台湾的一篇横评核对：台湾尚未开放，仅限美国 Frontier 计划企业 | [个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}}) |
| 2026-12-12 | 已知问题页更新：管理员账号须加入 Frontier，才能在支出策略配置中看到 Autopilot；成员资格更新后可能需要几个小时同步 | [文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}}) |

服务说明页把 Autopilot 公开预览列为 2026-11-30，Sales Development Agent、Service Agent 与 Copilot Studio 智能体为 12-03，消费计费自可用之日起；该页的资料页收录说明记载，此前版本写的是 11-24 与 12-01（[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})）。可用性初期限于美国部分符合条件的 Frontier 客户，新 Frontier 租户陆续推出（[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。管理员文档提醒「仅加入 Frontier 并不会启用每一项预览功能」，预览功能可能不会正式发布（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})）；社区作者转述 Learn 称某些 Frontier 体验可能只以付费方式提供（[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})、[启用前核查]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-autopilot-what-to-check-first" >}})）。

租户是否已启用，已知问题页给出的判定是：管理中心同时出现「Copilot > Autopilot」页和支出策略中的 Autopilot 选项；已启用的租户会收到消息中心帖 MC1557732（后续阶段用不同编号），但部分早期访问租户收不到，「请以管理中心的检查为准」；只在 Agents 页看到「Autopilot (Frontier)」不代表已启用（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。

TestingCatalog 转述 Shahine 称当天以公开预览发布（[TestingCatalog 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-testingcatalog-autopilot-launch" >}})）。UC Today 11-18 称 Autopilot 没有 GA 日期、没有公布价格，并称微软未说明是否需要 Microsoft 365 Copilot 许可证或消耗 Copilot Credits（[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})），这与同期的 Learn 要求页不符。微软内部的试点是自愿参加，据 Inside Track，「需求已经超过了可提供的名额」（[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})）。

## 前提与激活

| 层面 | 要求 | 来源 |
| --- | --- | --- |
| 账户 | Microsoft 365 工作或学校账户，不支持个人账户 | [Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}}) |
| 许可证 | Microsoft 365 Copilot 许可证，并开启消费计费；服务说明页写明要求落在负责该 Autopilot 的「责任用户」身上 | [Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})、[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}}) |
| 计划 | 加入 Frontier 预览并接受预览条款；Frontier 要求租户至少持有一个 Microsoft 365 Copilot 或 E7 许可证 | [管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}}) |
| 计费 | 被含 Autopilot 的支出策略覆盖 | [管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}}) |
| OneDrive | 启用 OneDrive 创建，Autopilot 的智能体身份需要它（入门页 12-03 新增） | [Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})、[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}}) |
| 安全能力 | Entra Agent ID、MXC（Intune Plan 1 或 E3）、审计日志为必需，见[安全]({{< relref "/docs/microsoft-autopilot/analysis/security" >}}) | [Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})、[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}}) |
| Agent 365 | 产品页与 WindowsForum 列为前提；要求页、服务说明页、许可指南的前提中没有它，许可指南把「Agent 365 付费许可证」列为高度推荐 | [Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})、[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})、[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})、[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})、[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}}) |

服务说明页还强调 Microsoft 365 Resources for Agents「不是用户许可证」，每个受支持的智能体实例自动获得资源配置，费用走 Copilot Credits（[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})）。

管理员激活分三步，「每一步都是必需的」：在管理中心 Copilot > 设置 > Copilot Frontier 中给用户开访问；在成本管理中建含 Autopilot 的支出策略；在 Agents > All agents 中用激活向导启用 Autopilot (Frontier)，向导依次为选择用户、支出策略、安全策略、接受权限、记忆与个性化、查看并激活（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})）。Mechanics 演示中，管理中心 Copilot 下的 Autopilot 页负责设置（需启用按用量计费）、入门引导和待处理的访问请求（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）。用户随后在 Copilot 的 Home 中创建，每人一个（[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})、[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})）。

已知问题页补充了几处卡点：用户须同时在激活组和含 Autopilot 的支出策略中，否则看到「你无权访问 Autopilot」，可选「请求访问权限」；激活和加入策略后「变更可能需要一两天才能生效」；激活向导在支出策略一步「下一步」始终不可用时，须由全局管理员完成，向导可能新建一个支出策略（[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。社区作者转述 Learn：Frontier 的变更最长可能三小时生效，统一的「发布首选项」页从 2026 年 11 月中旬逐步推出（[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})、[启用前核查]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-autopilot-what-to-check-first" >}})）。CIAOPS 作者称激活所需的确切管理员角色未能核实（[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})）。

## 收费结构：固定费加按量

许可指南（11 月新增 Autopilot 一节，12 月版仍保留）与服务说明页给出相同的结构（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})、[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})）：

| 项目 | 计费方式 |
| --- | --- |
| 智能体账号、邮箱地址、对 Exchange 与 OneDrive 工作区的持续访问 | 每个智能体每月固定 100 Copilot Credits |
| 智能体独立 Microsoft 365 资源的使用（收发邮件、长期存储工作成果） | 按量 |
| 智能体持续使用 Exchange、OneDrive 工作区所适用的保护措施 | 按量 |
| 模型、上下文、运行时、工具用量 | 按量 |

许可指南列出的按量付费单价为「$0.01/Copilot Credit」，Credits 在租户级汇集，计费月末结算；另有 AI Flex Plan（1 年或 3 年金额承诺）和为期一年的 Copilot Credit 预购计划（P3），P3 未用完的 Credits 过期，分级折扣「自 2027 年 1 月 1 日起」不再适用（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。指南称用量「取决于其使用方式，而非使用者」，由工作复杂度、运行频率、参考的信息量、采取的操作数量决定（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。同一「100 Credits/智能体/月 + 按量」结构也用于 12 月版新增的 Sales Development Agent 与 Service Agent（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。

推断：按 0.01 美元/Credit 计，每月 100 Credits 的固定费约合 1 美元，指南本身没有写这一换算；Autopilot 的成本主要取决于按量部分。

## 典型消耗：估算表出现后又被删去

11 月版许可指南给出每个 Autopilot 每月 Credits 的规划估算（按 20 个工作日，基于收件箱管理、承诺跟进、Teams 中指派的工作等早期用例）：轻度 5,000–10,000、中度 15,000–25,000、重度 40,000 以上。12 月版（PDF，元数据修改日期 2026-12-01）删去了这张表，正文只剩「仅为规划估算值；实际用量会有所不同」和「随着新功能的推出，我们将继续更新 Copilot Credit 范围」；以上差异见资料页收录说明（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。Kesslernity 作者在 11-18 引用了 11 月版的估算，并提醒商业论证建立在估算之上（[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})）。指南建议按用户规模、用量画像组合估算月度 Credits，再乘以适用单价（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。

推断：若按 11 月版估算和 0.01 美元单价，轻度约每月 50–100 美元、重度 400 美元以上；微软删去该表，说明这些数字尚不足以作为对外承诺。

## 「已公布」与「未公布」的并存

| 日期 | 说法 | 来源 |
| --- | --- | --- |
| 2026-11-17 | Shahine 答问：费用「全部包含在按量计费中」，不像给人那样为 M365 资源单独收许可费，「你不必在此之外再付月费」 | [Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}}) |
| 2026-11-18 | Ars Technica：按 Copilot Credits 计费，正式可用前「最终定价尚未公布」 | [Ars Technica 11-18]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-18-copilot-new-os-for-work" >}}) |
| 2026-11-18、21 | Kesslernity、Maxime Hiez 引 0.01 美元/Credit；Hiez 称「微软没有公布 Autopilot 专属价格」 | [Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})、[Autopilot 预览与治理缺口]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-21-copilot-autopilot-workspaces-frontier" >}}) |
| 2026-11-24 | CIAOPS 作者称在所读页面中没有找到已公布的每 Credit 单价 | [CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}}) |
| 2026-11-28 | 产品页：最终定价与打包方案在 GA 前公布 | [Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}}) |
| 2026-12-01 | 服务说明页、许可指南 12 月版：每月 100 Credits 固定费 + 按量，单价 0.01 美元 | [智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})、[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}}) |

Shahine 的「不再付月费」指没有单独的许可费，100 Credits 的固定费本身也是 Credits 计费，两种说法可以并存，但对买方而言措辞容易误解。许可指南写明 Frontier 计划的定价、业务模式、品牌、功能与可用性在 GA 前可随时变更（[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})）。

## 支出策略与用户侧

9 月的定价博文把 Copilot 分成两层：「日常 AI」由每用户月费的 USL 覆盖，「高级 AI」（Cowork、Code、Autopilot、前沿模型）按 Copilot Credits 计费，「UBB 建立在 USL 之上」（[Copilot 定价模式演进]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-copilot-pricing-model-evolution" >}})）；empowering.cloud 转述的 USL 标价为每用户每月 30 美元（[新 Copilot 详解]({{< relref "/docs/microsoft-autopilot/sources/community/2026-09-27-new-copilot-explained-empowering-cloud" >}})）。微软用插电式混合动力作比：USL 是电池，UBB 是油箱，部分能力「随着经济性允许再移入 USL」（[Copilot 定价模式演进]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-copilot-pricing-model-evolution" >}})）。企业客户的 UBB 在管理员创建支出策略前保持关闭（[Copilot 定价模式演进]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-copilot-pricing-model-evolution" >}})）；empowering.cloud 另据 Partner Center 公告称新购 Copilot Business 默认开启按量计费并带预设月度上限（[新 Copilot 详解]({{< relref "/docs/microsoft-autopilot/sources/community/2026-09-27-new-copilot-explained-empowering-cloud" >}})）。

支出策略在 Copilot > 成本管理 > 配置 > 支出策略中添加，范围为所有用户或指定组，勾选 Autopilot；可设每月限额、每用户限额或两者，加邮件提醒；付款方式为按用量付费的 Azure 订阅或预付 Copilot Credits；用户属于多项策略时以限额最高的为准（[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})）。empowering.cloud 提醒，支出策略的「自动应用新服务」默认开启，为 Cowork 建的策略会在 Autopilot 上线时自动把它纳入（[新 Copilot 详解]({{< relref "/docs/microsoft-autopilot/sources/community/2026-09-27-new-copilot-explained-empowering-cloud" >}})）。

用户一侧：使用页顶部有「Credits in use」指示器，但不显示已用或剩余数量；不在策略覆盖内或策略达上限时，Autopilot 不运行自动化、不响应新请求，也不解释原因，已知问题页把「额度用完时无应用内消息」列为限制（[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})）。管理员一侧，Mechanics 演示的 Autopilot Insights 与 Usage 显示采用率、组织支出、会话趋势、最常用工具和最常用的 AI 模型（[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})）。

成本的实际体验只有微软员工的一手记录：Inside Track 中 IT 经理 Desmond Lam 用了两个月后发现日常任务的 token 消耗「比他预想的多」，为此搭了一个监控支出、建议改用更便宜模型或降低运行频率的成本智能体，并称这是自己的疏忽而非平台意外（[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})）。社区作者建议启用前先设预算，试点时给每个用户刻意很小的预算，把触顶当作哪些例程昂贵的证据（[Autopilot 审批三档]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-21-copilot-autopilot-approval-model" >}})）。

## 2027 年 1 月起默认可见

消息中心 MC1546354（2026-11-09）宣布，Cowork、Code、Autopilot 等 UBB 入口将对有 Microsoft 365 Copilot 许可证的用户默认可见，没有适用支出策略的用户看到「Request access」或「Learn more」（[消息中心 MC1546354]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-09-mc1546354-ubb-discoverability" >}})）：

| 时间 | 变化 |
| --- | --- |
| 2026 年 11 月中旬 | 开放新管理设置「Access requests to usage-based billing experiences」 |
| 2026 年 12 月中旬 | 可加自定义指引 URL |
| 2027 年 1 月底 | 强制执行，退役旧设置；延期发布的客户为 2027 年 2 月底 |

通告写明「这一变更不会自动启用用量计费体验，也不会启动计费」（[消息中心 MC1546354]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-09-mc1546354-ubb-discoverability" >}})）。

## 早期 Scout 预览的计费

早期 Scout 桌面预览走另一套计费：令牌用量经 GitHub 账户计费，据 Semafor 从 GitHub Copilot 商业版（每席位每月 19 美元）和企业版（39 美元）的额度中扣除，访问还需 GitHub Copilot 席位与 Intune 策略（[Scout 管理员：访问概览]({{< relref "/docs/microsoft-autopilot/sources/official/2026-08-21-scout-admin-access-overview" >}})、[Semafor]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-03-semafor-scout-openclaw" >}})、[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})）。MC1479273 在 9 月仍把 GitHub Copilot 列为「AI 计费所需」（[消息中心 MC1479273]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-scout-desktop-maintenance-mode" >}})）。11 月起的 Autopilot 前提不再提 GitHub。

## 与消费级 Copilot 的区别

All Things Muse 的用量对照只涉及消费级 Microsoft 365 套餐：Copilot 没有消费级的定时智能体功能，Premium（19.99 美元/月起）用 Standard/More/Extensive 等标签而不是数字计量（[六款智能体用量上限对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})）。这与企业版 Autopilot 不是同一商品。dSebastien 称 Autopilot 是各家托管个人智能体中「唯一纯粹按用量计费的」（[dSebastien]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot" >}})）。

## 资料缺口

- 最终打包方案与 GA 时间；美国以外的开放计划；12 月版许可指南删去用量估算表的原因。
- 「不再付月费」与「每月 100 Credits 固定费」的官方统一口径。
- 用户侧的余额显示；按量部分中模型、运行时等各项的计价方式。
- 独立用户的成本实测（目前只有微软员工的一手记录）。

## 主要资料

- 官方：[许可指南]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-copilot-credits-guide-autopilot-pricing" >}})、[智能体资源]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-m365-resources-for-agents" >}})（收费结构、单价、估算表、公开预览日期）；[文档：已知问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-autopilot-known-issues" >}})、[Autopilot 入门]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-get-started" >}})（12 月的前提与卡点）；[管理员配置]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-admin-configure" >}})、[Autopilot 要求]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-requirements" >}})（前提与激活）；[Copilot 定价模式演进]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-copilot-pricing-model-evolution" >}})、[消息中心 MC1479277]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-mc1479277-new-copilot-autopilot" >}})（USL 与 UBB）；[Ignite 专场：跟进到底]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-automate-follow-through-autopilot" >}})（Ignite 答问）；[消息中心 MC1557730]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-mc1557730-autopilot-frontier" >}})、[Copilot 十月新功能]({{< relref "/docs/microsoft-autopilot/sources/official/2026-10-30-whats-new-copilot-october-2026" >}})、[Tech Community 博文]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-trusted-personal-teammate" >}})、[Copilot 博客 Ignite 2026]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-copilot-at-ignite-2026" >}})、[Autopilot 产品页]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-28-autopilot-product-page" >}})、[新版 Copilot 与 Autopilot 发布]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-new-copilot-home-code-autopilot" >}})、[消息中心 MC1479273]({{< relref "/docs/microsoft-autopilot/sources/official/2026-09-25-scout-desktop-maintenance-mode" >}})（推出节奏）；[消息中心 MC1546354]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-09-mc1546354-ubb-discoverability" >}})（2027 年默认可见）；[Autopilot 实机演示]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-20-autopilot-mechanics-demo-evo-atlas" >}})、[使用 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-use" >}})、[Autopilot 常见问题]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-24-autopilot-faq" >}})、[应用卡]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-17-autopilot-application-card" >}})；[内部推广 Autopilot]({{< relref "/docs/microsoft-autopilot/sources/official/2026-11-19-autopilot-personal-agent-era-inside-track" >}})、[五条智能体工作流建议]({{< relref "/docs/microsoft-autopilot/sources/official/2026-12-03-five-tips-building-ai-agent-workflows" >}})（内部试点与成本体验）；[Scout 发布稿]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-introducing-microsoft-scout" >}})、[消息中心 MC1332811]({{< relref "/docs/microsoft-autopilot/sources/official/2026-06-02-mc1332811-introducing-scout" >}})、[Scout 管理员：访问概览]({{< relref "/docs/microsoft-autopilot/sources/official/2026-08-21-scout-admin-access-overview" >}})（早期预览）。
- 媒体：[Ars Technica 11-18]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-18-copilot-new-os-for-work" >}})、[Fortune]({{< relref "/docs/microsoft-autopilot/sources/media/2026-09-25-fortune-copilot-super-app" >}})、[Redmondmag]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-20-redmondmag-autopilot-rollout" >}})、[TestingCatalog 11-17]({{< relref "/docs/microsoft-autopilot/sources/media/2026-11-17-testingcatalog-autopilot-launch" >}})、[Semafor]({{< relref "/docs/microsoft-autopilot/sources/media/2026-06-03-semafor-scout-openclaw" >}})。
- 社区：[新 Copilot 详解]({{< relref "/docs/microsoft-autopilot/sources/community/2026-09-27-new-copilot-explained-empowering-cloud" >}})、[dSebastien]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-04-dsebastien-microsoft-autopilot" >}})、[向 Frontier 推出]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-17-autopilot-frontier-rollout-windowsforum" >}})、[启用前核查]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-autopilot-what-to-check-first" >}})、[Scout 企业部署治理]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-18-microsoft-scout-enterprise-deployment-governance" >}})、[Autopilot 审批三档]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-21-copilot-autopilot-approval-model" >}})、[Autopilot 预览与治理缺口]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-21-copilot-autopilot-workspaces-frontier" >}})、[CIAOPS：启用指南]({{< relref "/docs/microsoft-autopilot/sources/community/2026-11-24-how-to-enable-copilot-autopilot" >}})；[认识 Ray：上手记]({{< relref "/docs/microsoft-autopilot/sources/community/2026-12-08-set-up-copilot-autopilot-meet-ray" >}})（新西兰租户 12-08 用上）、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})（台湾未开放）。
- industry：[UC Today]({{< relref "/docs/industry/sources/media/2026-11-18-uctoday-autopilot-vs-personal-agents" >}})（11-18 无价格无 GA）；[六款智能体用量上限对照]({{< relref "/docs/industry/sources/media/2026-11-15-ai-agent-usage-limits-compared" >}})（消费级 Copilot 对照）。
