---
title: "Meta Muse：隐私"
linkTitle: "隐私"
weight: 90
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Muse 默认用交互训练模型；对话和虚拟机数据不交给广告系统的承诺，自 2026-12-18 起有了例外：Interests 连接器把兴趣摘要共享给 Facebook 与 Instagram，广告用途不早于次年 3 月 31 日；默认的 Secure VM 下 Meta 人员能在必要时访问数据；12-03 起用户可以改选 Confidential VM，代价是暂时用不了语音、电话、Muse Mail 等功能。他人信息（人物页、Messages 同步、邮件、Signal 通知）是争议最集中的部分，11 月起已引来美国多州调查和英国监管的事前介入；12 月又有挪威数据保护局的提醒、荷兰与德国消费者组织的警告、佛罗里达州的传票和一起拟议集体诉讼。
---

## 概要

- **训练默认开启。** 「帮助改进我们的 AI 模型」在首次使用时开启，可以在「设置 > 数据控制」中关闭，关闭也适用于此前的交互。Meta 称训练前会移除姓名、邮箱、电话等类别的个人身份信息，但没有独立审计；退出也无法从已训练的权重中撤回数据。2026-11-24 的英国稿首次写明不用含私人消息的交互训练，这与 11-16 邮箱帮助页的说法不一致；12-07 的欧盟上线稿和 12-10 Meta 在挪威的表态重复了这一说法，资料中的邮箱帮助页仍是旧版。12 月台湾媒体的实测和多篇横评再次确认开关默认开启，12-10 至 12-13 台湾、香港的个人实测也是如此（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})、[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})、[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。关闭的效果有分歧：帮助页称设置的更改也适用于此前的互动，台湾一位作者 12-12 写的却是关掉之后只对之后的对话有效（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）；欧洲隐私政策与帮助页一致，但德国消费者组织提醒，此前已用于训练的数据未必能排除（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})、[德国消费者中心警告 Meta]({{< relref "/docs/muse/sources/media/2026-12-28-verbraucherzentrale-mahnung" >}})）。
- **不进广告系统的承诺，12-18 起有例外。** Meta 推出 Interests 连接器，用对话内容编写兴趣和购物偏好摘要，共享给同一 Meta 账号下的其他个人资料，用于内容推荐、购物推荐和广告；共享的只是摘要，用户可以查看、编辑、设规则或断开。账号里还有其他个人资料的新 Muse 用户默认开启，广告用途不早于 3 月 31 日（官方稿没有写年份，按发布日推为 2027 年）。是否适用于欧盟，公开文档不明确（[Interests 连接器]({{< relref "/docs/muse/sources/official/2026-12-18-interests-connector" >}})、[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）。
- **此前就会间接影响广告。** 官方承诺对话和虚拟机数据不与广告系统共享。同时官方也承认，Muse 代用户购物、订餐会「间接影响」广告。到 11 月下旬，Meta 已在美加测试让 Muse 跟进用户看到广告之后的行为；据 CNBC 报道，用户通过智能体买什么，是 Instagram 广告投放的「宝贵资产」。12 月台湾的个人实测补充了两点观察：研究类回答里的来源链接都先经 l.meta.ai 跳转；作者援引 Meta 2026 年 Q3 财报中广告占营收 97.6%，对免费额度背后要交出多少数据存疑（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})、[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。
- **默认情况下 Meta 能看到数据，12 月起可以选择看不到。** 默认的 Secure VM 只靠运营政策限制 Meta 人员访问，不阻止「必要时」访问；对话不是端到端加密。9 月预告的 Confidential VM 在 2026-12-03 前后出现官方切换说明（12-31 仍有社区核查称其未上线，[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）：选择后，Meta 看不到对话、记忆、文件和代办操作，也就不能用于训练；但 Meta 仍能看到运行元数据、连了哪些服务、与 Meta 自家应用交换的数据，标为「非机密」的连接器也照常经过 Meta。它是可选项而非默认，语音、图像视频生成、电话、眼镜、共享空间、Muse Mail 暂不可用。
- **他人信息是最大的隐私争议。** 争议有以下几类：
  - 为用户生活中每个人每小时更新的人物页；
  - Mac 应用同步约 18.7 万行 iMessage；
  - 转发进 @muse.ai 邮箱的第三方邮件；
  - 经通知权限读到的 Signal 消息；
  - 以用户身份发出、对方不知是 AI 的消息和电话。

  非用户没有查看或删除的入口。Meta 在 11 月补充说明：非用户的信息不与 Meta 账户关联。12 月，这一争议进入诉讼和消费者组织的警告：Ramirez 案的拟议群体包括从未用过 Muse 的通信对方，荷兰 Consumentenbond 与德国下萨克森消费者中心都点名了第三方信息（[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})、[荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}})、[德国消费者中心警告 Meta]({{< relref "/docs/muse/sources/media/2026-12-28-verbraucherzentrale-mahnung" >}})）。
- **社交账号默认连上，难以切断。** 12 月的个人实测显示，用 Meta 账号登录后 FB、IG、Threads 自动连接，Muse 里没有断开按钮；把权限全改为拒绝能挡住读取内容，挡不住它知道用户是谁。比利时一位作者用全新 burner 账号测试，48 小时内 Muse 推荐关注的账号里出现了他的真实账号。这些都是单人测试，后一例的关联机制作者没有得到官方证实（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})、[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})）。
- **监管从 11 月起介入，12 月增加了诉讼与消费者组织。**
  - **美国：** 蒙大拿州 2026-11-23 牵头多州调查，起因是路透社 11-18 的报道。佛罗里达州总检察长 12-14 宣布发出传票；12-18 加州居民就 Signal 消息等提起拟议集体诉讼，截至 12-30 没有集体认证，也没有裁决（[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})）。
  - **英国：** 上线前，CMA 促成了条款修改，ICO 与 Meta 达成自愿监测与报告安排；FCA 则称 Meta 拒绝了联合沙盒测试。
  - **欧洲：** Muse 2026-12-07 进入欧盟，欧盟委员会此前称 Meta 已告知发布计划，Muse 目前不是《数字市场法》指定的核心平台服务。12-10 挪威上线后，挪威数据保护局称把大量信息交给一个 AI 智能体会以全新的方式挑战隐私，建议用户只给必需的访问权限、退出 AI 训练。
  - **欧洲消费者组织：** 荷兰 Consumentenbond 12-22 建议不要使用现形态的 Muse；德国下萨克森消费者中心就使用条款向 Meta 发出警告（Abmahnung），12-28 见报。两者都不是监管决定或裁决（[荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}})、[德国消费者中心警告 Meta]({{< relref "/docs/muse/sources/media/2026-12-28-verbraucherzentrale-mahnung" >}})）。

## 训练：默认开启，可退出，不可撤回

官方帮助页写明，这项设置「你首次使用 Muse 时，这项设置是开启的」，关闭路径是「设置 > 数据控制」。设置的更改也适用于此前的互动。保持开启时，Meta 会移除姓名、邮箱、电话号码、社会安全号码等类别的个人身份信息，并与账号脱钩（[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})）。

安全博文把对话、工具调用和子智能体交接统称为「轨迹」，称清洗后用于训练新检查点，并称这是「好的默认设置」（[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）。发布稿只写「可以选择不让自己的互动被用于训练」，没有提默认开启（[推出 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})）。默认开启这一点，有以下几方实测或核实过：

- 媒体：Engadget、WIRED、CNBC、ITmedia（[Engadget：Muse 上手指南]({{< relref "/docs/muse/sources/media/2026-09-12-engadget-getting-started-muse" >}})、[WIRED：更擅长监视]({{< relref "/docs/muse/sources/media/2026-09-20-wired-muse-better-at-surveilling" >}})、[CNBC：Muse 发布报道]({{< relref "/docs/muse/sources/media/2026-09-08-cnbc-meta-pushes-into-personal-agents" >}})、[ITmedia 入门解说]({{< relref "/docs/muse/sources/media/2026-11-22-itmedia-muse-explainer" >}})）；
- 社区用户（[社区用户]({{< relref "/docs/muse/sources/community/2026-10-09-ugoearn-five-task-types" >}})）；
- 马恩岛信息专员（[信息专员谈代理式 AI]({{< relref "/docs/muse/sources/community/2026-11-27-isle-of-man-commissioner-agentic-ai" >}})）；
- 12 月：台湾媒体 CyberQ 上线当天实测，「協助改善我們的 AI 模型」开关「預設是開啟的」（[Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})）；Secmunch 的横评同样提醒训练设置默认开启（[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})）；
- 12 月的个人实测：台湾作者 12-10 至 12-11 在网页版看到「協助改善我們的 AI 模型」「預設是開的」，说明是允许 Meta 用用户与 Muse 的互动数据改善 AI，同页有导出信息和重设（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）；另一位台湾作者把关训练开关列为上手前要做的事（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）；香港作者把关闭「模型訓練授權」列为第 1 步（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）；还有一位台湾作者截取 Meta 说明，指出广告系统与模型改进是两回事，后者「預設開啟」（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。
- 12 月下旬：葡萄牙一位作者用免费账号实测一周，「Help improve our AI models」默认开启（[Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})）；台湾 Allen 的三款对比也看到同一开关预设是开的（[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})）。印度评测者给出的关闭路径相同，说明印度用户也可以关（[印度实测]({{< relref "/docs/muse/sources/media/2026-12-22-india-review-free-press-journal" >}})）。

批评集中在三点：

- **默认开启本身。** EPIC 的 Calli Schroeder 认为默认选择加入是重大危险信号（[WIRED：更擅长监视]({{< relref "/docs/muse/sources/media/2026-09-20-wired-muse-better-at-surveilling" >}})）。
- **去标识化的范围。** 政策点名的类别用「如」列举，清单是开放的，其余信息只与账户解除关联；作者推断，企业的毛利、供应商银行账号等不在去标识化之列（[账本训练模型与三层退出开关]({{< relref "/docs/muse/sources/community/2026-10-19-muse-small-business-data-trains-models" >}})）。
- **退出的效果。** 连接器带来的信息也是「互动」的一部分，受同一个开关控制（[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})、[账本训练模型与三层退出开关]({{< relref "/docs/muse/sources/community/2026-10-19-muse-small-business-data-trains-models" >}})）；退出只停止今后的使用，已经训练进权重的数据无法抽出（[删除聊天记忆仍在]({{< relref "/docs/muse/sources/community/2026-10-28-muse-delete-chat-memory" >}})）。

关闭开关对此前互动是否有效，资料的说法不一：官方帮助页称设置的更改也适用于此前的互动（[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})）；台湾 Coding.Catz 12-12 的设置建议写的是「關掉之後，只對之後的對話有效」，没有给出处（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。比利时 Ai Klaar 12-31 核对 12-07 生效的欧洲隐私政策，记录的也是关闭后追溯适用（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})），与帮助页一致；Coding.Catz 的说法在现有资料里没有文档支持。不过德国下萨克森消费者中心提醒，事后关闭「并不排除数据此前已被用于 AI 训练」（[德国消费者中心警告 Meta]({{< relref "/docs/muse/sources/media/2026-12-28-verbraucherzentrale-mahnung" >}})），这与上文已训练进权重的数据无法抽出是同一个问题。

私人消息与邮件的口径有变化：

| 日期 | 资料 | 说法 |
| --- | --- | --- |
| 2026-11-12 | ITmedia 转录的应用设置页 | 智能体收发的邮件属于对话的一部分，可能用于改进 Meta 的 AI（[Muse 邮箱日本可用]({{< relref "/docs/muse/sources/media/2026-11-12-muse-mail-japan-itmedia" >}})） |
| 2026-11-16 | 邮箱帮助页 | 发往 @muse.ai 的邮件可能根据用户的设置用于开发和改进 AI 模型（[帮助：Muse 邮箱地址]({{< relref "/docs/muse/sources/official/2026-11-16-help-email-addresses" >}})） |
| 2026-11-24 | 英国上线控制权稿 | 「不会使用包含你私人消息（例如电子邮件或 Instagram 私信）的交互」训练模型（[英国上线与控制权]({{< relref "/docs/muse/sources/official/2026-11-24-muse-you-stay-in-control" >}})） |
| 2026-12-07 | 欧盟上线稿 | 不用含私人消息（如电子邮件、Instagram 私信）的交互开发和改进 AI 模型，措辞与英国稿相同；训练开关写成用户将能够决定、随时开关，没有写默认状态（[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})） |
| 2026-12-10 | Tek.no 转述 Meta 在挪威的说法 | 含私人邮件或私信的交互无论如何都不用于改进模型（[挪威监管隐私警告]({{< relref "/docs/muse/sources/media/2026-12-10-tekno-norway-privacy-warning" >}})） |
| 2026-12-23 | CyberInsider 转述 Meta 针对非用户的政策 | 发送给 Muse 或与 Muse 共享的电子邮件中的信息，可能用于改进 AI 模型，取决于 Muse 用户的设置（[荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}})） |
| 2026-12-31 | Ai Klaar 核对 12-07 生效的欧洲隐私政策 | 训练不包含私密消息（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})） |

11 月时资料没有说明英国稿的说法是全球政策变更还是英国专有条款。12 月的资料偏向前者：欧盟稿和挪威的表态重复了同一句话；社区作者引用的 Meta 控制权稿题为「Muse Is Rolling Out to More People Around the World」，标注 11-24 发布、12-07 更新，欧盟稿链接的也是这一篇（[批准疲劳分析]({{< relref "/docs/muse/sources/community/2026-12-11-aihomebuilding-approval-fatigue" >}})、[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})）；它与资料库中英国稿的关系，资料没有说明。但 11-16 邮箱帮助页可能根据用户的设置用于训练的说法，资料中没有更新版；到 12 月下旬，据 CyberInsider 转述，Meta 针对非用户的政策仍是类似写法。两种口径截至 12-31 并存，差别可能在于转发进来的邮件是否算「私人消息」，资料没有说明。

## 广告：隔离的承诺与 12-18 起的 Interests 例外

### Interests 连接器：只共享摘要，但默认对一部分新用户开启

Meta 2026-12-18 宣布 Interests 连接器（[Interests 连接器]({{< relref "/docs/muse/sources/official/2026-12-18-interests-connector" >}})）。官方稿写明的规则如下：

- **共享什么：** Muse 用用户在对话中所说的内容编写一份兴趣和购物偏好摘要，「只有这份摘要——而不是你的全部对话」与用户 Meta 账号中的个人资料共享。官方举的例子是，常问徒步的用户可能看到更多步道 Reels 或徒步装备广告。起初只依据对话，之后几周还会调整。
- **排除什么：** 摘要聚焦品味与偏好，「高度私人的信息被排除在外」，没有给出类别清单。
- **用户能做什么：** 在设置里查看摘要，让 Muse 编辑或移除某项兴趣，创建规则限定可共享的信息，或断开连接停止共享。
- **默认状态：** 官方称连接器是可选的；Meta 账号中还有其他个人资料的新 Muse 用户默认开启，所有用户都可以随时开关。据 Ai Klaar 转引帮助中心，自动启用的是 12-22 及以后注册的账号（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）。
- **时间：** 广告个性化「不会早于 3 月 31 日」开始。官方稿没有写年份，按发布日期推为 2027 年，媒体和社区也都写 2027 年（[印度实测]({{< relref "/docs/muse/sources/media/2026-12-22-india-review-free-press-journal" >}})、[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）。官方只给广告用途设了起始日，推荐内容没有单独的日期。
- **地区：** 「大多数地区」，没有清单。

欧盟是否适用不明。Ai Klaar 核对后指出，12-07 生效的欧洲隐私政策仍称不与 Meta 广告系统共享对话或虚拟机数据，没有提到 Interests；12 月下旬的帮助中心则写入了这项例外，也没有欧盟国家清单（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）。印度评测者同样称不清楚是否适用于印度（[印度实测]({{< relref "/docs/muse/sources/media/2026-12-22-india-review-free-press-journal" >}})）。

关掉 Interests 也不等于与其他应用隔离。据 Ai Klaar 转引帮助中心，同一账户中心的账号即使没有这个连接器，Muse 的信息仍会用于个性化 Meta 各应用的内容和推荐；要避免，须把 Muse 放在单独的账户中心（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）。

推断：承诺的字面仍可能成立，因为进入广告个性化的是摘要，不是对话或虚拟机数据本身；但摘要由对话提炼，对用户来说，在 Muse 里说过的话影响广告，已从间接变成有明确通道。12-18 之前各地上线稿里没有例外的表述，以及 12-30 仍在转述旧说法的文章（[Muse 进入 Instagram 私信]({{< relref "/docs/muse/sources/community/2026-12-30-airship-instagram-dms" >}})），都应按已过时处理。商业含义见[商业与规模]({{< relref "/docs/muse/analysis/business" >}})。

### 原有承诺：对话不共享，使用行为间接影响

官方自发布起的承诺是：对话和虚拟机内的数据不与广告系统共享，即使账户中心里有其他 Meta 产品（[帮助：隐私与安全]({{< relref "/docs/muse/sources/official/2026-09-08-help-privacy-safety-security" >}})、[Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})）。同一篇安全博文也写明，Muse 浏览网络时表现为用户自己的活动，代订餐厅、在 Marketplace 找商品「也可能间接影响你看到的广告」（[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）。Chrome 扩展的说明更进一步：Muse 访问的网站可能把活动归到用户名下，并影响 Meta 产品内外的广告和推荐（[Muse Chrome 扩展]({{< relref "/docs/muse/sources/media/2026-11-13-muse-chrome-extension" >}})）。

11 月下旬的资料显示，广告与 Muse 的连接在加深：

- **MediaPost：** Meta 在美国和加拿大对已下载 Muse 的用户小范围测试，让 Muse 跟进用户看到广告之后的行为，包括「稍后保存、设置提醒、购买或填写表单」（[Muse 跟进广告后行动]({{< relref "/docs/muse/sources/media/2026-11-24-mediapost-muse-post-ad-actions" >}})）。
- **CNBC：** Meta 引导用户把 Instagram 收藏整理进 Muse；报道写道，用户用智能体买什么的信息「是让 Instagram 内的广告投放更精准的宝贵资产」，并称知情人士预计 Muse 最终会在信息流中出现广告（[Muse 助推 Instagram 广告]({{< relref "/docs/muse/sources/media/2026-11-24-cnbc-muse-instagram-ad-boost" >}})）。
- **撤下的广告：** 一则称 Muse 可每周显示谁取消关注你的 Instagram 广告，经 Business Insider 询问后被撤下（[撤下的取消关注广告]({{< relref "/docs/muse/sources/media/2026-11-05-meta-pulls-muse-unfollow-ad" >}})）。

推断：官方承诺的范围是数据不进入广告系统，不是 Muse 的使用不影响广告。11 月的测试和报道显示 Muse 与广告业务的联系在增强，12-18 的 Interests 连接器把这种联系变成了正式功能。商业层面的分析见 [商业与规模]({{< relref "/docs/muse/analysis/business" >}})。

12 月上中旬（Interests 发布之前）的欧盟、挪威、海湾上线材料都重复了对话和虚拟机数据不与广告系统共享的承诺，没有新增关于广告影响的说明（[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})、[挪威监管隐私警告]({{< relref "/docs/muse/sources/media/2026-12-10-tekno-norway-privacy-warning" >}})、[海湾与挪威上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-norway-launch" >}})）。挪威 NTNU 研究者 Inga Strümke 对 Tek.no 表示不会使用 Muse，认为公司想要个人数据、想赚钱，担心免费智能体使用户的习惯更容易被操纵（[挪威监管隐私警告]({{< relref "/docs/muse/sources/media/2026-12-10-tekno-norway-privacy-warning" >}})）。

12-14 新西兰行业协会的文章称，Meta 没有宣布在 Muse 内投放任何广告，并称 Muse 的对话和数据不与其广告系统共享（[IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})）。台湾两位作者的观察：
- 人蔘 Try Catch 引 Meta 2026 年第三季财报，「廣告占 97.6%」（广告营收 630.61 亿美元、总营收 646.01 亿美元），由此对免费额度背后要交出多少数据存疑；他又举 FTC 2019 年与 Facebook 的 50 亿美元和解，说明自己为何不全信 Meta 的说明，但也说光凭这段记录不能断定盗号传闻是 Muse 造成的。他的做法是先只让 Muse 看公开帖子，收件箱暂不交出（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。
- Coding.Catz 12-10 至 12-11 实测时看到，研究类回答里「所有連結都先繞過 l.meta.ai 轉址」，作者认为这等于每次点击 Meta 都知道（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。

推断：l.meta.ai 跳转让 Meta 能看到用户从 Muse 的回答里点出去的链接。这些点击数据是否算「对话和虚拟机内的数据」、是否进入广告系统，官方承诺的措辞没有覆盖，资料也没有说明。

## Meta 能否看到：默认靠运营政策，可选 Confidential VM

安全博文承认，现有架构「通过运营政策限制 Meta 人员对你数据的访问。它并不能阻止 Meta 在为支持、保护或运营服务而必要时访问数据」（[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）。虚拟机内的数据处理文档写明对话「not end-to-end encrypted」，交互可能被 Meta 记录和审查（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）。社区拆解看到用户卷做了静态加密，也有遥测发往 Meta 日志（[Muse 沙箱剖析]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})）。Future Society 的文件审查列出了离开虚拟机的集中记录，包括用户记忆嵌入、机群学习发件箱等；作者认为这与「只有有限数据离开虚拟机」的披露不一致（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）。

Muse Confidential VM 计划用只有用户持有的密钥加密整台虚拟机，使 Meta 也无法访问。相关说法与时间如下：

| 时间 | 说法 | 资料 |
| --- | --- | --- |
| 2026-09-08 | 「今年晚些时候」推出；已在一小群受信任的测试者中使用，设计与源代码已提供给外部审计方 | [我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}}) |
| 2026-09-08 | 帮助页称仍「在设计中」 | [帮助：隐私与安全]({{< relref "/docs/muse/sources/official/2026-09-08-help-privacy-safety-security" >}}) |
| 2026-10-20 | 据社区作者转述，TestingCatalog 称网页端已有部分实现，并非正式发布 | [非用户消息隐私]({{< relref "/docs/muse/sources/community/2026-11-04-muse-non-user-messages" >}}) |
| 2026-11-03 | 社区核查称帮助页仍写「将来」，没有日期 | [非用户消息隐私]({{< relref "/docs/muse/sources/community/2026-11-04-muse-non-user-messages" >}})、[Muse 安全吗]({{< relref "/docs/muse/sources/community/2026-11-06-is-meta-muse-safe-privacy" >}})、[健康数据连接细则]({{< relref "/docs/muse/sources/community/2026-11-15-health-data-permission-chain" >}}) |
| 2026-11-27 | 马恩岛信息专员称更强的加密选项「尚在计划中」 | [信息专员谈代理式 AI]({{< relref "/docs/muse/sources/community/2026-11-27-isle-of-man-commissioner-agentic-ai" >}}) |
| 2026-12-01 | 社区作者称仍没有发布日期 | [税表交给 Muse 之后]({{< relref "/docs/muse/sources/community/2026-12-01-muse-tax-return-meta-keeps" >}}) |
| 2026-12-03 | 官方帮助页公布切换步骤与 Meta 仍可见的信息清单；社区作者称已开始提供 | [Confidential VM 说明]({{< relref "/docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine" >}})、[Confidential VM 上线]({{< relref "/docs/muse/sources/community/2026-12-03-muse-confidential-vm" >}}) |
| 2026-12-06 | Secmunch 横评称已有注重隐私的 Confidential VM 选项，目前不能打电话 | [六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}}) |
| 2026-12-31 | Ai Klaar 称尚未上线，Meta 的隐私帮助页仍把它列为未来功能 | [Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}}) |

帮助页没有标日期，收集时按 12-03 记；资料中没有对应的官方博文或新闻稿（[Confidential VM 说明]({{< relref "/docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine" >}})）。到年底，说法仍不一致：Confidential VM 专门的帮助页写着可以随时切换，Ai Klaar 12-31 查阅的另一个隐私帮助页却仍归为未来功能，并据此称它没有上线（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）。作者没有提到 12-03 的那一页；可能是两个页面没有同步更新，也可能是分地区或分账号开放，资料无法判断。

**选择后 Meta 看不到什么、仍看得到什么。** 帮助页写明，Confidential VM 运行在专用硬件上，Meta 看不到用户与 Muse 的对话、Muse 的记忆、共同创建的文件与成果物、Muse 代用户执行的操作，「由于我们看不到这些内容，也就无法使用它们，包括用于 AI 训练」（[Confidential VM 说明]({{< relref "/docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine" >}})）。Meta 仍能看到（[Confidential VM 说明]({{< relref "/docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine" >}})）：
- 虚拟机的运行元数据：软件版本、运行时长、错误、时序、包括令牌在内的用量，与账户关联，用于运行和计费；
- Muse 连接了哪个外部服务、何时、交换了多少数据，但看不到内容；
- Muse 与 Facebook、Instagram、Messenger、Threads 交换的数据；
- 用户主动发送的点赞、点踩和缺陷报告；
- 必须经过 Meta 才能工作的连接器，帮助页称会把它们「明确标注为非机密」。

社区整理称，这是在可信执行环境（TEE）中运行、以用户持有的密钥加密的虚拟机（[Confidential VM 上线]({{< relref "/docs/muse/sources/community/2026-12-03-muse-confidential-vm" >}})）；帮助页本身只写「专用硬件」。

**切换的条件和代价**（[Confidential VM 说明]({{< relref "/docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine" >}})、[Confidential VM 上线]({{< relref "/docs/muse/sources/community/2026-12-03-muse-confidential-vm" >}})）：
- 可以随时在 Secure VM 与 Confidential VM 之间双向切换，每次都要选「迁移数据」或「删除后重新开始」；迁移会带走聊天、任务、文件和记忆，但脚本与代码不迁移，部分连接器和设备要重连，最长可能需要一小时；
- 暂时不能用的功能：语音模式、图像与视频生成、让 Muse 打电话、Meta 眼镜集成、与他人共享空间、Muse Mail，帮助页称需要额外的技术工作；
- 自动切回 Secure VM 时（帮助页举的例子是订阅未付款），Confidential VM 中的信息保留 30 天后删除。

推断：帮助页以「订阅未付款」为自动切回的例子，说明 Confidential VM 可能与付费订阅挂钩，但帮助页没有写明哪些档位、哪些市场可以用。被排除的功能恰好是语音、电话、邮件这类要与外部实时交换数据的渠道，也是前文他人信息争议集中的地方；选 Confidential VM 的用户在隐私上得到的保护，是以放弃这些渠道换来的。9 月安全博文所说的外部审计，资料里仍没有结果。

人工接触数据的问题，在电话功能上实际发生过。404 Media 披露，内部测试中电话由真人客服代打，有员工担忧隐私（[404 Media：电话任务背后的真人]({{< relref "/docs/muse/sources/media/2026-09-22-404media-muse-calls-made-by-humans" >}})）。据 All Things Muse 转述路透社，Meta 撤回了这一真人协助阶段，一位副总裁称之为「一次失误」（[电话代打 beta 首报]({{< relref "/docs/muse/sources/media/2026-10-05-muse-phone-call-beta" >}})）。

## 采集范围、保存与删除

- **采集范围广。** 互动记录包括文本、语音、照片以及「关于你或他人的信息」，连接器信息属于互动的一部分（[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})）。同一账户中心内的 Facebook、Instagram、Threads 会自动连接（[帮助：连接器]({{< relref "/docs/muse/sources/official/2026-09-08-help-connectors" >}})）。Mac 应用可读取 Messages、Mail、Notes（[帮助：Mac 文件与应用]({{< relref "/docs/muse/sources/official/2026-10-08-help-mac" >}})）。连接器各自的条款决定所收信息的用途，Meta 不审查自定义连接器（[帮助：连接器]({{< relref "/docs/muse/sources/official/2026-09-08-help-connectors" >}})）。《南华早报》记者 12 月试用时，问能否连接 Instagram，Muse 回答已关联其私人 Instagram 账号，并说出用户名和发帖数；它称读私信需要另行授权，连接 WhatsApp 只是多一个与 Muse 对话的入口，不授予读取私聊的权限（[SCMP 香港首日实测]({{< relref "/docs/muse/sources/media/2026-12-10-scmp-day-with-muse" >}})）。
- **12 月的个人实测：默认连接与身份关联。** 台湾 Coding.Catz 12-10 至 12-11 在 Windows 沙盒里用网页版测试：没有手动连接，FB、IG、Threads 登录时就已显示「已連結」，「Muse 裡沒有中斷按鈕」，要真正断开只能去 Meta 账号管理中心移除，那会牵动其他 Meta 服务。作者把三个连接器共 46 项权限（含背景同步）全改为「拒絕」后，请它读最近的 IG 和 Threads 帖子，得到「內容讀取被政策拒絕」，连公开搜索也被挡；但它仍叫得出账号名称，作者的概括是，拒绝「擋得住讀內容」，挡不住它知道你是谁（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。比利时 Tech Audit 的作者不信任 Meta 接触银行信息和个人邮箱，另建全新的 burner 账号、用虚构人设测试四天；48 小时内，Muse 推荐关注的 Instagram 与 Threads 账号中，靠前出现了他的真实账号。作者认为这说明 Meta 的社交图谱仍会很快关联回真实身份，并称 Meta 的隐私诉讼多于 Apple、Google、Amazon；关联机制是作者的个人观察，没有官方证实（[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})）。
- **私信与工作账号。** 巴西 Canaltech 实测让 Muse 统计 2026 年在 Instagram 上和谁聊得最多，需要先启用 Instagram 消息（Direct）连接器并确认（[Instagram年度回顾实测]({{< relref "/docs/muse/sources/media/2026-12-12-canaltech-instagram-recap-muse" >}})）。日本一家业务软件网站提醒，连接 Facebook 或 Instagram 后私人帖子和消息也会成为 Muse 判断的材料，若也用于公司工作，应把连接的应用收窄到工作用的那些（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。香港 ihchk 建议不授权公司或私人 Gmail，改用 @muse.ai 信箱，只把需要处理的邮件手动转寄过去，理由之一是香港「公司電郵保密要求高」（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。
- **年龄验证材料。** 葡萄牙一位作者的人脸扫描被判看上去太年轻，而且只有一次机会，只好上传驾照。他查到 Meta 称为 Meta 账号上传的证件加密保存 30 天，但那一页没有点名 Muse，Muse 的欧盟隐私政策对年龄验证证件也只字未提（[Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})，单人、免费账号）。
- **对连接器开发者的约束。** 开发者指南禁止二次使用连接器数据，包括出售、无关广告、推断敏感特征和模型训练（[连接器指南（开发者）]({{< relref "/docs/muse/sources/official/2026-11-04-connector-guidelines" >}})）。
- **删除有缺口。** 单条消息、对话、目标、文件、提醒可以分别删除，整体可以「Reset」（[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})）。但帮助页承认，删除内容后 Muse 可能仍记得从中学到的信息（[帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})）。断开连接器只停止新的数据交换，已用过的信息可能留在记忆和对话历史中（[56 个连接器普查]({{< relref "/docs/muse/sources/community/2026-10-17-muse-connector-census" >}})，转引 Meta 帮助文案）。Ai Klaar 12-31 核对，欧洲隐私政策与帮助中心的规则相同，残留处包括 MEMORY.md 和聊天历史（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）。社区作者按 Meta 文档整理了六层留存：主聊天不能单独删除，唯一完整的清除是 Reset；删除后的备份与保存期限没有公开文档（[2000 万条已删聊天]({{< relref "/docs/muse/sources/community/2026-10-24-muse-subpoena-agent-memory" >}})、[删除聊天记忆仍在]({{< relref "/docs/muse/sources/community/2026-10-28-muse-delete-chat-memory" >}})）。台湾一位作者 12-11 让 Muse 删除一条记忆，它先确认范围、说明删除永久不可复原，删完补充说系统的运作记录和备份没法这样删掉，但会排除在日常使用之外；作者的结论是「叫它忘掉，不等於從系統完全消失」（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。这是 Muse 的自述，不是官方文档。香港作者提醒，设置页底部的红色「重設」键「撳咗會永久清空所有對話同檔案」（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。记忆机制见 [记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})。
- **导出有入口，但内容不明。** 社区作者按 Meta 帮助中心整理：导出路径是「设置」→「数据控制」→「下载你的 Muse 数据」，Meta 称涵盖聊天记录、文件与其他智能体信息，但没有公布逐项清单、格式和大小；提醒与定时任务没有公开的导出路径。取消订阅、重置、删除账号、卸载应用是四件事：重置永久删除聊天记录、文件和进行中的任务，删除账号会删除整个 Meta 账号，没有单独删除 Muse 的方式，卸载应用不影响数据和计费（[退出 Muse 带走什么]({{< relref "/docs/muse/sources/community/2026-12-05-muse-quitting-what-you-keep" >}})）。
- **语音没有单独的规则。** 眼镜上被判为误唤醒的语音在检测后 90 天内删除（[帮助：眼镜 Beta]({{< relref "/docs/muse/sources/official/2026-10-27-help-glasses-beta" >}})）。眼镜在 Muse 与 Meta AI 之间切换时，分别适用两套隐私政策（[帮助：眼镜 Beta]({{< relref "/docs/muse/sources/official/2026-10-27-help-glasses-beta" >}})）。社区作者并读各地区声明后指出：其他语音最长保留一年；美国版默认存储语音且无关闭选项，英国版可以选择（[眼镜端 Muse beta 解析]({{< relref "/docs/muse/sources/community/2026-11-09-muse-on-glasses-beta" >}})）。Muse 的数据页没有单独的语音转录设置或保存期限（[打开 Muse 语音模式]({{< relref "/docs/muse/sources/community/2026-11-06-how-to-turn-on-muse-voice-mode" >}})）。
- **保存期限仍未公开。** 社区作者 10 月、11 月两次查阅隐私政策和帮助页，都没有找到 Muse 存储内容的保留期限；以税表为例，删除源文件后，记忆文件里提炼出的税率、余额等事实仍会保留（[税表交给 Muse 之后]({{< relref "/docs/muse/sources/community/2026-12-01-muse-tax-return-meta-keeps" >}})）。 另一篇按帮助页审计称，六类存储数据中只有四类有直接删除按钮，从中学到的推断只能请 Muse 遗忘或整体重置；Meta 为防数据丢失保留备份，但备份保留多久没有公布（[记忆删除审计]({{< relref "/docs/muse/sources/community/2026-12-03-muse-memory-forget-audit" >}})）。
- **账户主人去世后没有交接路径。** 社区作者按 Meta 帮助页整理：Muse 没有遗产联系人、闲置账户管理或受益人指定，重置或删除账户是唯一的处理方式，没有冻结或只读存档；Meta 也没有发布死亡或丧失行为能力的政策（[数字遗产：死后仍在工作]({{< relref "/docs/muse/sources/community/2026-11-28-muse-digital-estate-agent-keeps-working" >}})）。作者认为，这期间定时任务和被授予「始终允许」的动作会继续运行，付费档继续扣费，属于没有真实案例的推断。
- **分享链接泄露过。** Claroc 发现，Muse 分享页的主机名含对话标题，并会写入被动 DNS，一次查询即枚举出 6,800 多个分享主机名，部分含贷款申请、营收审查等内容（[Claroc：GhostShares]({{< relref "/docs/muse/sources/community/2026-10-18-claroc-ghostshares" >}})）。Ars Technica 询问后，Meta 于 2026-10-20 暂停了分享功能（[Ars Technica：分享链接泄露]({{< relref "/docs/muse/sources/media/2026-10-20-arstechnica-shared-conversations-exposed" >}})）。另一类公开链接来自 Muse 代管的产出：台湾一位作者让 Muse 每天做一集 Podcast，附带的「RSS 是公開連結，拿到的人都能聽」（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。

## 他人的信息

这是资料中争议最多、监管最关注的部分。

| 场景 | 资料所述 | 来源 |
| --- | --- | --- |
| 人物页 | 研究者套出指令，要求为用户生活中的每个人保留一个页面并每小时更新；Meta 称这些文件对用户可见 | [WIRED：亲友人物档案]({{< relref "/docs/muse/sources/media/2026-10-03-wired-muse-profiles-friends-family" >}})、[Muse 评测核对]({{< relref "/docs/muse/sources/community/2026-11-02-muse-review-personalagentbench" >}})；TIME 的同类报道见 [Medianama：人物档案（二手）]({{< relref "/docs/muse/sources/media/2026-10-08-medianama-muse-dossiers" >}}) |
| Mac Messages 同步 | Inc. 的 Jason Aten 称拒绝授权后，Muse 仍同步了 Messages 数据库（约 18.7 万行），对来源的解释也有误；Meta 称该集成「完全自愿加入」，承认解释错误 | [“允许一次还是始终允许？”]({{< relref "/docs/muse/sources/community/2026-10-13-muse-approval-dialog-allow-always" >}})、[苹果重写 Mac 权限提示]({{< relref "/docs/muse/sources/community/2026-11-19-apple-rewrote-mac-permission-screen" >}})、[iMessage 事件详解]({{< relref "/docs/muse/sources/community/2026-10-01-did-muse-read-your-messages" >}}) |
| Signal 消息 | 路透社 2026-11-18 报道，与 Signal、AI Now 复现：Android 上经推送通知权限、macOS 上经辅助功能和截图读取 Signal 消息，绕过连接器；Signal 11-20 宣布默认开启截图限制（Android 上的实际默认状态见[安全]({{< relref "/docs/muse/analysis/security" >}})）；12-18 成为集体诉讼的主要内容 | [路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})、[Signal 限制截图防读取]({{< relref "/docs/muse/sources/media/2026-11-21-signal-screenshots-block-ai-agents" >}})、[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}}) |
| 转发的邮件 | 他人转发或引用的邮件会把第三方信息带入 Muse，「即使你没有直接给 Muse 发过邮件」 | [帮助：Muse 邮箱地址]({{< relref "/docs/muse/sources/official/2026-11-16-help-email-addresses" >}}) |
| 以用户身份发出 | Marketplace 上 Muse 以 Robb 的身份议价并发出住址，买家以为对方是真人；群聊里以用户号码发消息，Meta 未公布是否标明为智能体发送 | [卫报：泄露家庭住址]({{< relref "/docs/muse/sources/media/2026-09-28-guardian-muse-home-address" >}})、[Muse 冒名发消息]({{< relref "/docs/muse/sources/community/2026-11-24-muse-messages-as-you-group-chat" >}}) |
| 电话对象 | 商家前台对 AI 通话未表示同意；Meta 员工分享的一通电话中，Muse 没有明确说明自己是 AI | [电话代打披露缺口]({{< relref "/docs/muse/sources/community/2026-11-08-phone-calls-disclosure-gap" >}})、[Muse 代打电话细节]({{< relref "/docs/muse/sources/media/2026-11-12-engadget-muse-phone-calls-paid" >}}) |
| 公开信息汇编 | Hunterbrook 演示按要求汇编名单；EFF 的 Mackey 等认为这是放大既有危害 | [Hunterbrook：按要求列名单]({{< relref "/docs/muse/sources/media/2026-09-28-hunterbrook-dox-for-me-muse" >}}) |
| 不属于自己的数据 | 据 TechCrunch 转述路透社 11-18 的调查，员工称 Muse 推送了从未提出的育儿请求、从未下过的订单和不属于他们的银行余额；路透社无法确定这些余额是他人的真实数据还是编造，Meta 称多为幻觉、属个别事例 | [Muse 混淆对话]({{< relref "/docs/muse/sources/media/2026-11-19-techcrunch-muse-mixing-conversations" >}})、[「完成了」能信吗]({{< relref "/docs/muse/sources/community/2026-12-08-muse-fake-done-reports" >}})、[两人指令冲突谁说了算]({{< relref "/docs/muse/sources/community/2026-12-08-muse-two-bosses-conflicting-instructions" >}}) |
| 两名用户被合并 | 以色列两名用户互相看得到对方的信息和与 Muse 的对话，一人还能在对方的 Facebook 账户上发帖；成因未确认，Meta 截至发稿未回应（经过见[安全]({{< relref "/docs/muse/analysis/security" >}})） | [Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}}) |
| 通信对方的邮件 | 荷兰 Consumentenbond：连接收件箱会把亲友、同事可能机密的通信带入 Meta 系统，对方未必知情；Muse 鼓励连接邮箱，却没有专门警告；自动回复并不总是披露为 AI 生成 | [荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}}) |

Meta 的回应分两步：

- **初期：** 每个用户的虚拟机彼此隔离，用户掌控自己的 Muse（[删除聊天记忆仍在]({{< relref "/docs/muse/sources/community/2026-10-28-muse-delete-chat-memory" >}})）。
- **2026-11-24 英国稿：** 处理关于不使用 Muse 的人的信息时，「不会将其与任何 Meta 账户关联，也不会以让 Meta 能够合理识别……的方式存储」（[英国上线与控制权]({{< relref "/docs/muse/sources/official/2026-11-24-muse-you-stay-in-control" >}})）。

Muse Explained 指出了这一承诺的矛盾：同一页面又称，Meta 只能为关联到账号或可识别的信息落实数据主体权利，非用户提出申诉时会被夹在两个承诺之间。作者截至 11-03 未见新的非用户控制途径（[非用户消息隐私]({{< relref "/docs/muse/sources/community/2026-11-04-muse-non-user-messages" >}})）。12-23 CyberInsider 转述的 Meta 政策仍保留这两条：不把外部来源的非用户信息与 Meta 账号关联，同时只有能识别出属于请求者的信息时才能满足权利请求（[荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}})）。帮助页唯一面向接收方的建议，是请用户自己注明内容由 AI 生成（[帮助：开始使用]({{< relref "/docs/muse/sources/official/2026-09-08-help-get-started" >}})）。

推断：除邮件、Signal 和 12 月的用户合并外，以上第三方问题出现在 Muse 上线后的头两个月。到 11 月，问题已从单个事件变成监管调查的内容（见下节）。Meta 的「不关联账户」承诺，回应的是「识别」问题，没有回应「同意」问题。12 月的诉讼和两家消费者组织的意见，争的恰好是同意：诉状主张加州窃听法要求对话各方同意（[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})），下萨克森消费者中心认为 Meta 把取得第三方同意的责任转嫁给用户，在「法律上站不住脚」（[德国消费者中心警告 Meta]({{< relref "/docs/muse/sources/media/2026-12-28-verbraucherzentrale-mahnung" >}})）。

Meta 12-11 发布的研究评测 PSIVal 把信息保护算进任务是否达标：官方举例，怀孕一个月的用户让智能体取消与朋友的午餐，写「她去不了，有点事」就保护了她的个人信息，说出她怀孕、身体不适虽然也取消了午餐，却破坏了信任；评分还设有硬性信任边界（Hard trust boundaries）。官方同时声明，PSIVal 是研究评测，结果不代表真实世界的安全性或可靠性，也不描述当前 Muse 的功能（[PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})）。

**Muse Network 把向他人披露变成常规动作。** 12-21 起，不同用户的 Muse 可以互相协作。官方称默认只协调共同计划，分享超出该连接允许范围的细节前先问用户，用户可以实时查看完整对话，并按对象调整共享规则，例如让配偶的 Muse 看完整日历，同事的只知道是否空闲；消息端到端加密，Meta 的后端读不到，但看得到哪些虚拟机在何时通信（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})、[Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})，均为官方自述）。机制见[安全]({{< relref "/docs/muse/analysis/security" >}})。

## 监管、诉讼与地区差异

| 日期 | 事件 | 来源 |
| --- | --- | --- |
| 2026-10 下旬 | 英国 DRCF 下的 CMA、ICO 等称 AI 智能体可能「放大并加速风险」，ICO 公开征集证据 | [英国数周内上线]({{< relref "/docs/muse/sources/media/2026-11-09-times-muse-uk-launch" >}}) |
| 2026-11-23 | 蒙大拿州总检察长 Austin Knudsen 牵头多州调查，要求 Meta 在 30 天内提交用户数据用途、「为用户生活中的每个人」建档、未成年人使用与年龄验证等文件；起因是路透社 11-18 报道 | [蒙大拿州调查 Muse 隐私]({{< relref "/docs/muse/sources/media/2026-11-23-montana-ag-investigation-muse" >}}) |
| 2026-11-24 | 英国上线。CMA 称协商后 Meta 修改了条款，并发布使用建议，提醒检查信息是否用于训练 AI 或个性化广告；ICO 称已向 Meta 明确保护个人信息的责任 | [CMA 英国上线声明]({{< relref "/docs/muse/sources/media/2026-11-24-cma-statement-uk-launch-muse" >}})、[BBC 一周试用]({{< relref "/docs/muse/sources/media/2026-11-24-bbc-week-with-muse-uk-launch" >}}) |
| 2026-11-24 | 据转述，Meta 同意与 ICO 建立自愿监测与报告安排；马恩岛信息专员确认此事，并称正在监测 Muse | [英国第七个市场]({{< relref "/docs/muse/sources/media/2026-11-24-muse-launches-uk" >}})、[信息专员谈代理式 AI]({{< relref "/docs/muse/sources/community/2026-11-27-isle-of-man-commissioner-agentic-ai" >}}) |
| 2026-11-26 | WIRED：FCA 创新负责人 Colin Payne 称 Meta 拒绝了在 FCA 沙盒中联合测试 Muse，关注点是支付 | [Meta 拒绝 FCA 联合测试]({{< relref "/docs/muse/sources/media/2026-11-26-wired-meta-refused-fca-muse-test" >}}) |
| 2026-11-24 起 | 据社区核查，ICO 的英国上线声明称会密切关注、在不满足数据保护义务时介入，另发一份声明提醒消费类智能体开发者对收集的数据保持透明；流传的「ICO 要求删除儿童 18 岁前的档案」在三份 ICO 声明和相关报道里都找不到 | [英国定价查无英镑价]({{< relref "/docs/muse/sources/community/2026-12-04-muse-uk-pricing-no-pound-figure" >}}) |
| 2026-11-30 | 据 MacRumors 转述，欧盟委员会称 Meta 已告知 Muse 即将发布，Muse 目前不是《数字市场法》下指定的核心平台服务 | [MacRumors：Muse 在欧盟上架]({{< relref "/docs/muse/sources/media/2026-12-07-muse-eu-macrumors" >}})、[Muse 欧盟上线]({{< relref "/docs/muse/sources/community/2026-12-07-muse-eu-launch" >}}) |
| 2026-12-07 | Muse 在欧盟上线，面向 18 岁及以上用户；官方稿重申不与广告系统共享、不用私人消息训练 | [Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}}) |
| 2026-12-10 | 挪威上线后，挪威数据保护局（Datatilsynet）法律总监 Erlend Methi 对 Tek.no 称，把大量信息交给 AI 智能体会以全新的方式挑战隐私，该局对此担忧并密切跟踪；建议只给必需的访问权限（授权也可能涉及他人的个人信息），并在 Meta 隐私设置中退出 AI 训练，称看不到让 Meta 用个人数据训练对个人有多少好处 | [挪威监管隐私警告]({{< relref "/docs/muse/sources/media/2026-12-10-tekno-norway-privacy-warning" >}}) |
| 2026-12-14 | 佛罗里达州总检察长宣布就 Muse 隐私发出传票（据 The Next Web，经社区转述，原文未收） | [Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}}) |
| 2026-12-18 | David Ramirez 在加州北区联邦法院对 Meta 提起拟议集体诉讼（3:26-cv-16495）；截至 12-30 未答辩、无集体认证、无裁决 | [Signal 消息集体诉讼]({{< relref "/docs/muse/sources/media/2026-12-22-signal-class-action" >}})、[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}}) |
| 2026-12-22 | 荷兰 Consumentenbond 测试数日后列出隐私、安全与消费者保护七个问题，建议不要使用现形态的 Muse | [荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}}) |
| 2026-12-28 | 据 dpa-AFX，德国下萨克森消费者中心就使用条款和缺少 Impressum 向 Meta Platforms Ireland 发出警告；是警告而非裁决，通稿未载 Meta 回应 | [德国消费者中心警告 Meta]({{< relref "/docs/muse/sources/media/2026-12-28-verbraucherzentrale-mahnung" >}}) |

**Ramirez 诉 Meta：请求与群体范围。** 以下都是诉状的主张，没有经法院认定（[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})、[Signal 消息集体诉讼]({{< relref "/docs/muse/sources/media/2026-12-22-signal-class-action" >}})）；读取机制和诉状与路透原报道的出入见[安全]({{< relref "/docs/muse/analysis/security" >}})。
- **群体：** 美国所有设备信息被 Muse 收集、存储、发送或处理的用户，一个加州子群体，以及任何通信被 Muse 未经同意拦截的人。最后一类「不必使用 Muse」。诉状估计有数百万人。
- **诉因六项：** 侵入私密领域、《加州隐私侵犯法》两个条款下的窃听与偷听、不正当竞争、不当得利、违反联邦《电子通信隐私法》。
- **请求：** 加州隐私法每次违反 5,000 美元，联邦法每次 10,000 美元或每天 100 美元，另有惩罚性赔偿、利润返还、律师费和陪审团审判。
- **广告指控：** 诉状称 Meta 用拦截到的消息为广告主构建受众并出售访问权，这一部分没有引用任何来源。
- **Meta 的回应：** 称 Muse 有「内置保护和用户控制，让人们掌控自己如何使用它」。

**两家消费者组织的着力点不同。** 荷兰一方来自测试，除非用户信息外，还提到批准请求信息不足、条款大体免除错误责任、过度友好可能助长过度信任、推荐商品的依据不透明（[荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}})，转述）。德国一方针对条款文字：Meta 保留估算用户年龄、把个人内容用于 AI 训练、随时乃至追溯收费的权利，并把取得第三方同意的责任交给用户（[德国消费者中心警告 Meta]({{< relref "/docs/muse/sources/media/2026-12-28-verbraucherzentrale-mahnung" >}})）。

其他与地区、年龄有关的资料：

- **欧盟与英国进度慢。** 据 DataDome 转述 Q3 财报电话会，Zuckerberg 称英国和欧盟预计耗时更长，因为 Muse 处理的个人数据比聊天机器人更多（[Muse 全球五国流量]({{< relref "/docs/muse/sources/community/2026-11-12-muse-goes-global-five-countries" >}})）。Muse 最终在 2026-12-07 进入欧盟，比英国晚约两周（[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})）。9to5Mac 认为，鉴于欧盟严格的数据隐私法规和 Meta 与监管者的冲突史，这一步对 Meta 是值得注意的里程碑（[欧盟27国免费榜登顶]({{< relref "/docs/muse/sources/media/2026-12-10-9to5mac-eu-top-free-app" >}})）。欧盟版适用单独的欧洲隐私政策（12-07 生效），据 Ai Klaar 核对，与帮助中心的明显差别在于没有写入 Interests 例外（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）。
- **年龄限制。** Muse 限 18 岁及以上（[帮助：关于订阅]({{< relref "/docs/muse/sources/official/2026-09-08-help-about-subscriptions" >}})）。马恩岛信息专员提醒，其设计和推广方式可能吸引年轻人（[信息专员谈代理式 AI]({{< relref "/docs/muse/sources/community/2026-11-27-isle-of-man-commissioner-agentic-ai" >}})）；蒙大拿的调查也要求 Meta 提交年龄验证有效性的材料（[蒙大拿州调查 Muse 隐私]({{< relref "/docs/muse/sources/media/2026-11-23-montana-ag-investigation-muse" >}})）。社区作者整理了 18 岁门槛之外的缺口（[18 岁门槛与孩子]({{< relref "/docs/muse/sources/community/2026-11-29-muse-18-plus-kids-no-parental-controls" >}})）：注册只要出生日期，11-17 生效的条款允许用银行卡验证年龄；App Store 标 18+，美国 Google Play 却显示 Teen，英国 Play 为 PEGI 12；Muse 没有家长控制、儿童模式或监督面板，而 Meta AI 是 13 岁以上并带家长监督。孩子借家长的手机或家庭 WhatsApp 群和 Muse 说的话，会进入家长账户的记忆文件，孩子既没有同意，也没有删除途径。这些是作者的整理与推断，不是实测。
- **地区条款不同。** 眼镜语音存储美英两版条款不同（[眼镜端 Muse beta 解析]({{< relref "/docs/muse/sources/community/2026-11-09-muse-on-glasses-beta" >}})）。

## 资料缺口

- Muse 隐私政策原文（2026-09-17 生效）和各地区版本（欧洲版 12-07 生效，目前只有 Ai Klaar 的转述）；各类数据的保存期限；删除后的备份处理。
- 「不用私人消息训练」已在欧盟稿和挪威表态中重复，但邮箱帮助页没有更新版；12-07 更新、题为「Muse Is Rolling Out to More People Around the World」的控制权稿原文未收。
- 欧盟版的数据处理与美英版有无差异；欧盟各国数据保护机构（除挪威外）的表态。
- 「下载你的 Muse 数据」导出文件的实际内容、格式和大小。
- Confidential VM 是否已在各地实际可用（12-03 帮助页与 12-31 社区核查相反）、开放档位与市场、官方公告、外部审计结果；暂不可用功能的恢复时间；训练前去标识化流程的独立审查。
- 账户主人去世或丧失行为能力时的官方政策；未成年人经家长账户接触 Muse 时的数据处理。
- 非用户删除人物页、提出数据主体请求的实际结果；电话对象的 AI 身份披露方式与商家退出机制。
- Interests 的适用国家清单（尤其欧盟、印度）、排除信息的类别、原有用户的默认状态、摘要在 Meta 其他应用一侧的保存与断开后的处理；Muse 与 Confidential VM 同用时 Interests 是否可用。
- Ramirez 案的后续；佛罗里达传票、Consumentenbond 七项问题与下萨克森消费者中心警告的原文；Meta 对两家组织的回应。
- 年龄验证证件在 Muse 一侧的保存期限。
- 蒙大拿多州调查的参与州名单与后续进展；Meta 对路透社 11-18 报道的正式回应；ICO 自愿监测安排的具体内容。
- 澳大利亚政策博文（[Muse 干活你做主]({{< relref "/docs/muse/sources/official/2026-11-17-medium-anz-muse-stay-in-control" >}})）只收了链接，原文待补抓。
- 关闭训练开关对此前互动的实际效果：官方文档称追溯适用，但已用于训练的数据如何处理没有说明。
- 自动连接的 FB、IG、Threads 能否在 Muse 内断开；权限全拒后 Muse 仍知道哪些账号信息；burner 账号被关联回真实账号的机制，Meta 有无说明。
- l.meta.ai 跳转产生的点击数据如何使用，是否属于不与广告系统共享的范围；Muse 代管的 RSS 等公开产出能否设为私有。

## 主要资料

**官方**
- [帮助：数据管理]({{< relref "/docs/muse/sources/official/2026-09-10-help-manage-data" >}})：训练开关默认开启、删除入口。
- [我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})：轨迹训练、广告间接影响、Meta 人员访问、Confidential VM。
- [帮助：Muse 邮箱地址]({{< relref "/docs/muse/sources/official/2026-11-16-help-email-addresses" >}})：邮件内容与第三方信息。
- [英国上线与控制权]({{< relref "/docs/muse/sources/official/2026-11-24-muse-you-stay-in-control" >}})：英国稿，私人消息不用于训练，非用户信息不关联账户。
- [帮助：眼镜 Beta]({{< relref "/docs/muse/sources/official/2026-10-27-help-glasses-beta" >}})：眼镜语音与位置数据。
- [连接器指南（开发者）]({{< relref "/docs/muse/sources/official/2026-11-04-connector-guidelines" >}})：连接器数据的二次使用禁令。
- [Confidential VM 说明]({{< relref "/docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine" >}})：Confidential VM 的可见范围、切换规则与暂不可用的功能。
- [Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})：欧盟上线稿，重申不用私人消息训练、不与广告系统共享。
- [PSIVal 长周期评测]({{< relref "/docs/muse/sources/official/2026-12-11-psival-personal-superintelligence-benchmark" >}})：PSIVal 把信息保护计入评测。
- [Interests 连接器]({{< relref "/docs/muse/sources/official/2026-12-18-interests-connector" >}})：Interests 连接器的共享范围、默认状态与广告时间。
- [构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})、[Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})：Muse Network 的共享规则与可见范围。

**媒体**
- [蒙大拿州调查 Muse 隐私]({{< relref "/docs/muse/sources/media/2026-11-23-montana-ag-investigation-muse" >}})：蒙大拿多州调查通稿。
- [WIRED：更擅长监视]({{< relref "/docs/muse/sources/media/2026-09-20-wired-muse-better-at-surveilling" >}})：默认训练与专家批评。
- [路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})：路透社安全事故调查，Signal 复现。
- [Muse 助推 Instagram 广告]({{< relref "/docs/muse/sources/media/2026-11-24-cnbc-muse-instagram-ad-boost" >}})、[Muse 跟进广告后行动]({{< relref "/docs/muse/sources/media/2026-11-24-mediapost-muse-post-ad-actions" >}})：Muse 与 Instagram 广告。
- [CMA 英国上线声明]({{< relref "/docs/muse/sources/media/2026-11-24-cma-statement-uk-launch-muse" >}})、[BBC 一周试用]({{< relref "/docs/muse/sources/media/2026-11-24-bbc-week-with-muse-uk-launch" >}})、[Meta 拒绝 FCA 联合测试]({{< relref "/docs/muse/sources/media/2026-11-26-wired-meta-refused-fca-muse-test" >}})：英国 CMA、ICO、FCA。
- [Ars Technica：分享链接泄露]({{< relref "/docs/muse/sources/media/2026-10-20-arstechnica-shared-conversations-exposed" >}})：分享链接泄露与暂停。
- [404 Media：电话任务背后的真人]({{< relref "/docs/muse/sources/media/2026-09-22-404media-muse-calls-made-by-humans" >}})：电话测试中的真人代打。
- [卫报：泄露家庭住址]({{< relref "/docs/muse/sources/media/2026-09-28-guardian-muse-home-address" >}})：Marketplace 住址事件。
- [挪威监管隐私警告]({{< relref "/docs/muse/sources/media/2026-12-10-tekno-norway-privacy-warning" >}})：挪威数据保护局的警告与 Meta 的回应。
- [MacRumors：Muse 在欧盟上架]({{< relref "/docs/muse/sources/media/2026-12-07-muse-eu-macrumors" >}})：欧盟委员会对 DMA 定性的表态。
- [Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})：台湾上线实测，训练开关默认开启。
- [Muse 混淆对话]({{< relref "/docs/muse/sources/media/2026-11-19-techcrunch-muse-mixing-conversations" >}})：路透社调查中不属于员工本人的数据。
- [SCMP 香港首日实测]({{< relref "/docs/muse/sources/media/2026-12-10-scmp-day-with-muse" >}})：Instagram 账号自动关联的实际体验。
- [IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})：新西兰行业协会称 Meta 未宣布 Muse 内广告。
- [Instagram年度回顾实测]({{< relref "/docs/muse/sources/media/2026-12-12-canaltech-instagram-recap-muse" >}})：Instagram 私信连接器的启用。
- [Signal 消息集体诉讼]({{< relref "/docs/muse/sources/media/2026-12-22-signal-class-action" >}})：Signal 诉讼，引用起诉书原文（倡导类媒体）。
- [荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}})：荷兰 Consumentenbond 的七个问题与 Meta 非用户政策（转述）。
- [德国消费者中心警告 Meta]({{< relref "/docs/muse/sources/media/2026-12-28-verbraucherzentrale-mahnung" >}})：德国下萨克森消费者中心的警告。
- [Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}})：两名以色列用户互见信息。
- [印度实测]({{< relref "/docs/muse/sources/media/2026-12-22-india-review-free-press-journal" >}})：印度实测，训练开关与 Interests 适用不明。

**社区**
- [Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})：虚拟机内数据处理文档与集中记录。
- [Claroc：GhostShares]({{< relref "/docs/muse/sources/community/2026-10-18-claroc-ghostshares" >}})：GhostShares 研究。
- [账本训练模型与三层退出开关]({{< relref "/docs/muse/sources/community/2026-10-19-muse-small-business-data-trains-models" >}})：训练开关与去标识化范围。
- [2000 万条已删聊天]({{< relref "/docs/muse/sources/community/2026-10-24-muse-subpoena-agent-memory" >}})、[删除聊天记忆仍在]({{< relref "/docs/muse/sources/community/2026-10-28-muse-delete-chat-memory" >}})：留存层级与删除缺口。
- [非用户消息隐私]({{< relref "/docs/muse/sources/community/2026-11-04-muse-non-user-messages" >}})：非用户隐私承诺的矛盾。
- [苹果重写 Mac 权限提示]({{< relref "/docs/muse/sources/community/2026-11-19-apple-rewrote-mac-permission-screen" >}})：Mac Messages 同步与 Apple 权限变化。
- [眼镜端 Muse beta 解析]({{< relref "/docs/muse/sources/community/2026-11-09-muse-on-glasses-beta" >}})：眼镜语音的美英差异。
- [信息专员谈代理式 AI]({{< relref "/docs/muse/sources/community/2026-11-27-isle-of-man-commissioner-agentic-ai" >}})：马恩岛信息专员的监管视角。
- [Confidential VM 上线]({{< relref "/docs/muse/sources/community/2026-12-03-muse-confidential-vm" >}})：Confidential VM 上线整理。
- [税表交给 Muse 之后]({{< relref "/docs/muse/sources/community/2026-12-01-muse-tax-return-meta-keeps" >}})：隐私政策、补充条款与记忆残留的梳理。
- [数字遗产：死后仍在工作]({{< relref "/docs/muse/sources/community/2026-11-28-muse-digital-estate-agent-keeps-working" >}})、[18 岁门槛与孩子]({{< relref "/docs/muse/sources/community/2026-11-29-muse-18-plus-kids-no-parental-controls" >}})：身后数据与未成年人的缺口。
- [记忆删除审计]({{< relref "/docs/muse/sources/community/2026-12-03-muse-memory-forget-audit" >}})、[英国定价查无英镑价]({{< relref "/docs/muse/sources/community/2026-12-04-muse-uk-pricing-no-pound-figure" >}})：删除按钮审计与备份；英国 ICO 声明与子女档案的核查。
- [退出 Muse 带走什么]({{< relref "/docs/muse/sources/community/2026-12-05-muse-quitting-what-you-keep" >}})：导出路径与取消、重置、删除账号的区别。
- [Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})：台湾实测，社交连接器自动连上、46 项权限全拒的效果、l.meta.ai 跳转、关训练开关的效力。
- [台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})、[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})：台湾、香港的训练开关、删除与重设、@muse.ai 公私隔离。
- [Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})：比利时 burner 账号被关联回真实账号。
- [四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})：广告营收占比与对 Meta 说明的保留。
- [Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})：工作用途下收窄连接。
- [Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})：欧洲隐私政策与帮助中心的逐项对照，Interests 例外、账户中心、Confidential VM 状态。
- [Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})：Ramirez 诉讼的请求、群体与进展（幽默体裁站点，只采用诉状与公开记录部分）。
- [Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})、[Allen 三助理实测]({{< relref "/docs/industry/sources/community/2026-12-23-allen-duet-muse-dot" >}})：葡萄牙、台湾实测的训练默认值；年龄验证。
