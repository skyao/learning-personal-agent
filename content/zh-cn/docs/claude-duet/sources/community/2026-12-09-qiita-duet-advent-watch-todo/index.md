---
title: "试用 Claude Duet：盯守 Advent Calendar、只用手机做 ToDo 应用"
linkTitle: "Qiita Duet 盯守与手机开发"
date: 2026-12-09
originalTitle: "Claude Duetを使ってみた！"
sourceUrl: "https://qiita.com/warisuno/items/119c79ff5091931430da"
author: "warisuno"
publisher: "Qiita"
language: ja
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
tags: [实测评测, 持续执行, 连接器]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后抽取；删去页首 Advent Calendar 横幅、作者头像、标签与文末点赞、登录引导，多个一级标题按规则降为二级、二级降为三级，相对链接改为绝对地址；13 张配图已下载到本目录 images/。作者为个人 Pro 套餐，连接了 GitHub、Notion、Google 日历与 Google 文档；文中有与 dots、Muse 的一节简短对照（引官方介绍），主体为 Duet 实测，按 Susan Sly 一文惯例放 claude-duet/community。原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：作者把原先用 Claude 定时任务执行的 Progate 社区 Advent Calendar 新帖盯守迁到 Duet，改为每 3 小时检查一次，有新帖时生成 Discord 告知文并推送到手机，无新帖时不通知。作者还只用手机让 Duet 依据 Google 文档中的设计书与空 GitHub 仓库实现一个 ToDo 应用，确认设计后 Duet 建了 PR 并在完成时通知，期间可关闭应用；Duet 自称后台在运行 Claude Code，但该会话不出现在 Claude Code 会话列表中。次日晨间通知结合日历、GitHub 与对话历史，提醒作者当天应写自己负责的 Advent Calendar 文章。作者认为 Duet 适合按小时级频率定期盯守、并能判断是否需要通知，不适合常时监视即时反应，且用量消耗偏多。

**保留理由**：已收资料中首次记录「无新帖时不通知」的盯守判断与只用手机经 Duet 建 PR 的完整过程，并留有「Duet 自称后台运行 Claude Code、但会话不在列表中」这一可核细节。
