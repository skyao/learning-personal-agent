---
title: "在 ChatGPT 工作区中管理 dots"
linkTitle: "帮助：工作区管理"
date: 2026-11-05
originalTitle: "Managing dots in ChatGPT workspaces"
sourceUrl: "https://help.openai.com/en/articles/20001554-manage-dots-in-chatgpt-workspaces"
publisher: "OpenAI 帮助中心"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
updatedAt: 2026-12-10
dateNote: "2026-11-30 直接下载原文（此前 help.openai.com 对自动访问返回 403，本轮可直接下载）；页面显示「Updated: 9 days ago」，据此推算更新日期约为 2026-11-21。2026-11-30 发现原文更新：（1）新增个人 dot 管理：工作区所有者与管理员可查看全部个人 dot（创建者、启用或暂停状态、已保存费用档位、服务账号身份或 dot ID、Slack 连接状态），可暂停或恢复单个 dot，管理员暂停时停止计费、恢复后继续计费，可删除个人 dot，删除后暂停计费；（2）新增用量与审计：工作区分析展示活跃 dot 用户总数与已启用 dot 数，审计日志记录暂停、恢复、删除等管理操作；（3）启用流程新增 Agent Security 策略要求（审批策略须含 on-request，审批人须含 auto-review）；（4）管理员预览截至 2026-11-18，之后默认开放（管理员可退出）；（5）移除成员访问的流程扩写：撤销全部授权会隐藏并暂停 dot、标记为停用，恢复权限回到此前暂停状态，撤销时停止计费、恢复后继续计费，并新增离职检查清单；（6）权限表改写：「Use dots (Beta)」改为「Use dots」，Slack 权限改为仅 Slack；（7）云端计算机新增 Agent security 网站允许与屏蔽列表适用 dot 云端浏览器，更广的网络策略支持仍在开发中；（8）新增「Residency and data controls」一节。旧版依据 2026-10-27 的 Internet Archive 快照直接翻译、无 original.md 存档，本次比对以旧版译文为准。另注：11-10 轮次收录的 What's new 称 Enterprise「11-18 起计费」，与 20001530 现文「免费至 2027-01-13、2027-01-14 起计费」不一致，收录以官方帮助文章现文为准。2026-12-01 发现原文更新：删除两处「saved cost tier」——个人 dot 清单不再列出已保存费用档位，审计日志不再记录费用档位变更；页面显示「Updated: 7 hours ago」，据此推算更新日期约为 2026-12-01。2026-12-10 发现原文更新：删除管理员预览期（截至 2026-11-18、预览期默认关闭、之后默认开放、管理员可在预览期启用、转换前后复查权限）的整段时限表述，权限表「Use dots」说明改为「Allows members to use dots in this workspace」，并写明其余权限仅适用于已有 dots 访问权限的成员、启用访问不会自动为成员创建 dots、每位成员自行设置自己的 dot；页面标题由「Manage dots in ChatGPT workspaces」改为「Managing dots in ChatGPT workspaces」。页面显示「Updated: 11 hours ago」，据此推算更新日期约为 2026-12-10。旧译文已删除，translation 改回「待翻译」"
tags: [开放与价格]
products: [dots]
---

{{< source-info >}}

**收录说明**：帮助中心文章会持续更新，本页对应 2026-12-10 直接下载的版本（页面显示「Updated: 11 hours ago」）。2026-12-10 原文更新后旧译文已删除，translation 改回「待翻译」，原文全文存于本目录的 original.md，网站上不显示。设置项名称保留英文原文，以便与界面对照。

**内容摘要**：面向 ChatGPT Enterprise、Edu 与 Healthcare 工作区所有者，说明 dots 在测试期间及之后的管理设置。dots 访问默认关闭，需在权限与角色里开启「Use dots」，Slack、本地计算机访问和自定义规则各有单独权限，且启用还须满足 Agent Security 策略要求（审批策略含 on-request、审批人含 auto-review）；2026-12-10 的更新已删除管理员预览时限表述，改为其余权限仅适用于已有 dots 访问权限的成员、每位成员自行设置自己的 dot。新增的个人 dot 管理允许工作区所有者与管理员查看全部个人 dot、暂停或恢复单个 dot、删除个人 dot，管理员暂停、删除与撤销成员访问时停止计费，恢复后继续计费。工作区分析展示活跃 dot 用户总数与已启用 dot 数，审计日志记录暂停、恢复、删除等管理操作；移除成员访问时要检查所有授予过权限的角色，并按离职清单复查应用、网站登录、本地计算机与 Slack 身份。Enterprise 的模型控制不适用于 dots，发布时 Enterprise 不支持通过 iMessage、RCS 或 WhatsApp 发手机消息。2026-12-01 的原文更新删除了两处「已保存费用档位」：个人 dot 清单不再列出该项，审计日志也不再记录费用档位变更。

**保留理由**：这篇给出 Enterprise 下 dots 各项权限的名称、默认状态、计费启停规则与审计方式，设置项保留了英文原文，可以直接和管理界面对照；个人 dot 管理与用量审计是 2026-11-30 更新新增、旧版没有的内容。

