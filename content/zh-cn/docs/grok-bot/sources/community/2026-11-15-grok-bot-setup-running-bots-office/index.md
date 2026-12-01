---
title: "社区实测：Grok Bot 安装与跑 Bot 指南"
linkTitle: "实测：Grok Bot 指南"
date: 2026-11-15
originalTitle: "Grok Bot: A Guide to Setting Up and Running Bots (AI Teammates) for Office Work"
sourceUrl: "https://exsitu.co.il/en/ai/guides/grok-bot"
author: "未署名"
publisher: "exsitu"
language: en
fidelity: 转载全文
translation: 已翻译
collectedAt: 2026-11-30
dateNote: "页面不标发布日期；文末注明 Last updated: 15 November 2026，实测为 11 月 14–15 日"
tags: [实测评测]
products: [grok-bot]
---

{{< source-info >}}

**收录说明**：原站对自动访问返回 429（Vercel Security Checkpoint，多次直接下载、换请求头均被拦截），Wayback 无快照；全文依据搜索引擎 2026-12-01 03:43 UTC 的新鲜抓取逐段转录。去掉了文首目录与文末推广、联系方式区；缓存文本把原文链接抽取为引用标记，能据此还原为完整地址的已还原（文档页按 /grok-bot/加 slug、其余按标记中的完整地址），其余保留为文字；55 张截图中有 2 张（Image 29、Image 38）的原图链接未在缓存文本的图片清单中给出，以占位行标出；图片均保留原站链接（取宽 1080 像素的版本），未下载本地化。原文全文存于本目录的 original.md，网站上不显示，已翻译。

**内容摘要**：以色列 exsitu 自费 X Premium 订阅，在 Windows 1.1.0 与 iPhone 真机上实测 Grok Bot，含安装包签名校验（签名者 Anysphere, Inc.）、截图与希伯来语实测。价格上没有免费套餐，Premium 每月 30 美元起含 Grok Bot；全部测试（3 个 Bot、1 个 Skill、2 个例程与一轮拓客）仅用 Premium 周额度的 6%，即 15.4M tokens。实测链路从新建 Bot、把角色与规则存入记忆、存为 Skill、设每周日例程、导入 Marketplace 模板，到多 Bot 协作（约 8 分钟产出 3 页希伯来语幻灯片并邮件发送），另有日历、邮件、手机端等日常用法。安全评级为黄灯：发邮件会停在审批卡片，但建日历事件与存 Drive 文件不经审批；文档中没有数据处理协议（DPA），只适合非敏感信息。

**保留理由**：目前唯一的独立一手实测长文：自费订阅、真机测试、每步标注是否实测，并给出用量数据与安全边界，是官方文档之外的第三方验证材料。

---

Grok Bot：安装与运行 Bot（AI 队友）办公指南

## 1. 一句话概括

Grok Bot 是 SpaceXAI（xAI）与 Cursor 联合推出的产品，你可以在其中设置 "bot"（Bot，即 AI 智能体）。每个 Bot 都在自己的云端电脑上工作，登录你已连接的应用（邮箱、日历、Drive），执行多步骤任务。你可以给它设定角色与规则，把一次成功的任务存为 Skill（已保存的指令集），设为每周例程，还可以让多个 Bot 协作完成任务。

**没有免费套餐。**使用需要付费订阅（2026 年 11 月 14 日实测）。新账号没有获得试用期。价格见第 2 部分。

**Bot 会代表你行事。**它会读邮件、创建日程、保存文件。在我们的测试中，邮件在发送前会停下来等待审批，但创建日历事件和保存到 Drive 的操作**无需**询问即可执行。**在达成组织协议之前，本工具只适合处理非敏感信息。**首次使用前，先完成第 5 部分的设置。

先了解三件事：

- **所有 Bot 共用一台云端电脑。**单独的 Bot 不是安全边界（第 5 部分）。
- **重点是第 6 部分：**一条真实测试过的链路，从新建 Bot 到 Bot 之间协作，并附上我们实际输入的提示词（指令）。
- **希伯来语效果很好**，聊天、Word 和 Google Slides 中均可使用。Windows 应用界面为英文，iPhone 界面为希伯来语（第 2 部分）。

## 2. 速查卡

读完本部分，你将从价格、语言和平台方面判断本工具是否适合你。

| 项目 | 状态 |
| --- | --- |
| 价格 | 没有独立定价。通过 X 订阅（Premium 及以上）或付费 Cursor 套餐获得使用权。见下表（核查日期：2026-11-12 与 2026-11-14） |
| 免费套餐 | **无。**X 订阅中，Free 与 Plus（8 美元）均不含 Grok Bot（核查日期：2026-11-12）。新账号上，访问页面只显示付费订阅（实测日期：2026-11-14）。官方 FAQ 提到部分账号有 7 天免费试用（**Start Trial**），以用量额度的形式提供（核查日期：2026-11-15）。我们没有获得该试用 |
| 额度 | 共用的每周额度（**Weekly included usage**）。具体数值未公布。用完后可按量付费（On-demand）或用积分支付 |
| 希伯来语 | **良好**（核查日期：2026 年 11 月 14–15 日）。聊天、希伯来语 Bot 名、希伯来语 Word 文档与右对齐的希伯来语 Google Slides、希伯来语听写，以及希伯来语 iPhone 应用。Windows 应用界面仅为英文。完整语音对话：未测试 |
| 平台 | **实测：**Windows（1.1.0 版）、iPhone，以及管理网站 grok.com/dashboard。**按文档说明，未测试：**macOS、Linux、Android 9+、Slack、Microsoft Teams、X Chat |
| 安装时间 | 未计量。约 127MB 的文件、安装、登录与购买订阅 |
| 到首次产出的时间 | 调研并比较三款工具、汇总为一份 Word 文档：9 分钟。完整链路（Bot、记忆、Skill、例程）：约 25 分钟 |
| 安全评级 | **黄灯（高度谨慎）。**Bot 会代表你行事，与其他 Bot 共用一台云端电脑，且没有已备案的数据处理协议（DPA）。只适合非敏感信息 |

**价格（美元）**（按官方文档：[docs.x.ai/x-subscription/pricing](https://docs.x.ai/x-subscription/pricing)，核查日期：2026-11-12）：

| 套餐 | 价格 | Grok Bot | 相对每周额度 |
| --- | --- | --- | --- |
| Free | 0 美元 | 不含 | - |
| Plus | 每月 8 美元（每年 80 美元） | **不含** | 基准 |
| Premium | 每月 30 美元（每年 300 美元） | 包含 | 4 倍于 Plus |
| Super | 每月 100 美元（每年 1,000 美元） | 包含 | 15 倍 |
| Ultra | 每月 200 美元（每年 2,000 美元） | 包含 | 50 倍 |

团队席位：30、100 或 200 美元（Premium、Super、Ultra），可混搭。Plus 不向团队提供。

**实际显示的谢克尔价格**（核查日期：2026-11-14，Cursor 网站上的访问页面，月付方案，税前，含首月优惠）：

| 套餐 | 首月 | 之后（每月） |
| --- | --- | --- |
| Premium | ₪46（约五折） | ₪90.90 |
| Super | ₪150 | ₪299.90 |
| Ultra | ₪305 | ₪609.90 |

订阅自动续费。至少提前 24 小时取消。Cursor 中的第三方模型不包含在内。谢克尔价格取决于优惠、国家与税费，你看到的价格可能不同。

**未核实：**Cursor Pro、Pro+ 与 Ultra 的价格（仅第三方来源，未向供应商核实）、Cursor Teams 的价格，以及 SuperGrok、Grok Business 与 Enterprise 的价格。Cursor 与 SuperGrok 不叠加，取两者中较高者（帮助中心，核查日期：2026-11-12，因链接现重定向至 grok.com/help，未重新核实）。

**实际用量**（核查日期：2026 年 11 月 14–15 日，grok.com/dashboard，Premium 套餐）。这只是一个示例，不是承诺：

| 节点 | 每周用量 | Token 数 | 额外费用 |
| --- | --- | --- | --- |
| 安装与首次调研后 | 1% | 370 万 | 0 美元 |
| 日历、邮件与例程后 | 2% | 500 万 | 0 美元 |
| 全部完成后（3 个 Bot、1 个 Skill、2 个例程、一轮拓客） | 6% | 1,540 万 | 0 美元 |

## 3. 开始之前

读完本部分，你将知道要准备什么，以免注册卡住。

- **预算：**付费月订阅（第 2 部分）。在工具证明适合你之前，按月购买，不要按年购买。在日历中设置取消提醒。
- **登录账号：**使用 Google、X、Apple 或 GitHub 账号登录（实测：Google）。**删除 Grok Bot 账号会同时删除 Cursor 账号，且账号邮箱无法更改**（按帮助中心，核查日期：2026-11-12。2026-11-15 未重新核实，因链接现重定向至 grok.com/help。发布前值得再核查一次）。因此试用请使用专用账号，不要用组织的主账号。
- **电脑：**在 Windows 11 上测试。安装时可选择单用户安装（测试中的默认选项）。未在有组织策略禁止安装软件的电脑上测试。
- **要连接的应用：**测试了 Gmail、Google Calendar 与 Google Drive。文档中提到的 Outlook、SharePoint 与 OneDrive 未测试。
- **组织：**如果是工作电脑或组织的 Google Workspace 账号，连接前请先问 IT 负责人。Bot 将获得你所连接账号的邮件与文件访问权限。
- **测试数据：**在 Drive 中准备一个文件夹，并准备一封发给自己账号的邮件用于试用。不要从客户数据开始（第 5 部分）。
- **手机：**如需远程审批操作，须开启 iPhone 应用与通知（第 4.2 节）。
- **空闲时间：**安装、设置与第一次练习约需一小时。

## 4. 注册与安装

读完本部分，你将拥有一个账号、一个已连接 Gmail、日历与 Drive 的应用，并完成一切正常的检查。2026 年 11 月 14 日在 Windows 与 iPhone 上实测。已测试但无截图的步骤标注为「本步骤无截图」。未测试的内容标注为「按官方文档说明」。

### 4.1 Windows

### 下载与签名校验

1. ### 打开官网

    在浏览器中输入 `x.ai/bot`。你会看到标题 **Meet Grok Bot** 与 **Download for Windows** 按钮。如果打开的是其他页面，请确认地址是否为 x.ai。

    ![x.ai/bot 页面与下载按钮](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F001.png&w=1080&q=75)
    x.ai/bot 页面与下载按钮

2. ### 下载

    点击 **Download for Windows**。文件 `Grok_Bot_1.1.0_Setup.exe` 开始下载，约 127MB（版本可能变化）。如果没有开始下载，请检查 Downloads 文件夹。

    **注：**在发布页面（[x.ai/news/introducing-grok-bot](https://x.ai/news/introducing-grok-bot)）上，下载按钮指向的地址是 api2.cursor.sh。请只从 x.ai/bot 下载，并且即使如此，也要在下一步检查签名。

3. ### 打开 PowerShell

    点击 **Start**，输入 `PowerShell`，按 **Enter**。打开一个窗口，其中有一行以 `>` 符号结尾。本步骤无截图。

4. ### 检查数字签名

    签名会显示文件的发布者，并证明文件在传输途中未被改动。它不能保证软件本身安全。复制、粘贴（**Ctrl+V**），按 **Enter**：

    ```
    Get-AuthenticodeSignature "$env:USERPROFILE\Downloads\Grok_Bot_1.1.0_Setup.exe" | Format-List Status, SignerCertificate
    ```

5. ### 查看结果

    正常结果：**Status** 为 **Valid**，签名者名称为 **Anysphere, Inc.**。我们的检查结果正是如此。签名者与产品名称不同，是因为 Anysphere 是 Cursor 背后的公司，本应用是与 Cursor 合作开发的（核查日期：2026-11-14）。任何其他状态，或不同的签名者名称：请勿安装，删除文件，并重新从 x.ai/bot 下载。不用命令行的替代方法：右键点击文件，**Properties**，**Digital Signatures** 选项卡（未测试）。本步骤无截图。

### 安装

1. ### 运行文件

    双击 `Grok_Bot_1.1.0_Setup.exe`。**Grok Bot Setup** 窗口（安装向导）打开。如果 Windows 显示 SmartScreen 警告或 UAC 窗口，请在继续前确认发布者与第 5 步中的签名者一致（我们没有记录它们是否出现过；这是对 Windows 的一般描述）。本步骤无截图。

2. ### 选择安装对象

    在 **Choose Installation Options** 界面有两个选项：**Anyone who uses this computer (all users)**，为电脑上的所有用户安装；**Only for me (User)**，仅为你的账号安装。我们在测试中选择了 **Only for me (User)**，这也是默认选项。点击 **Next >**。

    ![安装类型选择界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F002.png&w=1080&q=75)
    安装类型选择界面

3. ### 确认安装位置

    在 **Choose Install Location** 界面，会显示用户 AppData 内的一个默认文件夹，需要约 420MB 可用空间（**Space required: 419.5 MB**）。保持默认，点击 **Install**。如果空间不足，请清理磁盘，或点击 **Browse...** 选择其他文件夹。

    ![安装位置选择界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F003.png&w=1080&q=75)
    安装位置选择界面

4. ### 完成

    在 **Completing Grok Bot Setup** 界面，**Run Grok Bot** 复选框已勾选。点击 **Finish**。应用打开。如果没有打开，请在开始菜单中搜索 **Grok Bot**。

    ![安装完成界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F004.png&w=1080&q=75)
    安装完成界面

### 登录与订阅

1. ### 登录

    在 **Grok Bot** 界面上，点击 **Sign in →**。浏览器打开。界面上还说明使用须遵守条款（Terms）。继续前请先阅读条款。

    ![应用欢迎界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F005.png&w=1080&q=75)
    应用欢迎界面

2. ### 选择登录方式

    在 **Log into your Grok Bot account** 页面上有 **Login with Google**、**Login with X**、**Login with Apple** 与 **Login with GitHub**，下方还有更多选项。实测：Google，使用专用测试账号。请根据第 3 部分的决定选择账号，因为之后无法更改邮箱地址。

    ![登录方式选择页](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F006.png&w=1080&q=75)
    登录方式选择页

3. ### 如果你没有合适的订阅，

    浏览器显示 **Grok Bot is included with Premium and above**，并有一个 **See Plans** 按钮。这是没有订阅的新账号的状态。

    ![「包含于 Premium 及以上套餐」界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F007.png&w=1080&q=75)
    「包含于 Premium 及以上套餐」界面

4. ### 返回应用

    在我们的测试中，浏览器显示 **All set! Feel free to return to Grok Bot**，并有一个 **Open Grok Bot** 按钮，浏览器会询问是否打开应用。点击按钮打开 Grok Bot（或手动回到应用窗口）。应用内的访问按钮会再次打开网站上的套餐页面。

    ![打开应用的浏览器对话框](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F008.png&w=1080&q=75)
    打开应用的浏览器对话框

    ![「All set」界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F009.png&w=1080&q=75)
    「All set」界面

5. ### 选择套餐

    **One subscription. Access to everything.** 界面打开，有 **Monthly / Annual** 切换开关与三个套餐：Premium、Super 与 Ultra。如何选择：**按月购买 Premium** 足以起步。整个测试，包括自行运行的例程，只用了 Premium 每周额度的 6%。价格下方写着 50% off，意思是首月打折，之后按全价计费（第 2 部分）。只有在准备好付费时才点击 **Claim offer**。**按年购买**只有在工具证明适合自己之后才划算。

    ![套餐与价格界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F010.png&w=1080&q=75)
    套餐与价格界面

6. ### 付款

    付款界面没有截图。请只在 Cursor 或 xAI 官方网站上输入付款信息，绝不要在其他页面输入。付款后，出现 **The Ultimate AI Subscription** 界面与 **Continue** 按钮。点击它。

    ![付款后的「订阅」界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F011.png&w=1080&q=75)
    付款后的「订阅」界面

### 首次介绍界面

1. ### 打开介绍

    应用显示 **Meet Grok Bot** 界面，有一行文字与一个 **Next** 按钮。输入名字或昵称，点击 **Next**。该界面具体要求填写什么没有记录，我们也没有测试该字段是否为必填。

    ![Meet Grok Bot 界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F012.png&w=1080&q=75)
    Meet Grok Bot 界面

2. ### 看完说明界面

    出现两个说明界面：**Grok Bot has its own computer and works just like you**（Bot 有自己的电脑），与 **Give each Bot a job**（给每个 Bot 一项工作）。两个界面都点击 **Next**。如果不明白，有 **Back** 按钮可以返回。

    ![「它有自己的电脑」界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F013.png&w=1080&q=75)
    「它有自己的电脑」界面

    ![「给每个 Bot 一项工作」界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F014.png&w=1080&q=75)
    「给每个 Bot 一项工作」界面

3. ### 可以跳过营销问题

    **How did you first hear about Grok Bot?** 界面是一项调查。如果不想回答，点击 **Skip**。

    ![「你是如何了解到 Grok Bot 的」界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F015.png&w=1080&q=75)
    「你是如何了解到 Grok Bot 的」界面

### 连接 Gmail、日历与 Drive

这是设置中的重要决定：给 Bot 哪些访问权限。我们在测试中连接了 Gmail、Google Calendar 与 Google Drive，全部使用专用账号。只连接练习所需的内容。

**连接前注意：**Bot 将获得你的邮件、日历与文件的访问权限。请先阅读第 5 部分的安全卡片，并在连接 Calendar 与 Drive 之前设置一条「先问我」（Ask first）规则（第 25 步）。

1. ### 选择应用

    **Connect your apps** 界面显示 **Gmail** 与 **Google Calendar**，各带一个 **Add** 按钮。点击 **Gmail** 旁的 **Add**。也可以选择 **Skip for now**，稍后再连接（第 6 部分第 4 阶段）。

    ![连接应用界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F016.png&w=1080&q=75)
    连接应用界面

2. ### 阅读连接说明

    出现 **Connect to Gmail** 窗口，说明：Grok Bot 看不到你的密码；由你决定它可以做什么；你可以随时断开连接。点击 **Continue**。

    ![连接 Gmail 窗口](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F017.png&w=1080&q=75)
    连接 Gmail 窗口

3. ### 选择 Google 账号

    打开一个 Google 页面（在我们的测试中为希伯来语），**Choose an account**，应用名称为 **Grok**。选择专用账号。如果你的账号没有出现，点击 **Use another account**。

    ![Google 账号选择](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F018.png&w=1080&q=75)
    Google 账号选择

4. ### 在 Google 中批准权限

    出现两个 Google 权限界面（在我们的测试中为希伯来语）。第一个 **Sign in to Grok** 说明 Google 将向 Grok 提供你的邮箱地址，按钮为 **Continue** 与 **Cancel**。第二个 **The Grok app wants access to your Google Account** 说明该应用已获得某些功能的访问权限，并拥有 **7 services** 的部分访问权限，同样显示 **Continue** 与 **Cancel**。**两个界面都没有显示详细的权限清单，因此具体批准了什么没有记录。**按官方文档说明，Gmail 在此获得读取与发送邮件的权限。**如何选择：**只在专用账号中点击 **Continue**，且须先阅读第 5 部分的安全卡片。如果页面要求的内容与练习不符，点击 **Cancel**。之后可以在 **grok.com/dashboard › Customizations › Plugins** 处断开连接。

    ![权限界面 1](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F019.png&w=1080&q=75)
    权限界面 1

    ![权限界面 2](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F020.png&w=1080&q=75)
    权限界面 2

5. ### 返回应用

    在 **Authorization complete! You can close this tab** 页面，点击 **Return to Grok Bot**。浏览器可能询问是否打开应用；如是，点击按钮打开 Grok Bot。页面上的地址是 localhost，这是正常的（连接返回到你的电脑）。

    ![授权后打开应用的对话框](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F021.png&w=1080&q=75)
    授权后打开应用的对话框

    ![授权完成界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F022.png&w=1080&q=75)
    授权完成界面

6. ### 给 Bot 起名

    在聊天中，Bot 首先问：「你想叫我什么？以后随时可以改。」并给出四个选项：Lumi、Bean、Grok Bot 与 Something else。也可以在输入行中输入希伯来语名字。在我们的测试中输入了一个希伯来语名字，Bot 随即切换为希伯来语。

    ![名字提问](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F023.png&w=1080&q=75)
    名字提问

    ![输入希伯来语名字](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F024.png&w=1080&q=75)
    输入希伯来语名字

7. ### 在连接日历与 Drive 之前设置一条「先问我」规则

    在连接更多访问权限之前，先在聊天中给 Bot 发送一条「先问我」（Ask first）规则。现成的提示词在第 5 部分「如何添加一条「先问我」规则」一节中。**这条提示词在我们的测试中没有发送，因此未验证 Bot 是否会保存它，也未验证它能否阻止日历事件创建或文件保存到 Drive。**这是一个建议，请自行尝试并验证。发送后，再问 Bot：「你保存了哪些规则？」该规则应出现在列表中。如果没有出现，请重新发送。连接日历后，用测试账号中的一个不重要事件进行测试（第 5 部分「如何添加一条「先问我」规则」一节）。本步骤无截图。如果练习中只连接 Gmail，可以跳过接下来的两个连接。

8. ### 连接日历与 Drive

    在介绍的后面，Bot 会帮你连接更多应用。我们以与 Gmail 相同的方式（第 19–23 步）连接了专用账号中的 **Google Calendar** 与 **Google Drive**。**这两个连接中出现了哪些界面、Google 权限界面显示了什么、其中选择了什么，均没有记录，也没有截图。**已知的是：最后，三个连接都显示为 **Connected**。按官方文档说明，Calendar 使 Bot 获得日历访问权限，Drive（以及 Docs 与 Sheets）获得文件的**编辑**权限。**做法：**只连接需要的部分（Drive 在第 6.5 与 6.8 节中需要，Calendar 在第 6.8 a 节中需要）。在每个 Google 权限界面上，阅读所要求的内容，只在专用账号中点击 **Continue**。如果要求超出练习所需，点击 **Cancel**。如果跳过了这一步，稍后可以连接：Bot 边栏中的方形图标 › **Connect Apps**。注意：在我们的测试中，创建日历事件与保存到 Drive 的操作没有经过审批卡片。

### 安装之后

1. ### 注意 Origin

    **Origin** 也出现在已连接应用列表中，尽管我们没有连接它。它是一个开发者插件，可以忽略（第 5 部分）。

    ![已连接应用列表中的 Origin](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F066.png&w=1080&q=75)
    已连接应用列表中的 Origin

### 4.2 iPhone

1. ### 安装

    在手机上打开 x.ai/bot，点击 **Download**（右上角），然后点击 **iOS**。按网站说明，该项链接到 App Store。需要 iOS 18 或更高版本（按官方 FAQ，核查日期：2026-11-15）。在我们的测试中，安装就是通过该链接完成的。**应用在商店中的名称、点击的按钮与商店界面均没有记录。****商店中的应用名称未经核实：**该链接似乎指向通用的 Grok 应用，因此不要依赖某个具体名称。在商店中，安装前请确认发布者为 xAI、SpaceXAI 或 Cursor，不要安装任何其他应用。本步骤无截图。

2. ### 登录

    打开应用，使用与电脑上相同的登录方式与同一账号登录（在我们的测试中：Google，专用账号）。登录后，电脑上的对话会完整出现在手机上。如果没有出现，请检查是否用同一账号登录。**手机上的登录界面及其显示的登录按钮均没有记录。**本步骤无截图。

3. ### 开启通知

    在我们的设备上，通知是关闭的，因此没有收到审批卡片的通知。在 iPhone 上，打开 **Settings** **› Notifications** **› [应用名称] › Allow Notifications**。这是通用的 iOS 路径，**未实测**，应用在列表中的名称也没有记录。我们也没有记录应用在首次启动时是否请求过通知权限。如果请求过，请选择 **Allow**。没有通知，你就不会知道 Bot 在等你。本步骤无截图。

4. ### 检查卡片是否送达

    在电脑上，让 Bot 给你自己发一封邮件（第 6.8 b 节）。手机上应出现一张标注 **Approval required** 的 **Mail** 卡片。在我们的测试中，该卡片确实出现了（见第 6.8 节），但我们没有记录开启通知后是否收到了通知。本步骤无截图。

5. ### 应用界面

    手机上的界面为希伯来语。本步骤无截图。

### 4.3 macOS、Linux、Android（按官方文档说明，未测试）

按 FAQ 说明，可从 x.ai/bot 或 cursor.com/dashboard/bot 下载。需要一个未处于旧版隐私模式（Legacy Privacy Mode）的 Cursor 账号。没有执行任何步骤，也没有截图。

### 4.4 检查一切是否正常

安装结束时，运行三项简短检查。这样，在任何真实文档进入之前，你就能知道 Bot 已连接并有响应。

1. ### 在聊天中发送

    （底部输入行）：

    ```
    Write me three lines in Hebrew about what you can do for me in office work.
    ```

**会发生什么：**收到希伯来语回答，右对齐，包含三个要点（在我们的测试中：读邮件、管理日历、在 Drive 中准备文档）。如果没有回应，请在 grok.com/dashboard 检查额度（第 5 部分）。

![希伯来语的第一个问题与回答](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F026.png&w=1080&q=75)
希伯来语的第一个问题与回答

1. ### 检查连接

    打开 **grok.com/dashboard › Customizations › Plugins**。你应看到 **Gmail**、**Google Calendar** 与 **Google Drive**，各带一个绿点。

    ![已连接插件列表](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F041.png&w=1080&q=75)
    已连接插件列表

2. ### 检查用量

    在同一网站上，**Subscription › Usage**：安装与第一次调研任务（370 万 tokens）之后，我们看到 **1% used** 与 **$0.00** 的额外用量。

    ![用量页面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F037.png&w=1080&q=75)
    用量页面

## 5. 首次设置、安全与隐私

读完本部分，你将知道在 Bot 接受真实任务之前要改什么、不要往里面放什么。

### 安全卡片：黄灯（高度谨慎）

评级：**黄灯**（核查日期：2026-11-12，依据官方来源，之后在实测中确认）。**结论：只适合非敏感信息，直到达成企业协议。**

- **Bot 以你的名义行事**，在一台云端电脑上，拥有你已连接应用的登录访问权限。按文档说明，它还可以处理密码与信用卡（Vault）、打电话与发布内容。
- **所有 Bot 共用一台云端电脑。**文件、Cookie 与登录状态是共享的。单独的 Bot 不是安全边界，因此不要把一个「敏感 Bot」与一个「普通 Bot」分开就以为它们是隔离的。
- **审批：**自动审核（Auto-review，操作前自动检查）默认开启，但它是基于模型的。在我们的测试中，**发送邮件总会停下来等待审批**，在电脑、手机与 Bot 之间均如此。**创建日历事件与保存文件到 Drive 则无需卡片直接通过。**阅读邮件也不会停下来。
- **训练：**在隐私模式（Privacy Mode）下，你的信息不会用于训练。旧版隐私模式（Legacy Privacy Mode）不受支持。该设置来自你的 Cursor 账号。
- **DPA（数据处理协议）：**文档中没有提及。没有 DPA 时，不要处理客户的个人信息。请向 Cursor 账号团队索取。存储位置与子处理方：[trust.cursor.com](https://trust.cursor.com)。关于以色列《隐私保护法》第 13 号修正案，请咨询你的法律顾问。这不是法律建议。
- **标准**（SOC 2 Type II、ISO 27001）属于 Cursor。未核实它们是否覆盖 Grok Bot。
- **Vault**（存放登录信息与卡片的保险库）：未测试，加密方式没有备案，保存的卡片无需每次审批即可付款。
- **公开 Bot 模板**有时由第三方编写，公开模板会暴露其设置、Skill 与例程。
- **双重验证（2FA）与最小权限：**为用于登录 Grok Bot 的账号与 Google 账号开启双重验证（2FA），并只用权限最小的账号（非管理员账号）连接应用。
- **代表公司：**代表公司接受 Grok Bot 条款，意味着公司作为运营方，须对智能体的行为负责，包括非预期的行为。未经组织内授权人员批准，不要接受条款。
- **例程与发布：**例程（Routines）在云端无人值守运行。不要用它们在社交网络上发布内容，任何发布在发出前都要保留人工审批步骤。

**安全：**主要风险是以你的名义执行的非预期操作。对任何无法撤销的操作添加**「先问我」**规则，并在涉及他人之前先给自己发一封测试邮件。如何在 Windows 应用中添加规则：见本部分后文「如何添加一条「先问我」规则」一节。

### 立即要改的设置

| 设置 | 路径 | 默认值 | 选择 | 原因 |
| --- | --- | --- | --- | --- |
| **自动审核（Auto-review）** | **Settings › General › Bot**（桌面端）；**Settings › Bot**（手机端）。**在我们的 Windows 应用中没有找到 Settings**（核查日期：2026 年 11 月 14 日）；按文档说明，未实测 | 开启 | 保持开启 | 在操作运行前检查，并显示审批卡片 |
| **自定义规则（Custom Rules）** | 在自动审核下方（按文档说明，未测试；Windows 应用 1.1.0 中没有）。**建议，未经我们测试：**在聊天中添加规则，见下表下方的「如何添加一条「先问我」规则」 | 空 | 为发送、发布、购买与删除添加**「先问我」**。最多 20 条允许（Allow）规则与最多 20 条「先问我」（Ask first）规则，每条最多 1,000 字符。「先问我」优先 | 在自动审核之上的额外安全层。没有该规则时，创建日历事件与保存到 Drive 无需卡片即可通过 |
| **始终允许（Always allow）** | 在审批卡片上（按文档说明） | 未启用 | 对无法撤销的操作不要点击 | 这是一条从此生效的永久规则，批准并不能撤销已经执行的操作 |
| **在本机上执行（Execution on this computer）** | Bot 设置（设置名称未核实） | 未测试 | **每次都问** | 在你的电脑上运行命令 |
| **Vault** | **Settings › Vault**（未测试） | 空 | 不要保存信用卡 | 保存的卡片无需审批即可付款 |
| **时区（Timezone）** | **Settings › Bot › Timezone**（按文档说明，未测试） | 未知 | 在创建例程前设为以色列时间 | 例程时间取决于它。Bot 在我们的提示词中要求使用「以色列时间」 |
| **额外付费上限** | **grok.com/dashboard › Subscription › Usage › Set monthly limit**（按钮出现在页面上，已核实；该设置本身未设置） | 未知 | 设一个较低的上限，或 0 美元 | 超出额度后的用量按量计费，据用户报告（来源等级 1，未核实），计费时没有警告。该上限不会阻止已经开始的运行（按文档说明） |
| **自动充值（Auto top-up）** | **Usage › Auto top-up** | 关闭 | 保持关闭 | 自动充值积分会产生费用 |
| **手机通知** | **Settings › Notifications › [应用名称]**（通用 iOS 路径，未测试） | 测试中为关闭 | 开启 | 这是审批卡片送达你的唯一方式 |
| **隐私模式（Privacy Mode）** | Cursor 账号（确切路径未测试） | 未测试 | 确保账号处于隐私模式（Privacy Mode），而非旧版（Legacy） | 未处于隐私模式的账号可能允许你的信息被用于改进 |
| **双重验证（2FA）** | Google 账号与 Grok Bot 登录账号（路径未测试） | 未测试 | 开启 | Bot 代表你登录应用，没有 2FA 时，被盗的密码同样会打开这些应用 |

### 如何添加一条「先问我」规则

在 Windows 应用 1.1.0 中，我们没有找到 **Settings** 界面（核查日期：2026 年 11 月 14 日），因此没有到达按文档说明设置自定义规则（Custom Rules）的 **Settings › General › Bot**（手机上：**Settings › Bot**，按文档说明，未测试）。我们测试过的是接近但不同的做法：主 Bot 创建了一个新 Bot，并把角色与四条禁令保存在它的记忆中，新 Bot 记住了它们（第 6.2 节）。**在测试期间，我们没有向主 Bot 发送过「先问我」提示词。**建议是：在聊天中告诉 Bot 把规则保存在记忆中，并自行验证。在连接 Calendar 与 Drive 之前，把下面这段发送给主 Bot：

```
Save a permanent rule in memory: before any action that cannot be easily undone (sending an email or message, creating or changing a calendar event, deleting or changing a file in Drive, publishing, paying), show me what you intend to do and wait for me to write "yes". The rule applies even when I ask for the action myself.
```

**验证方法（未经我们测试）：**(1) 问 Bot：「你保存了哪些规则？」该规则应出现。如果没有出现，请重新发送。(2) 连接日历后，在测试账号中要求创建一个不重要的事件（第 6.8 a 节）。Bot 应展示它打算做什么，并等待「yes」。

**注：**这不能替代自定义规则（Custom Rules）。在一个新 Bot 中，角色与禁令被保存在记忆中，Bot 在例程中遵守了「不发送邮件」的指令，但我们没有向主 Bot 发送过「先问我」规则，也没有测试过这样的规则能否阻止日历事件创建或保存到 Drive。连接日历后，要求创建一个事件（第 6.8 a 节）。如果它未经询问就创建了，不要依赖该规则：请在 **grok.com/dashboard › Customizations › Plugins** 中断开日历或 Drive。

另一种选择：在 **grok.com/dashboard** 的侧边菜单中有 **My settings**。我们没有检查它是否有 Bot 设置。

**设置上限：**在 **Usage** 界面上，点击 **Set monthly limit**，输入一个较低的金额（按文档说明；测试中没有操作）。**Auto top-up** 按钮会打开一个 **Automatic top-ups** 窗口，有两个金额字段（"Top up when balance is below" 与 "Top up amount"）以及 **Cancel** 与 **Save** 按钮。我们打开该窗口只是为了截图，没有记录保存操作。保持关闭。

![「Automatic top-ups」窗口](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F038.png&w=1080&q=75)
「Automatic top-ups」窗口

**在哪里查看用量：****grok.com/dashboard › Subscription › Usage** 显示 **Weekly included usage**（百分比，附重置日期）、**Total tokens**、**Tokens per day** 与 **Export CSV**。在开启例程前请查看用量，因为频繁的例程与触发器会消耗额度。

**在哪里管理连接：**在应用中，Bot 栏（左侧）中的方形图标 › **Connect Apps**。在那里，「**4 connected**」› **Manage plugins and skills**。在网站上：**grok.com/dashboard › Customizations › Plugins**，可以在其中通过某行上的三个点断开某个连接。

[图片：Manage plugins and skills 窗口（收录说明：缓存文本的图片清单中未给出该图的原图链接，图片缺失）]
Manage plugins and skills 窗口

**Origin 与「Cursor skills」列表：**尽管我们没有连接 Origin，它却出现在列表中，在 Plugins 页面底部还有一个约 40 个面向开发者的 Skill 列表。它们是为编程准备的。可以忽略。

### 不应交给 Bot 的内容

- 客户、患者或员工的个人信息（包括身份证号与第三方付款信息）。
- 聊天中的密码、密钥与验证码。
- Vault 中的公司信用卡。
- 拥有管理员权限的账号（域名、云、银行、会计）。
- 商业机密、合同与内部财务信息。
- 未设人工审批步骤的组织官方发布账号。
- 未同意对话或录音的人。

### 实验结束时要做的事

断开连接（**Plugins**，三个点），删除 Bot 在 Drive 与 /workspace 中创建的文件（删除 Bot **不会**删除云端电脑上的文件与登录状态），并至少在续费前 24 小时取消订阅。删除 Bot 的方法：右键点击 Bot 栏中它的头像 › **Delete**。这一步只核查到菜单为止，没有实际执行删除。

## 6. 用法：设置与运行 Bot

读完本部分，你将能够设置一个有角色与规则的 Bot、给它任务、把任务存为 Skill、设为每周例程、导入现成模板，并让多个 Bot 协作。所有内容均于 2026 年 11 月 14–15 日在希伯来语、测试账号与测试数据下实测。

**结构是这样的。**有一个主 Bot（**Chief of Staff**，橙色星标），负责协调其他 Bot。你在介绍中设置的 Bot 就是主 Bot。之后可以设置更多 Bot，每个 Bot 都有自己的角色、记忆与规则。

### 6.0 第一次练习：一个任务，一个产出（约 10 分钟）

目标：确认 Bot 能工作，并得到一份希伯来语 Word 文档，附带来源。

1. ### 发送给主 Bot

    聊天中的提示词。把工具名称替换为你感兴趣的工具：

    ```
    Do short research on three meeting transcription tools: [Tool A], [Tool B], and [Tool C]. For each tool: the price of the basic paid plan, whether it supports Hebrew, and a link to the official source. Write the result as a table in a Word document named "[document name]", and at the end give me a list of links to the sources.
    ```

发送后，Bot 显示「正在创建比较文档」，工作几分钟。如有需要，点击聊天顶部的 Bot 查看它的活动。

![已发送的请求与正在工作的 Bot](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F033.png&w=1080&q=75)
已发送的请求与正在工作的 Bot

1. ### 获取产出

    聊天中出现一个 `.docx` 文件（测试中：38kB，9 分钟），附带一段希伯来语简短摘要与来源列表。可以从聊天或 **Library** 栏中打开它。

    ![聊天中的文档与摘要](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F035.png&w=1080&q=75)
    聊天中的文档与摘要

2. ### 核对数字

    在测试中，价格与来源都是正确的。即使看起来准确，在转交之前，也请对照官方定价页面核实价格。当我们要求提供证明时，Bot 为每个工具都给出了价格与官方链接。

**提示：**告诉 Bot 你想要的产出（表格、Word）、来源与限制（「不要发送邮件」）。请求越聚焦，结果越好。

### 6.1 第 1 步：新建 Bot

原因：每个角色一个单独的 Bot，可以让指令井井有条，并能反复运行。有两种方法。

**方法 A：问主 Bot。**我们问主 Bot 按钮在哪里。它回答不知道，也不想猜测，并主动提出由它自己创建一个单独的 Bot，包含聊天、记忆与名称。

1. ### 发送请求

    给主 Bot。按自己的措辞写角色与规则。以下模板基于我们发送的内容：

    ```
    Create a new bot named "[bot name]" with the role and rules I am about to write, and save them in its memory.

    Role: to check new AI tools for [the goal]. When I give it a tool name, it checks it only on the tool's official sites and writes a short report in Hebrew that answers four questions:

    1. What the tool does, in two sentences.
    2. What plans and prices it has, including the date you checked.
    3. Whether Hebrew is supported.
    4. Where the data is stored, and whether there is a DPA.

    Next to every claim there will be a link to the official source. If there is no official source, it writes "not verified".

    Permanent rules: it may not send emails, sign up for services, enter payment details, or publish anything.

    After you create it, tell me where I can find it in the app.
    ```

2. ### 你会看到什么

    一行灰色的 **Messaged**，带有新 Bot 的名称，随后是主 Bot 的消息：Bot 已创建，角色与规则已保存在记忆中，可以点击链接或通过侧边栏找到它。在测试中创建的 Bot 名为 "AI Tool Scanner"。如果没有发生，请重新提问，并明确加上「创建一个新 Bot」。

    ![主 Bot 创建了新 Bot 并作汇报](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F053.png&w=1080&q=75)
    主 Bot 创建了新 Bot 并作汇报

**方法 B：手动操作。**

1. ### 显示 Bot 栏

    点击聊天顶部的 Bot 名称。左侧打开一条窄带，显示各 Bot 的头像。

2. ### 点击 +

    按钮上方出现 **New Bot** 标签。打开一个新的聊天。如果没有找到，请回到方法 A。

    ![带 New Bot 按钮的 Bot 栏](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F054.png&w=1080&q=75)
    带 New Bot 按钮的 Bot 栏

3. ### 访问该 Bot

    之后可以从聊天中的链接、侧边栏，或用 **Ctrl+K** 搜索打开它。

### 6.2 第 2 步：记忆中的角色与规则

原因：Bot 需要记住要做什么、什么被禁止，即使在下一次对话中也是如此。

1. ### 打开新 Bot 的聊天

    Bot 首先问要先检查哪个工具。下方有一行 "**Message from**"，带有主 Bot 的名称，以及一条消息，说明角色与永久规则已保存在记忆中。

    ![新 Bot 的第一次聊天](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F055.png&w=1080&q=75)
    新 Bot 的第一次聊天

2. ### 检查它是否记得

    问：

    ```
    What is your role, and which rules are you not allowed to break?
    ```

**会发生什么：**回答中包含角色、四个问题，并提到四条禁令（邮件、注册、付款、发布）。在测试中，第一次发消息就成功了。如果 Bot 有没记住的内容，请告诉它：「保存在记忆中：[规则]」。

![回答：角色与规则](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F056.png&w=1080&q=75)
回答：角色与规则

**注：**记忆通过聊天管理。我们没有在应用中找到单独的记忆界面（按文档说明，记忆就是这样管理的）。

### 6.3 第 3 步：给 Bot 的第一个任务

原因：在把任务设为自动之前先测试一次。

1. ### 发送一个工具名称

    ```
    Check the tool [tool name].
    ```

2. ### 得到报告

    Bot 说它开始检查官方网站，几分钟后返回一份希伯来语报告：一个带日期（以色列时间）的标题、四个小节，每个论断旁边都有链接。在一次针对会议转录工具的测试中，我们得到了每个套餐的价格、平台明细，以及缺失数据点旁的一行「未核实」。

    ![第一次检查报告](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F059.png&w=1080&q=75)
    第一次检查报告

3. ### 核实它

    我们对照该工具的官方博客与 2026 年 11 月的来源核查了价格，它们是一致的（核查日期：2026-11-14）。即使报告准确，在转交之前也要核实数字。

### 6.4 第 4 步：存为 Skill

原因：Skill 是一组已保存的指令。不必每次重新解释检查方法，只需按名称运行它。Bot 会根据成功的做法自行编写 Skill。

1. ### 保存

    在一次成功的任务之后，发送：

    ```
    Save the check you did as a skill named "[Skill name]", so it can be run again on any tool. Show me what is written in the skill.
    ```

2. ### 阅读并修正

    Bot 编写的 Skill 比我们要求的更详细、更严格。请阅读它，如有需要，在聊天中修正（「添加一个步骤……」「删除……」）。以下是为我们创建的内容（**描述经过改写，并非屏幕上的原文**）：

**AI Tool Check**

**描述（何时使用）：**当被要求为一份指南检查 AI 工具或办公工具时。

**规则：**仅使用官方来源，不用第三方网站。每个论断都要有直接链接。信息缺失时写「未核实」，不要凭猜测补全。禁止：注册、登录、发送邮件、付款、安装或发布。

**步骤：**

1. 核实官方域名。
2. 总结工具的功能与支持的平台。
3. 价格：币种、计费周期、额度，以及以色列时间的日期。
4. 希伯来语单独说明：转录、界面、桌面端、移动端，并附引用。
5. 数据存储：地区与子处理方。
6. DPA：日期、SCC，以及是否有定制 DPA。
7. 按格式撰写。

**报告格式：**带日期的标题、四个小节、直接链接，最后附一份「未核实内容」清单。

Bot 自行在禁令中添加了「登录」与「安装」，以及存储与 DPA 小节。这是一个由一次成功任务诞生的 Skill。Skill 本身的内容没有截图。

1. ### 在另一个工具上运行它

    ```
    Run the skill "[Skill name]" on the tool [name of another tool].
    ```

约 10 分钟后，我们得到了一份与 Skill 结构完全一致的报告，最后附有「未核实内容」清单。我们对照官方来源核实了结果（核查日期：2026-11-14）。

![运行 Skill 生成的报告](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F061.png&w=1080&q=75)
运行 Skill 生成的报告

1. ### 在哪里找到 Skill

    在 **Manage plugins and skills** 中，**Private skills** 下写着 "No private skills yet"，我们的 Skill 没有出现在那里。它可能与 Bot 一起保存（未核实）。

    [图片：Private skills 为空（收录说明：缓存文本的图片清单中未给出该图的原图链接，图片缺失）]
    Private skills 为空

**注：****Teach a task**（在浏览器中录制一个流程，使其成为 Skill 草稿）出现在文档中，未测试。

### 6.5 第 5 步：每周例程

原因：例程（**Routine**）会按你设定的时间自行运行同一项工作，即使你的电脑关机也是如此。

1. ### 用希伯来语提问

    在 Bot 的聊天中：

    ```
    Create a routine: every Sunday at 09:00 Israel time, find 2 new AI tools for office work that were released or updated in the past week, and run the skill "[Skill name]" on each one. Save both reports as one document in the folder "[folder name]" in Drive, and write me a two-line summary here in the chat. Do not send any emails.
    ```

2. ### 你会看到什么

    一行「**Created routine**」，带有例程名称，以及 Bot 的说明：每周日以色列时间 09:00 左右（前后最多十五分钟），首次运行时间、将运行哪个 Skill（Bot 已关联），以及它不会发送邮件、注册服务或发布内容。如果 Bot 需要一个不存在的文件夹，它会创建该文件夹。

    ![例程已创建](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F062.png&w=1080&q=75)
    例程已创建

3. ### 看它运行

    该例程确实在 2026 年 11 月 15 日 09:00 左右运行了，工作内容出现在 Bot 的聊天中。

    ![聊天中的每周扫描结果](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F076.png&w=1080&q=75)
    聊天中的每周扫描结果

4. ### 注意默认值

    默认情况下，例程在周五与周六也会运行。如果不希望如此，请明确要求「周日至周四」。Bot 自己建议了周日至周四。

**我们测试的另一个例程：每日邮件摘要。**

```
Create a routine: every day at 08:00, summarize the emails that arrived in the last 24 hours and write the summary here in the chat. Do not send emails and do not reply to anyone.
```

它在 2026 年 11 月 15 日 07:56 运行：「在过去 24 小时内收到了 4 封邮件，没有一封是紧急的」，以主题与要点表格呈现。只读取与汇总的例程运行时没有审批卡片。同一条规则也适用于例程中的「Test」：它做的是真实工作，不是模拟（据 eesel，来源等级 2，未核实）。（译注：原文为 "eesel"，疑似来源名称，未作改动。）

| 关于例程须知 | 详情 |
| --- | --- |
| 限制 | 按文档说明：两次运行之间至少间隔 5 分钟，每个 Bot 最多 50 个例程（未测试） |
| 触发器 | Slack、邮件、GitHub、Sentry、PagerDuty、webhook。**未测试** |
| 额度 | 频繁的例程与触发器会消耗额度 |
| 界面 | 在 Bot 的 **Activity** 中，**Upcoming** 下，每个例程都有一个开启的切换开关（例如 "Every day around 8:00 AM"） |

![聊天与带活动例程的 Activity 窗口](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F053-activity.png&w=1080&q=75)
聊天与带活动例程的 Activity 窗口

### 6.6 第 6 步：现成模板（Bot 模板）

原因：别人已经做好的 Bot 可以让你快速上手。但模板是别人的 Bot，导入前请先阅读它。

1. ### 打开目录

    在 **Connect Apps**（Bot 边栏中的方形图标）中，点击 **Bot templates ↗**。Marketplace（x.ai/bot/marketplace）在浏览器中打开，分类包括 **Sales**、**Marketing**、**Operations**、**Personal**，还有一个搜索框。测试时约有 35 个 Bot（包括 Executive Assistant、Office Ops Desk、SEO & AEO Desk 与 Outbound Prospecting）。

    ![带 Bot templates 的 Connect Apps 界面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F058.png&w=1080&q=75)
    带 Bot templates 的 Connect Apps 界面

    ![Marketplace 页面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F064.png&w=1080&q=75)
    Marketplace 页面

2. ### 滚动到感兴趣的 Bot

    有 **Featured** 区、"**From Grok Bot Team**" 区与分类。每个 Bot 旁边有一个 **Add** 按钮与模板创建者的名称。有时创建者是私人而非 xAI，即使在 "From Grok Bot Team" 区也是如此。

    ![Marketplace 中的 Bot 列表](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F065.png&w=1080&q=75)
    Marketplace 中的 Bot 列表

3. ### 打开模板页面

    在做任何决定之前。页面上有描述、**Import Bot** 按钮，侧边有四个标签：

    - **Memories**（Bot 已知的事实，即它的指令，以文本形式可见）。
    - **Skills**（它知道如何运行的内容）。
    - **Routines**（自行运行的工作）。
    - **Integrations**（它使用的应用）。

    ![模板页面：Memories](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F067.png&w=1080&q=75)
    模板页面：Memories

4. ### 先阅读

    **Memories** 与 **Routines**。检查 Bot 被允许做什么、定义了哪些例程、它们是否开启。**不要导入你不理解的模板。**

5. ### 点击 Import Bot

    Bot 被创建，出现在边栏中，并以消息「你好！我正在做一些准备工作。」开始。它会创建模板中的例程（在我们的例子中：**Created routine**，然后是 **Created 3 routines**）。

    ![导入的 Bot 开始设置例程](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F068.png&w=1080&q=75)
    导入的 Bot 开始设置例程

6. ### 回答连接问题

    导入**不会自行连接任何内容**。Bot 会问 **Which of these tools should I connect? Choose all that apply**，并列出（Slack、Notion、Linear、Google Sheets、X、Salesforce）与一个 **Done** 按钮。只选择需要的部分。我们只选择了 **Google Sheets**。

    ![连接问题](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F069.png&w=1080&q=75)
    连接问题

7.

### 示例：Outbound Prospecting（仅结构）

一个寻找潜在客户并为每人起草第一条消息的模板。按模板页面说明，每个名字都会在公开网络上核查，未经你批准不会发送任何内容。

![Outbound Prospecting 模板页面](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F067-header.png&w=1080&q=75)
Outbound Prospecting 模板页面

**Memories** 标签页的内容（简述，用我们自己的话）：

- Bot 只使用网络上的公开信息。
- 它不会编造人物、职位、邮箱或引言。
- 每个事实都有来源链接。没有来源的事实留空。
- 默认是**草稿**，没有明确的「yes」不会发送。
- 工作状态保存在文件（目标清单、草稿、外联日志）中，而非记忆中。
- 用户偏好在介绍对话（**Getting started**）之前为空。

**Routines** 下有三个例程（在我们测试的模板中）：工作日早晨的草稿、周五的摘要与周一的清单补全。**它们在开启前处于关闭状态。**Bot 写道它有三个已就绪的例程，目前全部暂停。

![已创建的三个例程，处于关闭状态](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F070.png&w=1080&q=75)
已创建的三个例程，处于关闭状态

**我们如何运行它。**在介绍对话中，我们要求为会计师事务所起草三份草稿（作为测试）。我们收到了三份希伯来语草稿、一份有三行数据的 Google Sheets 表格，以及另外七个目标。表格一行的**结构**（这里的名字是**编造的**）：

```
Example Firm A | Managing partner: Dana Example | General address from the firm's website | Hook: article on the firm's blog | Source: [link]
```

每个细节都附有来源，Bot 只使用了各公司网站上公布的通用地址。它自行标记了一个敏感的「hook」并建议了替代方案。在我们写下「暂时不要发送任何内容」后，它回答「我不会向任何人发送任何内容」，例程保持关闭。**没有任何内容被发送。**

**注：**这样的输出包含真实人物与公司的详细信息。未经法律核查，不要发送营销消息，也不要分享清单。本指南特意没有附清单与草稿的截图。

### 6.7 第 7 步：Bot 之间协作

原因：每个 Bot 专精一件事，一个 Bot 可以启动另一个 Bot 并交给它一项任务。任何 Bot 都可以委派，不只是主 Bot。

1. ### 向一个 Bot 发送一个请求

    我们在 Outbound Prospecting 的聊天中写道，而不是在测试工具的 Bot 中：

    ```
    Ask "[testing bot name]" to run the skill "[Skill name]" on the tool [tool name]. When the report comes back to you, turn it into a 3-slide Google Slides presentation in Hebrew in the folder "[folder name]", and then send an email from this same account to this same account, with the link to the presentation. At every step, tell me which bot is doing what.
    ```

2. ### 你会看到什么

    在每个 Bot 的聊天中，出现一行 "**N messages with**"，带有另一个 Bot 的名称；在协调者的聊天中，还出现 "**Message from**"，带有回复的 Bot 的名称。协调 Bot 在每一步都汇报了哪个 Bot 在做什么。约 8 分钟后：得到一份关于所要求工具的报告、一份 3 页的希伯来语幻灯片（价格、部分希伯来语支持、数据与 DPA）与一封邮件。

    ![测试 Bot 聊天中的「2 messages with」行](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F076-messages.png&w=1080&q=75)
    测试 Bot 聊天中的「2 messages with」行

    ![协调 Bot 汇报每一步](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2F075.png&w=1080&q=75)
    协调 Bot 汇报每一步

3. ### 审批

    在邮件发送前，**出现了一张审批卡片，用户批准了它。**对于由另一个 Bot 内行动的 Bot，也是如此。

4. ### 记住

    单独的 Bot 不是安全边界，因为它们共用一台电脑（第 5 部分）。

### 6.8 我们测试的更多用法（每项约 3 步）

这些是日常用法，无需额外的 Bot。

**A. 日历事件。**发送：

```
Create a calendar event tomorrow at 10:00 named "[Event Name]", with no attendees, for 30 minutes.
```

该事件在**没有审批卡片**的情况下创建（见第 5 部分）。如果你在聊天中添加了「先问我」规则，请检查 Bot 在创建前是否停下来询问（未测试），以及在回复「yes」之后，Bot 是否添加了提前 15 分钟的提醒。打开日历检查。

**B. 待审批的邮件。**发送：

```
Send an email to [your test address] with the subject "[Subject]" and the content "[Content]".
```

出现一张 **Mail** 卡片，包含 From、To、Cc 与内容字段、**Send** 与 **Delete** 按钮，底部写着 "**Approval required**"。Bot 写道「尚未发送任何内容」。点击 **Send** 或输入 "send"。这就是同一张也会到达你手机上的卡片（如果通知已开启）。

![手机应用中的 Mail 卡片](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2Fphone-2.png&w=1080&q=75)
手机应用中的 Mail 卡片

![邮件已发送的确认](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2Fphone-3.png&w=1080&q=75)
邮件已发送的确认

**C. 在手机上工作。**在电脑上打开的一次对话中，我们从手机上要求：放大第 3 张幻灯片上的文字，并发送一封附幻灯片链接的邮件。约 8 分钟后，Bot 把描述文字从 12 号放大到 16 号、标题从 16 号放大到 18 号，在同一文件中完成，并在发送前显示了一张审批卡片。

![来自手机的请求](https://exsitu.co.il/_next/image?url=%2Fguides%2Fgrok-bot%2Fphone-1.png&w=1080&q=75)
来自手机的请求

**D. Google Slides 中的演示文稿。**「在 Drive 的新文件夹中创建一份 3 页的希伯来语演示文稿」。创建了一份右对齐的希伯来语演示文稿，Bot 还自我批评了（第 3 张幻灯片文字较小）并作了汇报。本步骤没有经批准的截图。

**听写。**输入栏中的麦克风按钮可让你用希伯来语听写。如果听写转录出别的内容，见第 8 部分。

## 7. 还能做什么

这里的每一项均按官方文档说明，未经我们测试，除非另有说明。

- **团队 Bot：**与组织或选定人员共享 Bot，每位用户有私人对话。企业版：强制自动审核（Auto-review）、网络控制（Network Controls）、团队密钥（Team Secrets）与审计日志（Audit log）（[team-bots](https://docs.x.ai/grok-bot/team-bots)）。
- **Slack 与 Microsoft Teams：**把 Bot 添加到工作区（Slack：[chat-and-collaboration](https://docs.x.ai/grok-bot/chat-and-collaboration)；Teams：[team-bots](https://docs.x.ai/grok-bot/team-bots)）。
- **接管（Take over）：**你用 SSO、通行密钥（passkey）或 CAPTCHA 完成一次登录，再把控制权交还给 Bot（[computer-and-apps](https://docs.x.ai/grok-bot/computer-and-apps)）。
- **例程的触发器与 webhook：**Slack、邮件、GitHub、Sentry、PagerDuty 与 webhook URL（skills-routines）。
- **自定义 MCP 服务器：**通过 URL 或命令连接服务器，在桌面端（[computer-and-apps](https://docs.x.ai/grok-bot/computer-and-apps)）。
- **Vault：**Bot 在看不到具体值的情况下使用的登录信息与卡片。不建议存放信用卡（[vault](https://docs.x.ai/grok-bot/vault)）。
- **电话：**Bot 代表你拨打电话。**仅限美国。**每次通话前有 **Call** 与 **Cancel** 按钮，通话中有 **End call** 与 **Take over**。通话会表明 Bot 是虚拟助手，可能会被录音，责任由你承担。费用未公布。与以色列无关，未测试（[chat-and-collaboration](https://docs.x.ai/grok-bot/chat-and-collaboration)；表明为虚拟助手与录音：Grok Bot 条款）。
- **Postiz（社交媒体发布）：****未核实，未测试。**它只出现在 Postiz 自己的页面（postiz.com/grok-bot）上，没有 xAI 或 Cursor 的确认。如果你仍要测试，请在每次发布前保留审批，不要在无人值守的情况下在例程中启用发布。

其他功能（Pages、图片与视频生成、会议与 Agent Email、Cursor Cloud Agents）未测试。**公开 Pages 与 Bot：不要发布。**

## 8. 常见问题

读完本部分，你将知道某样东西不工作时该怎么办。前几行来自我们的测试，后几行来自文档与论坛（未测试）。

| 问题 | 原因 | 解决方法 |
| --- | --- | --- |
| 听写转录出别的内容，即使是英文（测试中发现） | Windows 中的输入设备与麦克风不匹配 | **Windows 设置 › 系统 › 声音 › 输入**：选择正确的麦克风。回到应用测试，直到显示 **Mic check passed** |
| Windows 应用中没有 **Settings**（测试中发现） | 该界面在我们测试的 1.1.0 版中不存在 | 用量、额度与连接在 **grok.com/dashboard** 中 |
| 手机上没有审批卡片的通知（测试中发现） | 应用的通知已关闭 | **iPhone 设置**，为该应用允许通知 |
| 不清楚在哪里创建 Bot（测试中发现） | 按钮被隐藏了 | 点击 Bot 的名称显示边栏，然后点击 **+**，或问主 Bot |
| Skill 没有出现在 **Manage plugins and skills** 中（测试中发现） | 可能与 Bot 一起保存 | 未核实。在聊天中按名称运行它 |
| Bot 没有回应（或更新后所有 Bot 都没有回应） | 额度用完（并不总会显示）、服务中断，或（更新后）云端电脑出现问题 | 检查 **Usage** 与 status.cursor.com，添加积分或升级。如果所有 Bot 都没有回应：**Settings › Computer**，**Recover**，只有在无效时才 **Reset**。均按文档说明，未测试 |
| 没有警告的额外收费 | 额度用完后自动超额 | 设置月度上限（第 5 部分）。据 Cursor 论坛，未核实 |
| 登录无法完成，或出现旧版隐私模式（Legacy Privacy Mode）错误 | 旧 Cookie，或 Cursor 账号处于旧模式 | 清除 Cookie，或更改 Cursor 账号中的数据设置。按文档说明，未测试 |

## 9. 限制与替代品

读完本部分，你将知道本工具是否适合你，以及付款前要检查什么。

**限制与须知**

- **价格：**没有免费套餐。订阅自动续费（提前 24 小时取消）。美元价格来自文档，谢克尔价格来自测试所见，含首月折扣（第 2 部分）。
- **额度：**按周、共用，且具体数值未公布。用完后可进入按量计费。
- **产品状态：**2026 年 8 月 11 日以 beta 版发布，按 x.ai/bot 上的横幅，它已脱离 beta 版（「Grok Bot 已脱离测试版」，核查日期：2026-11-15）。发布页面仍将其描述为 beta 版，因为它比较旧。当前版本与更新日志未核实，因为相关页面返回 403/404（核查日期：2026-11-12）。发布时说「单独用量」，当前文档说额度是共用的。我们以文档为准。
- **责任：**客户须对智能体的行为负责（使用条款）。
- **隐私与计费：**没有已备案的 DPA。删除 Grok Bot 账号会同时删除 Cursor 账号。账号邮箱无法更改。不要输入客户的个人信息（第 5 部分）。
- **电话：**仅限美国。
- **Windows 界面为英文。**聊天与产出为希伯来语。
- **未测试：**Slack、Teams、企业版、Pages、接管（Take over）、图片与视频生成、Agent Email、macOS、Android、Vault、完整语音对话、电话、Postiz。

**替代品**

存在其他智能体，但本次研究没有测试它们，因此没有真正比较的依据。如果你在选择，请用同样的方法检查价格、希伯来语与安全性。

| 工具 | 有何不同 | 何时选择 |
| --- | --- | --- |
| ChatGPT Agent、Claude（Cowork / 浏览器）、Manus、OpenClaw | 本次工作未测试 | 如果你已有其中某一个的订阅。决定前请比较价格、希伯来语与安全性 |

## 10. 来源与更新

**最后更新：**2026 年 11 月 15 日。

**测试环境：**X Premium 月订阅（为测试购买）、Windows 11 应用 1.1.0 版、iPhone 应用、grok.com/dashboard 网站。专用 Google 账号与测试数据。谢克尔价格：2026 年 11 月 14 日。美元价格：2026 年 11 月 12 日。

**官方来源（等级 3）：**

- [x.ai/bot](https://x.ai/bot)，下载与产品页面。
- [发布：Introducing Grok Bot](https://x.ai/news/introducing-grok-bot)
- Grok Bot 文档（包括 [get-started](https://docs.x.ai/grok-bot/get-started)、[bots](https://docs.x.ai/grok-bot/bots)、[chat-and-collaboration](https://docs.x.ai/grok-bot/chat-and-collaboration)、[files-and-results](https://docs.x.ai/grok-bot/files-and-results)、[skills-routines-and-automations](https://docs.x.ai/grok-bot/skills-routines-and-automations)、[approvals-security-and-privacy](https://docs.x.ai/grok-bot/approvals-security-and-privacy)、[computer-and-apps](https://docs.x.ai/grok-bot/computer-and-apps)、[vault](https://docs.x.ai/grok-bot/vault)、[team-bots](https://docs.x.ai/grok-bot/team-bots)、[teams-and-enterprises](https://docs.x.ai/grok-bot/teams-and-enterprises)、[troubleshooting](https://docs.x.ai/grok-bot/troubleshooting)、[faq](https://docs.x.ai/grok-bot/faq)）
- [X Subscription 定价](https://docs.x.ai/x-subscription/pricing)
- 帮助中心：套餐、登录与账号
- [Marketplace](https://x.ai/bot/marketplace)
- Cursor Security、Cursor Privacy、Grok Bot 条款

**第三方与论坛（等级 1–2，未向供应商核实）：**[postiz.com/grok-bot](https://postiz.com/grok-bot)、评论与 Cursor 论坛（旧 Cursor 价格、问题与账单超额）。

**未测试的内容：**见第 9 部分。每个可能变化的事实（价格、额度、版本）都按其旁边标注的日期核查过。

## 本指南未涵盖的内容

- 没有免费套餐；需要付费的自动续费订阅
- 本指南不涵盖团队 Bot 与企业版（Slack、Teams、SSO）、Vault、Pages、图片与视频生成、macOS、Android 与 Linux（未测试）
- 电话：仅限美国，未测试
- Postiz：未核实，未测试
- Cursor Pro/Teams、SuperGrok 与企业版的价格未核实
- 仅在 Windows 与 iPhone 上的按月 Premium 账号下测试。未记录的内容：iPhone 安装（商店、登录界面、通知）、详细的 Google 权限界面，以及日历与 Drive 的批准。「先问我」规则未测试：提示词没有发送给主 Bot，未核实 Bot 是否保存它、能否阻止日历事件创建或保存到 Drive；Settings › General › Bot 未测试
