---
title: "了解 Muse 的 Confidential VM"
linkTitle: "Confidential VM 说明"
date: 2026-12-03
originalTitle: "Learn more about Confidential Virtual Machine for Muse"
sourceUrl: "https://www.meta.com/help/superintelligence/947796291517569/"
publisher: "Meta"
language: en
fidelity: 全文
translation: 待翻译
collectedAt: 2026-12-03
tags: [隐私, 安全, 运行环境]
products: [muse]
dateNote: "页面不标日期、JSON-LD 未取得，按收集日期（美东 2026-12-03）记；えま 12-03（JST）文已引用本页，页面不晚于美东 12-02 晚间出现。"
---
{{< source-info >}}

**收录说明**：直接下载返回 400 错误页，正文经页面文本抓取取得，并与えま 12-03 文引用的同一页内容核对；JSON-LD 日期未取得，日期按收集日期记，见 dateNote。原文全文存于本目录的 original.md，网站上不显示，待翻译。

**内容摘要**：用户可选择让 Muse 运行在 Confidential VM 上：它运行在专用硬件的保护区内，Meta 看不到用户的对话、记忆、共同创建的文件与成果物以及 Muse 代办的工作内容，也因此无法将其用于 AI 训练。Meta 仍可见的信息限于：VM 运行元数据（软件版本、运行时间、错误、用量含 token）、Muse 连接了哪些外部服务（仅时间与数据量，不含内容）、与 Facebook／Instagram／Messenger／Threads 等其他 Meta 产品交换的数据、用户主动发送的反馈，以及标为“非机密”的连接器往来。Secure VM 与 Confidential VM 可随时双向切换，切换时可选迁移数据（最长 1 小时，脚本与代码不迁移，部分连接器与设备需重连）或删除后重新开始；因欠费自动切回 Secure VM 时，Confidential VM 一侧信息保留 30 天后自动删除。Confidential VM 下暂不可用的功能有语音模式、图像与视频生成、电话代打、眼镜集成、与他人共享空间和 Muse Mail 六项。

**保留理由**：Confidential VM 正式上线的官方说明——9 月发布时预告“年内提供”，是已收 Secure VM 安全机制的升级；给出 Meta 可见与不可见信息的完整清单、双向切换规则与暂不支持的功能，是后续隐私讨论的一手出处。
