---
title: "安装和使用 Mac 版 Claude Duet"
linkTitle: "帮助：Mac 版安装使用"
date: 2026-12-10
originalTitle: "Install and use Claude Duet for Mac"
sourceUrl: "https://support.claude.com/en/articles/18942477-install-and-use-claude-duet-for-mac"
author: "未署名"
publisher: "Anthropic"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-10
dateNote: "帮助文档不标发布日期；日期取页面结构化数据中的最后修改时间（2026-12-10T17:48:44Z）"
tags: [功能更新, 设备, 运行环境, 隐私]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用仓库脚本 extract.py 抽取，无配图。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：Mac 版面向 Pro、Max、Ultra、Team 以及私有 beta 的 Enterprise，需要 Apple silicon 和 macOS 26.5 或更高版本，与手机和网页共用同一账号、聊天和任务；登录可用 Google、邮箱或组织单点登录，须年满 18 岁，Mac 应用不支持 Sign in with Apple，套餐与用量额度在网页购买。菜单栏状态（默认关闭）会检查最近输入、前台应用、其它应用的麦克风与通话、屏幕镜像与锁定等；语音通话用 Control-Command-T 启动，最长持续一小时，通话内容包括旁人所说可被保存在聊天中。日历与提醒事项仅限美国的 Pro、Max、Ultra，删除、一次改动超过五项、改带受邀者的活动或整个重复系列时即使设为 Always 也会先问；应用与文件夹访问为 beta 且默认关闭，逐个应用批准、Mac 锁定时也会截图并随对话保存，文件夹只读且不能加系统或源代码文件夹。从手机使用这台 Mac 须每 18 小时在 Mac 上确认一次，首次使用可能要求把聊天限定于受信任设备且不可撤销；组织管理方面，Duet 聊天（含截图和文件文本）尚不在 Compliance API 中，关闭 Cowork 或 auto mode 不影响 Duet，用 hooks 限制 computer use 或文件夹不受支持，并列出 com.anthropic.aibo.macOS 配置键。

**保留理由**：Mac 客户端的官方完整说明，首次系统披露本地应用与文件夹访问、锁屏截图、18 小时确认和组织配置等运行环境与隐私细节。
