---
title: "WorkBuddy：运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2026-12-13
sourcesUntil: 2026-12-12
description: >
  WorkBuddy 主要在用户自己的电脑上执行任务，手机和即时通讯软件只负责下指令和审批；电脑休眠或离线，远程任务就中断。11 月起有了第二个运行位置「云电脑」（BETA），但能力少于本机，规格与额度未公开；同月电脑操控（Computer Use）进入公测。12 月的 5.13.0（灰度中）让云端任务可以选分组，并修复长任务调用超过 60 秒必定失败等问题。
---

## 概要

- WorkBuddy 是 macOS 和 Windows 桌面客户端。经手机或即时通讯软件发起的任务也在用户电脑上执行，文件、命令行、已登录的网站、插件和 MCP 都来自本机。
- 前提是电脑在线：电脑休眠、断网或关闭客户端时，远程访问中断。官方给的办法是开启锁屏运行，或准备一台专属常开的主机。社区实测的设置是「允许锁屏运行」「运行时防止系统休眠」两个开关加「设备连接」里的远程连接。
- 12-08 版助理接入指南在页首推荐用移动端 App 下达任务，App 有「云端工作」和「连接电脑」两种模式，不需要创建机器人或配置凭证；即时通讯渠道仍可用。
- 本机执行受沙箱约束：默认以工作空间为边界，命令优先在沙箱中运行，可以按路径、命令前缀、域名配置允许、询问、拒绝三种规则。
- 云端是补充：任务可以选「云电脑」（BETA）或「这台电脑」两个运行位置。截至 2026-11-23 的帮助页，云电脑任务固定进默认空间，产物存在云端，专家团、依赖本地环境的套件技能、仅本地可用的连接器都用不了；规格、额度、时长限制仍未公开。5.13.0（12-09，灰度中）新增「云端任务创建时选择分组」，而已收的帮助页（12-03 版）仍写「没有分组选择入口」。
- 5.13.0 的修复集中在长时间和云端执行：长任务调用超过 60 秒必定失败、云电脑会话未知错误、云任务网络波动断连后卡在思考中、云端任务创建失败。
- 2026-11-20 起电脑操控（Computer Use）公测，macOS 与 Windows 均可，模型识别界面后点击、输入、滚动，不需要目标软件开放接口。社区实测显示它以技能形式运行，每一步截图、由视觉模型给出下一个动作再执行，能在后台操作微信等桌面软件，但慢；Windows 上可以在独立虚拟桌面里运行。
- 第三方普遍据此把 WorkBuddy 归为「桌面端 Agent」，与有自己云端电脑的 Personal Agent 区分开。12-10 的一篇千问办公分析把三家国内办公 Agent 按执行位置区分：WorkBuddy 以桌面执行为主、移动端做接续，豆包工作用云电脑跑长任务，千问办公把云端作为默认执行层。

## 任务在用户自己的电脑上执行

2026-03-04 的 4.5.0 正式版就是一款支持 macOS 与 Windows 的桌面助手，能读写文件、执行终端命令（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。帮助中心把「在获得授权后读取和处理本地文件」列为核心能力（[帮助：简介]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-overview" >}})）。运行依赖逐步补齐：4.6.3 起自动检测并安装缺失的 Python、Node.js；4.22.4 起为 CLI 类连接器按需托管 Node.js 运行时，5.3.11 补上 Python 类连接器运行时；4.22.4 加入实验性的 computer-use 工具，仅限 macOS；5.4.0（08-20）加入 Worktree 任务、Git 分支切换和后台命令面板（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

远程使用时分工很明确。接入指南写明，手机微信「仅发送指令、批准操作和后续消息」，项目文件、Shell 命令、已登录的网站与云服务凭证、插件、MCP、浏览器扩展、Computer Use 都来自电脑（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。助理（远程任务）与普通任务的环境不同：12-08 版助理页写明，助理使用专属工作目录和统一的远程任务会话，「保留完整对话历史，暂不支持清空」；普通任务可以自由指定工作目录、创建多个独立任务（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）。接入前提是电脑保持开机、WorkBuddy 处于运行状态，电脑和手机网络正常（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）。12-08 版接入指南在页首新增「推荐使用移动端 App」：App 用文字、语音、图片、文件下达任务，支持「云端工作」和「连接电脑」两种执行模式，登录同一账号即可，不需要创建机器人或配置应用凭证（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。

两篇实测描述了本机执行的样子。天工开智让它整理 40 个文件，它先把原文件夹整体备份，再建目录、移动、改名，完成后自行核对，40/40 通过（[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})）。程序员鱼皮把绑定本地文件夹比作「给 AI 划定一张办公桌」，称默认预装办公四件套、浏览器自动化等 10 个核心技能，其中 agent-browser 和 playwright-cli 用于浏览器自动化（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。

## 电脑离线即中断：锁屏运行与专属主机

官方对这个限制的说法很直接：电脑休眠、断网或关闭 WorkBuddy 时，「远程访问将暂时中断」（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。本地定时任务执行期间也不能关机或退出客户端（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。

官方给出的缓解办法（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：

- Mac 笔记本保持打开并接电，合盖使用须外接显示器以防休眠。
- 「锁屏远程」自 5.0.0（06-03）起提供；5.5.4（09-08）的「允许锁屏运行」分为关闭、熄屏后继续运行、保持屏幕常亮三种模式。
- 定时巡检、持续集成监控这类长期任务，建议用一台专属常开的 Mac 或 Windows 主机，装好依赖、凭证和插件，主电脑离线时微信助理仍能访问它。
- 5.9.1（10-22）起可以从同账号的其他电脑导入任务、空间和定时任务，5.9.3 把导入上限调到 100 GB。

程序员鱼皮的教程（12-04）给出的具体做法是：在「设置 → 通用」打开「允许锁屏运行」和「运行时防止系统休眠」，再到「设备连接」里开启远程连接，否则「电脑一锁屏断网，手机就叫不动它了」（[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})）。5.13.0（12-09，灰度中）新增移动端登录与远程连接的独立开关，可按渠道配置生效范围；5.13.1（12-10，灰度中）修复关闭锁屏运行后定时任务仍在锁屏状态下执行的问题，即此前关掉该开关并不能阻止定时任务在锁屏时运行（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

长时间运行的稳定性问题在日志中反复出现：5.12.2（11-30）修复长时间使用后内存占用过高导致卡顿、本地工具子进程异常退出后未清理，5.11.2（11-10）优化轮次结束后及时释放沙箱（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）；更早的，5.8.3（10-19）修复「长期运行后内存膨胀导致的卡死」，5.3.12 修复本地助理内存快速增长导致白屏或崩溃，5.9.3（10-27）修复 Windows 升级后沙箱初始化失败、所有工具执行报错（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。12 月的三个版本继续修这类问题（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：5.12.3（12-04）修复 macOS 更新重启后仍停留旧版、任务进行中升级后重启失败、数据目录迁到其他磁盘或 iCloud 后资料库提示网络异常；5.13.0 修复长任务调用超过 60 秒必定失败、本地数据异常导致应用无法启动、本地模型长时间无响应时对话被显示为中断；5.13.1 修复网络盘工作区中会话加载失败、无法发起对话。5.13.0 还修复了鸿蒙 PC 窗口按钮的显示问题，说明已有鸿蒙 PC 客户端。

## 工作空间与沙箱

默认权限以工作空间为边界，即新建任务时选择的目录或自动创建的任务目录；命令优先在沙箱约束下执行，被拦截时再按风险决定是否请用户确认（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。安全中心的「沙箱安全」是总开关，规则按文件路径、命令前缀、域名或 URL 三类配置；另有默认开启的安全网关（工作空间的出入流量统一经过）和本地与云端之间的端到端加密通道（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。权限细节见[安全]({{< relref "/docs/workbuddy/analysis/security" >}})。

迁到另一台电脑的任务，其文件单独放在 `~/WorkBuddy/{设备名}/` 下，与本机原有文件分开（[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})）。

首次打开含 `.codebuddy` 等开发配置目录的工作区时，会弹出信任确认；选「受限模式」则不加载其中的规则、命令和脚本（[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})）。项目功能读取的 `.codebuddy/` 配置与 WorkBuddy Code CLI 行为一致（[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})），说明 WorkBuddy 与腾讯的编程助手共用同一套本地执行框架。

## 云电脑（BETA）：第二个运行位置，能力少于本机

截至 2026-11-23 的云电脑帮助页，发起任务时可以选「云电脑」（任务在云端运行、可跨设备共享）或「这台电脑」（任务在本地运行），页面标 BETA，提示部分能力与本地任务不完全一致（[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})）。与本机的差别（[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})）：

| 方面 | 云电脑 |
| --- | --- |
| 工作空间 | 固定发起到当前账号的默认空间，没有分组选择入口（12-03 版措辞，此前写作「空间选择入口」）；默认空间不可用时任务无法提交 |
| 专家与技能 | 暂不支持专家团；本地专家在使用前自动上传；本地技能可以手动上传，依赖本地环境的「套件」技能不能上传 |
| 连接器 | 连接器市场只显示支持云端使用的连接器 |
| 产物 | 存在云端，「打开文件夹」置灰，「下载」改为「另存为」，HTML 用内置浏览器打开；可以生成公开链接分享 |
| 跨设备 | 云端任务的置顶状态在多个设备间同步 |

切回「这台电脑」后恢复全部连接器和最近一次本地工作空间（[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})）。更新日志中与云端相关的改动：5.11.1（11-03）优化云端任务离屏恢复与云电脑连接器，5.11.2 修复云端任务被误判为失败，5.12.0（11-23）支持查询冷归档中的云端任务和历史会话（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。页面没有写计费、算力额度、并发、超时，也没有说明云端环境里有什么（浏览器、文件系统）（[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})）。

5.13.0（12-09，灰度中）新增「云端任务创建时选择分组」，同版修复云电脑会话出现未知错误导致任务失败、云任务网络波动断连后卡在思考中、云端任务创建失败并提示检查网络（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。分组这一条与帮助页 12-03 版「没有分组选择入口」的写法不同：帮助页的表格反映的是 5.13.0 之前的状态，5.13.0 仍在灰度，两者都可能对部分账号成立。

此前云端只零散出现：

- **云端定时任务**：在云端沙箱执行，电脑关机或离线也能按时运行；但云端沙箱访问不到本机文件，提示词里不能引用本地路径，编辑时不选工作空间和权限，也不支持推送企业微信（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。
- **移动端 App**：有「云端工作」和「连接电脑」两种模式（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。
- **项目**：项目级 Skill 在云端统一管理；Web 端与客户端的个人 Skill 库互不相通，云上任务选不到客户端个人库里的 Skill（[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})）。
- **云电脑、云助理**：只在更新日志的修复项中出现，例如 5.7.6 修复云助理发消息后无回复、5.11.0 修复云电脑若干问题（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

推断：云电脑帮助页把此前零散的云端入口整理成了一个可选的运行位置，但从专家团、套件技能、连接器都受限看，它仍是本机执行的补充，而不是替代；WorkBuddy 并没有因此变成「每个用户一台云端电脑」的产品。是否每个用户一台独立环境、是否持久、有什么额度，资料仍没有说明。

## 电脑操控（Computer Use）公测

据 IT之家 2026-11-20 报道，WorkBuddy 上线电脑操控能力：识别网页、看懂客户端界面，完成点击、输入、滚动，「不需要目标软件开放接口，就能在后台操作」；进度在侧边小窗查看，完成后汇报结果。公测支持 macOS 与 Windows，客户端须升到 5.11.0 及以上并开启功能、完成授权，界面识别效果因软件而异（[IT之家：电脑操控公测]({{< relref "/docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta" >}})）。此前 4.22.4 的 computer-use 工具是实验性的、仅限 macOS（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

11 月下旬的三篇社区实测补充了实现细节：

- **开启**：在设置中安装电脑操控（Beta），授予辅助功能（模拟键鼠）和屏幕录制（截图识别）两项系统权限，重启 WorkBuddy 后在对话里描述需求即可，不需要配置 MCP（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})）。
- **工作方式**：cxuanAI 翻看本地插件缓存后称，电脑操控以技能形式存在（可用 `/workbuddy-computer-use` 调用），底层是独立的 Rust MCP 运行时，暴露点击、拖拽、滚动、按键、输入等 14 个原子工具；每一步都是「截新图、问内置视觉顾问下一步、执行一个动作」，主 Agent 自己不看截图（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）。这些细节来自作者对 macOS 版本地文件的解读，不是官方文档。
- **后台运行**：同文称运行时优先用 macOS 辅助功能和后台事件注入，点不到时才短暂切到前台，打字走剪贴板以绕开输入法，用户可以同时在前台工作；代价是一步一验，速度慢、积分消耗不低（[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})）。
- **画中画小窗与并行的边界**：路人甲TM 称它在后台跑、不占屏幕，侧边栏的画中画小窗实时显示正在操作的界面，可以随时停；所谓并行指不同软件各干各的，它正在用的软件同一时间只能有一方操作，用户要进去得先让它停（[电脑操控 Blender 实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-lurenjia-computer-use-blender" >}})）。
- **设置入口**：微笑哥在 Mac 上的路径是 设置 > 智能体 > 电脑应用操控，安装后开关为绿即开启；下面可以添加「禁止 WorkBuddy 操作的应用」；开启时的确认框提示使用电脑操控会额外消耗积分（[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})）。
- **Windows**：掘金作者小虎的实测中，电脑操控分「电脑应用操控」和「浏览器操控」，可以开一个独立的虚拟桌面执行，主桌面不受影响；但 WorkBuddy 是单实例程序，不能在两个桌面各跑一个任务（[掘金：电脑操控踩坑实测]({{< relref "/docs/workbuddy/sources/community/2026-11-22-workbuddy-computer-control" >}})）。

产品笔记作者三哥认为电脑操控在 Hy4 发布后上线，是因为 Hy4 首次支持电脑操作（[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})），这是作者的推断。实际效果见[实际效果与可靠性]({{< relref "/docs/workbuddy/analysis/reliability" >}})，安全限制见[安全]({{< relref "/docs/workbuddy/analysis/security" >}})。

本机执行也包括自己补环境：掘金作者小虎的视频工作流实测中，WorkBuddy 在 Windows 上发现缺少 edge-tts 后自行安装，再用脚本合成 MP4（[掘金：自动化工作流实测]({{< relref "/docs/workbuddy/sources/community/2026-11-07-workbuddy-automation-workflow-video" >}})）。

## 第三方的分类：桌面端 Agent

第三方普遍以运行环境区分 WorkBuddy 和 Personal Agent。程序员鱼皮称 WorkBuddy 这类桌面端 Agent「更像一个用你的电脑干活的实习生」，干活期间电脑要一直开着，也提到不少桌面端 Agent 支持把部分任务放到云端（[程序员鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})）。易论AI 对谈中，嘉宾认为二者的区别一是会不会主动做事，二是「有没有自己的电脑」（[易论AI 对谈]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})）。阿言er 提醒，桌面与云端并行的产品不等于「本地文件操作在电脑离线时仍能继续」（[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})）。

人人都是产品经理作者「拆个产品」12-10 的千问办公分析（数据截至 12-09）按执行位置比较三家国内办公 Agent：「WorkBuddy 以桌面执行为主、移动端做接续，豆包工作以云电脑跑长任务，千问办公则把云端作为默认执行层」；作者称千问办公从公测起就同时提供桌面、云端与企业协同三种形态，电脑关机后任务照常运行（[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})）。这是作者的归纳，千问办公与豆包工作的说法本库没有对应的官方资料。

《中国新闻周刊》则把 WorkBuddy 与 Muse、Dots、Claude Duet 并列为「关掉电脑仍在干活」的个人智能体（[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})），但文中没有单独说明 WorkBuddy 的运行位置。按官方帮助文档，这一说法只适用于云端定时任务。

## 资料缺口

- 云电脑的规格、持久化、并发、超时与计费；是否每个用户一台；云助理与云电脑的关系。
- 电脑操控的官方技术说明（运行方式、所用模型、Windows 与 macOS 的差别）；目前细节来自社区作者对本地文件的解读。
- 本地定时任务和远程任务的并发上限、最大执行时长（定时任务页只说「受任务频率、最大执行时长与系统并发控制限制」，未给数值）。
- 本机沙箱的实现方式（macOS、Windows 各用什么隔离技术）。
- 5.13.0 云端任务选分组之后，云电脑帮助页是否更新、默认空间的限制是否取消；移动端 App「云端工作」与云电脑是否同一套环境。
- 5.13.0 修复的「长任务调用超过 60 秒必定失败」影响哪些版本和任务类型。

## 主要资料

- 官方：[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})（云电脑与本机的差别）、[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})（本机执行与远程分工、锁屏与专属主机、推荐移动端 App）、[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})（助理的专属工作目录与单一会话、接入前提）、[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})（本地与云端定时任务）、[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})（工作空间、沙箱、信任确认）、[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})（`.codebuddy` 配置、Web 端与客户端的差异）、[帮助：简介]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-overview" >}})（本地文件操作）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（运行时、computer-use、Worktree、内存问题、5.12.3–5.13.1 的升级、云端与长任务修复、云端任务选分组）
- 媒体：[IT之家：电脑操控公测]({{< relref "/docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta" >}})（电脑操控公测）、[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})（把 WorkBuddy 列为个人智能体）、[天工开智实测]({{< relref "/docs/workbuddy/sources/media/2026-11-24-tiangongkaizhi-workbuddy-hands-on" >}})（先备份再整理文件的实测）
- 社区：[程序员鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[易论AI 对谈]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})、[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})（桌面端 Agent 的分类）、[千问办公产品分析]({{< relref "/docs/industry/sources/community/2026-12-10-qwenwork-organizational-path" >}})（三家办公 Agent 的执行位置对比）、[国产版 Codex 保姆级教程]({{< relref "/docs/workbuddy/sources/community/2026-12-04-yupi-workbuddy-hands-on" >}})（本地文件夹、预装技能、锁屏与防休眠开关）、[掘金：自动化工作流实测]({{< relref "/docs/workbuddy/sources/community/2026-11-07-workbuddy-automation-workflow-video" >}})（本机自装依赖）、[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[掘金：电脑操控踩坑实测]({{< relref "/docs/workbuddy/sources/community/2026-11-22-workbuddy-computer-control" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})（电脑操控的开启、工作方式与 Windows 虚拟桌面）、[电脑操控 Blender 实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-lurenjia-computer-use-blender" >}})（画中画小窗与并行的边界）、[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})（设置入口与额外消耗积分的提示）、[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})（迁入文件的存放）
