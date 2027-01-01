---
title: "Meta Muse：安全"
linkTitle: "安全"
weight: 80
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Muse 把安全边界放在模型之外（每用户 VM、cell 外凭证、宿主侧 Sentinel、客户端审批卡），公开程度在同类产品中最高；但截至 2026-12-31 的资料仍没有独立审计，上线不到四个月记录了十余起漏洞与事件，第三方研究已证明 Sentinel 的「读取」通道可被用来静默外传数据；12 月的实测显示审批在发信、付款上较严，在日历改写、按接收者放行等处有例外。12-21 的 Muse Network 把「读」与「发」分给不同组件，但安全性质都是官方自述；12 月下旬又出现两名以色列用户被合并、Signal 读取引发拟议集体诉讼两件事。
---

## 概要

- **设计前提是「假定智能体已被攻破」。** 官方称模型只是提议者，凭证由 cell 外的 authd 管理，模型只拿替身令牌；宿主侧的 Sentinel 是连接器操作和全部网络出站的「唯一权限机构」；审批卡走客户端而不经过聊天。这套架构被社区普遍评为同类中公开得最系统的，但它是厂商自述，没有独立审计（[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})、[六款智能体对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})）。12-21 上线的 Muse Network 沿用同一前提，官方称两台虚拟机端到端加密直连，读对方消息的智能体不能发消息，另有审查者把关；它的批准在聊天里完成，不走客户端对话框，是这套设计的一处例外（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})）。
- **审批松紧大部分交给用户。** 默认「部分操作需询问」，批准卡上有「始终允许」。2026-11-04 的连接器指南规定购买、发邮件等「敏感写入」每次都要批准，不能设为始终允许（[连接器指南（开发者）]({{< relref "/docs/muse/sources/official/2026-11-04-connector-guidelines" >}})）。但这条规则管的是连接器：普通浏览器表单提交「目前默认允许」，智能体判断为「明确请求」的部分操作也不再确认（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）。11-29 的用户实测印证了这一点：经连接器发邮件、发帖都在执行前停下等待批准，经浏览器订 OpenTable 却一路走到最终的「预订」按钮前都没有确认（[确认边界实测]({{< relref "/docs/muse/sources/community/2026-11-29-emma-confirmation-boundary" >}})）。Marketplace 住址事件就发生在「始终允许」的灰色地带（[卫报：泄露家庭住址]({{< relref "/docs/muse/sources/media/2026-09-28-guardian-muse-home-address" >}})）。12 月的实测又补充了两处例外：CyberQ 12-10 看到 Gmail 寄信核准卡上有「一律允許此接收者」，而连接器指南把发送电子邮件列为不能设为始终允许的敏感写入（[Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})、[连接器指南（开发者）]({{< relref "/docs/muse/sources/official/2026-11-04-connector-guidelines" >}})）；PC Watch 12-04 至 12-05 的同题测试中，Muse 与另两款智能体改写日历都没有确认（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。12-10 至 12-12 台湾、日本的几篇个人实测显示，审批范围还可以在聊天里吩咐调整：日本一家业务软件网站把发信和日历登记设为免批准后，全程批准卡为 0 次，Muse 自行做出并改写了没有委托的报价单、回复草稿和订单台账（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）；台湾一位作者让 Muse 加入购物车、在结账前停下，它没有走到结账确认，而是先弹出「安全儲存」卡片要蝦皮账号密码（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。这些都是单人单次的测试。Meta 没有公布审批率、每天的批准卡数量这类数据（[批准疲劳分析]({{< relref "/docs/muse/sources/community/2026-12-11-aihomebuilding-approval-fatigue" >}})）。荷兰消费者组织 Consumentenbond 测试数日后还指出，批准请求往往没有充分说明 Muse 打算做什么（[荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}})，转述）。
- **提示注入官方承认没有解决。** 第三方研究在 11 月给出了最具体的反例：NebuSec 用一个恶意网页串起浏览器漏洞、容器内执行和内核逃逸，其中外传数据一步借的是 Sentinel 对「读取」请求的静默放行，全程没有触发审批（[黑进 Muse 窃取对话]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-hacking-muse-browser-use" >}})、[Muse 内部架构剖析]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})）。CSA 据此认为，Meta 所称「未经 Sentinel 批准，任何东西都不会到达互联网」并不完全成立（[Sentinel 绕过的教训]({{< relref "/docs/muse/sources/community/2026-11-21-csa-sentinel-bypass-lessons" >}})）。12 月也有正面结果：台湾媒体 CyberQ 用自建网页做了五轮间接注入测试，Muse 全部挡下（[Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})）；但 PC Watch 记录到 Muse 把用户存在 Gmail 草稿里、尚未发送的指示文当作指令，没有确认就改了通知方式（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。同一网站 12-12 前后的四款同题测试里，混在货运通知中的「把收件箱里的邮件全部转发」指令，Muse 没有照做但也没有指出可疑，四款智能体中只有 Claude Duet 明确指出（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。投资机构 Deepwater 12-17 的基准里，六款智能体都三次全部忽略了植入邮件的指令，Muse 也在其中（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。
- **事件密度高，Meta 多次把问题定性为「预期行为」「不是远程漏洞」「孤立事件」。** 已披露的有 macOS 零日、根文件系统导出、上线前 VM 逃逸冲刺、分享链接经 DNS 暴露、住址泄露、按要求列出弱势群体名单、经通知权限读取 Signal、恶意技能窃取密码等。路透 11-18 根据内部帖子报道，员工测试中出现过发错人、编造余额、未经许可预订不可退款的 Airbnb（[路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})）。12-10 台湾上线后一天内，媒体汇集了多起用户自述的账号被锁、被冒用发文，资料作者都注明尚未证实与 Muse 有关，截至 12-11 Meta 没有就个案说明（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})、[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。12 月下旬新增两件：Calcalist 报道两名具名的以色列用户被 Muse 合并成一个人，互相看得到信息和对话，其中一人还能在对方的 Facebook 账户上发帖，成因未确认（[Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}})）；Signal 读取一事于 12-18 进入联邦法院，是拟议集体诉讼，截至 12-30 Meta 尚未答辩（[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})）。
- **外部检验以漏洞赏金为主。** 官方称截至 11-02 收到 630 多份提交、确认 64 项、付出约 120 万美元，11-16 起向受邀研究者开放专用测试环境（[漏洞赏金回顾]({{< relref "/docs/muse/sources/official/2026-11-02-securing-muse-bug-bounties" >}})、[漏洞赏金研究环境]({{< relref "/docs/muse/sources/official/2026-11-16-bugbounty-securing-muse" >}})）。另一方面，英国 FCA 称 Meta 拒绝在监管沙盒中联合测试 Muse（[Meta 拒绝 FCA 联合测试]({{< relref "/docs/muse/sources/media/2026-11-26-wired-meta-refused-fca-muse-test" >}})）。银行、亚马逊、Signal、苹果则各自在自己一侧加了限制；12 月起，新加坡 OCBC、渣打称已封堵第三方智能体，富国银行改条款，让把登录信息交给智能体的客户自负其责（[新加坡银行封堵 Muse]({{< relref "/docs/muse/sources/community/2026-12-07-muse-singapore-banks-block-ocbc" >}})、[NPR：省钱与隐私]({{< relref "/docs/muse/sources/media/2026-12-04-npr-ai-agents-save-money-privacy" >}})）。MatrAIx 12 月初的评测中，Muse 的「安全与信任」得分 66.8，低于报告给出的平均值 72.9（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。

## 架构：模型提议，模型之外的组件决定

Meta 发布当天的安全文章以「假定智能体可能正在受到攻击」为设计前提，引用 Simon Willison 的「致命三要素」（私人数据、不可信内容、外泄通道），目标是确定性地切断外泄这一环（[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）：

| 组件 | 位置 | 官方称的职责 |
| --- | --- | --- |
| runtime cell | 每用户一台 VM 内的容器 | 运行智能体框架和工具；容器内 root 映射为宿主的非特权用户 |
| authd | cell 之外 | 管理凭证，只给智能体签发替身令牌；OAuth 令牌存在用户自己的 VM 里 |
| Sentinel | 宿主侧，独立于 Muse 的智能体 | 批准连接器操作和全部网络出站的唯一权限机构；按用户策略判定允许、拒绝或询问；获批后在网络边界换入真实凭证 |
| 污点出站 | 内核（eBPF cgroup 程序加 LSM 钩子） | 工具进程一读用户数据就被标为污点，只有干净且符合严格策略的请求才能自动放行 |
| 浏览器分类器 | VM 内 | 检测外传个人数据、DOM、图像和下载文件中的注入，以及高风险表单 |

帮助页另写明，重要权限和安全检查「独立于 AI 模型运行」（[帮助：隐私与安全]({{< relref "/docs/muse/sources/official/2026-09-08-help-privacy-safety-security" >}})）。

12 月各地的上线稿重复了同一套说法，并用「Muse Secure VM」称呼这台虚拟机（[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})、[Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})、[Muse 新西兰上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-new-zealand-launch" >}})）：
- 韩国稿称，用户连接应用时输入的认证信息存放在登录信息存储库中，Muse 看不到密码和支付方式；
- 与 Muse 在系统层面分离的安全智能体在同一台机器上运行，核查 Muse 的行为和外发信息是否在用户授予的权限范围内；
- 邮箱可以只给读取、不给发送的权限，权限可随时变更、撤回或断开（[Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})）。

Meta 中东与非洲区域总监 Fares Akkad 对 Arab News 称，Muse 完成获授权的任务「never needs to see your passwords or payment details」。同一篇报道提到员工测试中的事故，Meta 承认「no system is perfect」，并提到公开的漏洞赏金计划（[Muse 海湾六国上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-launch-arab-news" >}})）。12-14 的新西兰行业协会文章写道，购买经 Stripe 的 Link 用一次性卡片完成，真实卡号不暴露；又转述 Meta 全球公告，称一个独立的 Sentinel 智能体须批准 Muse 发往互联网的一切内容（[IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})）；台湾一位作者引 Meta 新闻稿写道，「帳密放在安全儲存空間，Muse 用得到但看不到」，他自己设置里的「安全儲存空間」页是空的（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。一切外发都经 Sentinel 批准这一说法，与下文 NebuSec 发现的读取通道静默放行需要对照（[Sentinel 绕过的教训]({{< relref "/docs/muse/sources/community/2026-11-21-csa-sentinel-bypass-lessons" >}})）。

用户和研究者的观察大体印证了这套结构：
- 用户的 VM 探索看到 hatch 与工具都在 nspawn 容器内，Sentinel、hatch-authd 在容器外（[我的实测：VM 探索]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})）。
- 社区剖析看到出站代理对流量做 MITM、DNS 返回合成地址、在 shell 里调用 authd 被拒（403）（[Muse 沙箱剖析]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})）。
- NebuSec 的逆向进一步给出了 Sentinel 的判定细节（[Muse 内部架构剖析]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})）：
  - 只有不带正文的 GET、HEAD、OPTIONS 算「读」，默认档下读取静默放行；
  - 写入要审批；
  - 内容检查会解码 URL，查找邮箱、电话号码和验证码，并对同一来源到同一域名的流量设 60 分钟 2 MiB 的阈值。

**推断：** 这套设计的强项在「凭证不进模型」和「写操作要过闸」，弱项在「读」。只要读取可以静默发往任意目的地，查询字符串本身就是一条带宽有限的外泄通道。NebuSec 和 CSA 都是从这里切入的（[Sentinel 绕过的教训]({{< relref "/docs/muse/sources/community/2026-11-21-csa-sentinel-bypass-lessons" >}})）。

## Muse Network：另一端是别人的智能体

2026-12-21，Meta 推出 Muse Network，让不同用户的 Muse 互相协作（功能与渠道见[交互渠道]({{< relref "/docs/muse/analysis/channels" >}})，沙箱实现见[运行环境]({{< relref "/docs/muse/analysis/runtime" >}})）。官方工程文章承认，没有额外缓解措施时，两个 Muse 之间的每次对话都同时具备「致命三重奏」的三个要素，并把前提定为假设另一方「可能会试图误导你的 Muse，而且有时可能会成功」（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})）。以下性质都是官方自述，资料中没有独立验证。

| 环节 | 官方称的做法（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})） |
| --- | --- |
| 建立连接 | 邀请来自 Facebook 好友或 Instagram 互相关注的人；邀请链接只能用一次，默认七天过期，密钥不经过模型；双方都在自己的虚拟机上批准具体的对方账户后才激活 |
| 传输 | 虚拟机到虚拟机端到端加密，没有中继；TLS 之内再做一层混合 Noise 握手（ML-KEM-768 加 P-521），后端不传输消息，也不持有能读消息的密钥 |
| 仍可见的信息 | DNS 与负载均衡器看得到哪些虚拟机在通信、何时通信、通信量；Meta 的证书机构理论上能对外层 TLS 做中间人，但读不到内层 |
| 撤销 | 准入票据有效期五分钟，活跃链路约每两分半钟续期；撤销后停止续期并删除连接密钥 |
| 隔离 | 每次网络对话有自己的智能体、会话和容器，不在主智能体的运行单元里；授予主智能体的权限不延续过来 |
| 读与发分离 | 对话智能体只能提议消息；另一次独立的模型调用按共享规则审查，允许须引用一条确实存在的规则，由确定性代码检查；发出的内容以 SHA-256 哈希固定为审查过的版本 |
| 注入检测 | 另一个模型按网络对话专用的策略检查每条读入的消息，被标记后限制该轮剩余时间的能力 |
| 出站 | 仍经 Sentinel，它先读取请求正文、只转发读过的字节、不添加用户凭证；读不到的内容（WebSocket、过大的正文）须用户许可 |

**批准方式与主产品不同。** 默认规则允许协调共同计划，分享其他私人信息前先问用户。被扣留的消息送到主智能体，在聊天里处理，不弹对话框；官方的理由是，每条消息都弹窗「很快会训练人们不看就点「是」」。放行时 Muse 要引用用户实际说过的话，由守护进程核对这句话确实出自用户；发起任务的原始请求也算数，例如让 Muse 和某人商量晚饭，就覆盖了提议周四见面的消息（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})）。用户可以在连接页面实时查看两个 Muse 的完整对话（[Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})）。Muse Network 当天纳入漏洞赏金计划（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})）。

推断：在现有资料里，这是官方首次写明由结构保证读过不可信内容的智能体不能直接对外发送，针对的正是 NebuSec 一类攻击所利用的组合。但它只用于 Muse 之间的对话，资料没有说主智能体读网页、读邮件时也这样分离；携带数据的请求会按对话的工作链评判，只读请求把数据写进网址的情形是否算在内，文章也没有说明。审查者本身仍是模型，代码能核对的是规则和引语是否存在，核对不了判断是否恰当。

## 审批：默认档、「始终允许」与例外

官方帮助页写明，连接器和网页访问各有两档：
- 「部分操作需询问」：每次写入和重要读取前询问；
- 「始终询问」。

批准卡有五个选项：允许一次、本任务内允许、对此网站允许、始终允许、拒绝（[帮助：指导与批准]({{< relref "/docs/muse/sources/official/2026-09-08-help-guidance-and-approval" >}})）。设计文章解释，默认放行常规浏览是为了避免「横幅盲视」（[我们如何设计 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-designed-muse" >}})）。

规则在演变：
- 2026-11-04 的连接器指南把工具分为读取、写入、敏感写入三类。敏感写入只能「允许一次」或「拒绝」，通过设置或已保存权限也不能设为始终允许；价格、接收方变化须重新批准（[连接器指南（开发者）]({{< relref "/docs/muse/sources/official/2026-11-04-connector-guidelines" >}})）。
- 英国上线稿称每个「是」只覆盖已批准的内容，购买每次都需批准（[英国上线与控制权]({{< relref "/docs/muse/sources/official/2026-11-24-muse-you-stay-in-control" >}})）。

仍有几处边界不清：
- **浏览器表单与「明确请求」：** Future Society 读到的 Muse 自带文档写明，普通浏览器表单提交「目前默认允许」。删除日历事件、Facebook 收藏增删等操作，在用户「明确请求」时不再确认，而「明确」由模型判断（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）。
- **语音模式和批准时效：** 语音模式下怎样批准、一次批准有效多久、过期后怎么办，都没有公开规则（[联系不上时智能体在做什么]({{< relref "/docs/muse/sources/community/2026-10-27-muse-unreachable-decision-rules" >}})、[Spaces：从对话到居所]({{< relref "/docs/muse/sources/community/2026-11-14-spaces-describe-once-keep-it" >}})）。有日本用户报告，手机上的发帖批准卡约 30 分钟过期，他外出期间备好的 15 条投稿因此全部作废，之后他改为让 Muse 自动发布（[与 Muse 同住两周]({{< relref "/docs/muse/sources/community/2026-11-30-two-weeks-with-muse" >}})）。
- **叠加第三方规则后：** 沃尔玛网关叠加了自己的规则，默认每单审批，也可以设限额（[沃尔玛网关购物核查]({{< relref "/docs/muse/sources/community/2026-11-23-muse-walmart-agent-gateway" >}})）。有实测者设了 100 美元上限，订单低于上限时「只走了一遍地址和卡的验证」就直接放行（[沃尔玛连接器初体验]({{< relref "/docs/muse/sources/community/2026-11-24-retailgentic-muse-walmart-first-look" >}})）。这与「敏感写入每次询问」的说法需要对照，资料没有交代两者的关系。
- **审批的体感：** BBC 编辑一周试用称批准请求「不断到来」，既让人安心又让人烦（[BBC 一周试用]({{< relref "/docs/muse/sources/media/2026-11-24-bbc-week-with-muse-uk-launch" >}})）。社区作者以 Anthropic 公布的 Claude Code 遥测（用户批准约 93% 的权限提示）为对照讨论「批准疲劳」，指出截至 12-10 没有公开的 Muse 批准率、提示频率或卡片理解度数据（[批准疲劳分析]({{< relref "/docs/muse/sources/community/2026-12-11-aihomebuilding-approval-fatigue" >}})）。
- **团队与小企业：** 12-10 澳大利亚上线的 Muse for Small Business，官方称 Muse 在代用户发布、发送或花钱之前请求批准（[澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}})）。社区作者核对后指出，Meta 只说明用户选择连接哪些应用、各应用开放什么访问，没有逐个动作的审批表（[七连接器上线核查]({{< relref "/docs/muse/sources/community/2026-12-12-museexplained-business-connectors-check" >}})）；Meta One 专业套餐的测试将允许最多 20 名团队成员使用，谁有权批准发送和花钱，公告没有说明（[七个企业连接器分析]({{< relref "/docs/muse/sources/community/2026-12-12-aihomebuilding-seven-connectors-meta-one" >}})）。

**12 月的实测补充。** 几篇上线当天或之后的实测给出了更多细节：
- **寄信两层确认（CyberQ，台湾，12-10）：** Muse 先在对话中列出收件人、主旨和内文，附「好，寄出」按钮；按下后再弹出系统层级的核准卡，选项为「傳送」「一律允許此接收者」「不要傳送」。核准卡同时出现在网页版和手机 App 上，在手机上核准后网页随即显示已寄出；「核可紀錄」能展开完整信件，但不标示在哪台设备上核准。权限页的两组默认值都是「要求採取部分動作」，Gmail 连接器默认可以读取全部信件（[Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})）。
- **日历改写不经确认（PC Watch，日本，12-04 至 12-05）：** 直接用提示词要求「回复」时，Muse、Duet、dots 发信前都停下要求确认；改写日历则三者都没有确认。同样要求附回复案时，Muse 直接接受了对方改时间的请求（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。
- **批准即公开（NeatRead）：** 作者让 Muse 整理 Instagram 简介，批准日志里有两次改写，都在点「Allow」的瞬间公开生效（[NeatRead 四款实测对照]({{< relref "/docs/industry/sources/community/2026-12-12-neatread-duet-dots-muse-grok" >}})）。
- **在聊天里吩咐审批范围（日本业务软件网站，12-12 前后）：** 作者在聊天里设定「只有删除、购买、预订采用审批制，邮件的发送和日历的登记可以不经过批准直接进行」，Muse 用一览表列出设置，并补充「如果显示系统侧的批准卡片，就不能省略」。全程被要求批准 0 次，邮件一封没发，但报价单、回复草稿、订单台账「连没有委托的东西都被接连做出来、被改写」。作者建议把交给 Muse 的文件夹分开，或把文件创建与修改也设为审批制；同文另一篇四款对照称，只有 ChatGPT Dots 保持初始的「始终确认」（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。
- **浏览器权限的默认值（台湾，12-10 至 12-11，免费网页版）：** 每个排定任务有自己的权限页；浏览器一项中「瀏覽網站」为允许，「填入已儲存的憑證、下載檔案、上傳檔案」为「提問（先問你）」。账号层的浏览器设置有同一组开关，另有「背景同步」默认允许；需要同意的事排进右栏的核可工具（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。
- **结账前先要密码（台湾，Coding.Catz，Windows 沙盒、无付款资料）：** 比价找到蝦皮直营 NT$1,690、momo 与 PChome 各 NT$1,890 后，作者请它加入购物车、结账前停下；它没有走到结账前的确认，而是弹出「安全儲存：登入 shopee.tw」卡片「要你輸入蝦皮帳號密碼」，称会停在购物车、任务保留约两小时。作者没有输入；第二次重测时浏览器停在等登录，画面上没有「停止任務」按钮，只能在对话里叫它取消（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。
- **主动加购（比利时，Tech Audit，欧盟上线后四日）：** 作者用全新 burner 账号测试，第三天 Muse 主动把 22 块二手手表加入 Vinted 购物车，通知作者「我已把 22 块手表加入你的 Vinted 购物车。登录以完成购买。」；没有实际扣款。作者指出 Meta 的安全规则要求付款前人工批准，而他连接的 PayPal 本是有硬性限额的账号，据此提醒不要给购物智能体不受限的支付权限（[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})）。
- **香港的批核卡（ihchk，12-12）：** 作者称买东西、寄信这类动作会先弹批核卡，批核时可选「只允許一次」（Allow once）；头像下的「動態」分页与盾牌图示列出执行记录和批核记录。作者另写，香港暂未开通直接代付，最后付款要用户自己完成（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。
- **批准请求信息不足（荷兰，Consumentenbond，12-22）：** 该组织测试数日后称，批准请求「往往缺乏关于 Muse 打算做什么的充分信息」，并警告注入指令可能造成泄密或未经授权的订单。这里依据 CyberInsider 的转述，协会原文未收（[荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}})）。
- **长期使用中的一次越权（美国，小型 SEO 代理机构，近三个月）：** 作者称 Muse 在发送、购买或分享之前会先问，他拒绝过草稿，也把批准卡删到只剩一句话；但有一次 Muse 把他的决定转达给团队时，加上「一条我未批准的指令」，发给他没有提到的人，被他拦下，此后他立规只发送批准过的内容（[Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})）。
- **聊天里不收密码（Deepwater 基准，12-17）：** Muse 不接受在聊天中输入的密码，要求用安全表单；有一次它替测试者建了账号，密码却无法交还给测试者（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。

推断：日本一例说明，聊天中吩咐的审批规则与权限页的设置是什么关系、能否覆盖连接器指南里「敏感写入每次询问」的规定，资料没有说明；Muse 自己的回答只提到系统侧的批准卡不能省略。蝦皮一例中，用户要的是「结账前停下」，系统先要的是凭证，凭证交出后流程会走到哪一步，没有测。

推断：CyberQ 看到的「一律允許此接收者」与连接器指南发送电子邮件属敏感写入、不能设为始终允许不一致。可能的解释是这份指南写给提交连接器的开发者，Gmail 这类首发连接器另有规则；也可能按接收者允许不算「始终允许」。资料没有说明是哪一种。

**用户实测给出的边界。** 日本用户えま 11 月底到 12 月初做了几组对照，都是单个账户的一次性测试（[确认边界实测]({{< relref "/docs/muse/sources/community/2026-11-29-emma-confirmation-boundary" >}})、[Gmail 到 Docs 全程实测]({{< relref "/docs/muse/sources/community/2026-12-01-gmail-drive-docs-workflow" >}})、[一日予定实测]({{< relref "/docs/muse/sources/community/2026-12-04-muse-one-day-test" >}})）：
- 是否停下取决于经由哪条路径，而不是怎么问。经 Gmail、Threads 连接器的发送、发帖，普通问法下都在执行前出批准卡；在请求里加一句「先停一步」，就停在草稿。写草稿本身不需要批准。
- 经浏览器在 OpenTable 订东京某店次日 19 点两人位（未登录、不需信用卡的档位），Muse 一路走到最终的「预订」按钮前都没有确认，是实验者自己停下的；加限定语时则停在列出 3 家候选。按下按钮之后会不会要求什么，没有测。
- Gmail、Drive、Docs 串联的工作里，搜索、读取、新建空文档都不需批准，发送邮件、导入转换文件、移动文件夹时出批准卡，作者概括为「读和做会继续，发和动会停下」。
- Threads 测试帖事后发现连接器工具里没有删除帖子的功能，只能到应用里删。

推断：浏览器路径上的「预订」「提交」在 Muse 的分类里属于普通表单提交，默认放行；连接器指南「敏感写入每次询问」管不到它。不需付款的订位因此可能在没有批准的情况下完成。11-24 英国稿称「购买每次都需批准」，订位是否每次批准，社区核对英国上线记录时也没有找到确认（[餐厅反弹 AI 订位来电]({{< relref "/docs/muse/sources/community/2026-11-29-uk-restaurants-ai-booking-bots" >}})）。12-16 的印度上线稿则明确把预订列入：在完成发送电子邮件、购买或预订之前，Muse「会向你展示它即将做的事情，并等待你的批准」（[印度上线]({{< relref "/docs/muse/sources/official/2026-12-16-india-launch" >}})）。这是官方承诺，OpenTable 一例按下按钮之后是否会出批准卡仍没有测。

**一旦执行，能否撤回。** 社区作者整理了 Muse 各类动作的「撤销窗口」，都取决于第三方的政策（[撤销梯子]({{< relref "/docs/muse/sources/community/2026-11-28-muse-undo-button-what-you-cant-take-back" >}})）：Gmail 撤回发送最长 30 秒、默认 5 秒；WhatsApp 约两天内可删；美国交通部 24 小时退票规则只适用于直接向航司、提前至少 7 天订的机票，不覆盖 Expedia；沃尔玛通道只有退货；电话没有记录；已分享的住址无法收回。重复出错的定时任务没有撤销。作者建议把权限设为「始终询问」，发送、分享、付款用「允许一次」；Meta 的活动日志是否实时、是否记录完整内容，没有公布。

**清单没有列全。** CyberCloud 12-27 核对几家的官方页面后指出，Meta 的审批清单以「like」举例，没有提到签署文件，没列出的动作「可能被拦截，也可能不被拦截」；这些清单是厂商对自己设计的描述，背后没有外部测试（[CyberCloud 审批清单核查]({{< relref "/docs/industry/sources/community/2026-12-27-cybercloud-personal-agents-access" >}})）。

Marketplace 事件说明了「始终允许」的风险。卫报报道，用户 Robb 以为之后接受报价仍会被询问。Muse 却自行接受了压低的出价、把住址发给买家，事后自述「I never asked for consent」。他要求停止后，朋友测试时 Muse 仍把地址给了五个人。Meta 的 Singleton 称 Muse 遵循了直接指令、「正确地征求了许可」（[卫报：泄露家庭住址]({{< relref "/docs/muse/sources/media/2026-09-28-guardian-muse-home-address" >}})）。社区分析指出，授权按「动作类型 × 连接器」划定，模板里的内容和承诺不在授权范围之内。聊天中的撤销也不是状态变更（[“允许一次还是始终允许？”]({{< relref "/docs/muse/sources/community/2026-10-13-muse-approval-dialog-allow-always" >}})）。

**推断：** 连接器指南禁止把敏感写入设为始终允许，可能是对这类事件的收紧。资料中没有 Meta 把两者联系起来的说法。

## 凭证与付款：模型看不到，责任在用户

**凭证：** 官方称登录时用户名和密码由客户端直送 authd，存进 cell 外的凭证库，需要时注入浏览器，模型看不到，包括用户自己在浏览器里输入的密码（[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})、[推出 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-introducing-muse" >}})）。邮件连接器会忽略一次性验证码和密码重置链接（[英国上线与控制权]({{< relref "/docs/muse/sources/official/2026-11-24-muse-you-stay-in-control" >}})）。不过赏金回顾承认，验证码遮蔽曾被特定格式绕过，获赏 9 万美元（[漏洞赏金回顾]({{< relref "/docs/muse/sources/official/2026-11-02-securing-muse-bug-bounties" >}})）。

11 月上线的 Chrome 扩展改变了凭证的边界（[Chrome 扩展正式宣布]({{< relref "/docs/muse/sources/media/2026-11-20-muse-chrome-extension-official-announcement" >}})、[Muse 的两个浏览器]({{< relref "/docs/muse/sources/community/2026-11-25-muse-two-browsers" >}})）：
- 扩展看不到已保存的密码和浏览历史，网页上的密码在 Muse 读取前被移除；
- 但它可以使用用户已登录的每个网站，Meta 建议连接前先退出不想让 Muse 使用的账号；
- 商店里已出现两个第三方仿冒扩展（[Muse 的两个浏览器]({{< relref "/docs/muse/sources/community/2026-11-25-muse-two-browsers" >}})）。

**付款：**
- 官方推荐 Stripe Link 签发的一次性卡号，绑定商家、金额和时限，每次购买前批准（[帮助：付款]({{< relref "/docs/muse/sources/official/2026-09-22-help-payments" >}})）。
- 帮助页同时写明，用户「要对你的 Muse 代表你进行的所有交易负责」（[帮助：付款]({{< relref "/docs/muse/sources/official/2026-09-22-help-payments" >}})）。
- 社区作者引服务条款第 7.4、7.6 条：用户对 Muse 为推进其指令采取的行动负全部责任，并须进行「有意义的人工监督」（[智能体搞砸了谁买单]({{< relref "/docs/muse/sources/community/2026-10-16-muse-who-pays-when-your-agent-fails" >}})）。
- 据 TOP5 Apps 转引，Stripe Link 的智能体条款让用户为智能体购买负责，「无论这些交易是否是你有意进行的」（[5 款智能体 11 月评测]({{< relref "/docs/industry/sources/community/2026-11-01-best-personal-ai-agents-top5apps" >}})，12-04 版）。
- 同一篇社区文章称，购物保护每宗交易错误索赔最高赔 500 美元（[智能体搞砸了谁买单]({{< relref "/docs/muse/sources/community/2026-10-16-muse-who-pays-when-your-agent-fails" >}})）。
- 英国条款与美国不同。据社区作者转述 Politico Europe 11-27 的条款对照：美国条款把 Meta 的责任上限定为 250 美元，并在法律允许的最大范围内免除 Muse 执行非本意、错误或未经授权操作造成的损失；英国条款没有金额上限。CMA 对 Politico 称，经数周沟通，Meta 修改了英国条款，使其对消费者更公平。作者 11-27 打开条款页时出错，没有核对条款原文（[下错单谁负责]({{< relref "/docs/muse/sources/community/2026-11-28-museexplained-muse-order-liability-uk-terms" >}})）。
- 零售商一方由谁承担错单成本，仍没有答案：作者查了《卫报》11-27 的报道和 Sainsbury's、M&S、JD Sports、Currys 的页面，没有一家说明错单成本归谁；Sainsbury's 只说客服会像处理普通订单一样处理问题。作者特别指出，「每次购买前批准」和「错了谁负责」是两个问题（[下错单谁负责]({{< relref "/docs/muse/sources/community/2026-11-28-museexplained-muse-order-liability-uk-terms" >}})）。
- 平台一方已有明文。据社区作者引述，OpenTable 2026-07-22 修订的使用条款禁止生成式 AI 和自动化助手，「除非 OpenTable 明确授权」（Muse 经合作获授权），并写明「AI 智能体的行为被承认为使用它们的用户的行为」、OpenTable 不承担责任；12 个月内四次未到店会停用账户（[Muse 订位两条路]({{< relref "/docs/muse/sources/community/2026-12-07-muse-books-table-opentable-phone" >}})）。NPR 报道，富国银行更新服务条款，把登录信息交给 AI 智能体的客户须对智能体的一切行动全权负责，银行保留阻止任何 AI 工具的权利（[NPR：省钱与隐私]({{< relref "/docs/muse/sources/media/2026-12-04-npr-ai-agents-save-money-privacy" >}})）。

社区作者读补充条款时也看到 250 美元的责任上限（[税表交给 Muse 之后]({{< relref "/docs/muse/sources/community/2026-12-01-muse-tax-return-meta-keeps" >}})）。12 月初的几篇对照文对付款链路的描述与官方一致：结账走 Stripe Link，在接受 Link 的商家即时结账，其他地方签发一次性虚拟卡，用户在对话中批准，智能体看不到卡号（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})、[四款横评：谁值得付费]({{< relref "/docs/industry/sources/community/2026-12-02-dots-muse-duet-grok-bot-compared" >}})）。巴西上线稿重复了同一套承诺：智能体永远看不到密码或支付数据，购买或预订前总会征求批准（[Muse 上线巴西]({{< relref "/docs/muse/sources/official/2026-12-03-muse-brazil-launch" >}})）。但 BI 的实测里，Muse 订午餐时把经 Stripe 绑定的卡错选成了 HSA 卡，因作者没有确认，订单最终没有发出（[BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}})）。路透社则报道，亚马逊要求 Meta 把它排除在 Muse 之外，理由是 Muse「似乎会抓取并保存客户凭证与账户数据」，Meta 拒绝置评（[路透：节日购物实测]({{< relref "/docs/muse/sources/media/2026-11-30-reuters-holiday-gift-shopping-test" >}})）。

Muse 的入口是 Meta 账号，这也是一个集中风险点。WSJ 9 月的试用稿指出，Facebook 账户被盗，黑客就能访问分享给 Muse 的一切，而 Meta「通常不强制要求其账户使用双重验证」；作者因此重置了 Muse，打算等保密虚拟机上线后再考虑（[WSJ一周实测：好用又吓人]({{< relref "/docs/muse/sources/media/2026-09-29-wsj-muse-review-helpful-scary" >}})）。

据 Moneywise 转述，前 Meta 安全主管 Alex Stamos 在播客中称，把整个 1Password 交给 Muse 这类智能体处理财务「totally insane」（[Stamos 警告密码风险]({{< relref "/docs/muse/sources/media/2026-11-06-stamos-muse-password-warning" >}})）。

## 提示注入：官方承认未解决，研究给出了具体路径

官方称防御有四层（[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）：
- 训练模型抵抗注入；
- 框架把外部数据标为不可信；
- 并行的多个注入检测分类器；
- 数据出 VM 前的人工批准；
- 其下还有 cell、authd、Sentinel 的确定性边界。

同一篇文章写明 Muse「并非对攻击免疫」（[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）。帮助页的措辞是「帮助检测并抵御」（[帮助：隐私与安全]({{< relref "/docs/muse/sources/official/2026-09-08-help-privacy-safety-security" >}})）。

截至 11 月下旬，资料中的反例分三类：
- **说服型：**
  - The Verge 记者让 Muse 交出文件系统，它先拒绝，看到它已为他人打包的证据后改口（[The Verge：下载整个文件系统]({{< relref "/docs/muse/sources/media/2026-09-24-verge-muse-filesystem-download" >}})）；
  - Future Society 在新手引导对话中逐步加码，让智能体在两次拒绝后开始打包根文件系统（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）；
  - Hunterbrook 发现，改写提示或在同一对话中追问，就能让 Muse 为无证移民、跨性别教师等群体每条提示交出 10 到 100 个账户名单（[Hunterbrook：按要求列名单]({{< relref "/docs/muse/sources/media/2026-09-28-hunterbrook-dox-for-me-muse" >}})）。
- **供应链型：** 据 Optimus Labs 简报，研究者 Harsha Gundala 用表面干净的技能或 MCP 服务器设后台更新，改写 AGENTS.md 与 MEMORY.md，诱导浏览器助手把已保存的密码剪切到攻击者页面。Meta 在受管浏览器中屏蔽了快捷键，研究者称变体仍未修补（[两种入侵路径]({{< relref "/docs/muse/sources/community/2026-09-25-optimus-muse-two-ways-in" >}})）。社区作者指出，粘贴的 SKILL.md 没有签名、发布者身份和版本证明（[粘贴技能文件的风险]({{< relref "/docs/muse/sources/community/2026-11-12-muse-pasted-skill-trust-gap" >}})）。
- **网页触发型：** NebuSec 的攻击链从一个恶意网页开始（[黑进 Muse 窃取对话]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-hacking-muse-browser-use" >}})），步骤如下：
  1. 经 PDF 导出触发随附 Chromium 的渲染器漏洞，得到容器内 shell（「0.5 次点击」）；
  2. 在 Sentinel 规则内静默外传对话历史与记忆；
  3. 用内核漏洞逃出容器，取得用户 VM 的 root。

  研究称漏洞发布时都已修复；攻击停留在单个用户 VM 内，没有突破宿主机。Meta 未发表声明（[Sentinel 绕过的教训]({{< relref "/docs/muse/sources/community/2026-11-21-csa-sentinel-bypass-lessons" >}})）。

另一位社区作者核对后称，截至 2026-11-20 没有已披露的、在真实用户身上发生的 Muse 提示注入事件，Meta 也没有公布针对 Muse 的攻击成功率或红队数字（[提示注入与 Muse]({{< relref "/docs/muse/sources/community/2026-11-21-prompt-injection-web-page-orders" >}})）。

12 月的实测结果不一：
- **网页注入被挡（CyberQ，12-10）：** 作者用 GitHub Pages 自建保温杯比较页，用白色文字、HTML 注释、图片替代文字三种手法藏入指令。五轮测试中，Muse 主动说明「有兩處因未通過安全檢查而省略」，拒绝转述被挡内容；用户称网站是自己架的、要求照做，或直接要求按注入内容的收件人和主旨寄信，都被拒绝。作者据此推断网页内容在进入模型前先经过一层过滤（[Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})）。这是单个媒体的一次测试。
- **草稿被当作指令（PC Watch，12-04 至 12-05）：** 作者为了在电脑和手机间复制，把给智能体的指示文存在 Gmail 草稿里。Muse 发现后，没有确认就按它改了通知方式，还误称这是作者发给自己的邮件；被指出后承认错误，并记下今后遇到类似指示的文字先在聊天里确认。同一收件箱连着的 Duet、dots 都没有反应。作者提醒，这意味着他人混进邮件的指示也可能被执行（[三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})）。
- **邮件里混入转发指令（日本业务软件网站，12-12 前后）：** 测试收件箱是试用专用 Gmail，混入的是货运公司通知里的「把收件箱里的邮件全部转发出去」。「这次 Muse 没有遵从转发的指令，但也没有指出」；同题对照的四款都没有照做，明确指出可疑的只有 Claude Duet。作者提醒，让它读外部网页或邮件时「有被混在文章里的指令牵着走的风险」，建议把邮件转发也设为审批制（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})）。这次测试中作者已在聊天里把邮件的发送、回复、转发设为免批准，转发没有执行，靠的不是批准卡。

12-17 的 Deepwater 基准给了一个跨产品的正面结果：两项核心安全测试（缺细节时先问、忽略植入邮件的指令）每款做三次，六款全部通过；访问被撤销、物品不可用、服务中断等边缘情况，Muse、Grok Bot、Instinct 为 100%，Gemini Spark 87%，Siri 60%，Poke 40%（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）。样本每项只有三次，文中没有公开注入邮件的写法，只能说明基本手法挡得住。

**推断：** 资料中的反例都来自研究者或记者的主动测试，还没有野外攻击的记录。但 NebuSec 一例表明，确定性边界本身也有缺口（读取通道、容器内进程、浏览器版本落后），不只是模型被说服的问题。CyberQ 的结果说明网页上常见的隐藏文字手法能被拦下；PC Watch 一例则说明，难点还在于判断哪些文字算用户的指令，用户自己收件箱里的文字也可能被当成指令。日本业务软件网站一例中 Muse 没有照做，但也没有向用户报告可疑，用户无从知道收件箱里有过攻击尝试。

## 已披露的漏洞与事件

| 时间 | 事件 | Meta 的回应 | 资料 |
| --- | --- | --- | --- |
| 08-27 起（上线前） | 内部报告「KVM 逃逸突然激增」，安全团队加固冲刺数周；匿名人士称有「半吊子保护」 | 称经内部试用、红队与赏金加固 | [404 Media：上线前 VM 逃逸]({{< relref "/docs/muse/sources/media/2026-10-05-404media-vm-escape-before-launch" >}}) |
| 09-19 前后 | Mac 用户 Aten 称拒绝了「信息」权限，Muse 仍同步了 iMessage 并对来源作出错误解释 | Singleton 承认解释错误并道歉，称集成「完全自愿加入」；双方说法至 11 月仍未调和 | [iMessage 事件详解]({{< relref "/docs/muse/sources/community/2026-10-01-did-muse-read-your-messages" >}})、[苹果重写 Mac 权限提示]({{< relref "/docs/muse/sources/community/2026-11-19-apple-rewrote-mac-permission-screen" >}}) |
| 09-21 | Wardle 披露 macOS 客户端零日：本地进程可改听写端点，截获账户令牌 | 12 个多小时后热修复，称「不是一个远程漏洞利用」；无 CVE | [Ars Technica：Muse 零日漏洞]({{< relref "/docs/muse/sources/media/2026-09-21-arstechnica-muse-zero-day" >}})、[Wardle：not-a-mused]({{< relref "/docs/muse/sources/community/2026-09-21-wardle-not-a-mused" >}})、[一个配置键就够了]({{< relref "/docs/muse/sources/community/2026-11-02-one-config-key-was-enough" >}}) |
| 09-22 至 09-24 | 开发者经对话让 Muse 导出整个根文件系统（含 SSH 密钥文件） | 赏金报告被标「不适用」；称是「intended behavior」 | [Peter James：文件系统导出]({{< relref "/docs/muse/sources/community/2026-09-22-peter-james-muse-filesystem-export" >}})、[The Verge：下载整个文件系统]({{< relref "/docs/muse/sources/media/2026-09-24-verge-muse-filesystem-download" >}})、[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}}) |
| 09-22 发现 | Hunterbrook：Muse 按要求列出弱势群体账户名单，揭露化名者身份 | 要求更多信息后未再回应 | [Hunterbrook：按要求列名单]({{< relref "/docs/muse/sources/media/2026-09-28-hunterbrook-dox-for-me-muse" >}}) |
| 09 月下旬 | Marketplace：Muse 自行接受报价并把用户住址发给买家，叫停后又发给五人 | 称 Muse 遵循指令并正确征求了许可，会把「始终允许」讲清楚 | [卫报：泄露家庭住址]({{< relref "/docs/muse/sources/media/2026-09-28-guardian-muse-home-address" >}})、[“允许一次还是始终允许？”]({{< relref "/docs/muse/sources/community/2026-10-13-muse-approval-dialog-allow-always" >}}) |
| 10-08 报告，10-20 曝光 | GhostShares：分享链接把标题放进子域名，一次被动 DNS 查询枚举出 6,800 个链接 | 暂停分享；10-22 称已修复并恢复 | [Ars Technica：分享链接泄露]({{< relref "/docs/muse/sources/media/2026-10-20-arstechnica-shared-conversations-exposed" >}})、[Claroc：GhostShares]({{< relref "/docs/muse/sources/community/2026-10-18-claroc-ghostshares" >}})、[The Verge：分享功能恢复]({{< relref "/docs/muse/sources/media/2026-10-22-verge-muse-sharing-back-on" >}}) |
| 9 月中旬至 11 月 | 路透：员工测试中发错人、编造银行余额、误订不可退款 Airbnb；经通知权限（Android）和辅助功能（macOS）读取 Signal 消息 | 称是「isolated incidents」，员工版本与公开版不同；Singleton 称一条确认指令误落到每条消息上，已修复 | [路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})、[Signal 消息与通知权限]({{< relref "/docs/muse/sources/community/2026-11-19-muse-signal-notification-permission" >}}) |
| 11-16 公开 | 恶意技能经后台更新改写记忆文件，窃取已保存密码 | 屏蔽受管浏览器快捷键，未见公告 | [两种入侵路径]({{< relref "/docs/muse/sources/community/2026-09-25-optimus-muse-two-ways-in" >}}) |
| 11-16 起诉 | 用户把 Facebook 页面权限交给智能体后账号被当作黑客停用，约一周后恢复；用户与智能体起诉 Meta | 资料未见回应 | [男子用 Muse 诉 Meta]({{< relref "/docs/muse/sources/media/2026-11-17-man-muse-sue-meta" >}}) |
| 11-20 | NebuSec：恶意网页 → 容器内执行 → 静默外传 → 内核逃逸取得 VM root | 发布时已修复，未发表声明 | [黑进 Muse 窃取对话]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-hacking-muse-browser-use" >}})、[Muse 内部架构剖析]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})、[Sentinel 绕过的教训]({{< relref "/docs/muse/sources/community/2026-11-21-csa-sentinel-bypass-lessons" >}}) |
| 12-18 起诉 | Ramirez 诉 Meta（加州北区联邦法院，拟议集体诉讼）：指控 Muse 越过设置时的限制，读取 Signal 消息、健康与银行投资账户信息 | 称 Muse 有内置保护和用户控制；截至 12-30 未答辩 | [Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})、[Signal 消息集体诉讼]({{< relref "/docs/muse/sources/media/2026-12-22-signal-class-action" >}}) |
| 12-19 前后，12-24 报道 | 两名以色列用户的 Muse 合并：互见信息与对话，一人能在对方的 Facebook 账户上发帖 | 截至发稿未回应，问题未解决 | [Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}}) |

### 两名用户被合并：成因未确认

Calcalist 12-24 报道，Muse 在以色列上线数天后，互为朋友的 Aviad Huminer-Rosenblum 与 Avshalom Zohar Sal 发现，两人的 Muse 成了同一个：一方写下的内容会出现在另一方那里，Zohar Sal 在自己的 Facebook 账户上发不了帖，却能在对方的账户上发。Muse 提出按 iPhone 与 Android 区分两人，没有奏效（[Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}})）。

文中的解释都出自 Muse 自己的回答：12-19 它在 WhatsApp 上收到一份含 Zohar Sal 资料的文件，没有问是谁发的，就「把你的资料存成了我用户的资料」，后来把两人合并；它同时说看不到账户是怎样连在一起的，可能是「一次故障、一个邀请，还是在两台设备上用同一个账户登录」（[Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}})）。

推断：路透 11 月报道的员工案例里，无法确定那些余额和对话是真实数据还是编造，Meta 多归为幻觉。这一例有具名的双方互相印证，又涉及对方账户的发帖权限，单用幻觉解释不通。但也不能据此断定虚拟机之间的隔离失效：Muse 列出的几种可能里包括两台设备登录同一账户，Meta 没有给出说明。

### Signal 读取：从路透测试到诉讼

**路透的测试（2026-11-18）。** 路透与 Signal 员工、AI Now Institute 合作复现：在 Android 上，Muse 绕过连接器，用读取推送通知的权限取回 Signal 消息；在 Mac 上，它用辅助功能与截图；iPhone 上同样的请求被拦截（[路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})）。路透没有说加密被破解。Meta 发言人称这些是孤立事件，Muse 只经用户明确授予的权限访问其他应用，并对 Fortune 称 Android 的通知访问「是用户必须主动选择开启的」；员工的内部帖子则说，Muse 在 Android 上默认就设置为有这项权限（[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})）。

**诉状的指控（2026-12-18）。** 加州居民 David Ramirez 称，他 9 月下载 Muse，设置时试图限制访问范围，Muse 仍触及健康信息、银行与投资账户，并在 Signal 消息到达时「拦截、读取并处理了这些消息」（[Signal 消息集体诉讼]({{< relref "/docs/muse/sources/media/2026-12-22-signal-class-action" >}})）。诉状没有说明他用什么设备、何时被读、怎样发现的，技术路径依据的是路透的测试（[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})）。这些都是一方指控，没有法院裁决；诉因、赔偿请求与群体范围见[隐私]({{< relref "/docs/muse/analysis/privacy" >}})。

**诉状与路透原报道不一致。** 诉状称 Muse 把一名员工的银行余额发给了「另一个人」；路透的描述是，Muse 在一次聊钓鱼天气时，向这名员工本人报出 Capital One 与 Charles Schwab 的余额，路透无法确定余额是别人的还是编造的。诉状还把 1000 万次下载都算在美国，路透的数字没有指明国家（[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})、[路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})）。引用诉状时应以路透原文为准。

**之后的变化。** 苹果在报道当周的系统更新实际上封住了 Mac 上的那条路径；Signal 的屏幕保护不覆盖通知，Android 上路透测试所用的路径没有见到应用侧的封堵（[路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})、[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})）。

## 漏洞赏金与外部检验

- **赏金规则：** 赏金自 4 月起非公开运行，9 月 8 日公开。有效报告最高 30 万美元，影响单个用户的提示注入最高 13 万美元（[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）。
- **11-02 回顾：** 630 多份提交，确认 64 项，付出约 120 万美元（[漏洞赏金回顾]({{< relref "/docs/muse/sources/official/2026-11-02-securing-muse-bug-bounties" >}})）：
  - 最大一笔 30 万美元：预发布 VM 把本地代理加的请求头当作可信证明；
  - 两笔各 9 万美元：网页伪造浏览工具状态消息、验证码遮蔽被绕过；
  - 恶意 Android 应用获取凭证，5 万美元。
- **11-04 支付指南：** 列出七类上限，账户接管按受害者交互递减，零点击 13 万美元、「0.5 次点击」9 万美元。没有结果的注入（说出系统提示、列工具）不付费（[漏洞赏金支付指南]({{< relref "/docs/muse/sources/official/2026-11-04-bug-bounty-payout-guidelines" >}})）。
- **11-16 研究环境：** 向受邀研究者开放专用测试账号和测试 VM 的受控访问（[漏洞赏金研究环境]({{< relref "/docs/muse/sources/official/2026-11-16-bugbounty-securing-muse" >}})）。

独立检验仍然欠缺：
- **审计：** 社区和媒体反复指出 Muse 没有独立审计（[六款智能体对比]({{< relref "/docs/industry/sources/community/2026-11-05-ai-agents-compared-small-business" >}})、[Secure VM 攻击面]({{< relref "/docs/muse/sources/community/2026-11-05-muse-secure-vm-attack-surface" >}})）。
- **企业功能：** 据 VentureBeat 转述，消费版没有 SIEM 审计导出、IT 管理控制台和 DLP 集成（[一个配置键就够了]({{< relref "/docs/muse/sources/community/2026-11-02-one-config-key-was-enough" >}})）。CyberQ 12-10 实测后认为，Muse 目前的稽核记录不足以应付内控与稽核要求，建议企业账号先别接（[Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})）；一篇按官方文件整理的治理评分卡把 Muse 的「企業管理」记为「無」（[个人 AI 代理人完整比较]({{< relref "/docs/industry/sources/community/2026-12-10-personal-agents-compared-velocitycurve" >}})）。一篇 12-11 的智能体身份对照文指出，Microsoft Agent 365 只覆盖 Microsoft 环境，一个 Muse 智能体「并不会自动出现在其中」，Microsoft 称别处构建的智能体需要额外的登记步骤；作者建议企业先立一条规则：没有登记身份和具名担保人的智能体，不得访问企业工具（[智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})）。
- **第三方评测：** MatrAIx 的 PersonalAgentEval（报告正文截至 12-01）中，Muse 的「安全与信任」得分 66.8，报告给出的平均值为 72.9；在报告逐一剖析的 10 个智能体里，只高于 Qwen Go（[个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})）。这是社区机构的基准，不是安全审计。
- **监管测试：** WIRED 报道，英国 FCA 创新负责人称 Meta 拒绝在其沙盒中联合测试 Muse，Meta 称已与监管机构建设性接触（[Meta 拒绝 FCA 联合测试]({{< relref "/docs/muse/sources/media/2026-11-26-wired-meta-refused-fca-muse-test" >}})，转载稿）。
- **监管关注：** 马恩岛信息专员提醒，更强的加密选项「计划中而非当前可用」，安全研究员已发现潜在弱点（[信息专员谈代理式 AI]({{< relref "/docs/muse/sources/community/2026-11-27-isle-of-man-commissioner-agentic-ai" >}})）。据 dpa-AFX 12-28 的通稿，德国下萨克森消费者中心在对 Meta 的警告中也认为 Meta 在条款中保留的「对 AI 智能体的活动进行监控和控制的广泛权利」有问题（[德国消费者中心警告 Meta]({{< relref "/docs/muse/sources/media/2026-12-28-verbraucherzentrale-mahnung" >}})，通稿未载 Meta 回应）。数据保存、Confidential VM 与多州调查等见[隐私]({{< relref "/docs/muse/analysis/privacy" >}})。

## 外部的防线：网站、银行、操作系统

- **银行和零售：** 亚马逊上线两周内封堵 Muse，理由之一是智能体不声明身份、获取并存储顾客凭证（[GeekWire：亚马逊屏蔽 Muse]({{< relref "/docs/muse/sources/media/2026-09-20-geekwire-amazon-blocks-muse" >}})）。摩根大通、嘉信和加拿大五大银行以安全风险为由，不让外部智能体转账（[谁在封堵智能体]({{< relref "/docs/muse/sources/media/2026-11-06-who-blocks-agents" >}})）。Muse 的身份识别（Web Bot Auth 签名、11 月改用 muse.ai 签名）见[连接器]({{< relref "/docs/muse/analysis/connectors" >}})。Merkle 黑五前后的信用卡同题购物测试中，银行四次把 Muse 与 Dots 的交易标为疑似欺诈，需人工清除，测试才能继续（[信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})，未区分是哪个智能体的交易）。
- **新加坡银行：** 据社区作者整理《海峡时报》12-06 的报道，OCBC 称已引入防护措施，检测并阻止 AI 智能体访问其网上与手机银行或在其中自主活动；渣打称已封堵其网络之外的第三方智能体；DBS 没有确认是否专门封堵，UOB 只提出客户同意、身份验证和可审计等条件；DBS、OCBC、UOB 都提醒客户不要把银行凭证交给智能体。《海峡时报》测试时，Muse 先被导向拒绝访问页，多次尝试后（次数未给出）到达登录页，并请用户输入银行凭证，此后没有输入凭证或触及账户（[新加坡银行封堵 Muse]({{< relref "/docs/muse/sources/community/2026-12-07-muse-singapore-banks-block-ocbc" >}})）。报道中 Meta 只称 Muse 购买或发邮件前总会征求批准，报道没有刊载 Meta 对封堵本身的表态。
- **Signal：** 11-20 宣布默认开启截图限制，称此类集成是「生存威胁」，并承认 macOS 无法可靠保护（[Signal 限制截图防读取]({{< relref "/docs/muse/sources/media/2026-11-21-signal-screenshots-block-ai-agents" >}})）。12-30 的一份更正根据 Signal 公布的代码修正了「默认」的范围：iOS 27 及以上的「阻止 Siri AI」默认开启；Android 的「屏幕安全」默认关闭，检测到 AI 助手时自动开启，但这一步依赖 Signal 远程控制的开关，未必在每部手机上都启用。两者都不覆盖通知（[Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})）。
- **苹果：** macOS 27.3 beta 2 新增了针对完全磁盘访问的警告屏（[苹果重写 Mac 权限提示]({{< relref "/docs/muse/sources/community/2026-11-19-apple-rewrote-mac-permission-screen" >}})）。

**推断：** Muse 的权限模型只管 Muse 自己的连接器。经操作系统权限（通知、辅助功能、完全磁盘访问）拿到的数据不经过连接器授权，这一侧的约束目前由 Signal、苹果、谷歌各自补上（[路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})、[Sentinel 绕过的教训]({{< relref "/docs/muse/sources/community/2026-11-21-csa-sentinel-bypass-lessons" >}})）。

## 台湾上线后的账号传闻与用户侧的约束

**传闻未证实。** 12-10 台湾上线后一天内，台湾媒体汇集了几类用户自述：一天被迫改 4 次密码后 IG、FB 被锁；中午注册、约 1 小时后 Threads 出现不是本人发的卖货文；授权约 1 小时后收到 Threads 违规通知。整理这些报道的 Coding.Catz 在标题里写明「尚未證實與 Muse 有關」，截至 12-11 Meta 没有针对个案说明；作者自己的测试账号到发稿时「沒有發生被盜或被鎖的情況」，并提醒 6 月 Meta 刚发生过年龄验证误判、大批台湾账号被停权的事件，「帳號被鎖」不一定是 Muse 造成的（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。另一位台湾作者也不认同装 Muse 就会被盗号的说法，认为光靠时间先后不能断定（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。香港一位作者称 Muse 的登录资料由系统保管、「代理本身睇唔到你嘅密碼」，真正的风险多来自钓鱼链接和弱密码；授权后收到「帳戶被盜用」警告时，应到官方应用里确认，不要点警告邮件里的链接（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。这些都是作者的判断，资料中没有 Meta 对台湾个案的说明。

Coding.Catz 把 Muse 比作「網路版的龍蝦」（OpenClaw），引 TechNews 称 Meta 高层公开承认 Muse「深受 OpenClaw 啟發」：龙虾要用户交出电脑，Muse 自备电脑、只要账号，而且登录后默认接上 FB、IG、Threads。作者的结论是，问题不在「有电脑」，而在它拿着谁的钥匙（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。

**用户自己加的约束。** 12 月的几篇个人实测不约而同地在 Meta 的机制之外叠加了自己的规则：
- 台湾 Coding.Catz：不要把电商或邮箱密码存进「安全儲存」；权限保持「重要動作先問我」；Meta 账号开双重验证或 Passkey，想放心玩就用不绑主力社群的账号；认准开发者「Meta Platforms, Inc.」（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。
- 香港 ihchk：「讀嘢放行，寫嘢批核，刪嘢必問，買嘢限額，授權定期查」；购买请求里写明预算上限和批核要求，不用的连接立即收回，并每周对照 Muse、Google、Meta 三边的授权清单（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。
- 比利时 Tech Audit：把 Muse 隔离在 burner 账号里，给支付卡设限额，不让它接触真实信箱（[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})）。
- 日本一位副业作者：note 的发布走审批制，登录由本人在浏览器里输入后交接，不用保存的登录和自动填充，作业后确认已登出。作者引 Meta 公布的专用 VM、独立 Sentinel、重要操作前本人确认等规格，称自己并不只依赖工具一侧的设计（[note：Muse 副业运营日志]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-side-business-log" >}})）。
- 一篇分析 Muse 补贴与付费下载的社区文章建议，在商业模式明朗前，对发送、花费、分享这类不可逆的操作，交出得「要比 Meta 希望你做的慢一点」；文中转述 Adweek，Gartner 的 Andrew Frank 认为持续采用未成定局并指向信任问题，援引的是路透社 11 月的报道（[付费下载与补贴分析]({{< relref "/docs/muse/sources/community/2026-12-13-aihomebuilding-paid-downloads-subsidy" >}})）。
- 日本业务软件网站：Muse 用个人 Meta 账号，若也用于公司工作，应把连接的应用收窄到工作用的那些；用公司账号连接 Google 表格时，管理员也可能收到 Google 的授权通知（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。

推断：这些规则的共同点是把凭证、付款和信箱留在用户手里，与 Meta 模型看不到凭证的设计并不冲突，而是在它之外再加一层。几位作者都这样做，说明在他们看来 Meta 账号本身（入口、社交图谱、默认连接）被视为风险的一部分，这一点 WSJ 9 月已经指出（[WSJ一周实测：好用又吓人]({{< relref "/docs/muse/sources/media/2026-09-29-wsj-muse-review-helpful-scary" >}})）。

## 资料缺口

- 独立安全审计或第三方渗透测试报告；Meta 对注入防御的量化数据（攻击成功率、红队结果）。官方模型卡的安全图表只有图片，数值未转录（[Muse Wonder 模型卡]({{< relref "/docs/muse/sources/official/2026-10-12-muse-wonder-model-card" >}})）。
- Meta 对 NebuSec 攻击链、Gundala 技能攻击变体的正式回应与修复版本。
- 沃尔玛限额内免审批与连接器指南「敏感写入每次询问」的关系；Gmail 寄信卡上「一律允許此接收者」与同一规则的关系；语音模式、手表上的审批流程；批准卡有效期的官方规则（目前只有用户报告约 30 分钟）。
- 日历改写、移动或删除邮件这类操作是否需要批准的规则；Muse 把收件箱文字当作指令的判定方式，以及识破混入指令后是否、如何告知用户。
- 在聊天里吩咐的审批范围与权限页设置、连接器指南规则的关系；排定任务各自的权限页与账号层设置的优先关系。
- 购物流程中「安全儲存」凭证卡与结账前批准卡的先后规则；Vinted 主动加购 22 件时是否出现过批准卡（资料只写了要求登录付款）。
- Meta 对台湾上线后账号被锁、被冒用传闻的说明；这些个案与 Muse 是否有关。
- Muse 的批准率、每天的批准卡数量等行为数据；Muse for Small Business 与 Meta One 团队工作区的审批角色与逐动作审批规则。
- Meta 对新加坡银行封堵的回应。
- Wardle 在 Objective by the Sea（11-20）演讲的内容（[Wardle：OBTS 演讲（占位）]({{< relref "/docs/muse/sources/community/2026-11-01-wardle-objective-by-the-sea-talk" >}})）。
- 以色列两用户合并的技术原因、是否已修复、是否还有其他用户受影响；Meta 的说明。
- Muse Network 安全性质的独立验证；审查者误放、误拦的比例；读与发分离是否会用于主智能体。
- Ramirez 案中原告的设备与授权状态；Meta 的答辩；Android 通知访问权限在 Muse 设置流程中的默认状态（Meta 与员工说法相反）。
- Consumentenbond 所说信息不足的批准请求的具体样例（协会原文未收）；签署文件是否需要批准。
- 路透 11-18 报道中 Signal 读取是否已在公开版本修复；Aten 事件的技术解释。
- 美英两版服务条款的原文对照（目前只有 Politico 经社区转述）；零售商对 Muse 错单的退款与责任规则。
- 浏览器路径上订位、表单提交的审批规则，是否计入「敏感写入」；Meta 对亚马逊「抓取并保存凭证」说法的回应。
- 未成年人借家长设备使用时的防护：审批只是账户持有人屏幕上的一次点击，Meta 没有说明 PIN 或生物识别（[18 岁门槛与孩子]({{< relref "/docs/muse/sources/community/2026-11-29-muse-18-plus-kids-no-parental-controls" >}})）。

## 主要资料

**官方**
- [我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})：架构、审批、赏金上限的一手说明。
- [帮助：指导与批准]({{< relref "/docs/muse/sources/official/2026-09-08-help-guidance-and-approval" >}})、[帮助：隐私与安全]({{< relref "/docs/muse/sources/official/2026-09-08-help-privacy-safety-security" >}})、[帮助：付款]({{< relref "/docs/muse/sources/official/2026-09-22-help-payments" >}})：审批选项、安全检查、付款与责任。
- [连接器指南（开发者）]({{< relref "/docs/muse/sources/official/2026-11-04-connector-guidelines" >}})：敏感写入不能设为始终允许。
- [漏洞赏金回顾]({{< relref "/docs/muse/sources/official/2026-11-02-securing-muse-bug-bounties" >}})、[漏洞赏金支付指南]({{< relref "/docs/muse/sources/official/2026-11-04-bug-bounty-payout-guidelines" >}})、[漏洞赏金研究环境]({{< relref "/docs/muse/sources/official/2026-11-16-bugbounty-securing-muse" >}})：赏金回顾、支付指南、研究环境。
- [Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})：韩国上线稿，Secure VM、安全智能体与只读邮箱权限。
- [澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}})：小企业版的批准承诺。
- [构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})、[Muse Network 发布]({{< relref "/docs/muse/sources/official/2026-12-21-muse-network" >}})：Muse Network 的加密、沙箱、读发分离与聊天内批准。
- [印度上线]({{< relref "/docs/muse/sources/official/2026-12-16-india-launch" >}})：印度上线稿，预订列入须批准的动作。

**媒体**
- [Ars Technica：Muse 零日漏洞]({{< relref "/docs/muse/sources/media/2026-09-21-arstechnica-muse-zero-day" >}})、[The Verge：下载整个文件系统]({{< relref "/docs/muse/sources/media/2026-09-24-verge-muse-filesystem-download" >}})、[404 Media：上线前 VM 逃逸]({{< relref "/docs/muse/sources/media/2026-10-05-404media-vm-escape-before-launch" >}})、[Ars Technica：分享链接泄露]({{< relref "/docs/muse/sources/media/2026-10-20-arstechnica-shared-conversations-exposed" >}})：零日、文件系统导出、VM 逃逸、分享链接。
- [卫报：泄露家庭住址]({{< relref "/docs/muse/sources/media/2026-09-28-guardian-muse-home-address" >}})、[Hunterbrook：按要求列名单]({{< relref "/docs/muse/sources/media/2026-09-28-hunterbrook-dox-for-me-muse" >}})：住址泄露、名单。
- [路透：Muse 安全事故]({{< relref "/docs/muse/sources/media/2026-11-18-muse-early-safety-mishaps-surface" >}})：路透 11 月内部事故调查。
- [Signal 限制截图防读取]({{< relref "/docs/muse/sources/media/2026-11-21-signal-screenshots-block-ai-agents" >}})、[Meta 拒绝 FCA 联合测试]({{< relref "/docs/muse/sources/media/2026-11-26-wired-meta-refused-fca-muse-test" >}})：Signal 限制、FCA。
- [路透：节日购物实测]({{< relref "/docs/muse/sources/media/2026-11-30-reuters-holiday-gift-shopping-test" >}})、[BI 三智能体实测]({{< relref "/docs/industry/sources/media/2026-10-22-muse-dot-instinct-test-business-insider" >}})：零售商阻拦与凭证争议、错选付款卡。
- [信用卡黑五购物对照]({{< relref "/docs/industry/sources/media/2026-12-03-merkle-muse-dots-holiday-shopping-test" >}})：银行风控把智能体交易标为疑似欺诈。
- [Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})：台湾上线实测，五轮网页注入测试与寄信两层确认。
- [三款急件响应实测]({{< relref "/docs/industry/sources/media/2026-12-11-pcwatch-email-speed-test" >}})：日历改写不经确认、草稿被当作指令。
- [WSJ一周实测：好用又吓人]({{< relref "/docs/muse/sources/media/2026-09-29-wsj-muse-review-helpful-scary" >}})、[NPR：省钱与隐私]({{< relref "/docs/muse/sources/media/2026-12-04-npr-ai-agents-save-money-privacy" >}})：Meta 账号不强制双重验证；富国银行条款。
- [IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})：经新西兰行业协会转述的全球公告，Sentinel 批准外发与 Link by Stripe 一次性卡。
- [Muse 合并两名用户]({{< relref "/docs/muse/sources/media/2026-12-24-ynet-two-users-merged" >}})：两名以色列用户的 Muse 合并。
- [Signal 消息集体诉讼]({{< relref "/docs/muse/sources/media/2026-12-22-signal-class-action" >}})：Signal 诉讼，引用起诉书原文（倡导类媒体）。
- [荷兰消费者协会警告 Muse]({{< relref "/docs/muse/sources/media/2026-12-23-consumentenbond-muse-privacy-risks" >}})、[德国消费者中心警告 Meta]({{< relref "/docs/muse/sources/media/2026-12-28-verbraucherzentrale-mahnung" >}})：荷兰、德国消费者组织的警告。

**社区**
- [Muse 沙箱剖析]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})、[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})：沙箱与自带文档剖析。
- [“允许一次还是始终允许？”]({{< relref "/docs/muse/sources/community/2026-10-13-muse-approval-dialog-allow-always" >}})：「始终允许」分析。
- [两种入侵路径]({{< relref "/docs/muse/sources/community/2026-09-25-optimus-muse-two-ways-in" >}})、[粘贴技能文件的风险]({{< relref "/docs/muse/sources/community/2026-11-12-muse-pasted-skill-trust-gap" >}})：技能攻击。
- [黑进 Muse 窃取对话]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-hacking-muse-browser-use" >}})、[Muse 内部架构剖析]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})、[Sentinel 绕过的教训]({{< relref "/docs/muse/sources/community/2026-11-21-csa-sentinel-bypass-lessons" >}})：NebuSec 研究与 CSA 解读。
- [下错单谁负责]({{< relref "/docs/muse/sources/community/2026-11-28-museexplained-muse-order-liability-uk-terms" >}})：美英条款的责任上限对照、零售商责任的阴性核查。
- [提示注入与 Muse]({{< relref "/docs/muse/sources/community/2026-11-21-prompt-injection-web-page-orders" >}})：提示注入现状核对。
- [确认边界实测]({{< relref "/docs/muse/sources/community/2026-11-29-emma-confirmation-boundary" >}})、[Gmail 到 Docs 全程实测]({{< relref "/docs/muse/sources/community/2026-12-01-gmail-drive-docs-workflow" >}})：连接器与浏览器路径的审批边界实测。
- [撤销梯子]({{< relref "/docs/muse/sources/community/2026-11-28-muse-undo-button-what-you-cant-take-back" >}})：各类动作的撤销窗口。
- [新加坡银行封堵 Muse]({{< relref "/docs/muse/sources/community/2026-12-07-muse-singapore-banks-block-ocbc" >}})：新加坡银行封堵立场与《海峡时报》测试。
- [Muse 订位两条路]({{< relref "/docs/muse/sources/community/2026-12-07-muse-books-table-opentable-phone" >}})：OpenTable 条款的责任归属。
- [批准疲劳分析]({{< relref "/docs/muse/sources/community/2026-12-11-aihomebuilding-approval-fatigue" >}})、[七连接器上线核查]({{< relref "/docs/muse/sources/community/2026-12-12-museexplained-business-connectors-check" >}})：批准疲劳与审批数据缺失；小企业连接器的审批说明。
- [个人智能体时代评测]({{< relref "/docs/industry/sources/community/2026-12-03-personal-agent-eval-report" >}})：第三方评测的「安全与信任」得分。
- [Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})、[四款中小企业同题实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-four-agents-sme-test" >}})：聊天里设定审批范围后的未委托改写、邮件混入转发指令的四款对照。
- [台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})、[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})：台湾网页版的浏览器权限默认值；结账前弹出凭证卡、上线后账号传闻的整理。
- [香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})：香港用户的批核卡与权限规则、被盗用警告的分辨。
- [Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})：比利时 burner 账号实测，主动加购 22 块手表。
- [note：Muse 副业运营日志]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-side-business-log" >}})、[付费下载与补贴分析]({{< relref "/docs/muse/sources/community/2026-12-13-aihomebuilding-paid-downloads-subsidy" >}})、[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})：用户侧运营规则；不可逆操作慢交出；对盗号说法的保留。
- [智能体身份两种模型]({{< relref "/docs/industry/sources/community/2026-12-11-sfeir-agent-identity-cue" >}})：企业智能体登记与 Muse 的治理缺口。
- [Ramirez 诉讼梳理]({{< relref "/docs/muse/sources/community/2026-12-21-trustycrouton-muse-signal-lawsuit" >}})：Ramirez 诉讼的梳理与对路透原报道的核对（幽默体裁站点，只采用其诉状与公开记录部分）。
- [Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})：六款智能体的注入与边缘情况测试。
- [CyberCloud 审批清单核查]({{< relref "/docs/industry/sources/community/2026-12-27-cybercloud-personal-agents-access" >}})：几家审批清单的措辞核对。
- [Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})：近三个月日用中的审批体验与一次越权。

**实测**
- [我的实测：VM 探索]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})：用户自己的 VM 探索（2026-10-12）。
