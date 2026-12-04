---
title: "从 1 次到 4 次：加入 Claude Duet 等待名单后用量重置增加了"
linkTitle: "用量重置 1 到 4 次"
date: 2026-12-02
originalTitle: "How I Went From 1 to 4 Claude Usage Resets Using Claude Duet"
sourceUrl: "https://medium.com/@jovin2/how-i-went-from-1-to-4-claude-usage-resets-using-claude-duet-ffba73fc2635"
author: "Jovin"
publisher: "Medium"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-03
tags: [开放与价格, 实测评测]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：原站直接下载返回 403，Wayback 无快照，全文经浏览器抓取取得；文中 50 秒演示视频未能取得，正文以占位行指向原文页。文末链接的作者自有指南 SoftReviewed 页面返回 404。原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：作者为印度 Claude Pro（20 美元/月）用户，加入 Duet 等待名单并创建首个频道后，账号可用重置次数从 1 次变为 4 次，新增 3 次于 12 月 16 日到期。文中记录了从印度注册的路径：无需美国账单地址或 VPN，在产品页用付费套餐邮箱加入等待名单，收到测试者邀请邮件后扫码接受，在 claude.ai 网页侧边栏找到 Duet 入口并创建频道。作者提醒，Anthropic 不保证每位等待名单用户都能获得额外重置；Duet 后台检查仍共用常规 5 小时与周限额。

**保留理由**：一手记录，首次证实加入 Duet 等待名单并创建频道后 Pro 账号实际多出 3 次重置及到期日，是已收推广额度帮助页（只写“部分符合条件的用户”）的具体佐证；另记录了印度用户无需美国账单地址的注册路径。

---

**我如何用 Claude Duet 把 Claude 用量重置从 1 次变成 4 次**

如果你每天都用 Claude，就会知道在重要任务进行到一半时撞上 5 小时用量上限有多令人沮丧。本周早些时候，我那个标准的 **Claude Pro（每月 20 美元）** 账号可用重置次数从 **1 次变成了 4 次**，而我做的只是加入 **Claude Duet** 等待名单（waitlist）并设置好第一个频道。

我在印度注册，没有美国账单地址，也没用 VPN，安装了移动端测试者应用，并在 `claude.ai` 网页侧边栏里发现了隐藏的 Duet 开关。

观看 50 秒的设置演示：

[视频：50 秒设置演示](https://medium.com/@jovin2/how-i-went-from-1-to-4-claude-usage-resets-using-claude-duet-ffba73fc2635)

## 为什么 Claude Duet 与普通聊天不同

**Claude Duet** 不是等你打开聊天窗口、输入提示词，而是运行在自带浏览器的独立云端虚拟机里，底层模型是 **Claude Opus 5.5**。即使你的手机或笔记本电脑关着，它也会在后台工作。

一旦你连接 **Gmail、Google 日历、Slack 和 GitHub** 等工具，Duet 每隔几小时检查一次，只在确实有事情需要你注意时发来一份简短简报。例如，如果客户在夜间报告了一个 bug，而同一问题又出现在 Slack 里，Duet 可以追查到 GitHub 上的拉取请求，并在你上班之前提醒你。

在发送邮件、付款、签署文件或删除文件之前，它会暂停并等待你的批准。内置的安全分类器还会阻止它分享信用卡号这类敏感信息。

## 我是怎么设置的（以及人们在哪儿卡住）

```
加入等待名单：前往 `claude.com/product/claude-duet`，填写与你的付费 Claude Pro、Max 或 Ultra 套餐绑定的准确邮箱地址。选择 Android 或 iPhone，并用一句话说明你打算如何使用。接受测试者邀请：收到批准邮件后，点击邀请按钮，用手机扫描二维码，然后在注册页面点击「接受（Accept）」。跳过桌面应用：Duet 目前还不会出现在 Claude 桌面应用中。在浏览器中打开 `claude.ai`，点击左侧边栏中新的 Duet 选项，创建你的第一个频道（我把自己的命名为 `test`）。
```

创建那个频道之后，我立刻查看了 **设置 → 用量**，看到账号里多出了 3 次重置（12 月 16 日到期）。Anthropic 并不保证每位等待名单用户都能获得额外重置，而且 Duet 的所有后台检查仍然共用你常规的 5 小时与每周限额——所以要让指令保持聚焦，以保护你的配额。

完整的套餐对比表和常见问题，请阅读我在 SoftReviewed 上的 Claude Duet Waitlist and Usage Reset Guide。
