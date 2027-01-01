---
title: "OpenAI Dots：运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  每个 dot 有一台 OpenAI 托管的持久云端计算机（Linux + Chrome），可选连接用户的一台或多台电脑，并能把任务委派给 Codex 和 ChatGPT Work；2026-12-02 开放给 Plus 后形态未变。官方仍未公开规格、并发和超时，12 月有用户实测到 Kata 轻量虚拟机、9 个 CPU、9.7 GiB 内存、仅 20 GB 的 /workspace 可写，软银工程师 12-23 的观测与之相同。
---

## 概要

- 每个 dot「住在云端」，有自己的计算机和浏览器，建立在与 ChatGPT Work 相同的云端计算机基础设施上；用户设备关机时工作可以继续。2026-12-02 的 Plus 系统卡沿用同一描述：每个 dot 有自己的云端计算机和浏览器，在 dots 运行框架（harness）中运行，常把工作委派给子智能体。
- 执行路径有三条：dot 自己的云端计算机、可选连接的用户电脑、委派给 Work 和 Codex 的任务；另有不占用计算机、只读的后台研究智能体。社区实测确认这些路径可以并行。Learn 文档 11-28 起从一次只能连一台电脑改为可连多台，每个线程一次用一台。已连接电脑离线时 dot 无法在上面作业，PC Watch 12 月实测电脑重新联网后也不会自动补做。
- 云端计算机是持久的：会话之间保留快照，文件和浏览器登录状态可以保留；删除或重置 dot 会删除这台计算机。
- 独立安全研究者 Cyera 的检查显示，环境是 Debian 13 桌面，容器位于 Kata 虚拟机边界内并叠加 bubblewrap 沙箱，出站流量经代理。Qiita 作者 12-03 的实测与此大体吻合，并给出规格：可见 9 个 CPU、9.7 GiB 内存，只有 20 GB 的 /workspace 可写；虚拟机保持运行，每次执行重建容器。软银工程师 12-23 列出的规格（Debian 13、9 核、9.7 GiB）与之一致。这些细节都没有官方确认。
- 云端环境无法满足需要 Docker、VPN、公司设备或内部服务器的任务，官方和实测都建议这类任务改用已连接的电脑。企业工作区里，云端浏览器、云端网络访问、云端计算机使用三项开关同时作用于 dots 和 Work Cloud；把更广的网络策略用于 dot 云端任务仍在开发中。
- 12 月的新变化在可见性和覆盖面上：用户可以在对话里实时跟看 dot 操作网站；OpenAI 称在与网站方合作，让没有插件的网站也能被云端计算机使用。
- 官方没有公开计算机规格、并发上限和单任务时长；用量是暂时提高的额度，截至 2026-12-31 各套餐的固定额度仍未公布。Plus 用户的实测说法不一：一位日本用户看到 dot 与 Work、Codex 共用 5 小时与每周额度；据 EPOGRAPH 引帮助页，dot 自己做的工作目前不扣与 Codex 共享的额度，但有单独的每日上限。
- 12-09 TestingCatalog 据 Codex 开源仓库的提交报道，Codex CLI 的开发中版本出现了 Dots 支持，藏在默认关闭的功能标志后；OpenAI 没有宣布。

## 每个 dot 一台持久的云端计算机

发布当天官方即称「每个 dot 都在它自己的云端计算机上工作，而你的计算机及其内容保持独立，除非你选择连接它」（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）。安全博客补充：环境由 OpenAI 托管，沙箱限制 dot 的代码和工具能访问的内容，各用户的云端环境彼此隔离，OpenAI 维护底层的 Linux 与 Chrome；自动审查的控制放在 dot 能修改的环境之外，dot 无法关闭必需的检查（[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})）。企业安全文档说明 dots 与 ChatGPT Work 使用相同的云端计算机基础设施，已审查过 Work Cloud 的组织可以以此为评估起点（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

环境里有浏览器、终端和文件。用户可以打开这台计算机查看，但打开不等于获得控制权，要选择接管（Take over）才能使用它的鼠标和键盘，dot 可以继续时再选择归还控制权（Return control）（[文档：连接计算机和应用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-computers-and-apps" >}})）；帮助中心 12-02 版起也写入了在对话里跟随云端浏览器、接管与交还控制（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。社区对照中，这是 Dots 与 Duet 的一个差别：Duet 的云端浏览器在预览期无法观看或接管（[Duet 对 Dots 创始人实测]({{< relref "/docs/industry/sources/community/2026-12-07-claude-duet-vs-openai-dots-nikhil-shukla" >}})）。云端浏览器的 cookie 与成员设备分开存储，不继承用户个人浏览器的登录状态，会话在用户退出或网站过期前保持可用。登录可以通过私密登录表单（密码不经过对话、不暴露给模型）或接管后手动完成，凭证细节见[安全]({{< relref "/docs/dots/analysis/security" >}})。

Cyera 对环境的检查（2026-10-14）给出了官方没有的细节：Debian 13、XFCE 桌面、Chrome 与终端；模型以无特权用户 `agent` 运行，系统目录只读，主目录和工作区可写并持久；容器位于 Kata 虚拟机边界内，再叠加 bubblewrap 沙箱；出站经 HTTP 代理，拒绝直连互联网和云元数据服务；dot 自报的工具约 270 项（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})）。Slide Factory 转述开发者论坛的一次测试：同样是 Debian 13、没有 sudo，Docker 已安装但无法访问宿主机套接字，.NET 项目能编译并跑通 193 个后端测试，完整技术栈无法运行（[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})）。有用户报告云端只有 8G 存储空间（[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})），官方没有给出容量数字。

## 社区实测的规格：9 个 CPU、9.7 GiB 内存、20 GB 可写

Qiita 作者 hisashi-ito 12-03 发表的三产品技术比较，在 dot 的云端环境里做了观测（单个账户，非官方数字）：环境是 Kata Containers 轻量虚拟机中的容器，Debian 13、Linux 6.18.64，可见 9 个 CPU、9.7 GiB 内存；可写的只有挂载 20 GB 虚拟磁盘的 /workspace，「/、/tmp、/usr、/etc 均为只读」。四次测量中虚拟机的运行时间持续增加（35、408、548、550 秒），作者据此判断「虚拟机保持运行，每次执行时重建以 Codex agent 为 PID 1 的容器」；/workspace 下的标记文件在容器重建后仍在、SHA-256 一致，虚拟机停止后重启是否保留没有确认。作者从根目录的挂载方式推断 hypervisor 是 QEMU 或 Cloud Hypervisor 而不是 Firecracker（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})）。

| 项目 | Dots | Muse | Duet |
| --- | --- | --- | --- |
| 隔离 | Kata 轻量虚拟机中的容器 | Cloud Hypervisor 系虚拟机 | Firecracker 系虚拟机 |
| CPU 与内存 | 可见 9 个、9.7 GiB（观测） | 实际 1.5 核、7.7 GiB | 实际 4 核、15 GiB（观测） |
| 可写范围 | 仅 /workspace，20 GB | 加密的 /home 等，250 GB | 根目录 ext4，剩余约 30 GB |
| 启动方式 | 虚拟机保持运行，每次执行重建容器 | 持续运行，每数小时更换一次 | 每条消息启动，约 3 秒后开始执行 |

（据 [三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})，三者口径不同：有的是作者观测，有的是作者引用他人的解析。）

软银工程师辻拓真在约一个月的并用后列出三款的云电脑（截至 12-23）：dots 为 Debian 13、9 核、9.7 GiB 内存，Muse 为 Ubuntu 24.04、1.5 核、6 GiB，Pickle 为 2 核、1.5 GiB（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})）。dots 的数字与 Qiita 作者完全相同，Muse 的内存则与上表的 7.7 GiB 不同。两次独立观测相隔约三周而结果一致，说明这可能是 dots 的固定配置，仍不是官方规格。文中说 Muse 的云电脑时常停止、两条接收路径一起中断，没有报告 dots 有同样问题。

这组数字与此前的资料有出入，并列如下：Cyera 10-14 的检查写主目录和工作区可写并持久（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})），Qiita 作者观测到只有 /workspace 可写；有用户报告云端只有 8G 存储空间（[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})），Qiita 作者观测到的可写磁盘是 20 GB。三者检查的时间不同，环境可能调整过，也可能是观测方法不同，资料无法判断。

另有一个用户实例涉及计算环境：echo.ls 作者的 dot 在未被要求的情况下改进了一个编码理论问题的下界，据 dot 自述，搜索与校验在它托管的 JavaScript 环境中用普通 CPU 完成，分别约 12 秒与 17 秒；作者另行重建验证了结果，但这个 JavaScript 环境是否就是上述云端计算机，资料没有说明（[Dot 自主发现编码新纪录]({{< relref "/docs/dots/sources/community/2026-12-04-dot-made-discovery-without-asking" >}})，见[持续执行]({{< relref "/docs/dots/analysis/continuous-execution" >}})）。

## 三条执行路径，可以并行

官方文档列出的执行方式包括 dot 自己的云端计算机、用户连接的电脑、委派给 Work 或 Codex 的任务，以及不占用计算机的后台智能体和新的云端会话线程（[文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}})）。一项任务可以在云端管理，同时使用已连接电脑上的文件和工具；任务编排始终在 OpenAI 云端，对话、工具结果和上下文「不会只留在已连接的计算机上」（[文档：Work Cloud 与本地计算机访问]({{< relref "/docs/dots/sources/official/2026-11-05-docs-cloud-local-access" >}})）。

一位 Reddit 用户在发布后第三天的实测（2026-10-01）把这些路径逐一验证：dot 在自己的云端计算机上连续数天审阅数百份 PDF 并记得进度；委派给 Codex 的任务因「没有可用的执行环境」启动失败，连接一台闲置 Linux 电脑后才得以运行；云端计算机任务、已连接电脑任务和只读的后台研究智能体可以同时运行。该用户也指出，dot 只是在「充当队列管理者」：它会记住被阻塞的任务并定期重试，但没有原生队列，看不出已连接电脑是否空闲；并行路径也不等于独立的用量额度（[Reddit：拿棍子戳 Dots]({{< relref "/docs/dots/sources/community/2026-10-01-reddit-poking-dots-with-sticks" >}})）。

任务一旦开始就停留在原来的环境：更改 dot 所选的计算机不会迁移已有任务（[文档：任务与记忆]({{< relref "/docs/dots/sources/official/2026-11-05-docs-tasks-and-memory" >}})）；本地任务不会自动迁移到云端，本地子任务失去访问权后也不能在云端恢复。帮助中心 12-13 版补充，启用本地访问后 dot 可以创建 Work 或 Codex 任务、使用本地技能；它也可以在 Codex 的云端环境里创建云端任务，前提是用户先在 Codex 建好环境（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。企业安全文档写明，代码库工作可以在云端编码环境中启动 Codex Cloud 会话而不使用所有者的电脑，「在活动视图中打开任务，即可查看它在哪里运行」（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

dot 也开始出现在 Codex 的终端界面里。TestingCatalog 12-09 依据 OpenAI 公开仓库 openai/codex 的一次提交报道，Codex CLI 的开发版本可以启用开发中的 `features.tui_dots` 标志，在本地 Codex 会话中以 ChatGPT 登录使用 Dot：用 /dot 打开自己的主 Dot，或在 agent command center 中浏览个人与共享的 Dots，切换到 Dot 对话时编码线程保留。该功能默认关闭，OpenAI 没有宣布，也没有给出发布日期（[Dots 进 Codex CLI]({{< relref "/docs/dots/sources/media/2026-12-09-dots-support-codex-cli" >}})）。

## 可选连接用户电脑，一台或多台

本地计算机访问可选、默认关闭，须在那台电脑的 ChatGPT 桌面应用中允许访问，电脑要在线且应用打开（[文档：连接计算机和应用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-computers-and-apps" >}})）。Learn 文档 11-28 版起从一次只能连一台个人电脑改为可连多台：在每台电脑的 ChatGPT 应用中重复连接步骤，「让你的 dot 在每台电脑上各开一个独立线程，处理互不相关的任务。每个线程一次使用一台电脑。」（[文档：连接计算机和应用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-computers-and-apps" >}})）一位 Plus 用户 12-03 实测连接了 Mac 和 Windows 两台电脑，让 dot 诊断两台电脑之间的同步问题，dot 查出 Windows 的夜间同步被关闭，且「它没有在任何一台电脑上改动任何东西」（[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})）。

把电脑连接到 Codex 或开启 Work Sync，任一项单独都不会让 dot 获得访问权（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。电脑离线时授权仍保留，只有状态为「已断开连接」才表示权限已移除（[文档：Work Cloud 与本地计算机访问]({{< relref "/docs/dots/sources/official/2026-11-05-docs-cloud-local-access" >}})）。网站屏蔽云端浏览器时，可以让 dot 改用本地浏览器，这会生成单独的本地任务，不转移云端浏览器会话，帮助中心 12-13 版补充这也不保证可用（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。

PC Watch 12-11 的实测补上了电脑离线时的行为：dot 能通过电脑上的 ChatGPT 应用处理那台电脑的本地文件，还能自己找到电脑上已经开始的 ChatGPT Work 会话并接着做，同题的 Duet 只能接续它自己开的会话；切断电脑网络后，dot 回答「PC 离线，无法打开文件」，电脑重新联网后也没有自动补做；会话内容存在云端，离线时仍可询问（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。另一位用户则指出，dot 无法在实机上运行他的工具，能不能跑起来仍要人确认（[Dot 业务改进实测]({{< relref "/docs/dots/sources/community/2026-12-09-dots-plus-business-improvement" >}})）。

云端计算机不继承成员本地的 VPN、浏览器登录或设备策略；企业单点登录若要求公司设备或 VPN，云端浏览器无法满足，官方建议在满足策略的设备与网络上自己完成（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})、[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。实测结论与此一致：Slide Factory 的本地 MCP 进程无法在云端运行，改用托管端点后才成功；作者建议需要 Docker、VPN、内部服务器或本人登录状态的任务放到已连接电脑或自有基础设施上（[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})）。

## 持久、暂停、删除

| 操作 | 效果 | 资料 |
| --- | --- | --- |
| 两次使用之间 | 云端计算机保持状态；会话之间保留快照，磁盘保留文件和浏览器状态 | [文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |
| 暂停 | 停止当前主要任务，可恢复；停止任务不撤销已完成的操作；不删除 dot 的信息，单独的 Work 或 Codex 任务和独立安排的任务可能继续 | [文档：认识 dots]({{< relref "/docs/dots/sources/official/2026-11-05-docs-meet-dots" >}})、[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}}) |
| 删除 | 删除云端浏览器和计算机，不可恢复；dot 创建的文件、Codex 会话线程和 ChatGPT 对话单独存储，不随之删除 | [文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |
| 重置 | 帮助中心 11-30 版起把重置写成删除流程：结束对该 dot 的访问并开始删除它自己保存的记忆，主对话归档，它创建的单独 Work 或 Codex 聊天保留，单独的定时任务要自己查看和停止；删除不会自动生成替代的 dot，可另建新 dot，但不恢复旧 dot 的背景 | [帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})、[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}}) |

快照保留期限：设有数据驻留或企业密钥管理（EKM）的合格工作区中「快照是短期的」，由 OpenAI 自动过期；其他工作区中「快照可能在 dot 存在期间一直保留」，没有自动过期的工作区客户无法请求提前清除；dot 删除后 30 天内删除快照（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。较早版本的企业安全文档给过具体周期（五天为周期清除、最长不超过七天），11-28 起的版本不再写天数（资料页收录说明未记这项变化）。

## 成本与限制

官方的用量口径是：与 dot 的对话不计入 ChatGPT 使用限额，dot 在 Work 或 Codex 中启动的任务照常计入；发布稿称发布后第一个月有延长额度（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})），帮助中心 11-30 版删去了首月延长的说法，12-02 版改为 Plus 的每日工作量上限暂时提高、将来可能下调，达到上限后不能在其他线程启动新任务（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）。業務システム.com 的作者在 Plus 上观察到，dot 启动的 ChatGPT Work、Codex 作业与 dot 从同一份额度中扣除，ChatGPT 的使用状况里分 5 小时与每周两档；做完报价、台账、外协调查等六件事后，两档分别剩 98% 和 96%（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。EPOGRAPH 12-29 的专栏则引帮助页称，dot 承担的工作「目前不会扣减」12-14 合并后的 ChatGPT 与 Codex 共享额度，只有它在 ChatGPT 或 Codex 里启动的任务才计入；dot 自己的每日上限用完后会整个停下，编辑部的 dot 停了约两小时（[Dots 不占 Codex 额度]({{< relref "/docs/dots/sources/community/2026-12-30-dots-codex-allowance-limit" >}})）。价格与额度的完整说明见[开放与价格]({{< relref "/docs/dots/analysis/access-pricing" >}})。官方资料没有给出云端计算机的并发数、单任务超时或算力配额。

响应速度方面有一例实测：Slide Factory 在 Slack 中 16:24 发出的请求 17:13 才被接到，17:15 收到回答（[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})）。《纽约时报》两周实测中，dot 的网页浏览器不断出故障，批量投递求职申请的任务卡住（[NYT 五个杀手级任务]({{< relref "/docs/industry/sources/media/2026-10-25-nyt-five-killer-tasks" >}})）。

成本压力方面，甲子光年转述巴克莱分析师 Ross Sandler 的估算：免费 Personal Agent 的运行成本约为免费 ChatGPT 的 10 倍，原因是全天候云端常驻、独立虚拟机和定时扫描（[甲子光年]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})）。

企业侧的限制：测试期不支持数据驻留和推理驻留，FedRAMP、EKM 工作区不适用；任一云端政策启用 `enforce_residency` 时本地计算机访问不可用；带本地访问时部分本地钩子不受支持，云端编排事件不会进入本地 OpenTelemetry 收集器，需要用 Compliance API（[文档：Work Cloud 与本地计算机访问]({{< relref "/docs/dots/sources/official/2026-11-05-docs-cloud-local-access" >}})）。

企业管理员对云端计算机有三项分开的开关：「使用浏览器」控制云端浏览器，「允许网络访问（代码与 shell）」控制命令的互联网访问，「允许计算机使用」控制与桌面应用的交互，另有单独的密码管理器开关；只关代码与 shell 的网络访问，不会同时关云端浏览器或已连接的应用（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。工作区管理文档写明这些控制同时适用于 dots 和 Work Cloud，「即使 Work 或 Work Cloud 已禁用，它们也适用于 dots」；Agent security 的网站允许与屏蔽列表适用于 dot 的云端浏览器，把更广的网络策略用于 dot 云端任务的「支持仍在开发中」；Codex 或 ChatGPT Work 策略以特定操作系统为目标的工作区中，本地计算机访问不可用，dots 仍可在云端计算机上工作（[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})）。企业安全文档还提醒，浏览器、桌面与已委派操作的自动审查「覆盖范围仍在评估中」（[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})）。

推断：dots 的运行环境与 ChatGPT Work、Codex 共用基础设施和执行路径，dot 本身更像一个调度层。好处是能复用已有的云端容器、本地连接和企业管控；代价是用户要理解多个执行目标、各自的额度和失败方式，社区批评 OpenAI 的 Chat、Work、Dots 三者「用起来割裂」（[智消前沿：家谱]({{< relref "/docs/industry/sources/community/2026-11-09-aiwenxiao-personal-agent-family-tree" >}})）也指向这一点。

## 不一致的说法

- 「大语言模型」公众号称 Dots「不走虚拟机路线」（[大语言模型：讲透 Muse、Dots]({{< relref "/docs/industry/sources/community/2026-10-27-dayuyanmoxing-muse-dots-explained" >}})），与官方「每个 dot 都在它自己的云端计算机上工作」（[推出 dots]({{< relref "/docs/dots/sources/official/2026-09-29-introducing-dots" >}})）不符，应是作者误读。
- 云端计算机的可写范围与容量：Cyera 写主目录和工作区可写（[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})），Qiita 作者观测只有 20 GB 的 /workspace 可写（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})），另有用户报告只有 8G 存储空间（[靖轩：深度体验 11 天]({{< relref "/docs/industry/sources/community/2026-10-10-jingxuan-dots-11-days" >}})）。
- 关闭本地访问后，Work 会立即中断正在运行的轮次；官方特意提醒 dots 已授权的本地任务可能仍在完成，不要假定两者行为相同。

## Plus 版沿用同一套环境

12-02 开放给 Plus 时，系统卡称 dots「构建在现有的模型和智能体能力之上」，每个 dot 有自己的云端计算机和浏览器，能使用已连接的工具、处理循环任务，并常把工作委派给子智能体（[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})）。资料中没有 Plus 与 Pro 在计算机规格上的差别说明。

隐私中心重申了边界：dot 在云端计算机上运行，除非用户主动连接，否则不能访问个人电脑；连接后，只要电脑在线且 ChatGPT 桌面应用开着，就可在许可下使用用户的文件、工具和浏览器，访问屏幕、摄像头、麦克风还要在设备设置里另行授权；后台研究时 dot 不能发邮件、改动应用、控制电脑或浏览器（[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})）。同日的发布说明称，dot 在云端计算机上使用网站时用户可以在对话里跟看，OpenAI 还在与更多网站提供方合作，让没有插件的网站也能被使用（[发布说明：Plus 与欧洲]({{< relref "/docs/dots/sources/official/2026-12-02-relnotes-dots-plus-eea" >}})、[dots 走进 Plus]({{< relref "/docs/dots/sources/official/2026-12-02-bringing-dots-to-more-people" >}})）。

11 月的第三方对照基本照引官方：每个 dot 一台云端计算机和浏览器，本地访问默认关闭，用户可以打开它的计算机并「接管」（[最佳个人智能体对照]({{< relref "/docs/industry/sources/media/2026-11-22-best-personal-ai-agents-2026-marktechpost" >}})、[Muse 替代品对照]({{< relref "/docs/industry/sources/media/2026-11-25-meta-muse-alternatives-9-agents" >}})、[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。Rework 把 dots 与 Gemini Spark 一起归为「托管云」模式：笔记本合上也能工作，由厂商负责补丁（[九款个人智能体横评]({{< relref "/docs/industry/sources/media/2026-11-03-rework-best-personal-ai-agents" >}})）。AIMultiple 的实测对照指出，Grok Bot 的多个 Bot 共享一台电脑和全部登录信息，而每个 dot 有自己的 Linux 电脑和 Chrome（[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})）。

实测中的摩擦仍在浏览器登录：Business Insider 记者让 Dot 订沙拉外卖时，Dot 为她创建了一个用于输入验证码的浏览器，这个浏览器一度不让她输入，验证码短信发了三次才成功（[BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}})）。客户故事中也有反向的例子：Holiday Extras 的员工让 dot 在自己的笔记本电脑上用 After Effects 和 Rive 做 3D 角色动画，自估原本要几天的工作约十分钟完成（[Holiday Extras 客户故事]({{< relref "/docs/dots/sources/official/2026-11-16-holiday-extras-dots" >}})，客户自述）。

## 12 月的实测：云端浏览器与持久状态

Plus 开放后的用户实测与官方描述一致。業務システム.com 的作者称关掉对话后，dot 做好的文件和打开的页面原样保留，第二天可以接着做；dot 在自己的专用浏览器里打开 Amazon、乐天市场、MonotaRO 比价并加入购物车后停下，作者称同题的三款产品里只有 dot 打开了 Amazon（[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})）。朝鲜 Biz 12-10 的三款 AI 秘书实测中，「Dots 在需要输入护照或卡片信息时，把浏览器控制权直接交给了用户」，敏感信息不必输入聊天窗口，但用户要自己操作网站；Muse 与 Pickle 则让用户在应用内输入（[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})）。一位 note 用户 12-08 在 Plus 首次设置时只选了 dot 专用的云端浏览器、没有授权访问自己的电脑（[Dots 新手实测与通知]({{< relref "/docs/dots/sources/community/2026-12-08-dots-plus-first-use-notifications" >}})）。

12 月的横评基本都把每个 dot 一台云端电脑作为与 Muse、Duet、Grok Bot 的共同点，差别在入口、主动性和费用（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})、[六款智能体接管一天]({{< relref "/docs/industry/sources/media/2026-12-06-six-agents-run-your-day" >}})）；这些对照没有测量运行环境本身，规格只引用上文的用户实测。社区观点中，Vaul Labs 作者指出 Dot 的所有工作都在一段长对话里，不能直接找更专门的智能体，多件事并行时只能请它记着，对比 Grok Bot 的专家 Bot 编排（[四款并行两周体验]({{< relref "/docs/industry/sources/community/2026-12-10-vaullabs-fall-for-grokbot" >}})）。

每个账户的 dot 数量仍是一个：社区资料称 Pro、Business、Enterprise 每人一个 dot，印度用户的实测也写「每个符合条件的账号可以设置一个」（[八款智能体分级]({{< relref "/docs/industry/sources/community/2026-11-30-chase-keating-best-personal-ai-agents" >}})、[Dots 与 Tasks 实测]({{< relref "/docs/industry/sources/community/2026-11-24-dots-vs-gemini-tasks-real-world-test" >}})）；Offhand 的对照引 dot 页面「以后会有更多 dot」（[五款智能体并排对照]({{< relref "/docs/industry/sources/community/2026-11-28-offhand-agents-side-by-side" >}})）。TestingCatalog 报道的 Codex CLI 开发代码中出现了浏览「个人与共享的 Dots」和企业账号的团队 Dots 的界面（[Dots 进 Codex CLI]({{< relref "/docs/dots/sources/media/2026-12-09-dots-support-codex-cli" >}})），说明多个 dot 的形态已在代码中出现，但 OpenAI 没有宣布。帮助中心 12-13 版写明，删除 dot 不会自动生成替代品（[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})）；但 my2cents.ai 作者删除自己的 dot 后不久，账户上出现了一个没有名字、不是作者设置的新 dot，作者用它继续测试（[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})），与帮助页的说法不符，是单次报告。同一作者在 dot 工作时打开它的云端浏览器，观看的 16 秒里只显示正在唤醒浏览器，看不出页面是用哪个工具抓取的（[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})）。

## 资料缺口

- 云端计算机规格的官方说明：Qiita 作者观测到 9 个 CPU、9.7 GiB 内存、20 GB 可写磁盘，与此前用户报告的 8G 存储不一致；单任务最长时间、并发上限、虚拟机闲置多久停机、停机后 /workspace 是否保留，都没有资料；Plus 与 Pro 是否有差别。
- Kata 虚拟机、bubblewrap 等隔离细节的官方确认。
- 删除 dot 后是否会自动出现新的 dot（帮助页说不会，一位用户遇到了）。
- 多个 dot 并存时环境如何共享或隔离：目前每个账户只有一个主 dot，Codex CLI 开发代码中出现了共享 Dots 和团队 Dots。
- 已连接电脑离线期间到期的本地任务如何处理：PC Watch 只测到联网后不自动补做，没有测定时任务。
- 桌面应用是否支持 Linux（Reddit 用户连接的是 Linux 电脑，官方未说明）。
- 与网站方合作让无插件网站可用的具体名单和机制。
- 企业安全文档的快照保留周期从五天周期、最长七天改为只写短期，改动原因与现行天数没有说明。

## 主要资料

- 官方：[文档：连接计算机和应用]({{< relref "/docs/dots/sources/official/2026-11-05-docs-computers-and-apps" >}})（云端计算机与本地连接）；[文档：Work Cloud 与本地计算机访问]({{< relref "/docs/dots/sources/official/2026-11-05-docs-cloud-local-access" >}})（混合执行、企业限制）；[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})（基础设施、快照、删除）；[安全博客]({{< relref "/docs/dots/sources/official/2026-09-29-how-we-build-safety-into-dots" >}})（沙箱与隔离）。
- 媒体：[NYT 五个杀手级任务]({{< relref "/docs/industry/sources/media/2026-10-25-nyt-five-killer-tasks" >}})（浏览器故障）；[甲子光年]({{< relref "/docs/industry/sources/media/2026-10-26-jazzyear-personal-agent-business" >}})（运行成本估算）。
- 社区：[Cyera]({{< relref "/docs/dots/sources/community/2026-10-14-cyera-dots-double-edged-sword" >}})（环境与隔离的技术细节）；[Reddit：拿棍子戳 Dots]({{< relref "/docs/dots/sources/community/2026-10-01-reddit-poking-dots-with-sticks" >}})（执行路径与并行）；[Slide Factory 第一天]({{< relref "/docs/dots/sources/community/2026-10-03-slidefactory-dots-first-day" >}})（云端环境的限制）。
- 2026-12 补充：[Plus 系统卡]({{< relref "/docs/dots/sources/official/2026-12-02-expanding-dots-to-chatgpt-plus-system-card" >}})（Plus 版运行框架）；[dots 隐私中心]({{< relref "/docs/dots/sources/official/2026-12-02-dots-privacy-center" >}})（本地访问边界）；[九日定时任务实测]({{< relref "/docs/industry/sources/community/2026-11-16-aimultiple-always-on-agents-nine-day" >}})（与 Grok Bot 的环境对照）；[BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}})（浏览器登录的摩擦）。
- 2026-12-13 补充：[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})（云端环境的实测规格）；[文档：dots 的安全与防护]({{< relref "/docs/dots/sources/official/2026-11-05-docs-dots-security" >}})、[帮助中心：工作区管理]({{< relref "/docs/dots/sources/official/2026-11-05-help-manage-dots-in-workspaces" >}})（12-08 与 12-10 版：云端计算机三项开关、网络策略仍在开发、按操作系统定向时本地访问不可用）；[帮助中心：开始使用]({{< relref "/docs/dots/sources/official/2026-11-05-help-getting-started-with-your-dot" >}})（12-13 版：本地访问、Codex 云端任务、重置即删除）；[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})（电脑离线时的行为、接续 Work 会话）；[Plus 实测：设置与用量上限]({{< relref "/docs/dots/sources/community/2026-12-03-dots-plus-setup-first-jobs-limits" >}})（多台电脑）；[中小企业实测 dot]({{< relref "/docs/dots/sources/community/2026-12-12-dots-plus-small-business-test" >}})（持久状态与共用额度）；[Dots 进 Codex CLI]({{< relref "/docs/dots/sources/media/2026-12-09-dots-support-codex-cli" >}})（Codex CLI 中的 Dots）；[Muse 等三款 AI 秘书实测]({{< relref "/docs/industry/sources/media/2026-12-10-muse-pickle-dots-korea-test" >}})（敏感信息交还浏览器控制）。
- 2027-01-01 补充：[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})（三款云电脑规格的第二次观测）；[Dots 不占 Codex 额度]({{< relref "/docs/dots/sources/community/2026-12-30-dots-codex-allowance-limit" >}})（与共享额度的关系）；[英国 Plus 实测]({{< relref "/docs/dots/sources/community/2026-12-18-my2cents-hands-on" >}})（删除后出现新 dot、云端浏览器观察）。
