---
title: "Meta Muse：连接器"
linkTitle: "连接器"
weight: 40
analyzedAt: 2027-01-01
sourcesUntil: 2026-12-31
description: >
  Muse 用 Meta 审核的目录连接器、用户自建的自定义连接器、云端浏览器和用户自己的 Chrome 四条路径接入外部服务；目录在两个多月里从几十家扩到一百多项，12 月随欧盟、韩国、台湾、香港、新西兰、海湾、印度等地上线和小企业版的七个商务连接器继续扩充，但「宣布」「上架」「可用」「有成交」之间差距明显。浏览器路线遭亚马逊、银行、eBay、美联航以及韩国、新加坡本地平台封堵，Meta 的应对是 Poppy 协议与沃尔玛 Agent Gateway 这类商家自建通道，截至 2026-12 两者都刚起步。12-18 宣布的 Interests 连接器方向相反：把 Muse 里的兴趣摘要送往 Facebook 和 Instagram。
---

## 概要

- **四条路径，治理强度依次递减。** 目录连接器由 Meta 与服务方合作集成并审核，在虚拟机外的权限分离进程里运行；自定义连接器由 Muse 按用户给的 API 或 MCP 文档自行接通，Meta 不审核；没有接口的网站由云端浏览器代用户操作；2026-11-20 正式宣布的 Chrome 扩展则借用用户自己已登录的浏览器。另有 Mac、安卓本机权限和 Gadgets 等设备侧接入。
- **授权粒度在目录连接器上最细。** 官方把工具分成读取、写入、敏感写入三档，购买、发邮件等敏感写入每次都要批准、不能设成「始终允许」；许多连接器可设只读。浏览器路线没有这些控制。Meta 自家的三个连接器是例外：12 月台湾实测发现，登录后 Facebook、Instagram、Threads 自动处于已连接状态，Muse 里没有断开按钮；把三者共 46 项权限全改成拒绝后，读取内容被挡住，但 Muse 仍叫得出账号名称（单次实测）。12-21 推出的 Muse Network 另加一层：与他人 Muse 对话的智能体不继承主智能体已有的连接器授权，要用须重新请求（官方称）。
- **目录扩张快，但宣布不等于可用。** Meta 9-23 宣布十家零售商，9-30 的应用内检查一家都没找到；社区实测 11-21 目录有 143 项，地区限制和「逐步推出」使各国用户看到的并不相同。真正走到对话内结账的，截至 2026-11-28 只有 Shopify、沃尔玛（11-23/24 起）、Gopuff 等少数几家，成交证据只有零星的用户自述：Retailgentic 11-24、AI Salon 作者感恩节夜各在沃尔玛下过单；CNBC 报道的一笔 AutoZone 订单 17 小时后被取消。12-03 报道的男装大码零售商 DXL 接入只到美国的商品发现，未提结账。总数的说法仍各不相同：Bloomberg 12-09 的横评写 Muse 插件「More than 60」，与社区实测的 143 项口径不同；Meta 中东与非洲区域负责人 12-10 称已收到超过 3,000 份连接器提交。Meta 至今不公布连接器数量，Asia Tech Times 12-31 称独立追踪者 12 月给出的数字从约 80 到 300 多，因账户而异。
- **新市场仍以本地大品牌连接器打包上线。** 12-03 的巴西上线稿一次列出 25 家本地连接器，覆盖购物、时尚美妆、超市、旅行、健康、教育、娱乐，体验分批开放；多数只做搜索和比较，最终下单由用户决定。12-01 CRM 厂商 Close 宣布 Muse 官方连接器上线，是资料中少见的工作类第三方连接器。12-07 至 12-11 的一轮扩张延续了这个做法：欧盟上线稿只说有「local connector partners」而不点名，由 trivago、雅高等合作方自己发稿；韩国 9 家、台湾 11 家、香港 8 家、海湾 11 家、挪威 4 家本地伙伴，新西兰 5 个连接器都不是新西兰公司；同期还有 DoorDash（12-08）、Eight Sleep 和 Polestar（首个汽车品牌连接器）等单独上线。12-16 印度上线又列出 17 个可用的本地连接器或网站体验，是已公布名单中仅次于巴西的一批。
- **小企业连接器成批出现。** 12-10 Meta 为 Muse for Small Business 新增 Adobe、Airtable、Gusto、Hootsuite、HubSpot、Xero、Zendesk 七个商务连接器，与已有的 Shopify、Slack 并列；据社区核对，官方页上 Airtable 标「Soon」，其余六个按当日上线呈现，Adobe 限美国先行。各连接器能写回业务系统到什么程度，截至 12-12 没有公布。
- **出现了把数据送出 Muse 的连接器。** 12-18 宣布的 Interests 把对话归纳成兴趣摘要，共享给用户 Meta 账号下的 Facebook、Instagram 等个人资料。只共享摘要，可以编辑或断开；用于广告个性化不早于 3 月 31 日。此前 Muse 数据不进广告系统的说法从此有了例外。
- **平台封堵是这个主题最大的变量。** 亚马逊 9-20 起封堵并让 Muse 的购物技能主动绕开亚马逊，路透社 11-30 报道亚马逊的理由之一是 Muse 似乎会抓取并保存客户凭证；嘉信、摩根大通和加拿大五大银行拒绝智能体用客户凭证进账户；eBay、The RealReal 收紧防御；美联航 11-11 以运输合同禁止智能体订票。12 月的新市场遇到同样的问题：新加坡 OCBC 对《海峡时报》称已上线检测与拦截，韩国的 Coupang、Catchtable 拦下 Muse 的访问，Naver、Korail 在登录或订票环节受阻，日本实测 Amazon.co.jp 直接拒绝，12-12 另一篇日本实测换了路径仍是错误页面。亚马逊与 Meta 正在谈判解封，目前只有 Fortune 一家报道。Deepwater 12-17 公布的基准里，Muse 9 次真实下单只完成 3 次，都走外卖配送应用，在亚马逊一分钟内被挡。
- **Meta 的应对是让商家「有门可走」。** Poppy（Personal Agent Protocol）1.0 于 11-13 发布，Shopify 自动为商家发布 poppy.json；沃尔玛用 MCP 网关加自家助手 Sparky 接 Muse。但实地核查显示 Shopify 文件只开放结账一项权限、版本号为 0.4，截至 11-15 也没有 Muse 应用内使用 Poppy 的证据。Shopify 仍是 Muse 店内结账唯一的通道：据商家工具厂商 Nile 12-08 的整理，Muse 店内结账目前只经 Shopify，订单在 Shopify 后台归入名为 Meta AI and Muse 的销售渠道，GA4 和自定义像素不触发，关闭目录访问也挡不住 Muse 浏览公开网站。

## 四条接入路径

| 路径 | 机制 | 谁审核 | 授权控制 | 主要问题 |
| --- | --- | --- | --- | --- |
| 目录连接器 | Meta 与服务方合作集成 API，另写 SKILL 说明用法；在运行时容器外的权限分离进程执行 | Meta 三阶段审核 | 读/写/敏感写分档，可只读，可断开 | 地区限制、逐步推出 |
| 自定义连接器 | 用户给 API 文档或 MCP 地址，Muse 在虚拟机内自行接通，凭证存入安全凭证存储 | 不审核 | 由用户和 Muse 自行设定 | 无人治理 |
| 云端浏览器 | 虚拟机里的浏览器像用户一样登录、操作网站 | — | 无范围屏、无只读开关；有全局询问档（始终询问或部分操作时询问）与按网站放行 | 被网站识别和封堵 |
| 用户的 Chrome | 2026-11 的 Chrome 扩展在用户已登录的浏览器里另开标签组操作 | — | 操作前批准、活动日志、随时撤销 | 借用用户身份 |

**目录连接器。** 帮助文档写明，连接器可在对话中说「Connect my Gmail」或在设置里授权；同一账户中心下的 Facebook、Instagram、Threads 自动连接，部分连接器（如日历）会主动推送变更（[帮助：连接器]({{< relref "/docs/muse/sources/official/2026-09-08-help-connectors" >}})）。台湾 Coding.Catz 12 月的实测补上了自动连接的另一面：三者登录时就是「已連結」，「Muse 裡沒有中斷按鈕」，要真断开只能去 Meta 账号管理中心移除，而那会牵动其他 Meta 服务（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。新加坡 CSA、GovTech、IMDA 11-06 联合提示的附录 B 以新加坡版 Muse（iOS v14.1、Android v14.0，截至 11-05）为例，也写明同一 Meta 账户中心的这三个账户会自动连接，断开要到 Meta 账户中心操作；不想让 Muse 用其他 Meta 账户，建议换一个未与它们关联的 Meta 账户来用 Muse（[新加坡三机构提示原文]({{< relref "/docs/industry/sources/media/2026-11-06-csa-govtech-imda-personal-ai-agents-advisory" >}})）。官方安全文章说明内置连接器由 Meta 与服务方合作集成，并为每个连接器编写 SKILL；业务逻辑由运行时容器外的 privsep 工作进程执行，每个进程按 cgroup 标识、只能取自己的凭证，日历进程拿不到邮件凭证（[我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})）。拆解资料与此一致：Muse 沙箱的 `/opt/hatch/bin` 下约 70 个工具都是 CLI 而不是 MCP 服务器（[Muse 沙箱剖析]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})）；第三方安全研究称智能体手里只有替代令牌，真实凭证由出口代理 Sentinel 在请求离开时换入（[Muse 内部架构剖析]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})）。用户实测中 Muse 自述「MCP 是协议，connector 是托管产品层」，连接器可用 MCP 做传输，但内部实现无法确认（[VM 探索实测]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})）。

**技能与连接器的分工。** 官方称技能（skills）是 Meta 开发的内置能力，自动可用、无需安装（[帮助：技能]({{< relref "/docs/muse/sources/official/2026-09-08-help-skills" >}})）。消费版应用没有安装第三方技能的入口，用户只能把 SKILL.md 粘贴进对话，仅在该对话生效（[粘贴技能文件的风险]({{< relref "/docs/muse/sources/community/2026-11-12-muse-pasted-skill-trust-gap" >}})）。涂鸦 11-12 发布的智能家居技能走的是另一条路：合并进 Meta 的 muse-gadget-sdk 仓库，用户自己取文件、填 API 密钥（[Tuya 智能家居 Skill]({{< relref "/docs/muse/sources/community/2026-11-12-tuya-cloud-devices-skill" >}})、[智能家居接入]({{< relref "/docs/muse/sources/community/2026-11-20-muse-smart-home-tuya-skill" >}})）。

**自定义连接器。** 帮助文档写明 Meta 不审查自定义连接器及其对信息的使用（[帮助：连接器]({{< relref "/docs/muse/sources/official/2026-09-08-help-connectors" >}})）。Engadget 引 Meta 称 Muse 可访问任何提供公开 API 的服务，作者让 Muse 指导接通了 Notion（[Engadget：Muse 上手指南]({{< relref "/docs/muse/sources/media/2026-09-12-engadget-getting-started-muse" >}})）；GeekWire 引 Meta 发布材料：有公开 API 就用用户提供的凭证连接，没有 API 时「可以像你一样通过浏览器使用这项服务」（[GeekWire：亚马逊屏蔽 Muse]({{< relref "/docs/muse/sources/media/2026-09-20-geekwire-amazon-blocks-muse" >}})）。社区实测把 Gemini API、Grok CLI 登记为自定义连接器，在 Muse 背后调用其他模型（[Muse 背后调用其他 AI]({{< relref "/docs/muse/sources/community/2026-11-27-emma-backstage-ai-crosscheck" >}})）。一篇日文指南转述官方文档：自定义连接器用 API 密钥或对方服务自己的 OAuth 登录接入，对方授予的 OAuth 范围与 Muse 一侧按操作设的权限分开管理，但不是所有外部 MCP 服务器都有同样的设置（[AI 参加外部服务的安全规则]({{< relref "/docs/muse/sources/community/2026-12-10-muse-external-service-safety" >}})）。一位台湾作者 12 月查阅 Meta 的连接器说明，同样写到部分连接器可以主动更新信息，「清單裡找不到的服務也能請 Muse 建立自訂連接器」（[四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})）。第三方服务也开始以自定义连接器的形式提供给 Muse 用户，例如抢订餐厅空位的 SeatSwiper，可在 Resy、OpenTable、SevenRooms 上盯放出的空位（[Muse 订位两条路]({{< relref "/docs/muse/sources/community/2026-12-07-muse-books-table-opentable-phone" >}})）。

自建连接能接通什么，主要看用户肯花多少工夫。美国一家小型 SEO 公司的老板用 Muse 近三个月，他与 Muse 一起搭的连接器平台接通了 Search Console 和 Analytics，三个客户的 WordPress 站点一天内连上；他自己的站点则试了几条登录路径都失败，最后靠站点上一个已有插件的令牌接通，他的评价是「连接可能耗掉一个晚上」（[Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})，单人自述）。数据服务商 Social Scraper 12-28 把自家服务接进网页版 Muse，四项任务都完成（[Grok Bot vs Muse 实测]({{< relref "/docs/industry/sources/community/2026-12-30-grok-bot-vs-muse-tested" >}})，发布方即连接器厂商，有利益关系）。

**浏览器兜底与 Chrome 扩展。** 没有连接器时 Muse 退回自己的浏览器，社区普查作者指出这条路径「没有范围屏、没有只读开关」（[56 个连接器普查]({{< relref "/docs/muse/sources/community/2026-10-17-muse-connector-census" >}})）。三机构提示附录 B（截至 11-05）显示，这条路径并非完全没有控制：网页访问有一项全局默认值，选「始终询问」时 Muse 访问任何网站前都会询问，选「部分操作时询问」时由 Muse 自己决定何时询问；批准时还有「本网站允许」这一按网站放行的选项（见下文授权粒度）。但附录写到的只读与读写之分只针对连接应用，网页访问只管询问与放行，没有提到按网站设只读，因此普查说的「没有只读开关」仍然成立；附录也没有写到浏览器路径有连接器那样列出权限范围的授权页（[新加坡三机构提示原文]({{< relref "/docs/industry/sources/media/2026-11-06-csa-govtech-imda-personal-ai-agents-advisory" >}})）。Chrome 扩展 11-13 被发现上架，11-20 由 Alexandr Wang 正式宣布，据 All Things Muse 转述 Digital Trends，上线一周约 20 万用户，定位是在网站封堵自行到访的智能体之际提供「第二条路径」（[Chrome 扩展正式宣布]({{< relref "/docs/muse/sources/media/2026-11-20-muse-chrome-extension-official-announcement" >}})）。社区分析把扩展和 Poppy 看作方向相反的两种解法：扩展借用户身份让网站察觉不到，Poppy 让网站识别并放行（[Muse 的两个浏览器]({{< relref "/docs/muse/sources/community/2026-11-25-muse-two-browsers" >}})）。扩展的商店用户数此后升到 200 万（12-20 首次达到，商店取整口径，不是活跃用户数，[Chrome 扩展达 200 万用户]({{< relref "/docs/muse/sources/media/2026-12-30-muse-chrome-extension-2-million-users" >}})，规模见 [商业与规模]({{< relref "/docs/muse/analysis/business" >}})）。

**本机与设备。** Mac 版读 iMessage 需要完全磁盘访问权限加应用内 Messages 连接器（[iMessage 事件详解]({{< relref "/docs/muse/sources/community/2026-10-01-did-muse-read-your-messages" >}})）；安卓拨号、短信工具对商家可代说话，对亲友只拨号，群发只起草（[OpenClaw 同源拆解]({{< relref "/docs/muse/sources/community/2026-11-04-muse-openclaw-teardown" >}})）。有报道称 Muse 经通知、无障碍等系统权限读到 Signal 消息，这条路径不属于连接器授权（[Signal 消息与通知权限]({{< relref "/docs/muse/sources/community/2026-11-19-muse-signal-notification-permission" >}})，详见 [隐私]({{< relref "/docs/muse/analysis/privacy" >}})）。Mashdigi 的对照表称，台湾版尚不支持 iOS App Intents 与 Android Connected Apps 的系统层联动（[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})）。WIRED 评测 Charm 挂件时指出它没有传统的应用商店，能做的事基本限于 Muse 已有的连接器，例如无法下载地图（[WIRED Charm 评测]({{< relref "/docs/muse/sources/media/2026-12-10-wired-muse-charm-review" >}})）。设备侧见 [设备]({{< relref "/docs/muse/analysis/devices" >}})。这条路径 12-18 进入诉讼：加州一名用户提起的拟议集体诉讼指控 Muse 靠读取推送通知绕开自己的连接器授权工具，指控尚未经法庭证实（[Signal 消息集体诉讼]({{< relref "/docs/muse/sources/media/2026-12-22-signal-class-action" >}})，详见 [安全]({{< relref "/docs/muse/analysis/security" >}})）。

**反方向的连接器：Interests。** 上面几条路径都是把外部数据和操作接进 Muse，12-18 宣布的 Interests 则把 Muse 里的信息送出去：Muse 把对话内容写成一份兴趣和购物偏好摘要，只把摘要、不把全部对话共享给用户 Meta 账号中的个人资料，用来个性化 Instagram、Facebook 的内容，以后也包括广告。它在设置里与其他连接器一样管理，可以查看、编辑摘要或断开；官方称「对于其 Meta 账号中还有其他个人资料的新 Muse 用户，该连接器默认开启」，用于广告个性化不早于 3 月 31 日（官方稿未写年份，按发布日推为 2027 年）（[Interests 连接器]({{< relref "/docs/muse/sources/official/2026-12-18-interests-connector" >}})）。欧盟是否适用，截至 12-31 仍不明确（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）。数据用途见 [隐私]({{< relref "/docs/muse/analysis/privacy" >}})，商业含义见 [商业与规模]({{< relref "/docs/muse/analysis/business" >}})。

## 授权粒度：读、写、敏感写

开发者指南给出的规则（[连接器指南（开发者）]({{< relref "/docs/muse/sources/official/2026-11-04-connector-guidelines" >}})）：

| 工具类别 | 何时询问 | 可选项 |
| --- | --- | --- |
| 读取 | 首次使用时询问，之后每次询问，除非选「始终允许」 | 允许一次 · 始终允许 · 拒绝 |
| 写入，不敏感 | 同上 | 允许一次 · 始终允许 · 拒绝 |
| 写入，敏感（购买、发邮件等） | 每次 | 允许一次 · 拒绝 |

指南还写明，敏感写入「不能被设为始终允许」，包括通过设置或已保存的权限；获批后价格、接收方等细节变了要重新批准。帮助文档称许多连接器可设只读（[帮助：连接器]({{< relref "/docs/muse/sources/official/2026-09-08-help-connectors" >}})）；ITmedia 记录日文版按服务逐个授权、读与写分开、可随时解除（[ITmedia 入门解说]({{< relref "/docs/muse/sources/media/2026-11-22-itmedia-muse-explainer" >}})）；用户实测 Gmail 可设成读邮件允许、发邮件需询问（[VM 探索实测]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})）。新加坡三机构提示的附录 B 记下了用户界面上的批准选项，比开发者指南的三项多：有「允许一次」「本任务允许」「本网站允许」「始终允许」等，视所选选项，Muse 可能不再逐次征求批准，就对同一任务、网站或连接器执行类似操作，提示要求批准前先看清每项许可的范围。网页访问另有一项全局默认值（Settings > Permissions > Web access defaults），分「始终询问」与「部分操作时询问」两档，后者由 Muse 自己决定何时询问；能接触重要账户时提示建议选前者。附录还写明「如果 Muse 在聊天中说的与活动日志不一致，以活动日志为准」；断开连接器后，Muse 已经用过的信息可能仍留在记忆中，重置也不会撤回已采取的行动或已分享的信息（[新加坡三机构提示原文]({{< relref "/docs/industry/sources/media/2026-11-06-csa-govtech-imda-personal-ai-agents-advisory" >}})，附录声明不是对 Muse 安全或隐私的评估）。海峡时报当天的报道称这份提示是在 Muse 于新加坡上线之后发布的，报道转述的五步建议针对个人智能体整体（[海峡时报：新加坡三机构提示]({{< relref "/docs/industry/sources/media/2026-11-06-straits-times-singapore-agent-advisory" >}})）。台湾 CyberQ 12-10 的实测列出了 Gmail 连接器以读写权限连接后的默认值：读取草稿、标签、邮件和搜索「允许」，建立草稿「允许」，寄送与取消订阅「詢問」，管理标签、标记已读未读、移至垃圾桶「需要另外授權」，后台同步「允许」；作者提醒默认可以读取全部邮件（[Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})）。两篇韩国、台湾实测都在授权后让 Muse 批量清理邮箱，分别移入垃圾桶 6,791 封和 254 封（[韩国实测主动做事]({{< relref "/docs/muse/sources/media/2026-12-10-trying-muse-korea-launch" >}})、[Muse 實測一週]({{< relref "/docs/muse/sources/media/2026-12-10-muse-one-week-test" >}})），这类删除就落在「需要另外授權」一档。

12 月港台的几篇实测和指南补充了设置层面的细节：

- **Meta 自家连接器的拒绝设置只挡内容。** Coding.Catz 把 Facebook、Instagram、Threads 三个连接器共 46 项权限（含后台同步）全部改成「拒絕」，再让 Muse 读自己的贴文，得到「內容讀取被政策拒絕」，连公开搜索也被挡；但 Muse 仍叫得出账号名称，作者的概括是「擋得住讀內容，擋不住它知道你是誰」。改成拒绝后，不用这三个连接器的排程照常运行（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})，单次实测）。
- **逐项设置与核可记录。** 香港的设置指南写的路径是「設定 → 權限 → 管理權限」，逐个服务调整，例如把 Google Drive 的「刪除檔案」和「更改分享權限」设为「每次詢問」；头像下的「動態」分页是执行记录，盾牌图标是核可记录（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。作者还建议定期把 Google 账户的「第三方存取權」、Meta 账号管理中心里的已连接应用与 Muse 自己的清单对照，「兩邊清單應該一致」，多出来的授权要收回（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。
- **授权在服务方一侧也有痕迹。** 一位日本作者用试用账号连 Google 表格时，收到 Google 发来的安全通知，作者提醒用公司账号连接时管理员也可能收到同样的通知（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。
- **以 Muse Mail 代替授权整个邮箱。** 香港作者建议不把公司或私人 Gmail 整个授权给 Muse，而是建一个 @muse.ai 地址（免费版也有），只把需要处理的邮件转寄过去；地址「建立後改唔到」，作者还称银行密码、健康、财务等敏感内容会被系统拦截、不能经邮件处理（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})，未见官方说明）。

12 月下旬的资料又补上三点：

- **授权不随对话转移。** Muse Network 里，与他人 Muse 对话的是单独的对话智能体。官方称，除非任务由用户自己的请求发起，否则它要用主智能体已设置好的工具和连接器仍须请求许可，用户可以只允许一次（恰好一次调用），或允许在这次对话中使用（[构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})）。机制见 [安全]({{< relref "/docs/muse/analysis/security" >}})，协作功能见 [交互渠道]({{< relref "/docs/muse/analysis/channels" >}})。
- **有的连接器以用户本人的名义行动。** 软银一位工程师把 Muse 接进自己的 Slack 约一个月，发现标准连接用的是用户个人的 token，Muse 发的帖「无法与人类的发帖区分」；他另建了一个 Muse 名义的 Slack 应用来解决（[三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})，单人实测，日本）。
- **看到的范围等于连接的范围。** 前述 SEO 公司的老板有两个 Slack 账号，只连了一个，另一个里的讨论 Muse 看不到，摘要因此不全（[Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})）。

12-10 的七个商务连接器沿用同一原则，Meta 称「nothing publishes, sends, or spends without your approval」（据 TechCrunch，[Muse 新增商业集成]({{< relref "/docs/muse/sources/media/2026-12-10-muse-adobe-hubspot-integrations" >}})）。社区核对指出，各连接器的说明用了「organize」「manage」这类没有边界的动词，哪些动作要先问用户，官方没有逐个说明（[七连接器上线核查]({{< relref "/docs/muse/sources/community/2026-12-12-museexplained-business-connectors-check" >}})）。退出 Muse 时，连接器授权存放在各应用一侧，重新使用需要逐个重新连接（[退出 Muse 带走什么]({{< relref "/docs/muse/sources/community/2026-12-05-muse-quitting-what-you-keep" >}})）。

这套规则覆盖目录连接器，不覆盖其他路径。卫报报道的 Marketplace 事件里，用户对 Marketplace 消息点了「始终允许」，Muse 随后代回了所有买家消息（[卫报：泄露家庭住址]({{< relref "/docs/muse/sources/media/2026-09-28-guardian-muse-home-address" >}})，事件经过见 [安全]({{< relref "/docs/muse/analysis/security" >}})）。QuickBooks、Stripe 等小企业连接器请求的 OAuth 范围，社区作者称在公开资料中找不到（[账本训练模型与三层退出开关]({{< relref "/docs/muse/sources/community/2026-10-19-muse-small-business-data-trains-models" >}})）。

## 目录的扩张：宣布、上架、可用、成交

**数量。** 各时间点的说法口径不同，不能直接比较：

| 时间 | 说法 | 来源与口径 |
| --- | --- | --- |
| 2026-09-08 | 「几十家合作伙伴」 | 官方（[Connect 2026 全部发布]({{< relref "/docs/muse/sources/official/2026-09-23-connect-2026-everything-announced" >}})） |
| 2026-09-23 | 新增 Walmart、Best Buy、Gap、Sephora、Wayfair 等十家零售商，Shop Pay、PayPal，Expedia「即将推出」 | 官方（[Connect 2026 全部发布]({{< relref "/docs/muse/sources/official/2026-09-23-connect-2026-everything-announced" >}})） |
| 2026-09-30 | 应用内连接器列表里找不到上述十家中任何一家 | 社区核查（[Muse 黑五购物指南]({{< relref "/docs/muse/sources/community/2026-11-13-muse-black-friday-shopping" >}})） |
| 2026-10-17 | 56 个已上线，其中 9 个 Meta 自有；另 6 个已宣布未上线 | 社区转引第三方目录（[56 个连接器普查]({{< relref "/docs/muse/sources/community/2026-10-17-muse-connector-census" >}})） |
| 2026-11-11 | 权限表 52 个连接器、246 个方法 | 用户拆解，未连接真实账户（[Muse 拆解实测]({{< relref "/docs/muse/sources/community/2026-11-11-muse-teardown-personalagentbench" >}})） |
| 2026-11-21 | 一次新增 29 项，总数 143 项；11-17 曾一次新增 19 项 | 用户定期检测，非官方数字（[连接器新增 29 件]({{< relref "/docs/muse/sources/community/2026-11-22-emma-connectors-29-added" >}})） |
| 2026-11-27 | 「已超过 200 个」 | 社区文章一句话，未说明口径（[丸投げ前的规约检查]({{< relref "/docs/muse/sources/community/2026-11-27-emma-marunage-terms-check" >}})） |
| 2026-12-09 | 插件「More than 60」，点名 Instagram、Threads、Facebook、Meta Business Manager | Bloomberg 五款横评，未说明口径（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})） |
| 2026-12-10 | 已收到超过 3,000 份连接器提交 | Meta 中东与非洲区域负责人 Fares Akkad 对 Arab News 所说，是提交数不是上线数（[Muse 海湾六国上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-launch-arab-news" >}})） |
| 2026-12 | 约 80 到 300+，因账户而异 | Asia Tech Times 12-31 汇总独立追踪者的统计，并写明 Meta 不公布应用内连接器数量（[灵光慢即是快分析]({{< relref "/docs/industry/sources/media/2026-12-31-asiatechtimes-lingguang-slow-is-fast" >}})） |

普查显示 Google 系有 9 个连接器、Microsoft 只有 Outlook 一个，健康类 5 个；Plaid 只读余额、不转账（[56 个连接器普查]({{< relref "/docs/muse/sources/community/2026-10-17-muse-connector-census" >}})）。这与开发者指南「目前不批准新的金融资金流动工具」一致（[连接器指南（开发者）]({{< relref "/docs/muse/sources/official/2026-11-04-connector-guidelines" >}})）。

**地区差异。** 每个新市场都带一批本地连接器，并都注明逐步推出：日本点名 Mercari、Money Forward ME、Ticket Pia（[日本上线]({{< relref "/docs/muse/sources/official/2026-10-23-japan-launch" >}})），截至 11-12 只有 Money Forward ME 经其自家公告确认上线，且为只读（[日本连接器 11-12 核查]({{< relref "/docs/muse/sources/community/2026-11-13-japan-november-12-check" >}})）；12-12 一位日本作者在自家账号的一览里看到 Gmail、Google 日历、云端硬盘、表格之外还列有 Money Forward ME（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）；新加坡有 Shopee、Grab、ShopBack 等八家（[新加坡上线]({{< relref "/docs/muse/sources/official/2026-10-27-singapore-launch" >}})）；澳大利亚有 Canva、Domain、Kogan 等九家（[Muse 上线澳大利亚]({{< relref "/docs/muse/sources/official/2026-11-17-muse-available-australia" >}})），EFTM 上线首日看到的列表略有不同（[澳大利亚上线实测]({{< relref "/docs/muse/sources/media/2026-11-18-muse-australia-hands-on" >}})）；英国点名 M&S、Sainsbury's、Argos 等 15 家，官方说有的可连个人账户，有的是 Muse「从第一天起就能在它们的网站上找到路」，也就是浏览器操作（[Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})）。社区核查称 11-24 没有找到任何英国合作方自己确认上线（[Muse 英国上线核查]({{< relref "/docs/muse/sources/community/2026-11-25-muse-live-uk" >}})）。账户层面也有地区闸门：受限账户看不到对应的连接器，Muse 被要求不说哪些地区有服务（[Future Society：Muse 文件审查]({{< relref "/docs/muse/sources/community/2026-09-26-future-society-muse-own-files" >}})）；日本账户看到 Walmart、Sweetgreen 显示「不在提供范围内」（[连接器新增 29 件]({{< relref "/docs/muse/sources/community/2026-11-22-emma-connectors-29-added" >}})）。

**12 月的新市场。** 12-07 至 12-16 的几地上线都带本地伙伴名单，名单来源各不相同：

| 地区 | 上线日 | 本地伙伴 | 来源与说明 |
| --- | --- | --- | --- |
| 欧盟 | 12-07 | 官方稿只说「popular global connectors alongside local connector partners across markets」，不点名；部分服务可直连账户，另与本地品牌合作让网站更易被 Muse 使用 | 官方（[Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})） |
| 欧盟（法、德、西等） | 12-07 | trivago 酒店比价，覆盖 700 多万家酒店，此前已在美、加、日、英上线；新闻稿没有说 Muse 能完成订房，不离开 AI 助手订房放在「in the future」 | trivago 新闻稿（[酒店比价接入 Muse]({{< relref "/docs/muse/sources/official/2026-12-07-trivago-muse-hotel-comparison" >}})） |
| 未写明（稿发巴黎，引 Meta 法国负责人谈 Muse 进入法国） | 12-07 | ALL Accor，覆盖 45 个以上酒店品牌，从灵感到预订；确认入住要「move seamlessly into ALL Accor」，订前每一步由用户批准 | 雅高新闻稿（[ALL Accor接入Muse]({{< relref "/docs/muse/sources/official/2026-12-07-accor-all-accor-muse" >}})） |
| 德国 | 12-07 | i10X News 称 9 家：trivago、idealo、SIXT、GetYourGuide、MediaMarktSaturn、Flix、Kleinanzeigen、ahead、Le Petit Chef | 社区核查只把 trivago 以外八家当线索（[欧盟上线无国家名单]({{< relref "/docs/muse/sources/community/2026-12-08-muse-eu-no-country-list-no-euro-prices" >}})） |
| 韩国 | 12-10 | 11번가、MyRealTrip、Musinsa/29CM、Socar、Yogiyo、Genie Music、CJ OnStyle、CJ Olive Young、Gmarket | 官方（[Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})） |
| 台湾 | 12-10 | momo、PChome、Shopee、91APP、ASUS、EVA Air、Agoda、KKday、Klook、FunNow、inline，陆续上线 | 据 All Things Muse 转述 mashdigi（[Muse 四地同日上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-korea-taiwan-hongkong-nz" >}})） |
| 香港 | 12-10 | Agoda、HKMovie、Keeta、KKday、Klook、OpenRice、THE GULU、Trip.com；am730 称连接 App 逐步推出，现阶段有手机内置日历、联系人、健康，Meta 与 Google 主要应用，以及 Spotify、Canva、Dropbox 等 | 据 All Things Muse 转述 Tatler Asia（[Muse 四地同日上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-korea-taiwan-hongkong-nz" >}})）；am730（[Muse 香港實測]({{< relref "/docs/muse/sources/media/2026-12-10-muse-hong-kong-cantonese-test" >}})） |
| 新西兰 | 12-10 | Agoda、Canva、Outlook、Ticketmaster、ShopBack；Meta 称以后加入本地购物、房产、健身品牌 | 官方（[Muse 新西兰上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-new-zealand-launch" >}})） |
| 海湾六国 | 12-10 | Bayut、Careem、Carrefour、dubizzle、Faces、Landmark Group、LuLu Hypermarket、MyAster、Ninja、noon、Salla；有的连个人账户（叫车、复购杂货），有的由 Muse 操作网站 | Arab News 采访 Akkad（[Muse 海湾六国上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-launch-arab-news" >}})） |
| 挪威 | 12-10 | Caia Cosmetics、Nordic Nest、Polestar、Prisjakt | 据 All Things Muse 转述 Nordic Startup News（[海湾与挪威上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-norway-launch" >}})） |
| 瑞典、挪威、丹麦、英国 | 12-11 | Polestar：了解车型配置、预约试驾，自称首个汽车品牌连接器伙伴 | Polestar 新闻稿（[Polestar 接入 Muse]({{< relref "/docs/muse/sources/official/2026-12-11-polestar-muse-connector" >}})） |
| 印度 | 12-16 | 外卖杂货 Zomato、Swiggy、Blinkit、BigBasket；旅行娱乐 MakeMyTrip、ixigo、Paytm Travel、BookMyShow、District；购物 Aditya Birla Lifestyle Brands、Woohoo；服务 Urban Company、Uber Parcel；健康 cult.fit、Ultrahuman、Practo、Orange Health Labs。Shop by Razorpay「即将推出」 | 官方，标题为「上线时可用的连接器（Connectors）和网站体验」，没有逐家说明是哪一种（[印度上线]({{< relref "/docs/muse/sources/official/2026-12-16-india-launch" >}})） |

「宣布」与首日可见的差距在新市场依旧：新西兰作者首次连接界面只看到 Gmail 和 Google Calendar，五个名单之中只有 Canva、ShopBack 与澳大利亚 9 家名单重合，五个都不是新西兰公司（[Muse 登陆新西兰]({{< relref "/docs/muse/sources/community/2026-12-10-muse-new-zealand" >}})）；澳大利亚小企业版新闻稿也写明「Feature and connector availability varies by market and account」（[澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}})）。新西兰广告行业协会 IAB NZ 12-14 列出的名单与 Meta 新闻稿相同（邮件一项写作 Outlook 或 Gmail），并转述 Meta 预计未来几周加入购物、房产、健身类的本地品牌（[IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})）。

印度名单的完成度同样参差。官方稿里，Zomato、Swiggy 能直接下单，Paytm Travel 能代订车票机票；MakeMyTrip、ixigo 只写到查找和排行程，cult.fit 目前只能看会员选项，课程预订以后才有。Razorpay 称很快会有 5,000 多个品牌经它的单一集成接入，这是预告，还没有上线（[印度上线]({{< relref "/docs/muse/sources/official/2026-12-16-india-launch" >}})）。Free Press Journal 的作者上线一周后能连 Zomato、Swiggy、Uber，以及 Gmail、Google Drive、Canva、Zoom 等，也提到「还有几款印度应用尚未加入」（[印度实测]({{< relref "/docs/muse/sources/media/2026-12-22-india-review-free-press-journal" >}})，单人实测）。

台湾的首日界面有两篇实测可对照。Allen 12-10 至 11 日在免费档网页版看到，设置里的精选连接器是 Gmail、Klook、Google 日历，下面还有 Google 云端硬盘、试算表、文件和 Outlook 邮件；单个排定任务的权限页另列「瀏覽器、Facebook、Instagram、Muse Mail、OpenTable、Threads」。作者全程没有连 Gmail 和 Google 日历，所测的 12 件事「一樣做得出來」（[台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})）。Coding.Catz 引 iThome、OakMega 称台湾首波串接 momo、PChome、蝦皮、長榮、KKday 等「11 家在地服務」，与上表的 11 家对得上（[Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})）。两篇都没有记下这些本地伙伴在界面上是否可见。

**购物连接的实际深度。** 各家集成程度差别很大：

| 伙伴 | 截至资料日期的状态 | 来源 |
| --- | --- | --- |
| Shopify | 符合条件的商店可在对话内结账，是最可验证的购物路径 | [Muse 黑五购物指南]({{< relref "/docs/muse/sources/community/2026-11-13-muse-black-friday-shopping" >}}) |
| Instacart | 交接型：Muse 建购物车，付款回 Instacart 应用；仅限美国，无优惠券、会员价 | [Muse 自绘购物车]({{< relref "/docs/muse/sources/media/2026-11-04-muse-instacart-shopping-cart" >}})、[Muse 黑五购物指南]({{< relref "/docs/muse/sources/community/2026-11-13-muse-black-friday-shopping" >}}) |
| Expedia | 11-09 前后上线，只有酒店搜索与预订，取消改签走 Expedia 客服 | [Expedia 接入 Muse]({{< relref "/docs/muse/sources/media/2026-11-09-skift-expedia-live-on-muse" >}}) |
| 沃尔玛 | 11-23 起经 Agent Gateway 对话内结账，用沃尔玛账户的卡，可设 50/100/200 美元等上限 | [沃尔玛网关购物核查]({{< relref "/docs/muse/sources/community/2026-11-23-muse-walmart-agent-gateway" >}})、[沃尔玛与 Muse 的规矩]({{< relref "/docs/muse/sources/media/2026-11-24-walmart-muse-shop-on-its-terms" >}}) |
| Gopuff | 11-24 上线，下单前显示库存与送达时间并请求批准 | [Muse 接入 Gopuff]({{< relref "/docs/muse/sources/media/2026-11-24-muse-gopuff-grocery-delivery" >}}) |
| Loblaw | 11-18 宣布为首个加拿大零售伙伴，称在 Muse 内结账 | [Loblaw 接入 Muse]({{< relref "/docs/muse/sources/official/2026-11-18-loblaw-first-canadian-retail-partner" >}}) |
| Uber Courier | 聊天中安排配送，用户批准后交给 Uber | [Uber Courier 接入]({{< relref "/docs/muse/sources/media/2026-11-10-uber-courier-deliveries" >}}) |
| Close（CRM） | 12-01 在更新日志宣布官方连接器上线，在「设置 > 连接器」搜索后连接 | [Close 接入 Muse]({{< relref "/docs/muse/sources/community/2026-12-01-close-for-muse" >}}) |
| Spotify | 9-23 Spotify 新闻室宣布：在 muse.ai 关联后，Muse 可播放、存歌、建歌单、在 Spotify Connect 设备上播放，也能按日程自动开始播放，或把每日简报做成个人播客 | [Spotify 接入 Muse]({{< relref "/docs/muse/sources/community/2026-09-23-spotify-muse-integration" >}}) |
| Zocdoc | 12-03 宣布：Muse 直连 Zocdoc 的 MCP 服务器，在 20 万多名已验证医生中比较空档并代订，预订在医生日历上确认；Muse 是 Zocdoc 第一个能查保险免赔额的智能体伙伴 | [Zocdoc 医疗预约接入]({{< relref "/docs/muse/sources/community/2026-12-03-zocdoc-muse-appointment-booking" >}}) |
| 巴西 25 家本地品牌 | 12-03 随巴西上线公布：Magalu、Shopee、VTEX、Carrefour、Rappi、Decolar、Localiza、RD Saúde、Wellhub、Cinépolis 等；体验分批开放，部分要在体验上线后才可用；旅行、租车可查询并预订，健康类可管理预约 | [Muse 上线巴西]({{< relref "/docs/muse/sources/official/2026-12-03-muse-brazil-launch" >}})、[巴西上线解读]({{< relref "/docs/muse/sources/community/2026-12-04-muse-brazil-launch" >}}) |
| Destination XL（男装大码） | 12-03 贸易媒体报道：经电商平台 Commercetools 接入商品目录，Muse 中可看到 DXL 商品的价格与库存；目前仅限美国的商品发现环节，未提在 Muse 内结账 | [DXL 目录接入 Muse]({{< relref "/docs/muse/sources/media/2026-12-03-destination-xl-muse-catalog" >}}) |
| VTEX（电商平台） | 12-03 VTEX 公告：Muse 可直接访问 VTEX 商家目录并在对话中展示商品，商家无需额外集成，目录、优惠和客服仍由商家控制 | [VTEX 商店目录接入 Muse]({{< relref "/docs/muse/sources/community/2026-12-03-vtex-muse-store-discovery" >}}) |
| OpenTable | 在「设置 > 连接器」登录自己的账户，Muse 搜实时空位、用户批准后才下单；只覆盖 OpenTable 网络，Resy、Tock 和只接电话的餐厅看不到 | [Muse 订位两条路]({{< relref "/docs/muse/sources/community/2026-12-07-muse-books-table-opentable-phone" >}}) |
| DoorDash | 12-08 上线，可订餐厅外卖、杂货和商店商品配送；据 All Things Muse，DoorDash CEO 10-29 称 Muse、Instinct 等外部智能体此前共带来「several hundred orders」，当季总订单 9.93 亿 | [DoorDash 接入 Muse]({{< relref "/docs/muse/sources/media/2026-12-08-doordash-muse-connector" >}}) |
| Eight Sleep | 12-09 由 Eight Sleep 在 X 宣布，连接器追踪站记为 12-10 上线：调 Pod 温度、设闹钟、问睡眠数据；该硬件没有公开 API，连接器是官方认可的接入途径 | [Eight Sleep 连接器]({{< relref "/docs/muse/sources/media/2026-12-11-eight-sleep-connector" >}}) |

买菜一类的几条路径深度不同。社区作者 12-06（未做下单实测）引 Instacart 帮助页：Muse 订单不可用嵌入式结账、忠诚与促销价、优惠券、Instacart 广告、取货、替换偏好、按过道浏览七项；Loblaw 由 Muse 像顾客一样浏览网站并在聊天内付款，英国 Sainsbury's 则在商店自己的结账流程付款；作者称 Marketplace Pulse 11-03 描述的 Muse 原生购物车组件没有已确认的上线日期（[Muse 买菜四路径]({{< relref "/docs/muse/sources/community/2026-12-06-muse-grocery-run-four-paths" >}})）。两天后 All Things Muse 写 Instacart 的方案「has since grown into」由 Muse 用连接器数据自行渲染的购物车（[DoorDash 接入 Muse]({{< relref "/docs/muse/sources/media/2026-12-08-doordash-muse-connector" >}})），两种说法尚未有实测对照。

**Shopify 通道的商家一侧。** 商家工具厂商 Nile 12-08 依 Shopify 帮助页和两家店铺后台的检查整理（[Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}})，厂商博客，三个测试账号都在美国以外，Muse 用的是欧盟账号，未测店内结账）：Muse 的商品数据来自 Shopify Catalog、Meta 商品目录和自己的网页浏览；Shopify 店铺的 Muse 店内结账默认开启，订单在后台归入 Meta AI and Muse 渠道，因为订单由服务器之间创建，GA4 和自定义像素都不会触发；帮助页写的是目录访问与智能体结账两个独立开关，Nile 12-07、12-08 检查的两家店看到的却是一个统一的托管设置；关闭目录访问并不能阻止 Muse 浏览公开站点。Nile 还称 Muse 的店内结账目前只经 Shopify，不在 Shopify 上的品牌只能被浏览；Nile 转述 Shopify Fall '26 Edition，称 Instinct、Claude Duet、Grok Bot 可以在非 Shopify 品牌那里用 Shop Pay。

**不走连接器的购物车。** 一位日本作者 12-12 的实测里，Muse 用自己的浏览器把商品放进乐天市场的购物车后停在购买之前，聊天里出现商品卡和「用（Muse 的名字）购买」的按钮，作者称「设计上可以把付款也交给 Muse」，但没有按下去；放进购物车的商品，用作者手机上的浏览器或乐天应用都看不到，因为 Muse 的专用浏览器与用户手机上的浏览器是两回事（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。香港的设置指南称 Muse 直接付款目前只限美国，港台用户要自己完成最后的付款（[香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})）。

巴西稿里合作方的说法透露了商家的动机：Magalu CEO 称其 WhatsApp 助手 Lu 已完成超过 70 万次购物，接入 Muse 是为了不局限于单一渠道；VTEX 称 Muse 是给客户的新销售渠道（[Muse 上线巴西]({{< relref "/docs/muse/sources/official/2026-12-03-muse-brazil-launch" >}})）。DXL 的动机更直接：据 Retail Dive，DXL 第三季度销售额下滑逾 4%、门店客流疲软，新任首席增长官把引流和获客列为扭亏重点；DXL 技术高级副总裁称「我们的顾客已经在问 AI 哪里能买到合身的衣服」（[DXL 目录接入 Muse]({{< relref "/docs/muse/sources/media/2026-12-03-destination-xl-muse-catalog" >}})）。

**机票与酒店是两条通道。** 社区作者对照 Skift 9-09 的实测与行业报道指出，Muse 订一趟旅行实际走两条路：机票经 Duffel 的实时 API（覆盖 500 多家航空公司，出票前重验价格，有订单对象，改退先报价后确认）；酒店则由浏览器操作 Expedia、Hotels.com 等网站，没有订单对象和客服对接（[机票与酒店两种通道]({{< relref "/docs/muse/sources/community/2026-11-30-muse-trip-two-pipes-flight-hotel" >}})，作者本人未经 Muse 订票）。旅行基准里 Muse 改签失败，原因正是「订票工具无法更改航班」（[旅行订票实测]({{< relref "/docs/industry/sources/community/2026-10-01-assistant-benchmark-travel-report" >}})），与此相符。

**沃尔玛通道怎样运作。** 据 Forbes，Muse 把购物清单交给 Walmart Agent Gateway，由沃尔玛挑选匹配商品；用户登录沃尔玛账户，在智能体档案里设消费上限，用沃尔玛账户里存的卡、按 Walmart.com 的价格在 Muse 内付款（[黑五考验与零售商]({{< relref "/docs/muse/sources/media/2026-11-29-forbes-muse-black-friday-retailer-approval" >}})）。社区作者的概括是「让不让进由店家决定」（[黑五智能体订单过半]({{< relref "/docs/muse/sources/community/2026-11-30-emma-muse-shopping-black-friday" >}})）。

黑五前一天的检索没有找到任何经 Muse 在沃尔玛或 Gopuff 完成的已验证购买；沃尔玛企业公告称 11-24 起可购物，其 Agent Gateway 页面却写着仅限受邀的早期测试版（[黑五购物核查]({{< relref "/docs/muse/sources/community/2026-11-27-museexplained-black-friday-purchase-check" >}})）。

之后出现了两例具名的用户自述，一成一败：

- AI Salon 的作者感恩节夜用约 30 分钟语音对话，让 Muse 在沃尔玛买了两台佳能打印机，税前 168.99 美元。Muse 起初走浏览器结账；作者要求改用能拿到 Muse 首单满 100 返 25 美元优惠的 ShopPay 后，Muse 在扣款前关掉了浏览器结账，请他一键连接 ShopPay，每一步都先征得批准。作者还说明，智能体目前买不了本地门店的优惠，也不能本地配送，订单都经 Walmart.com 从仓库发货（[AI Salon：遛狗时买打印机]({{< relref "/docs/muse/sources/community/2026-11-27-thesalon-muse-walmart-black-friday" >}})）。文中没有写明最终走的是 Agent Gateway 还是 ShopPay 路径。
- CNBC 报道，一位用户 10 月授权 Muse 在 AutoZone 买雨刮，约 17 小时后订单因未说明的错误被取消，Muse 随后建议她自己去亚马逊下单；同一用户让 Muse 找毛绒玩具，Muse 推荐了一家她没听说过、看不到评价的零售商的七五折商品（[CNBC：购物订单被取消]({{< relref "/docs/muse/sources/media/2026-11-28-allthingsmuse-muse-shopping-order-canceled-cnbc" >}})，All Things Muse 转述 CNBC 11-27 报道）。

Deepwater 的基准给出了一组受控结果：六款智能体各做 9 次真实结账，Muse 完成 3 次，全部是 Uber Eats、DoorDash 这类配送应用；Target 的按住验证让它停下，沃尔玛在一笔订单上拒绝了 Muse 所用的 Link 一次性卡。测试为期六周，跑沃尔玛任务时 Muse 还没有沃尔玛连接器，所以沃尔玛一项不反映接入网关后的效果（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})，机构自测，横向成绩见 [实际效果与可靠性]({{< relref "/docs/muse/analysis/reliability" >}})）。

欧盟有一个订位成功的例子：葡萄牙一位作者用免费账号让 Muse 订三人晚餐，给出邮箱、姓名和电话后十四分钟收到 TheFork 的确认。作者没有连接自己的 Gmail、日历或银行，文中也没有说明 Muse 是否经连接器操作（[Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})，单人实测）。

规模上只有一句间接的说法：Adweek 12-11 引此前报道的 Human Security 数据称，Muse 占网页上智能体结账的「lion’s share」，Meta 全球商业负责人以沃尔玛集成作为智能体商务的例子（[Adweek：Muse 增长停滞]({{< relref "/docs/muse/sources/media/2026-12-11-adweek-muse-growth-stalled" >}})）；没有给出订单数或金额。

## 向第三方开放：连接器平台

据 TechCrunch，Wang 在 Connect 上称开放开发者构建连接器后「不到一周」收到超过 1,500 份申请（[TechCrunch：Connect 上的 Muse]({{< relref "/docs/muse/sources/media/2026-09-23-techcrunch-everything-new-muse" >}})）；12-10 Meta 中东与非洲区域负责人 Fares Akkad 对 Arab News 称已收到「more than 3,000 Connector submissions」（[Muse 海湾六国上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-launch-arab-news" >}})）。11-04 的开发者指南把准入条件写得很具体（[连接器指南（开发者）]({{< relref "/docs/muse/sources/official/2026-11-04-connector-guidelines" >}})）：

- 连接器必须在工具内完成任务，把用户送去浏览器结账不合格；只包装公开页面或只给链接不够；
- 提交 API 或 MCP 文档、OAuth 凭证或 API 密钥、测试账户，经企业验证和数据处理问卷，分风险评估、逐工具审核、端到端质量检查（含人工）三个阶段；
- 推荐展示是另一项编辑决定；Meta 可要求修改、限制、暂停或移除连接器；涉及用户数据的安全事件须在 48 小时内通知 Meta；
- 金融数据可读，新的资金流动工具暂不批准。

合作方的经济关系资料不多。ShopBack 首席产品官称连接器两周建成，与 Meta 之间没有费用往来，是应邀加入（[ShopBack 接入 Muse 专访]({{< relref "/docs/muse/sources/media/2026-11-11-shopback-justin-lee-why-let-muse-in" >}})）；Meta 旅行负责人称正与旅行公司做更深集成（[Meta 高管谈 Muse 旅行]({{< relref "/docs/muse/sources/media/2026-11-13-meta-travel-integrations-bhatia" >}})）。交易费等商业条款见 [商业与规模]({{< relref "/docs/muse/analysis/business" >}})。

## 平台封堵：亚马逊、银行、零售与航空

**亚马逊。** GeekWire 报道，亚马逊 9-20 切断 Muse 在 Amazon.com 代购的能力，理由是 Meta 未事先告知、智能体浏览时不表明身份、似乎获取并存储顾客凭证；用户看到的弹窗写着「Continued access by an unauthorized AI agent violates Amazon's Conditions of Use」（[GeekWire：亚马逊屏蔽 Muse]({{< relref "/docs/muse/sources/media/2026-09-20-geekwire-amazon-blocks-muse" >}})）。亚马逊同时以自家 Buy for Me 会表明身份作对照（[GeekWire：谁拥有顾客关系]({{< relref "/docs/muse/sources/media/2026-09-22-geekwire-who-owns-customer-relationship" >}})）。Meta 方面的回应各报道说法不一：GeekWire 当时称 Meta 未回应，Digiday 后来称 Meta 拒绝了亚马逊的移除要求，GeekWire 11-17 记录 Meta 称 Muse 看不到密码和支付方式（[GeekWire：亚马逊屏蔽 Muse]({{< relref "/docs/muse/sources/media/2026-09-20-geekwire-amazon-blocks-muse" >}})、[沃尔玛与 Muse 的规矩]({{< relref "/docs/muse/sources/media/2026-11-24-walmart-muse-shop-on-its-terms" >}})、[Muse 默认绕开亚马逊]({{< relref "/docs/muse/sources/media/2026-11-17-do-not-search-amazon" >}})）。

此后的变化：

- 11 月中旬，Muse 的购物技能写入「除非用户要求，否则不要搜索 Amazon」，一般商品改去 Walmart、Target，由 Marketplace Pulse 前后对比发现、GeekWire 复现（[Muse 默认绕开亚马逊]({{< relref "/docs/muse/sources/media/2026-11-17-do-not-search-amazon" >}})）；
- 11-25 TechCrunch 转述 Fortune，两家就让 Muse 直连亚马逊举行多轮会谈，未决的是搜索结果呈现和广告，协议需两家 CEO 批准（[亚马逊或解除 Muse 封锁]({{< relref "/docs/muse/sources/media/2026-11-25-techcrunch-amazon-muse-blockade-talks" >}})）；社区核查指出各家报道都以 Fortune 为唯一来源，没有协议、条款或时间表（[亚马逊 Muse 封锁谈判]({{< relref "/docs/muse/sources/community/2026-11-26-amazon-meta-muse-blockade-talks" >}})）；
- 到 12 月封堵仍在：Deepwater 12-17 公布的六周测试里 Muse「在一分钟内被阻挡」，六款智能体没有一款在亚马逊完成结账（[Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})）；Asia Tech Times 12-31 称双方仍在谈判（[灵光慢即是快分析]({{< relref "/docs/industry/sources/media/2026-12-31-asiatechtimes-lingguang-slow-is-fast" >}})）；Nile 12-08 称亚马逊自 9 月下旬起拦截 Muse（[Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}})）；比利时作者 12-12 称亚马逊直接封堵 Meta 的智能体（[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})）；日本作者 12-12 让 Muse 比较安全鞋价格时，Amazon「即使换了别的路径尝试，也变成错误页面」，乐天市场和 MonotaRO 则能取到价格（[Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})）。

**零售商规则不一。** CNBC 11-27 汇总：亚马逊、eBay、美联航、Kohl's 限制或直接封堵智能体，Coach、Gap 只许浏览、不许结账，沃尔玛、丝芙兰向智能体开放（[CNBC：购物订单被取消]({{< relref "/docs/muse/sources/media/2026-11-28-allthingsmuse-muse-shopping-order-canceled-cnbc" >}})）。路透社 11 月的节日购物实测给出了各家的具体反应（[路透：节日购物实测]({{< relref "/docs/muse/sources/media/2026-11-30-reuters-holiday-gift-shopping-test" >}})）：
- 亚马逊称已要求 Meta 把它排除在 Muse 之外，理由是 Muse 似乎会抓取并保存客户凭证与账户数据，Meta 拒绝置评；
- Target 网站 Muse 无法扫描；Kohl's 称不支持第三方智能体购买；
- Ulta 称自动安全防护拦下了部分请求，Meta 称 Ulta 的封锁说法「不准确」，测试中 Ulta 三次失败后改从丝芙兰买；
- 沃尔玛 10 月起要求先登录，Meta 称这是「预期行为」。

Forbes 11-29 的总结是「零售商仍然决定这些智能体能否完成销售」：亚马逊 9 月起的封禁没有变化，黑五推广自家 Alexa for Shopping；eBay 的用户协议禁止代购智能体及未经人工审核的端到端下单；英国各合作方自行决定商店怎样接入（[黑五考验与零售商]({{< relref "/docs/muse/sources/media/2026-11-29-forbes-muse-black-friday-retailer-approval" >}})）。a16z 在 10-22 至 11-08 的测试里，Muse、Instinct、Dots 每次在亚马逊结账都被挡住，只有 Grok Bot 每次走到购物车（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。Alpha Flow 一文转述的同类测试（a16z 与 The Prompting Company，11,307 次）还给出商店一侧的差别：支持游客结账的商店 81% 能让智能体走到结账最后一步，强制登录的全部半路放弃（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。作者另提到，第九巡回法院 8 月在亚马逊诉 Perplexity 案中撤销初步禁令、发回重审，但这「远不是『Agent 访问一律合法』的定论」（[Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})）。欧盟一侧，比利时作者 12-12 引一份 12 月对 202 家大型零售商的审计称，27% 的网上市场、44% 的百货与服装零售商已封堵 AI 机器人，eBay 条款禁止自动购买机器人；他让 Muse 在 eBay、Vinted 和二手网站上搜寻指定款式的腕表来买，Muse 在 Vinted，Muse 把 22 块表放进购物车并通知他登录付款，作者没有付款（[Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})，数字为作者转引，安全一面见 [安全]({{< relref "/docs/muse/analysis/security" >}})）。

**银行与券商。** 嘉信 CEO 在 Bloomberg 采访中点名 Muse，称拦截试图转移客户资金的未经授权智能体，同时准备提供只读的 MCP 通道（[Bloomberg：嘉信理财拦截 Muse]({{< relref "/docs/muse/sources/media/2026-10-16-bloomberg-schwab-blocks-muse" >}})）。加拿大皇家银行 10-27 通知员工封堵第三方个人智能体直接访问网银，一天内 TD、BMO、Scotiabank、CIBC 跟进（[加拿大银行封堵智能体]({{< relref "/docs/muse/sources/media/2026-11-02-canada-banks-block-agents" >}})，All Things Muse 汇总 Bloomberg 等报道）。WIRED 记录美国银行提醒客户：把登录信息交给 AI 助手，要对由此产生的活动负责（[WIRED：颠覆尚未发生]({{< relref "/docs/muse/sources/media/2026-10-31-wired-muse-commerce-reality-check" >}})）。新加坡是 12 月新加的一例：《海峡时报》12-06 报道，OCBC 集团技术信息安全主管称已部署保护措施，检测并阻止 AI 智能体访问网上银行和手机银行或在其中自主操作；记者让 Muse 访问 OCBC 账户时，它先被导向「access denied」页面，在没有进一步提示的情况下多次尝试后仍到达登录页，并请用户输入凭据。渣打称已封堵其网络之外的第三方智能体，同时研究让智能体为机构交易的安全、受管控通道；星展未说是否专门封堵，只称未观察到第三方智能体未经授权访问客户账户；大华只谈广泛采用前要具备的条件（[海峡时报：OCBC 封堵智能体]({{< relref "/docs/muse/sources/media/2026-12-06-straits-times-ocbc-blocks-ai-agents" >}})；社区整理见 [新加坡银行封堵 Muse]({{< relref "/docs/muse/sources/community/2026-12-07-muse-singapore-banks-block-ocbc" >}})）。银行自己没有发布公告。

**零售与平台。** The RealReal 在 Verge 作者让 Muse 反复占住购物车后收紧机器人防御（[RealReal 收紧防御]({{< relref "/docs/muse/sources/media/2026-10-30-realreal-tightens-bot-defenses" >}})）；The Verge 记录 eBay 11 月起阻止 Muse 浏览，eBay 称是「选择性」限制而非全面禁令（[eBay 限制第三方智能体]({{< relref "/docs/muse/sources/media/2026-11-10-ebay-blocks-third-party-ai-agents" >}})）。沃尔玛是反例：早期用户在结账时被人机验证拦下，沃尔玛对 TechCrunch 称并非有意（[Sitedex：网站如何识别 Muse]({{< relref "/docs/muse/sources/community/2026-11-01-sitedex-muse-for-site-owners" >}})）；它随后自建网关（见下节）。据社区转述 Jefferies 报告，测试的数百家美国主要购物、旅行网站约三分之一直接封禁、三分之一质询或限制（[智能体购物的禁区]({{< relref "/docs/muse/sources/community/2026-10-30-muse-where-sites-block-your-agent" >}})，数字为二手）。

**新市场的本地平台。** 亚洲经济 12-10 的韩国实测记录，Coupang、Catchtable 等平台直接拦截 AI 智能体访问，商品查询和餐厅搜索做不了；Naver 购物与预订能搜商品、查余座，到登录购买时被拦；Korail 的预订也没有正常完成（[Muse 韩国两日实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-korea-hands-on-asiae" >}})）。The Korea Herald 实测中 Muse 查到了 KTX 车次与票价，登录时弹出独立窗口让用户输入密码，记者称 Korail 近来已限制对其预订系统的自动访问，包括韩国本土的智能体 Pickle（[韩国实测有波折]({{< relref "/docs/muse/sources/media/2026-12-10-muse-korea-gadget-review" >}})）。日本 12-05 的社区实测里，Muse 的云端浏览器访问 Amazon.co.jp 商品页 12.4 秒后被拒，没有可操作的验证码，ヨドバシ.com、ビックカメラ.com 则能取到含税价与库存（[日本实测 Muse 购物代行]({{< relref "/docs/muse/sources/community/2026-12-05-muse-shopping-test-jp" >}})）。台湾媒体 Mashdigi 12-10 回顾亚马逊一案，称其凸显「用戶授權，並不等於平台授權」（[Muse 平台守卫战]({{< relref "/docs/industry/sources/media/2026-12-10-muse-platform-guard-wars" >}})）。Bloomberg 的横评从反面说明 Meta 自家平台的优势：Muse 能在 Facebook Marketplace、Instagram、Threads 上做事，其他助手「more likely to be restricted from these platforms」（[Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})）。自家平台也不是毫无限制：一位用 Muse 运营 note 与 Threads 的日本用户记录到 Threads 一侧 12-03、12-09、12-10 三次返回 429 访问限制，作者每次立即停下、再按顺序和间隔恢复；文中没有说明走的是连接器还是浏览器（[note：Muse 副业运营日志]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-side-business-log" >}})，单个账号的记录）。

**航空。** 美联航 11-11 修订运输合同，把「AI Agent」定义为无论旅客是否监督或批准，禁止其订票、改票，CBS、CNBC 点名 Muse 与 OpenAI Dots（[美联航禁智能体订票]({{< relref "/docs/muse/sources/community/2026-11-13-united-bans-agent-booking" >}})、[美联航首个源站禁令]({{< relref "/docs/industry/sources/community/2026-11-12-muleai-united-origin-site-ban" >}})）。同一篇社区资料称达美允许经认证的 AI 助手预订，与 10 月中文媒体所说达美「禁止智能体代订机票」不同（[美联航禁智能体订票]({{< relref "/docs/muse/sources/community/2026-11-13-united-bans-agent-booking" >}})、[Agent 遭集体拉黑]({{< relref "/docs/industry/sources/media/2026-10-21-36kr-agents-blocked" >}})），可能是政策变了，也可能是转述有误。

**身份问题。** 截至 11-01，Muse 没有公布 user agent、IP 段或签名（[Sitedex：网站如何识别 Muse]({{< relref "/docs/muse/sources/community/2026-11-01-sitedex-muse-for-site-owners" >}})）；11-07 至 11-09 之间它把 Web Bot Auth 签名迁到 muse.ai（[Muse 占智能体请求 59%]({{< relref "/docs/muse/sources/community/2026-11-15-verify-muse-web-bot-auth-signatures" >}})），但签名只标识 Muse、不标识用户（[检测 Muse 请求]({{< relref "/docs/muse/sources/community/2026-10-14-detect-muse-ai-agent" >}})）。这条线的细节见 [安全]({{< relref "/docs/muse/analysis/security" >}})。

**Muse 自己怎样找商品。** a16z 依据 Muse 公开的检索日志发现，Muse 几乎总是先搜 Meta 自家的商品目录（Commerce Manager 中的商品），最多拉取 50 个选项，再启动浏览器搜索，平均只看三个产品页面；Muse 与 Dots 用自研搜索系统；外部连接器用得很少，Muse 提出连接应用的运行不到 1%（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。同一研究称 Muse 可原生使用 Shop Pay，并与沃尔玛在推出智能体对智能体的沟通渠道（[B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})）。

推断：封堵理由集中在三点——不表明身份、持有用户凭证、绕开平台自己的广告和客户关系。前两点是浏览器路线本身的问题，签名、Poppy 和商家通道能部分解决；第三点是利益问题。亚马逊谈判卡在广告、嘉信只开放只读通道，说明技术手段消除不了这一层。

## 协议与商家通道：Poppy、Agent Gateway、智能体对智能体

**Poppy（Personal Agent Protocol）。** Sierra 10-06 宣布协议，伙伴有 Meta、Genesys、Instinct、Rocket、Shopify、Stripe、Walmart，基于 OAuth，支持网站、API（MCP/OpenAPI）、商家智能体三种路径（[Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})）。11-13 发布 1.0：商家在 `/.well-known/poppy.json` 说明接入方式，用户在商家页面经 OAuth 授权、智能体不接触密码，Muse 称自己是首个支持 Poppy 的个人智能体（[Poppy 协议 1.0 发布]({{< relref "/docs/muse/sources/official/2026-11-13-poppy-personal-agent-protocol" >}})）；Sierra 称 Poppy 已对所有 Muse 用户开启，Muse 访问每个网站时优先查找 Poppy，Shopify 自动为每家商店发布 Poppy 文件，设计伙伴超过 100 家（[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}})）。

落地核查显示协议与实际部署之间仍有距离：

- 11-14 核查 9 家 Shopify 店铺：poppy.json 内容相同、`protocol_version` 为 0.4，只授予以登录顾客身份准备结账一项权限，没有查订单、退货等（[Poppy 文件实地核查]({{< relref "/docs/industry/sources/community/2026-11-14-shopify-poppy-file-live-check" >}})）；
- 1.0 没有解决支付，UCP 是结账协议而不是支付方式；协议自家演示站点 11-15 返回 Not Found（[poppy.json 内容核查]({{< relref "/docs/muse/sources/community/2026-11-15-poppy-json-inside" >}})）；
- 截至 11-15，没有 Poppy 在 Muse 应用内的实证；Mercury、土耳其航空、Synchrony 三个首批案例的措辞强弱不一，Hertz、BYLT 都是「将能够」（[Poppy 1.0 落地核查]({{< relref "/docs/muse/sources/community/2026-11-14-poppy-first-sierra-ledger" >}})）。

社区作者认为 Poppy 的分量在分发——Muse 预装优先查找、Shopify 默认发布——而不在协议本身（[从智能体一侧读 Poppy 1.0]({{< relref "/docs/industry/sources/community/2026-11-20-muleai-poppy-from-agent-side" >}})）。

**沃尔玛 Agent Gateway。** 沃尔玛用 MCP 网关接 Muse，理由是浏览网站的智能体走为人设计的步骤「缓慢且容易出错」（[沃尔玛连接器与 Sparky 分工]({{< relref "/docs/muse/sources/community/2026-11-22-walmart-connector-sparky-cart" >}})）。截图显示的分工是：Muse 负责查商品、建购物车、下单，沃尔玛自家助手 Sparky 只回答问题、不改动任何东西（[沃尔玛连接器与 Sparky 分工]({{< relref "/docs/muse/sources/community/2026-11-22-walmart-connector-sparky-cart" >}})）；Retailgentic 实测称这是首个同时有买方智能体和卖方智能体的连接器，设置里有「agent budget」和「Allow Muse to shop」开关（[沃尔玛连接器初体验]({{< relref "/docs/muse/sources/community/2026-11-24-retailgentic-muse-walmart-first-look" >}})）。Agent Profile 让智能体购买单独显示、可设上限、拿不到卡信息（[沃尔玛网关购物核查]({{< relref "/docs/muse/sources/community/2026-11-23-muse-walmart-agent-gateway" >}})）。

**商家智能体直连。** Decagon 11-13 宣布 Hertz 试点，Muse 不打电话、不开网页，而是把请求发到 Hertz 的个人智能体专属通道，由 Hertz 的 Decagon 智能体按既有流程处理（[Hertz 接入 Muse]({{< relref "/docs/industry/sources/community/2026-11-13-hertz-decagon-gateway-muse" >}})）。另据社区资料，Muse 没有原生 A2A 客户端，对 Google AP2 也未公布支持（[智能体间互操作]({{< relref "/docs/muse/sources/community/2026-11-17-agent-to-agent-interop" >}})）。

推断：从浏览器代操作转向商家自建通道，商家拿回了开放哪些操作、怎么定价、要不要做身份验证的控制权，Muse 能做的事也因此取决于每家商家的意愿。沃尔玛接入时把 Sparky 放进流程、Shopify 只开放结账，都说明商家开放的是对自己有利的那部分。

## 医疗预约：经 MCP 的确定性接入

Zocdoc 12-03 的新闻稿是资料中第一份医疗领域的接入一手说明（[Zocdoc 医疗预约接入]({{< relref "/docs/muse/sources/community/2026-12-03-zocdoc-muse-appointment-booking" >}})）：Muse 直连 Zocdoc 的 MCP 服务器，用户描述需要什么就诊，Muse 比较已验证的医生和实时空档并代订；Zocdoc 直连医生的排班系统，每次预订都在医生日历上确认，已在 Zocdoc 上的医生自动开通，不需另做集成；对符合条件的保险公司，Zocdoc 还会核验保险、查剩余免赔额。Muse 由此加入 Zocdoc 的 Care Access Network，同一网络里还有 Gemini、Amazon Health AI、Instinct 等。

Zocdoc CEO Oliver Kharraz 在 The Verge 的 Decoder 访谈里解释了这条路线：保险资格、自付额、医生是否有空这类信息，Zocdoc 有 20 年积累的「确定性层」，不让 AI 去猜；9 月起指标开始变化，公司为此把智能体当作「第三类受众」来建设（[Zocdoc 与没有网站的世界]({{< relref "/docs/muse/sources/media/2026-12-03-decoder-zocdoc-world-without-websites" >}})）。主持人称亚马逊在把所有智能体挡在外面，Kharraz 说那应由亚马逊自己表态（[Zocdoc 与没有网站的世界]({{< relref "/docs/muse/sources/media/2026-12-03-decoder-zocdoc-world-without-websites" >}})）。

推断：Zocdoc 与 Duffel、沃尔玛 Agent Gateway 属同一类：由服务方提供结构化接口，并自己负责确认结果，而不是让智能体去操作网页。这与上文浏览器路线遭遇的封堵正好相反，适合预约、出票这类需要确定结果的事务。

## 小企业连接器：12-10 的七个商务工具

12-10 Meta 为 Muse for Small Business 宣布七个新的商务连接器：Adobe、Airtable、Gusto、Hootsuite、HubSpot、Xero、Zendesk。据 TechCrunch，Muse 此前已能连接 Shopify、Slack 等数十个商务应用，Meta 还将在符合条件的 Meta One 专业订阅中测试 Muse（[Muse 新增商业集成]({{< relref "/docs/muse/sources/media/2026-12-10-muse-adobe-hubspot-integrations" >}})）。

| 连接器 | 用途说明 | 上线状态（截至 12-11 的社区核对） |
| --- | --- | --- |
| Adobe | 批量调色商品照、在聊天里找模板再到 Express 精修、把发票合同转为可搜索 PDF；据 TechCrunch、Gadgets360 起步工具为 Express、Photoshop、Lightroom、Acrobat，Meta 官方页未点名这四个 | 美国先行，其他市场随后 |
| Airtable | 跟踪库存、管理项目、分析业务数据 | 官方页写「Soon, you can use Airtable」，无日期 |
| Gusto | 查询入职、政策、薪资 | 按当日上线呈现 |
| Hootsuite | 出帖点子、内容日历、最佳发布时间 | 按当日上线呈现 |
| HubSpot | 找洞察、整理客户数据、起草邮件、规划下一步 | 按当日上线呈现 |
| Xero | 管理发票、付款、待付账单 | 按当日上线呈现 |
| Zendesk | 查工单、起草回复 | 按当日上线呈现 |

表中状态与用途取自社区作者对 Meta 12-10 官方页和 Semafor 的逐项核对（[七连接器上线核查]({{< relref "/docs/muse/sources/community/2026-12-12-museexplained-business-connectors-check" >}})），Adobe 的示例出自 Adobe 自己的 12-10 博文（据 [七个企业连接器分析]({{< relref "/docs/muse/sources/community/2026-12-12-aihomebuilding-seven-connectors-meta-one" >}})）。同一核对称 Salesforce、Zoom 接入 Muse，以及 Muse 可调用 OpenAI、Anthropic 的 API，在它读到的 12-10 资料里都查不到出处（[七连接器上线核查]({{< relref "/docs/muse/sources/community/2026-12-12-museexplained-business-connectors-check" >}})）；其中 Zoom 一项并不成立：Meta 9-29 的小企业版发布稿就列有 Zoom（[Muse for Small Business]({{< relref "/docs/muse/sources/official/2026-09-29-muse-for-small-business" >}})），印度评测者 12 月也把 Zoom 列为可连接的应用（[印度实测]({{< relref "/docs/muse/sources/media/2026-12-22-india-review-free-press-journal" >}})）。另一位社区作者指出，各家对 Airtable 是否已上线说法不一，各连接器能写回业务系统多深（而不只是读取和起草）也没有人公布（[七个企业连接器分析]({{< relref "/docs/muse/sources/community/2026-12-12-aihomebuilding-seven-connectors-meta-one" >}})）。

同日的澳大利亚小企业版新闻稿列出 Xero、Adobe、Hootsuite、HubSpot、Gusto、Zendesk 六个新连接器，与已有的 Shopify、Canva 并列，没有 Airtable；店主可经 Meta Business Manager 一步连接 Instagram 专业账号、Facebook 主页和广告账户，新闻稿注明功能与连接器「varies by market and account」（[澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}})）。

Meta 9-29 推出小企业版时，已列出 Asana、Box、Canva、Dropbox、Figma、Granola、HighLevel、Intuit QuickBooks、Klaviyo、Lovable、Notion、Shopify、Slack、Stripe、Zoom（[Muse for Small Business]({{< relref "/docs/muse/sources/official/2026-09-29-muse-for-small-business" >}})）。比利时一家 AI 咨询机构 12-31 核对后提醒，欧盟的连接器覆盖没有按国家公布，企业要到自己的应用设置里确认（[Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})）。Asia Tech Times 比较灵光与 Muse 的目录，认为灵光围绕钱包和日常，Muse 围绕办公桌：「一个助手卖的是跑腿办事，另一个卖的是工作场所」（[灵光慢即是快分析]({{< relref "/docs/industry/sources/media/2026-12-31-asiatechtimes-lingguang-slow-is-fast" >}})，记者判断）。

推断：这个概括适用于 Muse 的全球目录和小企业版，不适用于各国的本地名单。巴西、韩国、印度的名单以购物、外卖、出行和健康服务为主。Muse 的目录更像两层：通用的办公与 Meta 自家应用各国共用，生活服务逐国谈。

推断：12-10 的七个商务连接器补上了薪资、社媒排期和客服工单等经营环节，也是 Meta 把 Muse 推向付费商务订阅的配套。七家中有六家的动作是查询、起草和整理，涉及付款的只有 Xero 的管理发票和付款，读写的实际边界要等实测。

## 资料缺口

- 官方连接器总数和目录页；各国可用清单；「逐步推出」的本地连接器实际上线日期（日本 Mercari、Ticket Pia，英国各合作方）。
- 巴西 25 家、印度 17 家连接器的实际开放进度；印度名单中哪些是账户直连、哪些是网站操作；Shop by Razorpay 的上线日期。
- Interests 连接器在哪些国家提供（官方只说「大多数地区」），欧盟是否适用。
- 以色列的本地伙伴（资料只有一条 12-17 的报道链接，没有正文）。
- 接入沃尔玛连接器后 Muse 的实际成单率（Deepwater 的测试早于该连接器）。
- 经 Commercetools 这类电商平台接入的商品目录（如 DXL）何时、是否开放 Muse 内结账；它与目录连接器、Poppy 是什么关系。
- 经沃尔玛、Gopuff、Loblaw 完成的订单，目前只有个别用户自述和黑五份额数据，没有成交额统计；AI Salon 那笔订单最终走的是哪条结账路径；沃尔玛网关「仅限受邀」与「11-24 起可购物」两种说法的关系。
- Poppy 在 Muse 应用内的实际行为；Shopify 何时把 poppy.json 升到 1.0、开放订单类权限；Mercury、土耳其航空、Hertz 的用户实测。
- 小企业连接器（QuickBooks、Stripe 等）的 OAuth 范围；自定义连接器的安全边界和凭证存放的官方说明。
- 亚马逊谈判的第二个独立来源；Meta 对亚马逊封堵和「不要搜索 Amazon」技能的正式回应。
- 达美对第三方智能体的现行政策原文；美联航运输合同 Rule 5.H、6.J.6 原文。
- 开发者平台的审核通过率、审核周期；12-10 所说 3,000 多份连接器提交中有多少已上线。
- 12 月新市场的本地连接器首日实际可用情况：欧盟没有官方伙伴名单，德国 9 家只是媒体线索；台湾、香港名单「陆续上线」的日期。
- 七个商务连接器写回业务系统的深度和逐项审批设置；Airtable 的上线日期；Adobe 在美国以外的开放时间。
- trivago、ALL Accor 在 Muse 内能否完成订房，还是交接回各自平台。
- Instacart 由 Muse 自行渲染的购物车是否已上线（12-06 社区称无确认日期，12-08 All Things Muse 称已实现）。
- OCBC、渣打对封堵范围的公开说明（目前只有《海峡时报》采访中的表态）；韩国 Coupang、Catchtable 的拦截是针对 Muse 还是所有自动访问。
- Facebook、Instagram、Threads 自动连接且不能在 Muse 内断开的 Meta 官方说明（新加坡三机构提示的附录只写了要到 Meta 账户中心断开）；权限全部拒绝后 Muse 仍能识别账号身份的机制。
- Shopify 后台目录访问、智能体结账两个开关与统一托管设置之间的关系；非 Shopify 商店能否在 Muse 内结账；Muse 店内结账在美国以外是否开放（香港作者称直接付款只限美国）。
- 台湾 11 家、香港 8 家本地伙伴在首日界面上的实际可见情况（两篇台湾实测只记下了 Google、Microsoft、Klook、OpenTable 等）。
- Muse Mail 拦截敏感内容的官方说明。

## 主要资料

官方

- [帮助：连接器]({{< relref "/docs/muse/sources/official/2026-09-08-help-connectors" >}})：连接方式、只读、自定义连接器不审查。
- [我们如何将安全构建进 Muse]({{< relref "/docs/muse/sources/official/2026-09-08-how-we-built-safety-into-muse" >}})：目录连接器的权限分离实现。
- [连接器指南（开发者）]({{< relref "/docs/muse/sources/official/2026-11-04-connector-guidelines" >}})：读/写/敏感写三档、审核流程、金融工具限制。
- [Poppy 协议 1.0 发布]({{< relref "/docs/muse/sources/official/2026-11-13-poppy-personal-agent-protocol" >}})：Poppy 1.0 的 Meta 一侧说明与首批案例。
- [Connect 2026 全部发布]({{< relref "/docs/muse/sources/official/2026-09-23-connect-2026-everything-announced" >}})、[日本上线]({{< relref "/docs/muse/sources/official/2026-10-23-japan-launch" >}})、[新加坡上线]({{< relref "/docs/muse/sources/official/2026-10-27-singapore-launch" >}})、[Muse 上线澳大利亚]({{< relref "/docs/muse/sources/official/2026-11-17-muse-available-australia" >}})、[Muse 登陆英国]({{< relref "/docs/muse/sources/official/2026-11-24-introducing-muse-in-the-uk" >}})、[Loblaw 接入 Muse]({{< relref "/docs/muse/sources/official/2026-11-18-loblaw-first-canadian-retail-partner" >}})：Connect 与各国上线的连接器名单。
- [Muse 进入欧盟]({{< relref "/docs/muse/sources/official/2026-12-07-muse-eu-launch" >}})、[Muse 韩国上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-korea-launch" >}})、[Muse 新西兰上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-new-zealand-launch" >}})：欧盟、韩国、新西兰上线稿与本地伙伴。
- [澳洲小企业版上线]({{< relref "/docs/muse/sources/official/2026-12-10-muse-small-business-australia" >}})：澳大利亚小企业版与商务连接器。
- [酒店比价接入 Muse]({{< relref "/docs/muse/sources/official/2026-12-07-trivago-muse-hotel-comparison" >}})、[ALL Accor接入Muse]({{< relref "/docs/muse/sources/official/2026-12-07-accor-all-accor-muse" >}})、[Polestar 接入 Muse]({{< relref "/docs/muse/sources/official/2026-12-11-polestar-muse-connector" >}})：trivago、雅高、Polestar 的合作方新闻稿。

媒体

- [GeekWire：亚马逊屏蔽 Muse]({{< relref "/docs/muse/sources/media/2026-09-20-geekwire-amazon-blocks-muse" >}})、[GeekWire：谁拥有顾客关系]({{< relref "/docs/muse/sources/media/2026-09-22-geekwire-who-owns-customer-relationship" >}})、[Muse 默认绕开亚马逊]({{< relref "/docs/muse/sources/media/2026-11-17-do-not-search-amazon" >}})、[亚马逊或解除 Muse 封锁]({{< relref "/docs/muse/sources/media/2026-11-25-techcrunch-amazon-muse-blockade-talks" >}})：亚马逊封堵的理由、Muse 的绕行与谈判。
- [Bloomberg：嘉信理财拦截 Muse]({{< relref "/docs/muse/sources/media/2026-10-16-bloomberg-schwab-blocks-muse" >}})、[加拿大银行封堵智能体]({{< relref "/docs/muse/sources/media/2026-11-02-canada-banks-block-agents" >}})：嘉信与加拿大银行的封堵。
- [CNBC：购物订单被取消]({{< relref "/docs/muse/sources/media/2026-11-28-allthingsmuse-muse-shopping-order-canceled-cnbc" >}})：AutoZone 订单被取消、各零售商的智能体规则。
- [eBay 限制第三方智能体]({{< relref "/docs/muse/sources/media/2026-11-10-ebay-blocks-third-party-ai-agents" >}})、[RealReal 收紧防御]({{< relref "/docs/muse/sources/media/2026-10-30-realreal-tightens-bot-defenses" >}})：eBay、The RealReal 的限制。
- [Muse 自绘购物车]({{< relref "/docs/muse/sources/media/2026-11-04-muse-instacart-shopping-cart" >}})、[Expedia 接入 Muse]({{< relref "/docs/muse/sources/media/2026-11-09-skift-expedia-live-on-muse" >}})、[Muse 接入 Gopuff]({{< relref "/docs/muse/sources/media/2026-11-24-muse-gopuff-grocery-delivery" >}})、[沃尔玛与 Muse 的规矩]({{< relref "/docs/muse/sources/media/2026-11-24-walmart-muse-shop-on-its-terms" >}})：Instacart、Expedia、Gopuff、沃尔玛的集成深度。
- [Chrome 扩展正式宣布]({{< relref "/docs/muse/sources/media/2026-11-20-muse-chrome-extension-official-announcement" >}})：Chrome 扩展。
- [TechCrunch：Connect 上的 Muse]({{< relref "/docs/muse/sources/media/2026-09-23-techcrunch-everything-new-muse" >}})、[ShopBack 接入 Muse 专访]({{< relref "/docs/muse/sources/media/2026-11-11-shopback-justin-lee-why-let-muse-in" >}})：开发者申请数与合作方视角。
- [DXL 目录接入 Muse]({{< relref "/docs/muse/sources/media/2026-12-03-destination-xl-muse-catalog" >}})：DXL 经 Commercetools 接入商品目录，仅限美国商品发现。
- [Muse 新增商业集成]({{< relref "/docs/muse/sources/media/2026-12-10-muse-adobe-hubspot-integrations" >}})：12-10 七个商务连接器。
- [Muse 海湾六国上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-launch-arab-news" >}})、[海湾与挪威上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-gulf-norway-launch" >}})、[Muse 四地同日上线]({{< relref "/docs/muse/sources/media/2026-12-10-muse-korea-taiwan-hongkong-nz" >}})：海湾、挪威、台湾、香港的本地伙伴；3,000 多份连接器提交。
- [Muse 韩国两日实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-korea-hands-on-asiae" >}})、[韩国实测有波折]({{< relref "/docs/muse/sources/media/2026-12-10-muse-korea-gadget-review" >}})：韩国本地平台的拦截。
- [Muse 台湾上线实测]({{< relref "/docs/muse/sources/media/2026-12-10-muse-taiwan-launch-test" >}})：Gmail 连接器的默认权限。
- [DoorDash 接入 Muse]({{< relref "/docs/muse/sources/media/2026-12-08-doordash-muse-connector" >}})、[Eight Sleep 连接器]({{< relref "/docs/muse/sources/media/2026-12-11-eight-sleep-connector" >}})：DoorDash、Eight Sleep 连接器。
- [Adweek：Muse 增长停滞]({{< relref "/docs/muse/sources/media/2026-12-11-adweek-muse-growth-stalled" >}})：Human Security 数据称 Muse 占网页智能体结账的大头。
- [Bloomberg五款一月实测]({{< relref "/docs/industry/sources/media/2026-12-09-bloomberg-agents-mainstream-pick" >}})：Bloomberg 横评的插件数与 Meta 自家平台优势。

社区

- [56 个连接器普查]({{< relref "/docs/muse/sources/community/2026-10-17-muse-connector-census" >}})、[连接器新增 29 件]({{< relref "/docs/muse/sources/community/2026-11-22-emma-connectors-29-added" >}})：连接器普查与目录新增的实测数。
- [Muse 黑五购物指南]({{< relref "/docs/muse/sources/community/2026-11-13-muse-black-friday-shopping" >}})、[黑五购物核查]({{< relref "/docs/muse/sources/community/2026-11-27-museexplained-black-friday-purchase-check" >}})：宣布与可用、成交之间的核查。
- [AI Salon：遛狗时买打印机]({{< relref "/docs/muse/sources/community/2026-11-27-thesalon-muse-walmart-black-friday" >}})：沃尔玛下单的一手自述，浏览器结账与 ShopPay 两条路径的切换。
- [机票与酒店两种通道]({{< relref "/docs/muse/sources/community/2026-11-30-muse-trip-two-pipes-flight-hotel" >}})：机票与酒店两条通道。
- [Close 接入 Muse]({{< relref "/docs/muse/sources/community/2026-12-01-close-for-muse" >}})、[巴西上线解读]({{< relref "/docs/muse/sources/community/2026-12-04-muse-brazil-launch" >}})：Close 连接器；巴西本地连接器解读。
- [B2A 经济：智能体购物]({{< relref "/docs/industry/sources/community/2026-11-23-b2a-economy-how-agents-buy" >}})：a16z 的智能体购物测试，Muse 的检索顺序。
- [Alpha Flow：全球 PA 盘点]({{< relref "/docs/industry/sources/community/2026-12-05-global-personal-agent-review-2026" >}})：游客结账与强制登录的差别；亚马逊诉 Perplexity 案的进展。
- [Zocdoc 医疗预约接入]({{< relref "/docs/muse/sources/community/2026-12-03-zocdoc-muse-appointment-booking" >}})、[Zocdoc 与没有网站的世界]({{< relref "/docs/muse/sources/media/2026-12-03-decoder-zocdoc-world-without-websites" >}})：Zocdoc 经 MCP 接入，Zocdoc CEO 谈为智能体建设。
- [Spotify 接入 Muse]({{< relref "/docs/muse/sources/community/2026-09-23-spotify-muse-integration" >}})：Spotify 接入。
- [Muse 上线巴西]({{< relref "/docs/muse/sources/official/2026-12-03-muse-brazil-launch" >}})：巴西上线稿与 25 家连接器。
- [黑五考验与零售商]({{< relref "/docs/muse/sources/media/2026-11-29-forbes-muse-black-friday-retailer-approval" >}})、[路透：节日购物实测]({{< relref "/docs/muse/sources/media/2026-11-30-reuters-holiday-gift-shopping-test" >}})：Forbes 黑五零售商划线；路透社节日购物实测。
- [沃尔玛连接器与 Sparky 分工]({{< relref "/docs/muse/sources/community/2026-11-22-walmart-connector-sparky-cart" >}})、[沃尔玛网关购物核查]({{< relref "/docs/muse/sources/community/2026-11-23-muse-walmart-agent-gateway" >}})、[沃尔玛连接器初体验]({{< relref "/docs/muse/sources/community/2026-11-24-retailgentic-muse-walmart-first-look" >}})：沃尔玛连接器的分工与首次实测。
- [美联航禁智能体订票]({{< relref "/docs/muse/sources/community/2026-11-13-united-bans-agent-booking" >}})：美联航合同条款。
- [Poppy 1.0 落地核查]({{< relref "/docs/muse/sources/community/2026-11-14-poppy-first-sierra-ledger" >}})、[poppy.json 内容核查]({{< relref "/docs/muse/sources/community/2026-11-15-poppy-json-inside" >}})、[Poppy 文件实地核查]({{< relref "/docs/industry/sources/community/2026-11-14-shopify-poppy-file-live-check" >}})、[从智能体一侧读 Poppy 1.0]({{< relref "/docs/industry/sources/community/2026-11-20-muleai-poppy-from-agent-side" >}})：Poppy 落地核查与解读。
- [Muse 沙箱剖析]({{< relref "/docs/muse/sources/community/2026-09-01-adwankar-whats-in-a-muse" >}})、[Muse 内部架构剖析]({{< relref "/docs/muse/sources/community/2026-11-20-nebusec-inside-meta-muse" >}})：工具实现与凭证代换。
- [七连接器上线核查]({{< relref "/docs/muse/sources/community/2026-12-12-museexplained-business-connectors-check" >}})、[七个企业连接器分析]({{< relref "/docs/muse/sources/community/2026-12-12-aihomebuilding-seven-connectors-meta-one" >}})：七个商务连接器的上线状态核对与写回深度缺口。
- [Muse 买菜四路径]({{< relref "/docs/muse/sources/community/2026-12-06-muse-grocery-run-four-paths" >}})：四条买菜路径与 Instacart 的不可用功能。
- [Muse 订位两条路]({{< relref "/docs/muse/sources/community/2026-12-07-muse-books-table-opentable-phone" >}})：OpenTable 连接器与 SeatSwiper 自定义连接器。
- [海峡时报：OCBC 封堵智能体]({{< relref "/docs/muse/sources/media/2026-12-06-straits-times-ocbc-blocks-ai-agents" >}})、[新加坡银行封堵 Muse]({{< relref "/docs/muse/sources/community/2026-12-07-muse-singapore-banks-block-ocbc" >}})：新加坡银行封堵的原报道与社区整理。
- [日本实测 Muse 购物代行]({{< relref "/docs/muse/sources/community/2026-12-05-muse-shopping-test-jp" >}})：日本实测 Amazon.co.jp 被拒。
- [欧盟上线无国家名单]({{< relref "/docs/muse/sources/community/2026-12-08-muse-eu-no-country-list-no-euro-prices" >}})、[Muse 登陆新西兰]({{< relref "/docs/muse/sources/community/2026-12-10-muse-new-zealand" >}})：欧盟、新西兰名单与首日可见的差距。
- [AI 参加外部服务的安全规则]({{< relref "/docs/muse/sources/community/2026-12-10-muse-external-service-safety" >}})：自定义连接器的 OAuth 范围与按操作权限。
- [Muse 的两个浏览器]({{< relref "/docs/muse/sources/community/2026-11-25-muse-two-browsers" >}})：Chrome 扩展与 Poppy 的对照。
- [Poppy 协议发布]({{< relref "/docs/industry/sources/community/2026-10-06-introducing-personal-agent-protocol" >}})、[Poppy 1.0 发布]({{< relref "/docs/industry/sources/community/2026-11-13-releasing-personal-agent-protocol-1-0" >}})、[Hertz 接入 Muse]({{< relref "/docs/industry/sources/community/2026-11-13-hertz-decagon-gateway-muse" >}})：Sierra 与 Decagon 的协议、试点公告。

实测

- [我的实测：VM 探索]({{< relref "/docs/muse/sources/exploration/2026-10-12-muse-vm-exploration" >}})：连接器与 MCP 的关系、Gmail 分项授权。

12 月 13 日收集

- [Coding.Catz 台湾八项实测]({{< relref "/docs/muse/sources/community/2026-12-12-codingcatz-muse-taiwan-test" >}})：Meta 自家连接器自动连接、无断开按钮，46 项权限全拒的效果；台湾 11 家本地服务。
- [香港10個設定手冊]({{< relref "/docs/muse/sources/community/2026-12-12-ihchk-hong-kong-settings-guide" >}})：逐项权限、核可记录、两边授权清单对照、Muse Mail 的用法。
- [台灣完整實測12件事]({{< relref "/docs/muse/sources/community/2026-12-12-allenusesai-taiwan-full-test" >}})：台湾首日的连接器清单与排定任务的权限页。
- [Muse 九件事实测]({{< relref "/docs/industry/sources/community/2026-12-12-gyomu-muse-nine-errands" >}})：日本账号的连接器一览、Google 安全通知、乐天购物车、Amazon 错误页。
- [Nile：三款购物实测]({{< relref "/docs/industry/sources/community/2026-12-08-nile-shopping-agents-test" >}})：Shopify 通道的商家一侧（渠道、GA4、开关）、亚马逊拦截。
- [Tech Audit：欧洲四日实测]({{< relref "/docs/muse/sources/community/2026-12-12-tech-audit-muse-europe-test" >}})：欧盟的零售商封堵与 Vinted 购物车。
- [四款助理与 PA Cafe]({{< relref "/docs/industry/sources/community/2026-12-13-ginseng-four-assistants-pacafe" >}})、[IAB NZ：Muse 新西兰登顶]({{< relref "/docs/muse/sources/media/2026-12-14-iab-nz-muse-app-store" >}})：Meta 连接器说明的转述；新西兰连接器名单与后续品牌。
- [note：Muse 副业运营日志]({{< relref "/docs/muse/sources/community/2026-12-13-note-muse-side-business-log" >}})：Threads 的 429 限制。

12 月 15 日补充

- [新加坡三机构提示原文]({{< relref "/docs/industry/sources/media/2026-11-06-csa-govtech-imda-personal-ai-agents-advisory" >}})：新加坡 CSA、GovTech、IMDA 联合提示附录 B 的 Muse 演示（Meta 账户自动连接、批准选项、网页访问默认值、以活动日志为准）。
- [海峡时报：新加坡三机构提示]({{< relref "/docs/industry/sources/media/2026-11-06-straits-times-singapore-agent-advisory" >}})：提示发布的背景（Muse 新加坡上线后）与五步建议的媒体概述。

12 月 31 日收集

- [印度上线]({{< relref "/docs/muse/sources/official/2026-12-16-india-launch" >}})、[印度实测]({{< relref "/docs/muse/sources/media/2026-12-22-india-review-free-press-journal" >}})：印度上线的本地连接器名单与一周后的实测。
- [Interests 连接器]({{< relref "/docs/muse/sources/official/2026-12-18-interests-connector" >}})：Interests 连接器的运作方式与管理办法。
- [构建 Muse Network]({{< relref "/docs/muse/sources/official/2026-12-21-how-we-built-muse-network" >}})：Muse Network 的对话智能体须重新请求连接器授权。
- [Muse for Small Business]({{< relref "/docs/muse/sources/official/2026-09-29-muse-for-small-business" >}})：小企业版首批工具名单（含 Zoom）。
- [灵光慢即是快分析]({{< relref "/docs/industry/sources/media/2026-12-31-asiatechtimes-lingguang-slow-is-fast" >}})：连接器数量的追踪口径、与灵光目录的对照、亚马逊谈判现状。
- [Deepwater 六款基准]({{< relref "/docs/industry/sources/community/2026-12-17-deepwater-agent-benchmark" >}})：9 次真实下单的结果，亚马逊、Target、沃尔玛的拦截。
- [Fast Frigate 三个月日用]({{< relref "/docs/muse/sources/community/2026-12-29-fast-frigate-three-months" >}})：自建连接的工夫与可见范围的限制。
- [三智能体 Slack 一个月]({{< relref "/docs/industry/sources/community/2026-12-23-softbank-three-agents-slack" >}})：标准 Slack 连接以用户名义发帖。
- [Grok Bot vs Muse 实测]({{< relref "/docs/industry/sources/community/2026-12-30-grok-bot-vs-muse-tested" >}})：自定义连接器接通第三方数据服务（厂商自测）。
- [Aiprotivity 一周实测]({{< relref "/docs/muse/sources/community/2026-12-30-aiprotivity-muse-review" >}})：葡萄牙经 TheFork 订位成功。
- [Ai Klaar 欧洲隐私核查]({{< relref "/docs/muse/sources/community/2026-12-31-aiklaar-muse-europe" >}})：欧盟连接器覆盖与 Interests 适用范围的核查。
- [Signal 消息集体诉讼]({{< relref "/docs/muse/sources/media/2026-12-22-signal-class-action" >}})：指控 Muse 绕开连接器授权的集体诉讼。
- [Chrome 扩展达 200 万用户]({{< relref "/docs/muse/sources/media/2026-12-30-muse-chrome-extension-2-million-users" >}})：Chrome 扩展的商店用户数。
