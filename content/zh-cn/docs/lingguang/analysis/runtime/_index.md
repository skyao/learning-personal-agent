---
title: "蚂蚁灵光：运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  灵光 2.0 的任务在「独立的云端实例」上运行，关掉 App 后继续执行。晚点聊节目附录澄清：「独立云主机」强调任务与数据隔离，不等于每人独占一台物理服务器，底层按资源池调度。调度层是团队推倒开源方案后自研的 Agent Runtime，以「事项」（内部称 THREAD）为基本单元。手机本机的短信、闹钟、相册等能力也纳入执行。规格、并发与额度仍未公布。
---

## 概要

- 官方称灵光 2.0「运行在独立的云端实例上」，单次对话结束后任务仍可继续。媒体与评测者普遍称之为 24 小时运行的「独立云主机」；产品经理寺二的说法是给 Agent「配了一台 24 小时工作的电脑」。
- 晚点聊节目附录澄清，「独立云主机」主要强调不同用户的任务与数据相互隔离，「并不意味着每位用户独占一台物理服务器」，底层资源可按资源池调度。CTO 林怿也说，用户感到「始终在线」不代表后台一直运行，可以在合适时机唤醒、削峰填谷。
- 调度层是自研的 Agent Runtime：据 21世纪经济报道，团队最初想基于开源架构做，一两个月后发现桌面端「操纵一台电脑」的逻辑搬到移动端不可行，推倒重来。交互的基本单元从「对话」改为「事项」，内部叫 THREAD，一件事一个线程，状态持续保留。
- 执行不只在云端：读短信、设闹钟、改壁纸和备忘录等走手机本机能力，11-20 起通过快捷指令扩展系统操作；实测中闹钟只能设单次，调整与删除要跳回系统页面。
- 云端浏览器在国内电商面前受限（淘宝购物车被风控拦截）；林怿称硬用 Browser Use 进入不愿开放的平台「就变成对抗」。
- 截至 2026-12-03 的资料，仍没有规格、休眠回收、并发、超时与额度的说明，也没有用户观看或接管云端环境的说明。

## 每个用户一台云端主机

官方发布稿称，灵光 2.0 的主动发现与持续跟进依靠跨会话记忆、长程任务调度和工具调用的升级，并「运行在独立的云端实例上」，对话结束后任务仍可继续（[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})）。财经网与 AI故事计划转述官方宣传时写作「独立云主机」（[财经网]({{< relref "/docs/industry/sources/media/2026-11-06-caijingwang-transaction-management" >}})、[AI故事计划：二线厂]({{< relref "/docs/industry/sources/media/2026-11-05-aigushijihua-second-tier-personal-agent" >}})）。新眸称这台云主机「24 小时运行」，在它之上叠加跨会话记忆、长程任务调度、工具连接三层能力（[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})）。

智东西写到，产品「还提供独立电脑和浏览器」，可以通过网页操作处理任务；任务跑在云端，不会因为关掉应用停止，独立主机也为执行提供干净的环境（[智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})）。光子星球实测时退出 App，任务在后台执行，完成后在通知栏提醒；灵光自己说明价格监控会「自动生成一个事件，在云端环境中持续运行」（[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})）。小朱的截图里，灵光自述有「独立云主机机制」，每个用户有专属的云端运行环境（[小朱]({{< relref "/docs/lingguang/sources/community/2026-11-04-aizxiaozhu-lingguang-domestic" >}})），这是产品的自我描述，不是官方文档。

晚点聊 190 期节目页附录对「独立云主机」的解释是：主要强调不同用户的任务与数据相互隔离，「并不意味着每位用户独占一台物理服务器」，底层计算资源仍可以采用资源池方式调度（[晚点聊：蔡伟]({{< relref "/docs/lingguang/sources/media/2026-11-23-latetalk-190-caiwei" >}})）。附录由节目编辑撰写。中国テック番犬的日文稿称灵光为每位用户的智能体分配了云上的独立虚拟机（[中国テック番犬]({{< relref "/docs/lingguang/sources/media/2026-11-17-ant-lingguang-2-delegation-3-day-retention" >}})），该文的核心事实转述自晚点等中文报道，与附录的说法应以附录为准。产品经理寺二的说法是团队「给 Agent 配了一台 24 小时工作的电脑」，在云端虚拟机和沙盒中持续工作（[晚点：托管量]({{< relref "/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric" >}})）。

小象AI 认为整个架构以云端为中心，手机和电脑上只是「非常薄的 App 和 Web 界面」，好处是记忆连续、长程任务不受个人电脑开关机影响（[小象AI]({{< relref "/docs/lingguang/sources/community/2026-10-28-xiaoxiang-lingguang-2-hands-on" >}})）。

## 自研 Agent Runtime：以「事项」为单元

21世纪经济报道援引灵光负责人蔡伟：团队春节到 4 月反复论证 Personal Agent 是否值得成为独立产品形态，最终把交互主轴从「对话」改为「事项」，「灵光内部把这个基本单元叫做 THREAD」，一件事一个线程，状态持续保留、进度更新、有变化时主动通知。调度系统起初想基于开源架构做，一两个月后发现行不通：桌面端 Agent 的逻辑是「操纵一台电脑」，搬到移动端扩展性和可控性不够，于是推倒重来，「自研整套 Agent Runtime 调度系统」，解决何时调工具、什么条件触发任务、异常怎么处理（[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})）。晚点聊节目附录把 Agent Runtime 解释为「智能体的运行与调度层」（[晚点聊：蔡伟]({{< relref "/docs/lingguang/sources/media/2026-11-23-latetalk-190-caiwei" >}})）。

晚点的报道引产品经理寺二：团队三、四月探索时把交互单元从一问一答重新定义为参考 thread 概念的「一项事务」；2.0 的交互分三层，单次 Query、执行完即结束的单次任务、可持续事务（如「每天下午两点点一杯咖啡」「持续关注机票价格变动」）；初期场景聚焦「条件监控」和「定时任务」（[晚点：托管量]({{< relref "/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric" >}})）。蔡伟的灵感之一是 Claude Code：他让 Claude Code 盯股票波动，「超过阈值就发微信提醒」，结果真的推送了过来（[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})）。

CTO 林怿在硅谷101 访谈中强调 harness（智能体运行框架）一层：模型是概率模型，不能保证百分之百正确，「必须由工程手段兜底」（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。

## 手机本机能力

灵光的部分操作走手机本机而非云端：

- 读短信：光锥智能实测中，灵光在本机短信箱里连续读取 3 次才找到运营商回复；发短信要在对话框里多确认一轮（[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})）。
- 闹钟：霞光AI实验室实测，灵光思考约 12 秒后弹出确认提示，只设了单次闹钟；调整、关闭、删除、设重复闹钟都只能跳到手机闹钟页面由用户收尾（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）。
- 系统服务：可授权的系统服务包括日历、位置、闹钟、短信、通讯录（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）；21世纪经济报道实测时 App 内列有 11 项系统服务（[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})）。
- 11-20 新增相册连接，并「通过快捷指令支持修改壁纸、备忘录等系统操作」（[雷峰网：54 项]({{< relref "/docs/lingguang/sources/media/2026-11-20-leiphone-seven-connectors" >}})）。

推断：灵光是「云端调度 + 手机本机执行」的混合结构。长期盯梢跑在云端，涉及本机数据和系统设置的动作在手机上、由用户确认后完成。这与 Muse、Dots 等以云端虚拟机为主的产品不同；资料没有说明手机离线或关机时依赖本机的任务如何处理。

## 内测作者看到的 Linux 云电脑

特工宇宙在正式发布前两周的内测中称，灵光给每个用户分配一台 24 小时在线的独立 Linux 云电脑，有自己的浏览器，可以自行安装工具（[特工宇宙：内测]({{< relref "/docs/lingguang/sources/community/2026-10-13-tegongyuzhou-beta-hands-on" >}})）。作者的两个实测：

- 让云电脑里的浏览器打开作者自建的网页输入框，经 Claude Code 控制作者自己的电脑，一句话取回文件、调用电脑上的 Agent，任务「只跑了三分钟」。
- 让灵光在云电脑里下载 Claude Code 作为执行任务的子代理，顺手写出一个计算器小程序。奈势AI 转述了同一做法，未注出处（[奈势AI]({{< relref "/docs/industry/sources/community/2026-10-15-naishi-what-can-it-do" >}})）。

作者自述文章「更多是从内测体验和观察所做的理解与推测」，正式发布稿只写「独立云端实例」，所以「Linux」「完整机器」等细节应视为单个用户的观察。正式版中也有旁证：AI沃茨让灵光安装飞猪 Skill 时 GitHub 一直超时，灵光自己改为手动安装并把 Key 写进配置（[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})），说明环境内可以装 Skill 和命令行工具。

## 云端浏览器进不了淘宝

极客公园让灵光查看淘宝购物车，灵光只能在云端打开淘宝网页版，要求用户扫码、提交短信验证码登录，之后购物车被淘宝的反爬风控拦截，一直加载不出；同一任务千问可以直接列出购物车（[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。文章的解释是：美国电商分散，Muse 能用云端浏览器直接访问店铺；中国消费集中在少数超级 App 内部，网页这条路走不通。

推断：从这个例子看，灵光的云端浏览器是兜底手段，主路径是支付宝内置能力和官方连接器；在没有开放接口的国内平台上，「有一台云电脑」并不等于能办事。
林怿把这个问题归结为利益而不只是技术：对方不让用时硬用 Browser Use 进去「就变成对抗」（他以亚马逊为例）；对愿意开放但没有技术能力的小商家，Browser Use 是好方式（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。

## 成本与限制

官方没有公布单用户的算力额度、任务并发数或超时规则。

林怿称，用户感受到「始终在线」不代表后台必须一直运行，可以在合适时机唤醒；让 Personal Agent 24 小时运行难在成本和增量价值而不在技术，「空跑」没有增量；后台任务可以调度，避开高峰「削峰填谷」，更高效地使用推理硬件（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。晚点聊节目的时间轴列有「常驻 Agent 一定很贵吗？云主机方案的实际成本」一节，但资料页只有标题，没有内容（[晚点聊：蔡伟]({{< relref "/docs/lingguang/sources/media/2026-11-23-latetalk-190-caiwei" >}})）。

外部估算：21世纪经济报道引巴克莱，海外常驻型 Agent 单用户月成本约 4 美元（[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})）；Z Finance 设想一个重度用户挂上十个「每两小时查一次」的任务，云端每天要执行上百次检索与推理（[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})）。两者都不是灵光的数据，详见[商业与规模]({{< relref "/docs/lingguang/analysis/business" >}})。

## 资料缺口

- 云端实例的规格、操作系统、持久化方式；资源池调度下休眠与唤醒的规则。
- 用户能否查看云端浏览器的操作过程、能否接管登录。
- 每个用户的并发上限、单任务时长上限、每日额度。
- 手机离线时依赖本机能力的任务如何处理；快捷指令能覆盖哪些系统操作。
- 晚点聊 190 期中「框架的弯路」「云主机方案的实际成本」两节的正文。

## 主要资料

- 官方：[官方发布]({{< relref "/docs/lingguang/sources/official/2026-10-27-ant-group-lingguang-2-0" >}})，「独立的云端实例」的唯一官方出处。
- 媒体：[新眸]({{< relref "/docs/lingguang/sources/media/2026-10-27-xinmou-lingguang-china-solution" >}})、[智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})，独立云主机与浏览器；[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})，后台执行与通知；[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})，云端浏览器访问淘宝失败。
- 社区：[特工宇宙：内测]({{< relref "/docs/lingguang/sources/community/2026-10-13-tegongyuzhou-beta-hands-on" >}})，Linux 云电脑与 Claude Code 子代理；[AI沃茨：15 个 App]({{< relref "/docs/lingguang/sources/community/2026-10-27-kaerdeaiwozi-lingguang-15-apps" >}})，环境内安装 Skill；[Z Finance]({{< relref "/docs/lingguang/sources/community/2026-11-01-zfinance-lingguang-2-vs-muse" >}})，成本推演；[小象AI]({{< relref "/docs/lingguang/sources/community/2026-10-28-xiaoxiang-lingguang-2-hands-on" >}})，云端为中心的架构判断。
- 新增（2026-12-04）：[晚点聊：蔡伟]({{< relref "/docs/lingguang/sources/media/2026-11-23-latetalk-190-caiwei" >}})，「独立云主机」不等于独占物理服务器、Agent Runtime 释义；[21世纪经济报道]({{< relref "/docs/lingguang/sources/media/2026-12-02-21jingji-lingguang-vs-muse" >}})，自研 Agent Runtime 与 THREAD；[晚点：托管量]({{< relref "/docs/lingguang/sources/media/2026-11-13-latepost-tuoguanliang-metric" >}})，交互三层与 24 小时电脑；[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})，harness、唤醒与削峰填谷、Browser Use 的对抗；[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})，短信与闹钟的本机执行；[雷峰网：54 项]({{< relref "/docs/lingguang/sources/media/2026-11-20-leiphone-seven-connectors" >}})，快捷指令系统操作；[中国テック番犬]({{< relref "/docs/lingguang/sources/media/2026-11-17-ant-lingguang-2-delegation-3-day-retention" >}})，独立虚拟机的转述。
