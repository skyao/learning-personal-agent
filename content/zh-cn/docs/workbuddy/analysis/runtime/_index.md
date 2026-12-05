---
title: "WorkBuddy：运行环境"
linkTitle: "运行环境"
weight: 10
analyzedAt: 2026-12-05
sourcesUntil: 2026-12-04
description: >
  WorkBuddy 主要在用户自己的电脑上执行任务，手机和即时通讯软件只负责下指令和审批；电脑休眠或离线，远程任务就中断。11 月起有了第二个运行位置「云电脑」（BETA），但能力少于本机，规格与额度未公开；同月电脑操控（Computer Use）进入公测。
---

## 概要

- WorkBuddy 是 macOS 和 Windows 桌面客户端。经手机或即时通讯软件发起的任务也在用户电脑上执行，文件、命令行、已登录的网站、插件和 MCP 都来自本机。
- 前提是电脑在线：电脑休眠、断网或关闭客户端时，远程访问中断。官方给的办法是开启锁屏运行，或准备一台专属常开的主机。
- 本机执行受沙箱约束：默认以工作空间为边界，命令优先在沙箱中运行，可以按路径、命令前缀、域名配置允许、询问、拒绝三种规则。
- 云端是补充：任务可以选「云电脑」（BETA）或「这台电脑」两个运行位置。截至 2026-11-23 的帮助页，云电脑任务固定进默认空间，产物存在云端，专家团、依赖本地环境的套件技能、仅本地可用的连接器都用不了；规格、额度、时长限制仍未公开。
- 2026-11-20 起电脑操控（Computer Use）公测，macOS 与 Windows 均可，模型识别界面后点击、输入、滚动，不需要目标软件开放接口。社区实测显示它以技能形式运行，每一步截图、由视觉模型给出下一个动作再执行，能在后台操作微信等桌面软件，但慢；Windows 上可以在独立虚拟桌面里运行。
- 第三方普遍据此把 WorkBuddy 归为「桌面端 Agent」，与有自己云端电脑的 Personal Agent 区分开。

## 任务在用户自己的电脑上执行

2026-03-04 的 4.5.0 正式版就是一款支持 macOS 与 Windows 的桌面助手，能读写文件、执行终端命令（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。帮助中心把「在获得授权后读取和处理本地文件」列为核心能力（[帮助：简介]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-overview" >}})）。运行依赖逐步补齐：4.6.3 起自动检测并安装缺失的 Python、Node.js；4.22.4 起为 CLI 类连接器按需托管 Node.js 运行时，5.3.11 补上 Python 类连接器运行时；4.22.4 加入实验性的 computer-use 工具，仅限 macOS；5.4.0（08-20）加入 Worktree 任务、Git 分支切换和后台命令面板（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

远程使用时分工很明确。接入指南写明，手机微信「仅发送指令、批准操作和后续消息」，项目文件、Shell 命令、已登录的网站与云服务凭证、插件、MCP、浏览器扩展、Computer Use 都来自电脑（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。助理（远程任务）与普通任务的环境不同：助理固定使用专属文件夹，只有一个会话，所有远程指令集中处理，历史不可清空；普通任务可以自选工作目录、多任务并行（[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})）。

## 电脑离线即中断：锁屏运行与专属主机

官方对这个限制的说法很直接：电脑休眠、断网或关闭 WorkBuddy 时，「远程访问将暂时中断」（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})）。本地定时任务执行期间也不能关机或退出客户端（[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})）。

官方给出的缓解办法（[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）：

- Mac 笔记本保持打开并接电，合盖使用须外接显示器以防休眠。
- 「锁屏远程」自 5.0.0（06-03）起提供；5.5.4（09-08）的「允许锁屏运行」分为关闭、熄屏后继续运行、保持屏幕常亮三种模式。
- 定时巡检、持续集成监控这类长期任务，建议用一台专属常开的 Mac 或 Windows 主机，装好依赖、凭证和插件，主电脑离线时微信助理仍能访问它。
- 5.9.1（10-22）起可以从同账号的其他电脑导入任务、空间和定时任务，5.9.3 把导入上限调到 100 GB。

长时间运行的稳定性问题在日志中反复出现：5.12.2（11-30）修复长时间使用后内存占用过高导致卡顿、本地工具子进程异常退出后未清理，5.11.2（11-10）优化轮次结束后及时释放沙箱（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）；更早的，5.8.3（10-19）修复「长期运行后内存膨胀导致的卡死」，5.3.12 修复本地助理内存快速增长导致白屏或崩溃，5.9.3（10-27）修复 Windows 升级后沙箱初始化失败、所有工具执行报错（[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})）。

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

《中国新闻周刊》则把 WorkBuddy 与 Muse、Dots、Claude Duet 并列为「关掉电脑仍在干活」的个人智能体（[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})），但文中没有单独说明 WorkBuddy 的运行位置。按官方帮助文档，这一说法只适用于云端定时任务。

## 资料缺口

- 云电脑的规格、持久化、并发、超时与计费；是否每个用户一台；云助理与云电脑的关系。
- 电脑操控的官方技术说明（运行方式、所用模型、Windows 与 macOS 的差别）；目前细节来自社区作者对本地文件的解读。
- 本地定时任务和远程任务的并发上限、最大执行时长（定时任务页只说「受任务频率、最大执行时长与系统并发控制限制」，未给数值）。
- 本机沙箱的实现方式（macOS、Windows 各用什么隔离技术）。

## 主要资料

- 官方：[帮助：云电脑]({{< relref "/docs/workbuddy/sources/official/2026-11-23-help-cloud-computer" >}})（云电脑与本机的差别）、[帮助：助理接入指南]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant-guide" >}})（本机执行与远程分工、锁屏与专属主机）、[帮助：助理]({{< relref "/docs/workbuddy/sources/official/2026-11-02-help-assistant" >}})（助理的专属文件夹与单一会话）、[帮助：定时任务]({{< relref "/docs/workbuddy/sources/official/2026-10-28-help-automation" >}})（本地与云端定时任务）、[帮助：权限与沙箱]({{< relref "/docs/workbuddy/sources/official/2026-10-23-help-permission-modes" >}})（工作空间、沙箱、信任确认）、[帮助：项目]({{< relref "/docs/workbuddy/sources/official/2026-10-13-help-project" >}})（`.codebuddy` 配置、Web 端与客户端的差异）、[帮助：简介]({{< relref "/docs/workbuddy/sources/official/2026-09-24-help-overview" >}})（本地文件操作）、[更新日志]({{< relref "/docs/workbuddy/sources/official/2026-11-03-changelog" >}})（运行时、computer-use、Worktree、内存问题）
- 媒体：[IT之家：电脑操控公测]({{< relref "/docs/workbuddy/sources/media/2026-11-20-workbuddy-computer-use-public-beta" >}})（电脑操控公测）、[中国新闻周刊]({{< relref "/docs/industry/sources/media/2026-11-08-china-newsweek-personal-agents" >}})（把 WorkBuddy 列为个人智能体）
- 社区：[程序员鱼皮]({{< relref "/docs/industry/sources/community/2026-10-12-yupi-why-big-tech-personal-agent" >}})、[易论AI 对谈]({{< relref "/docs/industry/sources/community/2026-11-03-yilun-ai-personal-agent-overhyped" >}})、[阿言er 长文]({{< relref "/docs/industry/sources/community/2026-11-08-ayaner-product-to-architecture" >}})（桌面端 Agent 的分类）、[掘金：自动化工作流实测]({{< relref "/docs/workbuddy/sources/community/2026-11-07-workbuddy-automation-workflow-video" >}})（本机自装依赖）、[产品笔记：电脑操控跨应用实测]({{< relref "/docs/workbuddy/sources/community/2026-11-21-workbuddy-computer-control-woshipm" >}})、[掘金：电脑操控踩坑实测]({{< relref "/docs/workbuddy/sources/community/2026-11-22-workbuddy-computer-control" >}})、[cxuanAI：电脑操控打通微信]({{< relref "/docs/workbuddy/sources/community/2026-11-30-cxuanai-computer-use-wechat" >}})（电脑操控的开启、工作方式与 Windows 虚拟桌面）、[电脑操控 Blender 实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-lurenjia-computer-use-blender" >}})（画中画小窗与并行的边界）、[电脑操控办公五场景实测]({{< relref "/docs/workbuddy/sources/community/2026-11-28-weixiaoge-computer-use-office" >}})（设置入口与额外消耗积分的提示）、[甲木未来派：跨电脑迁移实测]({{< relref "/docs/workbuddy/sources/community/2026-11-24-jiaomu-cross-device-migration" >}})（迁入文件的存放）
