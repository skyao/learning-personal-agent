---
title: "Muse 推出 Confidential VM：连 Meta 也看不到的运行环境"
linkTitle: "Confidential VM 上线"
date: 2026-12-03
originalTitle: "MuseにConfidential VMが登場。Metaにも見られない環境に切り替えられる"
sourceUrl: "https://muse.emma-muse.com/articles/muse-confidential-vm"
author: "えま"
publisher: "えまのMuse活用ガイド"
language: ja
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-03
tags: [隐私, 安全, 运行环境]
products: [muse]
---
{{< source-info >}}

**收录说明**：直接下载后用仓库脚本 extract.py（div.article-body 容器）抽取；文末“次に読むべき1本”站内推荐卡片已删去；Secure VM 与 Confidential VM 对照图已本地化到 images/，头图为装饰图未收。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：2026 年 9 月发布时预告年内提供的 Confidential VM 已上线，官方帮助公布了切换步骤，用户可随时从 Secure VM 切换。切换后，对话、记忆、共同创建的文件与成果物以及 Muse 代办的工作内容，Meta 均不可见，也不会用于 AI 训练；Meta 仍可见运行元数据、Muse 连接了哪些外部服务（仅时间与数据量）、与其他 Meta 产品交换的数据、用户主动发送的反馈，以及标为“非机密”的连接器往来。切换时可选迁移数据（最长 1 小时，脚本与代码不迁移，部分连接器与设备需重连）或删除后重新开始；因欠费自动切回 Secure VM 时，Confidential VM 一侧信息保留 30 天。语音模式、图像与视频生成、电话代打、眼镜集成、与他人共享空间、Muse Mail 六项功能在 Confidential VM 下暂不可用。

**保留理由**：以官方帮助为准的 Confidential VM 上线独立整理，附 Secure VM 与 Confidential VM 对照图；是已收 11 月 15 日健康数据审计篇中“Confidential VM 截至 11-03 未上线”一说的后续进展。

---

Muse 在发布时（2026 年 9 月）预告「年内提供」的 Confidential VM 已开始提供。官方帮助页面已公开切换步骤。用户可以随时从现有的 Secure VM 切换过去。

补充：Muse 运行在分配给每位用户的专用虚拟机（VM，virtual machine）之上。目前的标准是 Secure VM，现在又加入了保密性更高（更难从外部看到内部）的选项 Confidential VM。

本文结论

- Muse 开始提供连 Meta 也无法查看内部的「Confidential VM」
- 切换后，对话、记忆、文件对 Meta 不可见，也不会用于 AI 训练
- 但图像与视频生成、Muse Mail 等部分功能暂时还不能使用

## 什么是 Confidential VM

它是在专用硬件的保护区域（TEE，可信执行环境）中运行的 VM。用户数据以用户一方持有并管理的密钥加密保存。

此前的 Secure VM 是以运营规则限制 Meta 访问的形式。Confidential VM 则更进一步，做到连 Meta 在技术上也看不到内部。发布时的说明称，「只有用户持有的密钥可以解密，Meta 自身也无法访问」。

## 切换后会怎样

- **对 Meta 不可见的内容**：与 Muse 的对话、Muse 的记忆、共同创建的文件与成果物，以及 Muse 代办的工作内容。由于 Meta 一侧看不到，也不会用于 AI 训练。
- **对 Meta 仍然可见的内容**：VM 的运行信息（软件版本、运行时长、错误、用量等运营与计费所需的范围）、连接过哪些外部服务（仅时间与数据量，看不到内容）、与 Facebook、Instagram 等其他 Meta 产品往来的数据、用户主动发送的评价与缺陷报告，以及明确标注为「非机密」的连接器（connector，集成功能）往来。

![Secure VM 与 Confidential VM 的区别](images/muse-confidential-vm-figure.webp)

Secure VM 与 Confidential VM 的区别

## 切换步骤与注意事项

从 Secure VM 到 Confidential VM 可以随时切换。切换时需选择以下二者之一。

- **迁移数据**：继承聊天、任务、文件、记忆。但脚本（自动处理的程序）与代码不会迁移。部分连接器与设备需要重新连接。迁移最长需要 1 小时。
- **删除后重新开始**：聊天、任务、文件、记忆将全部彻底删除，从全新状态开始。切换前也可以先下载自己的信息。

也可以从 Confidential VM 切回 Secure VM。这种情况下同样要选择迁移数据或删除后重新开始。另外，因订阅（付费套餐）未付款等原因自动切回 Secure VM 时，Confidential VM 一侧的信息会保留 30 天，之后自动删除。

## 尚不可用的功能

在 Confidential VM 下，以下功能暂时不可用。原因是需要为隐私保护机制做额外的适配工作，正在逐步推进。

- 语音模式
- 图像与视频生成
- Muse 代打电话
- 与 Meta 眼镜的联动
- 与他人共享空间
- Muse Mail

## 总结

- **Confidential VM 开始提供**：现在可以随时切换到连 Meta 也看不到的环境。
- **相应的限制**：图像与视频生成、Muse Mail 等部分功能暂时不可用。
- **迁移注意**：脚本与代码不会继承，连接器与设备可能需要重新连接。
- **今天要做的事**：最看重保密性的人，可以从设置里考虑切换。日常使用图像生成或 Muse Mail 的人，切换后这些将不可用，稳妥起见等到相应支持推进后再切换。

## 出处与确认方法

- **Meta 官方帮助「Learn more about Confidential Virtual Machine for Muse」（进一步了解 Muse 的 Confidential Virtual Machine）**（切换步骤、Meta 可见与不可见的信息、未支持的功能）：[Meta 官方帮助](https://www.meta.com/help/superintelligence/947796291517569/)
- **本文定位**：依据截至 2026 年 12 月 3 日的官方帮助内容撰写。
