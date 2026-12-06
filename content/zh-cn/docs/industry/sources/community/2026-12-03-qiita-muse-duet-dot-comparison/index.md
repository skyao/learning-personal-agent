---
title: "Meta Muse、Claude Duet、OpenAI dot 技术比较"
linkTitle: "三产品技术比较"
date: 2026-12-03
dateNote: "页面显示 Posted at 2026-12-02（UTC 显示）；结构化数据 datePublished 为 2026-12-03T01:40:33+09:00，文中 dots 实测时间为 12-03 01:47–01:56（日本时间），日期按日本时间填写"
originalTitle: "Meta の Muse、Claude Duet、OpenAI の dot の技術比較"
sourceUrl: "https://qiita.com/hisashi-ito/items/2b11d4f8a4f78777037e"
author: "hisashi-ito"
publisher: "Qiita"
language: ja
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-05
tags: [实测评测, 运行环境, 记忆与上下文, 安全]
products: [muse, claude-duet, dots]
---

{{< source-info >}}

**收录说明**：Qiita 作者 hisashi-ito 2026-12-03 日文技术比较，直接下载取得全文。发布日期取页面 JSON-LD 的 datePublished，页面显示 Posted at 2026-12-02（见 dateNote）。3 张流程/记忆关系图解已本地化。作者逐项标明出处：公式为各公司公开文档，解析为第三方对其 Muse 的调查报告，观测为前文 Duet 实测与作者本人 dots 实测，笔者为作者本人 Muse 的测量；官方文档中找不到的功能记为未确认，不记为非对应。比较下草由作者把 Muse 与 Duet 调查资料交给 dots 起草，Claude Code 再逐项对照各公司公开文档核对、作图与整理，比较对象与收录与否的判断由作者本人决定。原文全文存于本目录的 original.md，网站上不显示。

**内容摘要**：OpenAI 的常驻型 agent dots 自 2026-12-02 起向 ChatGPT Plus 全体用户开放，至此 Muse、Claude Duet、dots 三款各有专属执行环境、会主动行动的个人 agent 齐备，作者手头三款均可使用，遂按同一视角比较。结论是三款都会在对话之外推进工作、继承记忆、必要时通知用户，差异最大的三点是：dots 的主动调查只限只读，带操作的工作只做用户委托的；dots 的记忆与 ChatGPT 记忆部分共享但并不相同，无法逐条查看或删除；对外操作的许可机制分别是 Muse 预先划定范围、Duet 每次确认、dots 由另一机制对照后只在必要时交给人。执行环境实测：作者 2026-12-03 01:47–01:56 间四次让 dots 在云端计算机执行命令，从虚拟机启动参数中的 kata-containers.target 与 Kata agent 配置确认 dots 的工作环境是 Kata Containers、即轻量虚拟机中的容器，OS 为 Debian 13、Linux 6.18.64，可见 9 个 CPU、9.7 GiB 内存。dots 仅 /workspace 可写（20 GB 虚拟磁盘），/、/tmp、/usr、/etc 均为只读；虚拟机保持运行，每次执行重建以 Codex agent 为 PID 1 的容器，/workspace 下的标记文件重建后仍在且 SHA-256 一致。记忆方面，dots 的记忆与 ChatGPT 的记忆双向部分共享但并不相同，dots 自有上下文无法逐条查看、修改或删除，关闭记忆后新共享停止但已接收的部分不删除，删除 dots 才会清除其上下文；相比之下 Duet 会回答记住的内容、应要求删除，dots 的删除粒度更粗。

**保留理由**：这是同一作者在三款产品均可用的条件下所做的并排技术比较，提供了已收资料中没有的 dots 执行环境一手实测（Kata Containers 轻量 VM、Debian 13、仅 /workspace 可写）与 dots 记忆不可单条删除的细节；三点差异的结论与每项出处的逐项标注，可作为对照官方文档与既有 Muse、Duet 实测的依据。

---

Meta 的 Muse、Claude Duet、OpenAI 的 dot 的技术比较

最后更新于 2026-12-02　发布于 2026-12-02

本文是与 AI 一起写成的。比较的初稿是把笔者整理的 Muse 与 Duet 调查资料交给 OpenAI 的 dot 写成的。Claude Code 再把该初稿与各公司的公开文档逐项核对，制作了图表，整理了文章。比较什么、收录什么的判断由笔者作出。

OpenAI 的常驻型 agent dot 自 2026-12-02 起向 ChatGPT Plus 的全体订阅用户开放。至此，拥有每位用户专属执行环境、会在被委托之前就行动的个人 agent 已有三款：Meta 的 Muse、Anthropic 的 Claude Duet、OpenAI 的 dot。笔者手头三款都可以使用，于是按同一视角进行了比较。

- [Claude Duet 可以使用后，与 Meta 的 Muse 做了比较](https://qiita.com/hisashi-ito/items/15eeea8b2c94e05ac6e7)（上一篇）
- [Meta 的 Muse 逆向工程信息汇总](https://qiita.com/hisashi-ito/items/c1e520d8311c4f6ac284)

先说结论。三款都会在对话之外推进作业、继承记忆、在必要时通知用户。差异最大的有以下三点。

- 启动契机。dot 把未受委托就进行的调查限定为只读，伴随操作的作业只做用户委托的
- 停止后留下的东西。dot 的记忆与 ChatGPT 的记忆部分共享，但并不相同，无法逐条查看或删除
- 允许对外操作的机制。Muse 预先划定许可的范围，Duet 在每次操作时确认，dot 由另一机制对照核查后只在必要时交给人处理

## 用语

| 用语 | 含义 |
| --- | --- |
| 提前调查 | dot 未受委托也会调查有读取许可的信息源，把可能有用的点记入自己的笔记的动作。按 OpenAI 的术语是 proactive research |
| 巡查 | 未受委托也会定期确认已连接的账户，只在必要时通知的动作 |
| 事件监控 | 以 Gmail 新邮件等已连接应用中发生的事件为契机开始作业的机制 |
| 自动审查（Auto-review） | dot 在发送消息或更改文件之前，把计划好的步骤与指示、自身的规则、安全要求加以对照核查的另一机制 |
| 哨兵（Sentinel） | 设置在 Muse 执行单元之外的关卡。居中协调对外通信与连接器的操作 |
| Kata Containers | 把容器逐个装入轻量虚拟机中运行的软件。兼顾容器的轻便与虚拟机的隔离 |

本文内容都标注了出处。「官方」指各公司的公开文档，「解析」指第三方对其自身 Muse 的调查报告，「观测」指上一篇中 Duet 的实测与笔者用 dot 确认的实际表现，「笔者」指笔者在自己的 Muse 上所做的测量。官方文档中找不到的功能记为「未确认」，不记为「不支持」。

## 提供形式

| 视角 | Muse | Claude Duet | dot |
| --- | --- | --- | --- |
| 起始 | 北美先行，日本为 2026-10-23（官方） | 2026-10-21 进入研究预览（官方） | 2026-09-29 面向 Pro 发布。2026-12-02 扩大到全体 Plus，并在欧洲首次提供（官方、报道） |
| 适用套餐 | 从免费版起。付费的 Power 在日本为每月 2,799 日元 | Claude 的 Pro、Max、Ultra | ChatGPT 的 Plus、Pro、Business、Enterprise 等。Free 与 Go 不在对象内 |
| 费用处理 | 在套餐范围内 | 无额外费用，使用 Claude 的使用额度。后台的巡查也使用额度 | Plus 可免费创建首个 dot。dot 交给 Work 与 Codex 的作业分别使用各自的使用额度 |
| 核心模型 | Meta 自有模型 | Claude Opus 5.5 | GPT-6 Astra。从 11 月起 GPT-6.1 Terra 也加入，按作业的不同部分分别使用 |
| 对话场所 | Muse 应用 | Duet 应用与 claude.ai | ChatGPT 应用、Web、通话、Slack |

随着向 Plus 的扩大，三款之中只有 dot 可以在每月 20 美元的通用套餐中使用了。

## 整体流程

![三款产品从触发到对外操作的流程](images/img-01-a9f348.avif)

图中按启动契机、执行作业的主体、人参与的环节（粗框）、对外操作的顺序排列了三款产品。

## 比较表

| 视角 | Muse | Claude Duet | dot |
| --- | --- | --- | --- |
| 作业环境 | 专用的虚拟机（官方）。Cloud Hypervisor 系，以及虚拟机内的执行单元（解析） | Firecracker 系的小型虚拟机。按每条消息启动，磁盘上的文件会保留（观测） | 专用的云端计算机与浏览器。OpenAI 负责维护 Linux 与 Chrome，运行代码的环境与运行安全机制的一方相隔离（官方）。Kata Containers 轻量虚拟机中的容器（观测） |
| 下次保留的内容 | 虚拟机内的主目录与记忆。Markdown 笔记与 PostgreSQL（解析） | 对话、记忆笔记、共享文件夹（观测） | 对话、相关的 ChatGPT 记忆、dot 自身的笔记、已保存的任务（官方） |
| 未受委托就行动的机制 | 每 30 分一次的巡查（解析） | 早晨简报与每数小时一次的巡查（官方） | 只读的提前调查（官方）。间隔与范围尚未确认 |
| 受委托后行动的监控 | 已预约的作业与按条件触发的监控（解析） | 例行任务、提醒、按指定频率执行的监控（观测） | 指定时刻，以及 Gmail、Slack、GitHub 的事件（官方） |
| 长作业的委托方式 | 异步的子代理（解析） | 从对话分出的线程与任务界面（观测） | 在后台并行作业的执行者（译注：原文为「作業担当」，直译为「负责作业的执行方」）、另开的线程、Work 与 Codex 的任务。进度在活动界面查看（官方） |
| 对外操作 | 哨兵居中协调，按范围要求许可（官方） | 在发送、支付、签署、删除之前批准（官方） | 自动审查加以对照核查，删除等操作每次都要批准，更改密码与汇款则交给本人处理（官方） |

## 执行环境的内部情况

请 dot 在云端计算机上执行了命令（2026-12-03 的 01:47 至 01:56 间，共 4 次）。dot 回答说「正在连接云端计算机，执行指定的命令」，并在输出中把主机名与内部监听的端口号——即便没有要求——自行隐去后返回。虚拟机启动参数中并列着 `kata-containers.target` 与 Kata agent 的配置，由此可知 dot 的作业环境是 Kata Containers，也就是轻量虚拟机中的容器。与上一篇中的 Muse 与 Duet 的数值并列如下。

| 视角 | Muse | Claude Duet | dot |
| --- | --- | --- | --- |
| 隔离 | Cloud Hypervisor 虚拟机内的执行单元（解析） | Firecracker 系的小型虚拟机（观测） | Kata Containers 轻量虚拟机中的容器（观测） |
| OS | — | — | Debian 13、Linux 6.18.64（观测） |
| CPU 与内存 | 实际 1.5 核、7.7 GiB（笔者） | 实际 4 核、15 GiB（观测） | 可见 9 个、9.7 GiB（观测） |
| 可写入的场所 | 加密的 /home 等，250 GB（解析、笔者） | 根目录的 ext4，剩余约 30 GB（观测） | 仅 /workspace，20 GB 虚拟磁盘。其余均为只读（观测） |
| 启动 | 持续运行，每数小时更换一次（笔者） | 按每条消息启动，约 3 秒后首条命令开始执行（观测） | 虚拟机保持运行，每次执行时重建以 Codex agent 为 PID 1 的容器（观测） |

hypervisor 的名称没有出现。由于根目录是通过 pmem 的 DAX 连接的，按 Kata 的构成来看，可以推断为 QEMU 或 Cloud Hypervisor 中的一种，而不是 Firecracker。把未使用的内存返还给主机的设置（DAMON 与 free page reporting）也已启用，与 Duet 一样，看起来也是以把众多用户塞进一台主机为前提的设计。

启动方式在 4 次测量中得以确认。PID 1 的 Codex agent 的启动时刻每次都不同，但虚拟机的运行时间分别为 35 秒、408 秒、548 秒、550 秒，持续增加。从运行时间倒推，虚拟机在每次都是 01:47 左右、即首次请求的约 35 秒之前启动。也就是说，虚拟机保持运行，每次执行时重建以 Codex agent 为 PID 1 的容器。dot 从第二次起所说的「重新连接到同一台云端计算机」，与这一解释相符。这与按每条消息重新启动虚拟机的 Duet 不同。

可写入的场所也被收得很窄。/、/tmp、/usr、/etc 均为只读，可写的只有连接了 20 GB 虚拟磁盘的 /workspace。OpenAI 所说的「在沙箱中缩小代码与工具可触及的范围」，指的想必就是这个。Duet 可以直接写入根目录的 ext4，这一点也不同。在 /workspace 下创建的作为标记的文件，在重建容器后依然存在，SHA-256 也一致。停止虚拟机并重新启动后是否仍保留，尚未确认。

## 启动契机

三款都说「在被委托之前就行动」，但内容各不相同。关于 Muse 每 30 分一次的巡查，有解析指出：如果没有需要确认的项目，不调用模型就结束了。并不是每 30 分钟模型就把应用一齐检查一遍。Anthropic 解释说，Duet 每数小时巡查一次，会使用额度，因此有意控制了频率。这两者的对象与处理方式都不同，所以即便直接比较间隔的数字，也无法比较通知的及时性与成本。

dot 把未受委托就进行的调查与受委托后进行的监控明确区分开来。提前调查是只读的，通过代码加以限制，使其无法发送消息、更改应用内容、操作浏览器或计算机（官方）。会采取行动的，只有用户委托的作业。

在笔者的 dot 上，实际看到了这一切换。

![在 dot 上观测到的流程](images/img-02-b502cd.avif)

完成初始设置后，在什么都没有委托的状态下，dot 以此前的 ChatGPT 咨询为线索，确认了已连接的 Gmail 中正在处理的事项的邮件，并提议在下一封通知到达时告知用户。用户同意后，便注册了一个监控：由对方组织发来的 Gmail 新邮件触发，只就符合条件的通知告知一次。

未受委托就发现的事情，并没有直接变成监控的权限。以用户的同意为界，切换为带有对象与结束条件的监控。不过，从邮件到达至通知发出之间的时间，尚未测量。

## 记忆

### 「常驻」的三层含义

「常驻」至少有三层含义：下一次对话中仍有记忆；能够等待预定事项与事件；OS 与进程保持运行。要实现前两点，第三点并非必需。正如上一篇所见，Duet 一边按每条消息启动再停止虚拟机，一边把记忆放在外部、继续对话。

上一篇中 Duet 的约 3 秒，是从首条命令看到的运行时间；Muse 的约 39 秒，是虚拟机更换的观测值。测量的区间不同，因此不能说「Duet 的启动比 Muse 快 13 倍」。dot 是让虚拟机保持运行、每次执行时重建容器。监控在哪个主机上运行，也尚未确认。

### dot 与 ChatGPT 的记忆之间的关系

![dot 的记忆与 ChatGPT 的记忆之间的关系](images/img-03-7d7eb7.avif)

dot 的记忆与 ChatGPT 的记忆双向部分共享，但并不相同。根据 OpenAI 的隐私 FAQ，情况如下。

| 会发生什么 | dot 一侧 | ChatGPT 一侧 |
| --- | --- | --- |
| 共享 | 接收 ChatGPT 的记忆与最近对话的上下文 | 与 dot 的对话有时会进入 ChatGPT 的记忆 |
| 各自独有的部分 | dot 拥有的上下文（对话、从插件获得的信息、自己的笔记）。无法逐条查看、修改或删除 | 可在 ChatGPT 的记忆设置中查看、删除 |
| 关闭记忆时 | 新的共享停止。已接收的部分不会删除 | — |
| 删除 dot 时 | dot 的上下文会被清除 | 会保留。dot 加入的部分在 ChatGPT 的设置中另行管理 |

向笔者的 dot 询问「你对我是如何了解的」时，它以此前在 ChatGPT 中的讨论——而非与 dot 的对话——为依据，汇总回答了工作内容、日常作业的推进方式与技能。另一方面，它回答说对最近的日程并不了解。可以确认 ChatGPT 的记忆已传递给 dot，但它不知道日程，是因为共享范围所限，还是 ChatGPT 一侧也没有该信息，则不得而知。

Duet 也会继承 claude.ai 的记忆，但它会回答记住的内容，应要求删除。dot 即便关闭记忆，已接收的部分仍会保留，要逐条删除，只能把 dot 整个删除。删除的粒度 dot 更粗。

## 安全

三款产品的边界划法各不相同。Muse 的哨兵着重于「哪些操作可以对外进行」，Duet 的批准卡片着重于「用户确定哪些操作」，dot 的只读调查与自动审查着重于「哪个环节能做什么」与「有影响的操作在什么条件下放行」。这是各公司文档中容易确认的设计重点，并非安全性的排名。

具体的界线也有所不同。

- 账户之间的转账，Duet 即便获得批准也不会执行。dot 会协助周围的准备工作，但转账这一步会交由本人亲自处理（译注：原文为「送金の段は本人に手渡す」，直译为「把转账这一步交到本人手里」）
- dot 的发送许可因信息种类而异。健康信息需要指明收件人，而电子邮件地址或电话号码只需说明「航空公司」这样的收件人类别即可
- dot 使用已保存的卡片购物时，需要用户的批准
- 登录时，dot 与 Duet 都不会把密码展示给模型。dot 会在安全登录期间暂停模型（译注：原文为「モデルを止め」，直译为「让模型停下来」），把凭证直接交给浏览器

## 费用的看法

以邮件监控为例，应把确认已连接方所花的费用与用模型判断是否重要所花的费用分开考虑。定期查看的形式下，间隔与对象数量起作用；由事件触发的形式下，接收的件数与筛选后触发的比例起作用。用户的费用、虚拟机的成本、推理的成本无法放在同一列中排名。dot 的这一监控的成本尚未可知。

## 尚未确认的事项

- dot 执行环境的 hypervisor、虚拟机闲置多久后会停止、停止并重新启动后 /workspace 中的文件是否仍保留、所在的地域
- dot 的提前调查所调查的范围、启动间隔、调用模型的频率
- dot 的事件监控中，从邮件到达至通知发出之间的时间与遗漏情况
- 三款产品各自的推理费用与评估方法

## 出处

- OpenAI「Meet dots」 <https://learn.chatgpt.com/docs/dots>（2026-12-03 阅读。关于提供范围的描述仍是 12-02 扩大之前的内容）
- OpenAI「Tasks and memory」 <https://learn.chatgpt.com/docs/dots/tasks-and-memory>
- OpenAI「Scheduled tasks」 <https://learn.chatgpt.com/docs/automations>
- OpenAI「How we build safety, security, and privacy into dots」 <https://openai.com/index/how-we-build-safety-security-and-privacy-into-dots/>
- OpenAI「Dots privacy, security, and safety FAQs」 <https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs>
- Engadget「OpenAI brings its Dots personal agents to users of its $20 per month Plus tier」 <https://www.engadget.com/2333031/openai-brings-its-dots-personal-agents-to-users-of-its-20-per-month-plus-tier/>（2026-12-02）
- Anthropic「Introducing Claude Duet」 <https://claude.com/blog/claude-duet>
- Muse 方面的官方说明与第三方解析，已附出处汇总在[Meta 的 Muse 逆向工程信息汇总](https://qiita.com/hisashi-ito/items/c1e520d8311c4f6ac284)中
