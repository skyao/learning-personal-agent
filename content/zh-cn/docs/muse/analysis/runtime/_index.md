---
title: "Meta Muse：运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  每个用户一台云端 Linux 虚拟机，智能体跑在虚拟机内的容器里，凭证、审批、出站检查放在容器之外；计算按需拉起、空闲即回收，状态只靠一块 100 GB 加密卷延续。11 月起多了用户自己的 Chrome 和 Mac 两个本地执行面，12 月中旬又有了 Windows 应用；12 月起用户可以把整台虚拟机切到 Meta 也看不到内部的 Confidential VM。12 月中旬的社区实测里，Muse 会在自己的虚拟机上写常驻程序交给 systemd 托管，云端浏览器的登录状态和购物车与用户设备分开。12-21 的 Muse Network 在每台虚拟机里加了第二个容器，专门跑与别人的 Muse 的对话。
---

## 概要

- **一人一台云端虚拟机，智能体跑在容器里。** 官方称每个用户有一台专用的 Linux 虚拟机 Muse Secure VM，智能体和用户数据都在里面；harness（内部代号 Hatch）运行在虚拟机内的 systemd-nspawn 运行时容器（runtime cell）中，凭证代理、审批、出站检查 Sentinel 等服务放在容器之外。这一层次已有三份独立拆解和用户自己的实测相互印证，是同类产品中公开得最细的运行环境。
- **「常驻」是产品体验，计算并不常驻。** 实测显示虚拟机空闲几分钟到几十分钟就被回收，再次使用时冷启动一台新机器，挂上原来的加密用户卷；两天内换了 9 台、宿主 CPU 在 AMD 与 Intel 之间切换。跨机器延续的只有加密的用户卷。10 月实测的配置是 2 vCPU、约 8 GB 内存、约 100 GB 用户卷，空闲内存被气球驱动大量回收；12-10 台湾免费方案的社区实测为 4 vCPU、7.8 GiB 内存、150 GiB 家目录，分层结构不变。12-23 日本软银工程师的观测又是 1.5 核、6 GiB（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})）。官方至今没有公布规格，但 12-21 的工程文章写明「VM 可以休眠，Muse Network 连接可以唤醒它们」（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})），与实测看到的按需拉起一致。
- **环境对用户高度开放。** 用户可以看到命令、子智能体和浏览器，接管浏览器，安装软件，甚至打包导出整个根文件系统；Meta 称导出是「预期中的行为」。开放带来了可审计性，也让架构细节（以及攻击面）完全公开。
- **网页操作分两条路。** 默认是云端的 Chromium（独立租用的浏览器虚拟机，或回退到本机容器），出口在云与 CDN 网段，常被网站识别和拦截；2026-11-13 上架、11-20 正式宣布的 Chrome 扩展让 Muse 在用户自己的浏览器标签组里操作。Mac 应用则在本机读取文件和 Messages，12-15 前后 Windows 11 原生应用也上线（[Windows 应用]({{< relref "/docs/muse/sources/media/2026-12-16-windows-app-thurrott" >}})），形成云端为主、本地补充的混合结构。
- **隔离边界有两处公开的弱点。** 容器与虚拟机共享内核，第三方研究称内核逃逸后进程可经虚拟机自己的公网 IPv6 绕过 Sentinel；Meta 也写明默认的 Secure VM 不阻止 Meta 在运营必要时访问数据。12-03 前后，运行在专用硬件上的 Confidential VM 作为可选项上线，与 Secure VM 双向切换；代价是语音、电话、Muse Mail 等功能暂不可用。
- **Muse Network 沿用一人一台虚拟机，并多隔出一个容器。** 12-21 起两个人的 Muse 可以直接协作，官方称消息从一台虚拟机直达另一台，中间没有中继；每个对话在主智能体容器之外的对等单元（peer cell）里各用一个容器，没有凭证，内存和 CPU 预算单列。这些是 Meta 自述，没有独立验证。（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})）
- **12 月中旬的社区实测：虚拟机被当作自己的服务器用，也带来摩擦。** 台湾一位作者实测，Muse 为接收自建工单系统的消息，自己写程序放在云端电脑上交给 systemd 托管，经 WebSocket 保持连接，约两小时后订阅失效；另一位台湾作者看到它自己代管 Podcast 的 mp3 和 RSS。云端浏览器与用户设备分开：日本作者发现 Muse 放进乐天购物车的商品在自己手机上看不到；香港站长称授权后 Meta、Pinterest、Google 先后发出可疑登录警告，核对后都是 Muse 在云端登录所致；台湾作者遇到浏览器停在等登录时，界面上没有停止任务按钮。（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})、[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})、[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）
- **算力来自 AWS 和自家机房。** AWS CEO 在 re:Invent 上称 Muse 跑在数千万个 Graviton 核心上；早前的实测看到的宿主 CPU 是 AMD 和 Intel。

## 每个用户一台虚拟机，智能体在容器里

官方的说法从发布起没有变：[发布稿]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})称每位用户有一台专用虚拟机，「同时容纳智能体和个人的数据」，并自带浏览器；[安全架构文章]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})写明这是一台隔离的 Linux 机器，用于编译智能体写的代码、开发自定义技能、处理并发子智能体和定时任务，是用户放入 Muse 的一切内容的「记录系统」。各地上线稿沿用同一表述（[日本]({{< relref "/docs/muse/sources/official/2026-10-23-japan-launch" >}})、[澳大利亚]({{< relref "/docs/muse/sources/official/2026-11-17-muse-available-australia" >}})），[英国稿]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})改用更通俗的「就像一台只属于你的笔记本电脑」，并称信息和登录凭证不在 Meta 的其他服务里；12-07 的[欧盟上线稿]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})沿用这一表述，并称别人的 Muse 无法访问它们。Meta 高管 David Singleton 让用户把它看作「云端的免费计算机」（[The Verge]({{< relref "/docs/muse/sources/media/2026-09-24-verge-muse-filesystem-download" >}})）。12 月新西兰行业协会的文章转述 Meta 的说法，把 Muse Secure VM 描述为云端的专用计算机，安全存放所连服务的数据和凭证，密码和支付方式不进入智能体的视野（[IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})）。社区的说法与此一致：日本一位作者写明 Muse「在为每位用户准备的虚拟计算机（Muse Secure VM）以及其中的专用浏览器上作业」（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})），并在同题对比中总结，列入比较的 5 款产品（含只按公开信息列入的 Grok Bot）的共同点是「关掉对话后都在专用的云端 PC 上继续工作」（[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）；台湾 Coding.Catz 称它跟用户的电脑隔开、碰不到硬盘里的文件，前提是不装 Muse for Chrome（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。

虚拟机内部的分层，官方文章与第三方拆解一致：

| 层 | 内容 | 出处 |
| --- | --- | --- |
| 宿主与虚拟化 | Linux 宿主 → KVM → Cloud Hypervisor（不是 Firecracker） | [Adwankar 拆解]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})、[NebuSec]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})、[用户实测]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}}) |
| 用户虚拟机 | Ubuntu，2 vCPU、约 8 GB 内存，无 GPU，PCI 设备全是 virtio（2026-10）；12-10 台湾实测为 4 vCPU、7.8 GiB，Ubuntu 24.04.5 LTS | [用户实测]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})、[NebuSec]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})、[Muse 台灣上線比較]({{< relref "/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide" >}}) |
| 运行时容器 | systemd-nspawn；容器内 root 映射为虚拟机中的非特权 uid 131072；过滤系统调用（无 io_uring）、去掉 CAP_SYS_PTRACE 和 CAP_NET_ADMIN | [安全架构文章]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})、[用户实测]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}}) |
| 容器内 | harness Hatch（327 MB 的 Rust 二进制，与系统镜像分开以「实时更新包」交付）、工作区文件、工具二进制 | [Adwankar 拆解]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})、[安全架构文章]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}}) |
| 容器外 | hatch-safety（审查输入输出）、privsep、hatch-authd（代管连接器凭证）、Sentinel（出站检查）、postgres 状态库、推理与遥测代理；容器内外经带对端校验的 Unix 套接字通信 | [安全架构文章]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})、[NebuSec]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})、[CodePick]({{< relref "/docs/muse/sources/community/2026-09-24-codepick-muse-architecture" >}}) |
| 对等单元（12-21 起） | 运行时容器旁的第二个 systemd-nspawn 容器，只读根文件系统、独立用户命名空间；里面每个 Muse Network 对话再用一个容器 | [构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}}) |

模型推理不在虚拟机里，经代理发往外部（[CodePick]({{< relref "/docs/muse/sources/community/2026-09-24-codepick-muse-architecture" >}})）；但发给模型的请求在用户虚拟机上本地组装，个人内容来自家目录下的 Markdown 文件（[PersonalAgentBench 拆解]({{< relref "/docs/muse/sources/community/2026-11-11-muse-teardown-personalagentbench" >}})）。手机、网页客户端经加密传输直连用户的虚拟机（[安全架构文章]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）；Adwankar 观察到每台虚拟机都有公开域名，手机经 Noise_XX 会话直连，他认为这是与 Claude Code 云端虚拟机「完全没有入站」相比最大的架构差异（[Adwankar 拆解]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})）。官方 12-21 的文章印证了虚拟机接受入站连接这一点：ingress 与 sshd 是「VM 上仅有的被允许监听网络的进程」，ingress 面向开放互联网，以自己的用户身份运行，并带系统调用过滤和 eBPF 出站过滤（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})）。网站、App 和 WhatsApp 连到的是同一个智能体（[NebuSec]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})）。

工作区沿用 OpenClaw 的文件结构（SOUL.md、MEMORY.md、USER.md、IDENTITY.md 等），雷峰网据此称 Muse「就是给普通人用的 OpenClaw」；Nat Friedman 回应代码从零构建、产品上深受 OpenClaw 启发（[雷峰网]({{< relref "/docs/muse/sources/media/2026-10-23-leiphone-muse-openclaw-lineage" >}})、[Peter James 导出]({{< relref "/docs/muse/sources/community/2026-09-22-peter-james-muse-filesystem-export" >}})）。记忆文件的细节见[记忆与上下文]({{< relref "/docs/muse/analysis/memory" >}})。

## 计算按需拉起，状态靠一块加密卷延续

用户自己的实测（[VM 调研]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})，2026-10 上旬两天的观察）给出了官方没有公开的生命周期：

- **存储：** 四块盘中只有 100 GB、LUKS 加密、btrfs 格式、挂载为 `/home/hatch` 的用户卷是持久的；系统盘、容器镜像盘都是易失的。虚拟机被回收时这块卷摘下、挂到新机器上。Adwankar 与 NebuSec 的拆解给出相同的结构（[Adwankar 拆解]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})、[NebuSec]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})）。
- **回收：** 8 次释放都发生在空闲时，空闲约 3 到 28 分钟不等，没有固定阈值；有每 10 秒一次的写盘心跳时撑到 93 分钟，30 分钟一次的 cron 检查几乎不能续命；空闲 1 小时或隔夜必被回收。
- **拉起：** 两天内换了 9 台虚拟机，CPU 在 AMD EPYC 9D25、Intel Xeon 8321HC、AMD EPYC 9D64 之间无规律切换；新机器的拉起并不严格跟着用户消息。作者据启动记录推断恢复是冷启动，而不是内存快照。
- **内存：** 约 80% 的内存被 virtio-balloon 回收，实际可用约 1.5 GB。Adwankar 也观察到闲置机器只占约 2 GB 工作集，他推断这正是长期在线的按用户虚拟机能负担得起的原因（[Adwankar 拆解]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})）。

Adwankar 记录的另一面是机器池化：虚拟机以「无身份」状态预先启动，用户登录时把用户卷嫁接上去；发布新版本时换一台新机器，中断约 40 秒（13 秒到容器、约 40 秒就绪），家目录文件完好，虚拟机不能原地重启（[Adwankar 拆解]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})）。智能体安装的软件包记成清单，在新机器上重放，所以用户装的工具能跨替换保留。

算力的来源，AWS CEO Matt Garman 在 re:Invent（2026-12-01 前后）称，Muse 背后的智能体工作流使用了数千万个 Graviton 核心，依据是 Meta 与 AWS 4 月的协议；他把智能体称为「新型超级用户」，理由是拆解请求、规划、运行代码、检查结果这些步骤都吃 CPU（据 All Things Muse 转述，[Muse 用 Graviton]({{< relref "/docs/muse/sources/media/2026-12-01-muse-aws-graviton-cores" >}})）。这与上面实测看到的 AMD、Intel 宿主并不矛盾：同一篇报道也提到 Meta 另有 AMD EPYC 为 Muse 的计算环境供电。哪部分负载跑在哪类机器上，资料没有说明。

其他来源的规格说法不一：PC Watch 作者实测为「4 核 EPYC、内存只有 8GB」（[PC Watch]({{< relref "/docs/muse/sources/media/2026-11-19-pc-watch-muse-zaurus-developer" >}})）；ITmedia 称存储官方未公布，有人调查约 100 GB（[ITmedia]({{< relref "/docs/muse/sources/media/2026-11-22-itmedia-muse-explainer" >}})）；Arcjet 从网站一侧看到的 Muse 浏览器报告 6 个逻辑 CPU、约 16 GB（有时 8 GB）内存，作者提醒这些值不稳定（[Arcjet]({{< relref "/docs/muse/sources/community/2026-10-14-detect-muse-ai-agent" >}})）。浏览器可能运行在另一台虚拟机上，这些数字测的不一定是同一台机器。

12 月的三份社区实测给出的数字与 10 月不同：
- Qiita 作者 hisashi-ito 在自己的 Muse 上测得实际可用 1.5 核、7.7 GiB 内存，可写区（含加密的 /home）共 250 GB；虚拟机持续运行、每数小时更换一次，约 39 秒是虚拟机更换的观测值（[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})，2026-12-03 发布）。
- klab.tw 作者 2026-12-10 在台湾免费方案账号的云端电脑上用 Linux 命令量测：AMD EPYC 9D25，4 个 vCPU；内存 7.8 GiB，另有 1 GiB Swap；家目录是 150 GiB 的磁盘，系统根目录另有 7.5 GiB；Ubuntu 24.04.5 LTS，kernel 7.0；KVM 虚拟机里的 systemd-nspawn 容器，未检测到 GPU。量测当下可用内存只有约 680 MiB，但实际分配 3 GiB 时占用会被释放，分配可以成功（[台湾免费方案实测]({{< relref "/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide" >}})）。作者提醒 Muse 官方只写这台电脑有足够的存储、CPU 与内存，数字可能随帐号、方案与电脑更新而变动。
- 软银工程师辻拓真 12-23 列出的观测是 Ubuntu 24.04、1.5 核、6 GiB 内存，同表的 Dots 为 Debian 13、9 核、9.7 GiB。他还称「Muse 的云电脑常常停止」，文中没有给出次数和时长（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})，个人账户，与另两款智能体一起用了约一个月）。

前两份实测都确认了 KVM 加 nspawn 容器、无 GPU 的分层结构；约 39 秒的更换时间与 Adwankar 记录的版本滚动中断约 40 秒相当。

推断：与 10 月 [用户实测]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}}) 的 2 vCPU、100 GB 用户卷相比，12 月台湾实测的 vCPU 数和家目录容量都更大，日本两份实测的核数却是 1.5，可见 12 月的差异不是统一升级，更可能因账号、方案、地区或量测口径（虚拟机的 vCPU 与容器的 CPU 配额）不同。hisashi-ito 所说「每数小时更换一次」，与 10 月实测空闲 3 至 28 分钟即被回收的观察也不一致；两者的观测条件（是否有后台任务、观察时长）都没有写全，资料不足以判断回收策略是否改变。

推断：官方和媒体讲的「7×24 小时在后台工作」，落到实现上是「状态常驻、计算按需」。后台任务由定时器唤醒新机器执行，用户感受不到回收；代价是冷启动延迟和对空闲判定的依赖。官方 12-21 写明虚拟机可以休眠、由 Muse Network 连接唤醒（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})），是这一判断的官方旁证，但文章没有说明空闲多久休眠、唤醒要多久。这也解释了第三方成本测算的分歧：Z Finance 转述的摩根士丹利模型按 2 vCPU、8GB 沙箱计价，并指出 24/7 常驻与「按需拉起 + 状态快照休眠」相差一个数量级（[Z Finance]({{< relref "/docs/industry/sources/media/2026-10-21-zfinance-qi-junyuan-today" >}})）；海外独角兽讨论转述的同一机构估算 CPU 沙箱每用户每月 5 至 8 美元（[海外独角兽讨论]({{< relref "/docs/industry/sources/community/2026-10-23-haiwaidujiaoshou-discussion" >}})）。实测的回收行为更接近后一种模式。

## 环境对用户开放：看得见、接管得了、导得出

- **可见：** 用户在 App 里能看到它运行的命令、浏览器和启动的子智能体，Pat Simmons 认为 Dots 和 Grok Bot 展示得远不如它（[Pat Simmons 实测]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）；手机 App 有文件列表，可查看、下载虚拟机里的文件（[聚 AI 讨论]({{< relref "/docs/muse/sources/community/2026-10-04-juai-muse-discussion" >}})）。
- **可装可写：** Muse 有自己的文件系统、终端和完整浏览器，可以写代码构建工具（[设计文章]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})）；用户实测在里面装了其他 AI 的命令行工具（[Emma 实测]({{< relref "/docs/muse/sources/community/2026-11-25-emma-cli-ai-bridge" >}})），PC Watch 作者在里面搭了编译环境，又经 Tailscale 和 SSH 让它连到家里的机器做真机调试（[PC Watch]({{< relref "/docs/muse/sources/media/2026-11-19-pc-watch-muse-zaurus-developer" >}})）。用户说的 MCP 服务器，Muse 能在虚拟机里现写客户端接上，但只能连公开的 HTTPS 地址，够不到用户本机（[智能体互通]({{< relref "/docs/muse/sources/community/2026-11-17-agent-to-agent-interop" >}})）。12 月台湾的两篇实测里，Muse 把虚拟机当成自己的服务器：为了被自建工单系统唤醒，它自己写了一支程序放到云端电脑上，「把程式交給 `systemd` 管」，在后台用 WebSocket 保持连接，作者在官方文件里没有找到这种做法（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）；做每日 Podcast 时 mp3 和 RSS 都由它代管，约 5 分钟写出 36 项的 React App，约 2 分钟写出 559 行的单文件 HTML 小游戏，在 Muse 界面内直接可玩，但下载下来的文件名是拼音、没有扩展名（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。
- **过程可见的程度。** 台湾作者做简报时，右栏能看到写大纲、定样式、写生成简报的程序、写备注档、回头检查第 4 页这些步骤；右栏另有工作纪录、排定任务和核可工具（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。Coding.Catz 写小工具时，状态栏依次显示搜索 Steamworks 文档、写数据库结构、更新组件、修 App.tsx、检查手机版、审核截图（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。葡萄牙一位作者用免费账号测了一周，认为能打开浏览器、看到 Muse 访问的每个页面是「最好的部分」，因为可以确认它没有编造（[Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})）。
- **可导出：** 2026-09 两名开发者让 Muse 把整个根文件系统打包分享，压缩约 2.7 GB、解压 6.8 GB，含系统文件、内部文档、集成代码和子智能体日志（[Peter James 导出]({{< relref "/docs/muse/sources/community/2026-09-22-peter-james-muse-filesystem-export" >}})、[The Verge]({{< relref "/docs/muse/sources/media/2026-09-24-verge-muse-filesystem-download" >}})）。Meta 称这不带来对 Meta 基础设施或他人数据的访问，Friedman 称是「预期中的行为」（[The Verge]({{< relref "/docs/muse/sources/media/2026-09-24-verge-muse-filesystem-download" >}})）。凭证文件读不出来，SSH 密钥被排除（[Future Society 自查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）。
- **可清空：** 重置 Muse 会永久删除所有信息、聊天、文件和进行中的任务（[帮助：指导与批准]({{< relref "/docs/muse/sources/official/2026-09-08-help-guidance-and-approval" >}})）。

推断：上文实测显示虚拟机空闲即回收、每数小时更换，用户卷之外的进程不随机器保留；软件包会在新机器上重放，但资料没有说明智能体自己注册的 systemd 服务会不会随之恢复。台湾作者的 WebSocket 订阅约两小时后失效（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})），可能与虚拟机更换有关，资料不足以确认。软银工程师的 Slack 应用是第二个例子：实时接收（Socket Mode）和补漏用的轮询都跑在 Muse 的云电脑上，云电脑一停，两条路径同时中断，他把恢复后从哪里重新获取留作待解的课题（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})）。从这两例看，按需回收的虚拟机不适合当常驻服务器用。

开放的代价也来自同一处：产品不开源，但拆解者能从导出的文件里还原出几乎全部架构（[是否开源]({{< relref "/docs/muse/sources/community/2026-11-05-is-meta-muse-open-source" >}})）。镜像里的连接器管控配置自称「可见性管控，而不是能力边界」（[Future Society 自查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})），这类细节是安全研究的起点，见[安全]({{< relref "/docs/muse/analysis/security" >}})。

## 网页操作：云端浏览器为主，用户的 Chrome 为补充

**云端浏览器。** 官方称浏览器是真实、保持最新的 Chromium，运行在虚拟化层之后；驱动它的子智能体只看页面的无障碍树快照，不能在页面里运行 JavaScript，DevTools 被禁用；用户接管或凭证库填表时智能体暂停（[安全架构文章]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）。用户可以「打开浏览器」旁观、「接管浏览器」、「停止任务」（[帮助：浏览网页]({{< relref "/docs/muse/sources/official/2026-09-08-help-browse-web" >}})）。拆解显示浏览器通常从专门的浏览器虚拟机池中租用，租期 15 分钟，容器没有直达浏览器代理的路径（[Adwankar 拆解]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})）；NebuSec 列出四种浏览器后端，按任务选择，后三种用 Chromium 155.0.8059.80（[NebuSec]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})）。远程浏览器每个网站都要单独登录，审批卡约 30 分钟后过期，可能让任务中途终止（[两个浏览器]({{< relref "/docs/muse/sources/community/2026-11-25-muse-two-browsers" >}})）。

云端运行的直接后果是出口 IP 在机房。DataDome 统计 99.3% 的 Muse 请求来自云与 CDN 基础设施（Cloudflare 81.2%、Fastly 18.1%），只有 0.6% 来自消费级网络（[DataDome]({{< relref "/docs/muse/sources/media/2026-10-15-datadome-muse-29-million-requests" >}})）；用户实测小红书封禁了 Muse 的机房 IP，视频号登录态只能维持一两天（[村长七天实测]({{< relref "/docs/muse/sources/community/2026-10-03-cunzhang-seven-day-automation" >}})）；Muse 在 FlightHub 被机器人检查拦住后改经 Expedia 订票（[Pat Simmons 实测]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}})）。日本博主 2026-12-03 在 Web 版 muse.ai 上让 Muse 直接访问 Amazon.co.jp 商品页，12.4 秒后被拒，返回错误页，也没有出现可操作的 CAPTCHA；改为比较国内电商、输出比较表与网址后，酒店与商品比较都能跑完（[日本购物代行实测]({{< relref "/docs/muse/sources/community/2026-12-05-muse-shopping-test-jp" >}})）。Deepwater 的基准测试里，Amazon 在一分钟内拦下 Muse，Target 的按住测试让它停下（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。Velocity Curve 的横向对照（12-19 版）把 Muse、Dots、Duet、Gemini Tasks 归为纯云端路线，指出它们遇到需要登录公司内网或封锁云端连线的网站时无能为力（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）；这一说法没有计入 Muse 的 Chrome 扩展与桌面应用。网站的封堵和 Meta 的应对见[连接器]({{< relref "/docs/muse/analysis/connectors" >}})。另一个副作用是购物者手机上的联盟 cookie 不在 Meta 托管的浏览器里（[Hello Partner]({{< relref "/docs/muse/sources/media/2026-11-12-muse-uk-affiliate-pixels-blind" >}})）。

12 月中旬的社区实测补了几处细节：
- **购物车与登录状态留在云端。** 日本一位作者发现，Muse 放进乐天市场购物车的商品，用手机浏览器或乐天应用打开购物车都看不到，「专用浏览器与用户手机上的浏览器是两回事」（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。
- **云端登录会触发安全警告。** 香港站长称，Muse「喺雲端虛擬機運作，登入 IP 同地點同你部手機完全唔同」，加上自动化操作，供应商的安全系统会误报账户被盗用；站长亲历 Meta、Pinterest、Google 先后发出警告，逐一核对后都是自己的授权和 VPN（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。
- **人机验证与平台限制。** Nile 12-08 的购物实测中，Muse 先给初答，再在云端浏览器里逛店 2 至 8 分钟才定下 3 至 4 张商品卡；它的浏览器在 Target 上遇到 Google 的「异常流量」检查和一次「按住不放」检查后，转向其他来源（[Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}})）。巴西 Canaltech 称 Muse 用自己的浏览器抓取 Instagram 主页的主要信息，对 X 主页用同样的方法时加载旧帖受限（[Instagram年度回顾实测]({{< relref "/docs/muse/sources/media/2026-12-12-canaltech-instagram-recap-muse" >}})）。
- **旁观和取消。** 台湾作者 12-10 至 11 的实测中，右侧可以打开它的浏览器画面看筛选过程；在 data.gov.tw 下载公开 CSV 发生在它自己的云端浏览器里，核可工具没有出现要用户按的项目（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。Coding.Catz 的重测中，浏览器停在等蝦皮登录的页面，「連「停止任務」按鈕都沒有」，只能在对话里叫它取消（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。
- **服务重启会打断任务。** 一位用 Muse 运营 note 和 Threads 的日本作者记录，服务重启后有几次投稿结果没有返回；直接重跑可能重复投稿，作者记录的那一次是先在主页确认没有发出，再只重试一次（[note：Muse 副业运营日志]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-side-business-log" >}})）。

**Chrome 扩展。** 2026-11-13 扩展被发现上架，11-20 Alexandr Wang 正式宣布，称已有 20 万人使用（[Wang 宣布扩展]({{< relref "/docs/muse/sources/media/2026-11-20-muse-chrome-extension-official-announcement" >}})、[扩展上架]({{< relref "/docs/muse/sources/media/2026-11-13-muse-chrome-extension" >}})）。Muse 在用户自己的 Chrome 侧边栏里工作，只能在专属标签组内操作，网站看到的是已登录的用户本人，所以不用重新登录，也不被当作智能体拦截；把标签拖出标签组即收回控制权（[两个浏览器]({{< relref "/docs/muse/sources/community/2026-11-25-muse-two-browsers" >}})，作者未安装实测）。台湾 CyberQ 的上线实测中，Muse 在比价过程里主动推荐安装 Muse for Chrome，理由是比较不容易失败；作者认为这等于让智能体操作带着用户全部登录状态的浏览器，风险比云端电脑高得多，不建议一般用户开启（[Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})）。12 月另两篇台湾实测有同样的经历：比价做到一半，它建议安装 Chrome 扩展、直接用作者的浏览器查（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）；Coding.Catz 称它「會一直推薦你安裝「Muse for Chrome」」，装了就等于让它操作电脑上已经登录的浏览器（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。两位作者都没有装。扩展的使用面仍在扩大：Chrome 网上应用店显示的用户数在 12-20 首次达到 200 万，12-29 更新到 2.1.125 版；商店数字按档取整，不是活跃用户数（[Chrome 扩展达 200 万用户]({{< relref "/docs/muse/sources/media/2026-12-30-muse-chrome-extension-2-million-users" >}})）。

**云端浏览器的两个出口环境。** 日本用户 2026-11-28 实测，云端浏览器有 Environment 1、Environment 2 两个环境，每项浏览器作业用其中一个（[云浏览器双出口]({{< relref "/docs/muse/sources/community/2026-11-28-emma-cloud-browser-env" >}})）：
- Env 1 的出口是 Cloudflare（AS13335），Env 2 是 NTT DOCOMO BUSINESS（AS4713，主机名属家庭宽带线路）；作者据此判断前者是数据中心系、后者是家庭宽带系，内部怎样构成无法从外部确认；
- 应用界面没有切换开关，但在对话里指定「这个站点用 Environment 2 打开」，Muse 会照办；切换时不继承已开的标签页、输入内容和登录状态，不同作业可以并行用两个环境；
- 出口 IP 不固定，可能与其他用户共用，不适合加入白名单；作者没有找到官方的出口 IP 列表；
- 作者的建议是按网站固定环境，银行、支付这类核心账户用本人设备的浏览器，因为来回切换会像异常登录。

这是单个用户在日本的一次实测。它说明 Meta 在机房出口之外，已经用一个住宅类出口来缓解网站的拦截；Env 2 是否在所有市场都有，资料没有说明。

推断：扩展把执行从 Meta 的云挪到用户的机器上，绕开了机房 IP 的封堵，也把「隔离的虚拟机」这一卖点在网页操作上部分让渡给了用户的浏览器环境。两条路线的分工（低信任任务用远程浏览器、已登录的常用账户用扩展）目前只是社区建议，缺少实测。

## 本地执行面：Mac、Windows 应用与小设备

Mac 应用在用户电脑上查找、整理文件，读取 iMessage、备忘录、提醒事项、邮件和日历，需要 macOS 授予完全磁盘访问、自动化、通知三项权限；官方称完全磁盘访问覆盖所有文件，但智能体只用用户让它处理的部分（[帮助：Mac]({{< relref "/docs/muse/sources/official/2026-10-08-help-mac" >}})）。2026-09-23 Connect 大会称 Mac 版可操作 Mac 上的任何应用（[Connect 2026]({{< relref "/docs/muse/sources/official/2026-09-23-connect-2026-everything-announced" >}})）。不开这些权限时，智能体仍从云端电脑处理邮件、日历和浏览（[Mac 权限提示]({{< relref "/docs/muse/sources/community/2026-11-19-apple-rewrote-mac-permission-screen" >}})）。本地执行面依赖电脑在线：彭博的作者称，Muse 与 Grok 的 Mail、Calendar 集成只在 Mac 开机时有效，而 dots 有 iCloud Mail 和 Calendar 插件，设备关机时也能远程管理（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。韩国一位用户 12-30 的经历给出了离线时的表现：Mac 离线，早先交代的本地笔记一直待处理，Muse 在 Instagram 私信里说明了原因，并称会继续那项请求、不会重复创建（[Muse 进入 Instagram 私信]({{< relref "/docs/muse/sources/community/2026-12-30-airship-instagram-dms" >}})，单人一次）。

Windows 一侧，Alexandr Wang 12-15 宣布上线，Thurrott 12-16 报道它是 Windows 11 原生应用，与 Mac 版一样可以在用户许可后访问本地文件并执行任务，从 Microsoft Store 下载，可能尚未在所有市场提供（[Windows 应用]({{< relref "/docs/muse/sources/media/2026-12-16-windows-app-thurrott" >}})）。报道没有上手测试，Windows 版能否像 Mac 版那样操作其他应用、需要哪些系统权限，资料没有说明。

Windows 应用上线前，12-08 的一篇日文整理把让 Muse 操作用户电脑的途径归为三条（[Muse 操作电脑的风险]({{< relref "/docs/muse/sources/community/2026-12-08-muse-pc-control-security" >}})）：
- 官方的 Muse for Mac「电脑操作」，许可后可操作 Mac 上的应用，当时没有面向 Windows 的官方应用（12-15 起已有）；作者称这项功能在日本是否提供「公式に未確認」（2026 年 12 月）；
- Muse for Chrome 扩展，只操作 Muse 打开的标签组，不是整台电脑；
- 用户在自己电脑上搭 MCP 服务器，经自定义连接器接入，这种用法没有官方的操作文档。

作者还转述官方帮助：电脑操作的交互里可能包含屏幕截图。浏览器版 muse.ai 的作业在 Muse Secure VM 里进行，碰不到用户电脑的文件和应用。12 月的社区实测里，比利时作者的 macOS 应用每次登录都报错，客服没有回复，直到周六的应用更新才提示 Mac 功能在比利时被地区锁定（[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})）；台湾作者在网页版也还没看到操作 Mac 的功能（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。PC Watch 的同条件测试也因 Muse 连接电脑需要 Tailscale 之类的工具，没有把 Muse 纳入从外出地点向电脑分派工作的那一场景（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。安卓版沿用 OpenClaw 的说法，把手机称为「节点」，云端下命令、手机执行（[雷峰网]({{< relref "/docs/muse/sources/media/2026-10-23-leiphone-muse-openclaw-lineage" >}})）。手表应用相当于云端 Muse 的遥控器（[手表与 Wear OS]({{< relref "/docs/muse/sources/community/2026-11-12-muse-on-apple-watch-wear-os" >}})）；Gadgets SDK 让 Raspberry Pi 等设备上可以部署常驻程序接收事件（[涂鸦技能]({{< relref "/docs/muse/sources/community/2026-11-12-tuya-cloud-devices-skill" >}})）。设备细节见[设备]({{< relref "/docs/muse/analysis/devices" >}})。

## Muse Network：对外对话放进第二个容器

12-21 发布的 Muse Network 让两个人的 Muse 直接协作，在后台处理计划的来回沟通、提醒和跟进（[Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})）。官方工程文章称，能够不设中继服务器，是因为发布前很久就决定「每个 Muse 都有自己的专属 VM」。对运行环境的改动有四点，均为官方自述（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})）：

- **单独的对等单元。** 与别人的 Muse 的对话不在主智能体的运行时容器里进行，而在旁边第二个 systemd-nspawn 容器中；每个对话再各用一个容器，只有回环网络，出站只通向 Sentinel。单元内没有凭证，也没有通往 hatch-authd 的路由。
- **资源分开计。** 对等单元有自己的内存和 CPU 预算，官方称失控的对话「无法饿死你的主聊天」；所有对话容器共享同一组只读代码页，使每个对话一个进程负担得起。
- **休眠与唤醒。** 虚拟机可以休眠，Muse Network 连接可以唤醒它；消息在发送方虚拟机的发件箱里最长等一天，直到对方确认收到，每条恰好送达一次。
- **状态落在虚拟机内。** 连接、共享规则和待发消息由 Hatch 守护进程存在本机的 postgres 里，Meta 后端只保存连接记录、签发短期票据，不传输消息。

加密、审查与防注入的设计见[安全]({{< relref "/docs/muse/analysis/security" >}})，用户侧的连接与共享空间见[交互渠道]({{< relref "/docs/muse/analysis/channels" >}})。

推断：Muse Network 把一人一台虚拟机从隔离手段变成了组网的基础。新增的对等单元也说明，Meta 对不可信输入的处理是在同一台虚拟机里再加一层容器，而不是另起一台虚拟机；下文所述容器与虚拟机共享内核的问题因此仍与它有关。文章没有讨论内核逃逸。

## 隔离边界与 Meta 自身的访问

官方的隔离主张有两层：别的用户的智能体碰不到你的虚拟机；容器里的智能体碰不到凭证和出站通道。第三方研究对后一层提出了具体的反例：容器与虚拟机共享内核，内核逃逸后直接运行在虚拟机里的进程不受 cgroup 出站挂钩约束，可经虚拟机自己的公网 IPv6 绕过 Sentinel（[NebuSec]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})）；CSA 据此建议把出口管控放在虚拟机或宿主层（[CSA]({{< relref "/docs/muse/sources/community/2026-11-21-csa-sentinel-bypass-lessons" >}})）。已公开的事件有：漏洞赏金发现可触及用户虚拟机的漏洞，Meta 评为 SEV-2；404 Media 报道上线前（2026-08-27 至 09-18）因 KVM 逃逸报告激增紧急修复（[Secure VM 攻击面]({{< relref "/docs/muse/sources/community/2026-11-05-muse-secure-vm-attack-surface" >}})、[404 Media]({{< relref "/docs/muse/sources/media/2026-10-05-404media-vm-escape-before-launch" >}})）。漏洞赏金把 Linux 内核公开漏洞披露后 30 天内的报告排除在外（[赏金规则]({{< relref "/docs/muse/sources/official/2026-11-04-bug-bounty-payout-guidelines" >}})）。

对 Meta 自身，官方写明当前设计「并不阻止 Meta 在为支持、保护或运营该服务所必需时访问数据」，员工访问靠政策限制（[Secure VM 攻击面]({{< relref "/docs/muse/sources/community/2026-11-05-muse-secure-vm-attack-surface" >}})）。发布时预告的 Muse Confidential VM（用户持钥，Meta 也看不到）定在「今年晚些时候」（[安全架构文章]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）；10 月有人在网页设置里看到未完成的入口（[iFynx]({{< relref "/docs/muse/sources/community/2026-09-16-ifynx-muse-secure-vm" >}})）。12-03 的官方帮助页公布了切换办法（[Confidential VM 说明]({{< relref "/docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine" >}})）：
- Confidential VM 运行在专用硬件上，Meta 看不到对话、记忆、文件和代办操作；社区整理称这是可信执行环境（TEE）加用户持有的密钥（[Confidential VM 上线]({{< relref "/docs/muse/sources/community/2026-12-03-muse-confidential-vm" >}})）；
- 它与 Secure VM 可以随时双向切换，切换时选择迁移数据或删除重来；迁移不带脚本和代码，部分连接器、设备要重连，最长约一小时；
- 语音模式、图像与视频生成、电话、眼镜集成、共享空间、Muse Mail 暂不可用。

Confidential VM 是否人人可用，12 月底的资料说法不一。Ai Klaar 称截至 12-31「Muse 机密虚拟机尚未上线」，依据是 Meta 的隐私帮助页仍把它列为未来功能（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）；英国一份案头买家指南则称它是付费选项（[英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})）。12-03 的帮助页已写明切换步骤，并以订阅未付款作为自动切回 Secure VM 的例子，但没有列出可用的档位和市场（[Confidential VM 说明]({{< relref "/docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine" >}})）。

推断：较可能是 Meta 的两处帮助页没有同步，或 Confidential VM 只对部分档位、市场开放；资料里没有用户切换成功的实测，不能确认。

推断：Confidential VM 改变的是谁能看到虚拟机内部，不是执行模型：仍是每用户一台云端虚拟机，计算按需、状态在用户卷。被排除的功能多要与外部实时交换数据（语音、电话、邮件），说明这些链路目前要经过 Meta 能看到明文的服务。上文 NebuSec 指出的共享内核、IPv6 出站问题，在 Confidential VM 中是否仍存在，资料没有涉及。Meta 仍能看到的元数据范围见[隐私]({{< relref "/docs/muse/analysis/privacy" >}})，与[安全]({{< relref "/docs/muse/analysis/security" >}})也有交叉。

## 与其他跟踪产品的差别

| 产品 | 执行环境 | 与 Muse 的主要差别 | 出处 |
| --- | --- | --- | --- |
| Muse | 每用户一台 Linux 虚拟机，智能体在容器内；另有 Chrome 扩展、Mac 应用 | — | 上文 |
| Grok Bot | 每账户一台共享云电脑，所有 Bot 共用文件、浏览器会话和登录 | Muse 是单智能体，不存在多 Bot 共享凭证的问题 | [四款入门成本]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[Top5Apps]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}}) |
| Dots | 每个 dot 一台云电脑，可选连接用户本机 | 路线最接近；Dots 可借用户 Chrome 绕过拦截，Muse 到 11 月才有扩展 | [四款入门成本]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[Pat Simmons 实测]({{< relref "/docs/industry/sources/community/2026-10-06-pat-simmons-grok-muse-dots" >}}) |
| Claude Duet | 自己的云电脑，用户看不到也不能接管浏览器；社区观测为 Firecracker 系小型虚拟机，按每条消息启动 | Muse 的可见性和接管能力明显更强；Muse 的虚拟机持续运行、定期更换 | [四款入门成本]({{< relref "/docs/industry/sources/community/2026-10-01-dots-muse-grok-bot-duet-costs" >}})、[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}}) |
| Gemini Spark | iThome 称每项任务一台临时虚拟机（未注出处） | Muse 的状态跨任务保留在用户卷中 | [iThome]({{< relref "/docs/industry/sources/media/2026-10-02-ithome-five-proactive-agents" >}}) |

在 2026-11 的四款 20 美元档对比中，作者称 Muse 是唯一自带常驻电脑、不依赖用户笔记本或桌面应用的一款（[20 美元四家]({{< relref "/docs/industry/sources/community/2026-11-22-four-agents-twenty-dollars" >}})，作者未实测）。从上面的实测看，「常驻」指的是状态，不是计算。史旺基 12-10 的九款对照按「工作在谁的电脑上跑」分类，把 Muse 与 dots、Grok Bot 归为厂商提供云端电脑的一类（[史旺基九款代理比較]({{< relref "/docs/industry/sources/community/2026-12-10-swanky-personal-agents-compared" >}})）；klab.tw 的同表实测中，Muse 的 4 vCPU、7.8 GiB 只有 Grok Bot（8 vCPU、15.6 GiB，10 月量测）的一半左右，dots 为 9 vCPU、9.7 GiB，三家都没有公布硬件规格（[台湾免费方案实测]({{< relref "/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide" >}})）。

## 资料缺口

- 官方规格与运营参数：CPU、内存、存储配额，空闲回收阈值，冷启动延迟，并发子智能体上限，长任务超时。目前全部来自拆解和用户实测；10 月与 12 月的实测数字不一（2 vCPU、100 GB 对 4 vCPU、150 GiB），日本的两份观测又是 1.5 核；回收是「空闲几分钟」还是「每数小时」也说法不一，不清楚是规格调整、地区或账号差异，还是测量条件不同。
- Mac「电脑操作」在美国以外市场的开放情况（日本未确认，台湾网页版未见，比利时用户报告被地区锁定）；Mac 离线时依赖 Mac 的集成如何降级（目前只有韩国用户一次「待处理」的记录）。Windows 应用的权限模型、开放市场与实测。
- 浏览器虚拟机池的规模、租用失败时的行为、出口 IP 分配；Chrome 扩展的权限模型与实测（目前只有商店页和帮助中心的转述）。
- Confidential VM 的硬件方案、开放档位与市场（12 月底是否普遍可用，资料相互矛盾）、暂不可用功能的恢复时间；虚拟机隔离的独立审计；Meta 对 NebuSec 内核逃逸与 IPv6 出站研究的回应。
- 云端浏览器两个出口环境的官方说明，各市场是否都有住宅类出口；Graviton 与 EPYC 之间的负载分工。
- 长期使用中的环境稳定性：用户卷损坏、软件包重放失败、版本滚动时任务中断的记录（目前只有日本用户一次服务重启后投稿结果未返回的记录）；智能体自建的 systemd 服务能否跨虚拟机更换保留；软银工程师所说云电脑停止的频率与原因。
- Muse Network 对等单元的资源配额、并发对话上限与唤醒延迟，以及对其隔离的独立验证。
- 云端登录触发第三方安全警告的范围与应对，Meta 是否提供固定的登录来源说明；浏览器卡在等登录时怎样中止任务。

## 主要资料

官方：
- [How We Built Safety Into Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})：虚拟机、运行时容器、容器外服务、浏览器设计的一手说明。
- [发布稿]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})、[设计文章]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})：Secure VM 的定位与「自己的计算机」。
- [帮助：浏览网页]({{< relref "/docs/muse/sources/official/2026-09-08-help-browse-web" >}})、[帮助：Mac]({{< relref "/docs/muse/sources/official/2026-10-08-help-mac" >}})、[帮助：指导与批准]({{< relref "/docs/muse/sources/official/2026-09-08-help-guidance-and-approval" >}})：浏览器接管、Mac 权限、重置。
- [英国上线]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})、[赏金规则]({{< relref "/docs/muse/sources/official/2026-11-04-bug-bounty-payout-guidelines" >}})：最新的官方表述与隔离边界的赏金范围。
- [Confidential VM 说明]({{< relref "/docs/muse/sources/official/2026-12-03-help-confidential-virtual-machine" >}})：Confidential VM 的切换规则与限制。
- [构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})、[Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})：Muse Network 的对等单元、虚拟机直连、休眠与唤醒。

媒体：
- [The Verge]({{< relref "/docs/muse/sources/media/2026-09-24-verge-muse-filesystem-download" >}})：根文件系统导出与 Meta 的回应。
- [DataDome]({{< relref "/docs/muse/sources/media/2026-10-15-datadome-muse-29-million-requests" >}})：浏览器流量来源构成。
- [PC Watch]({{< relref "/docs/muse/sources/media/2026-11-19-pc-watch-muse-zaurus-developer" >}})：规格观察与经 SSH 外连家用设备的开发实测。
- [Wang 宣布扩展]({{< relref "/docs/muse/sources/media/2026-11-20-muse-chrome-extension-official-announcement" >}})、[雷峰网]({{< relref "/docs/muse/sources/media/2026-10-23-leiphone-muse-openclaw-lineage" >}})：Chrome 扩展；与 OpenClaw 的结构对照。
- [Muse 用 Graviton]({{< relref "/docs/muse/sources/media/2026-12-01-muse-aws-graviton-cores" >}})：AWS 称 Muse 用数千万个 Graviton 核心。
- [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})：Mail、Calendar 集成依赖 Mac 开机。
- [Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})：Muse 主动推荐安装 Chrome 扩展。
- [IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})：新西兰行业协会转述 Meta 对 Secure VM 的描述。
- [Instagram年度回顾实测]({{< relref "/docs/muse/sources/media/2026-12-12-canaltech-instagram-recap-muse" >}})：Muse 用自己的浏览器抓取 Instagram 主页，X 主页受限。
- [Windows 应用]({{< relref "/docs/muse/sources/media/2026-12-16-windows-app-thurrott" >}})：Windows 11 原生应用。
- [Chrome 扩展达 200 万用户]({{< relref "/docs/muse/sources/media/2026-12-30-muse-chrome-extension-2-million-users" >}})：Chrome 扩展的商店用户数与版本。

社区：
- [Adwankar 拆解]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})：Cloud Hypervisor、四块盘、池化与滚动更新、浏览器租用。
- [NebuSec]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})、[CSA]({{< relref "/docs/muse/sources/community/2026-11-21-csa-sentinel-bypass-lessons" >}})：执行层级、四种浏览器后端、出站绕过。
- [Peter James 导出]({{< relref "/docs/muse/sources/community/2026-09-22-peter-james-muse-filesystem-export" >}})、[Future Society 自查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})、[PersonalAgentBench 拆解]({{< relref "/docs/muse/sources/community/2026-11-11-muse-teardown-personalagentbench" >}})：导出内容、权限边界、请求组装。
- [两个浏览器]({{< relref "/docs/muse/sources/community/2026-11-25-muse-two-browsers" >}})：云端浏览器与 Chrome 扩展对照。
- [Secure VM 攻击面]({{< relref "/docs/muse/sources/community/2026-11-05-muse-secure-vm-attack-surface" >}})：已公开的隔离失效记录与 Meta 自身的访问。
- [云浏览器双出口]({{< relref "/docs/muse/sources/community/2026-11-28-emma-cloud-browser-env" >}})：云端浏览器两个出口环境的实测。
- [Confidential VM 上线]({{< relref "/docs/muse/sources/community/2026-12-03-muse-confidential-vm" >}})：Confidential VM 上线整理。
- [台湾免费方案实测]({{< relref "/docs/muse/sources/community/2026-12-10-meta-muse-taiwan-guide" >}})、[三产品技术比较]({{< relref "/docs/industry/sources/community/2026-12-03-qiita-muse-duet-dot-comparison" >}})：12 月的虚拟机规格实测，与 Grok Bot、dots、Duet 的对照。
- [Muse 操作电脑的风险]({{< relref "/docs/muse/sources/community/2026-12-08-muse-pc-control-security" >}})：让 Muse 操作用户电脑的三条途径。
- [日本购物代行实测]({{< relref "/docs/muse/sources/community/2026-12-05-muse-shopping-test-jp" >}})：云端浏览器在 Amazon.co.jp 被拒。
- [四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})：Muse 自写 WebSocket 常驻程序交给 systemd 托管。
- [Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})、[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})：台湾网页版实测，代管 RSS、写小工具、过程可见、无停止按钮、反复推荐 Chrome 扩展。
- [Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})：Secure VM 与专用浏览器，购物车在手机上看不到；五款都在云端 PC 上继续工作。
- [香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})：云端登录触发供应商安全警告。
- [Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}})：云端浏览器遇人机验证后换来源。
- [note：Muse 副业运营日志]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-side-business-log" >}})：服务重启后投稿结果未返回。
- [Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})：Mac 功能在比利时被地区锁定。
- [三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})：12-23 的云电脑规格观测，云电脑停止时两条 Slack 接收路径同时中断。
- [Muse 进入 Instagram 私信]({{< relref "/docs/muse/sources/community/2026-12-30-airship-instagram-dms" >}})：Mac 离线时本地任务待处理。
- [Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})、[英国买家指南]({{< relref "/docs/industry/sources/community/2026-12-28-uk-buyers-guide" >}})：对 Confidential VM 可用性的不同说法。
- [Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})、[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})：云端浏览器被零售商拦截；纯云端路线的局限。
- [Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})：旁观浏览器的一周实测。

实测：
- [Muse VM 调研]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})：用户 2026-10 上旬的实测，规格、持久卷、9 次替换、回收与拉起规律。
