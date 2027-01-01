---
title: "个人 AI 代理人完整比较（2026/12月）：Muse、ChatGPT Dots、Claude Duet、Grok Bot、Gemini、Microsoft Autopilot 与 Hermes"
linkTitle: "个人 AI 代理人完整比较"
date: 2026-12-10
sourceUrl: "https://velocitycurve.ai/blog/personal-ai-agents-comparison"
author: "李伟侠（Vincent）"
publisher: "维络曲线 Velocity Curve"
language: zh
fidelity: 全文
translation: 不需要
updatedAt: 2026-12-19
collectedAt: 2026-12-31
tags: [实测评测, 安全, 开放与价格]
products: [muse, dots, claude-duet, grok-bot, gemini-spark, microsoft-autopilot]
dateNote: "原文为繁体中文；文中称每月更新，2026-12-31 发现原文更新至 12-19 版（页面结构化数据 modified 12-25），已覆盖存档"
---

{{< source-info >}}

**收录说明**：直接下载繁体中文原文抽取正文，删去站内导航、作者卡片与文末订阅推广；相对链接已改为绝对地址。作者自述资料来自各家官方公告、说明文件、媒体报道与公开用户评测，治理评分卡依官方文件整理、非实际渗透测试；文中另讨论 Gemini Minis、Hermes Agent 与 OpenClaw，均不在跟踪清单内。

**内容摘要**：维络曲线完整比较（2026-12-19 更新版） Muse、ChatGPT Dots、Claude Duet、Grok Bot、Gemini Tasks、新版 Gemini agent、Gemini Minis、Microsoft Autopilot、Hermes Agent 与 OpenClaw 的功能、价格、执行环境、安全护栏与台湾可用性。文中称台湾现在能用的是 Muse、Dots（Plus 方案）、Claude Duet（需付费 Claude 方案）、Grok Bot 与 Gemini Tasks（是否在内以 App 显示为准），Microsoft Autopilot 与 12 月 14 日推出的新版 Gemini agent 尚未在台湾开放。作者以治理评分卡按代理人身份、权限隔离、高风险动作、凭证保护、活动纪录与企业管理逐项对照五款云端产品，并称只有 Gemini Minis 与 Microsoft Autopilot 让代理人拥有自己的企业账号。文中还按执行环境、技能沉淀、安全护栏与成本四点讨论各产品差异，并附企业选型建议表。

**保留理由**：这是中文圈少有的六款跟踪产品同表对照，含治理评分卡与台湾可用性，是已收英文案头对照之外的中文视角。

---

個人 AI 代理人完整比較（2026/12月）：Muse、ChatGPT Dots、Claude Duet、Grok Bot、Gemini、Microsoft Autopilot 與 Hermes

2026 個人 AI 代理人完整比較：Meta Muse、ChatGPT Dots、Claude Duet、Grok Bot、Gemini、Microsoft Autopilot 與 Hermes 的功能、價格、台灣可用性，加上治理評分卡與企業選型建議，每月更新。


本文在 AI 系統的位置

1. 應用與介面層
2. Agent 與模型層
3. 資料與整合層
4. 基礎設施與維運層
5. 治理與安全層

應用與介面層

2026 年下半年各大 AI 公司陸續推出個人 AI 代理人（Personal AI Agent），本文完整比較 Meta Muse、ChatGPT Dots、Claude Duet、Grok Bot、Gemini Tasks、新版 Gemini agent、Gemini Minis、Microsoft Autopilot、Hermes Agent 與 OpenClaw 的功能、價格、執行環境、安全護欄與台灣可用性，並以治理評分卡與選型決策表幫助老闆與決策者選出適合的工具，內容每月更新。

**最後更新：2026 年 12 月 19 日**（更新紀錄見文末）

## 30 秒重點整理

1. **想免費試用**：選 Meta Muse。12 月 9 日至 10 日陸續在台灣 App Store 與 Google Play 上架，有免費額度，生活雜事最順手。
2. **需要更廣泛的工作流與執行力**：選 Grok Bot（需付費綁 X 訂閱）。擅長設計、信件分類與多 Bot 分工，適合處理複雜的職場工作流程，但要預留用量預算。
3. **想要主動推進任務的幕僚**：選 Claude Duet（需付費 Claude 方案）。它會定期檢查你連接的帳號，整理好下一步，只有需要你決定時才來問你。
4. **企業導入**：最該看的是代理人有沒有獨立身分、權限能不能單獨收回、有沒有稽核紀錄，功能多寡反而其次。目前只有 Gemini Minis 和 Microsoft Autopilot 讓代理人擁有自己的企業帳號。
5. **台灣現在就能用的**：Meta Muse、ChatGPT Dots（Plus 方案）、Claude Duet（需付費 Claude 方案）、Grok Bot、Gemini Tasks（12 月起已擴大免費至 190 個國家與地區，台灣請以 App 實際顯示為準），以及開源的 Hermes Agent 和 OpenClaw。Microsoft Autopilot 尚未在台灣開放，12 月 14 日推出的新版 Gemini agent 分頁也還沒開到台灣，目前只有升級版 Gemini Live 的代理功能可以先試。

## 什麼是個人 AI 代理人（Personal AI Agent）

過去我們用 AI，是打開聊天視窗問一句、它答一句，視窗關掉，事情就停了。個人 AI 代理人換了一種工作方式：它有一台屬於自己的雲端電腦，裡面有瀏覽器、檔案和執行環境，你把事情交代下去，它會自己拆解步驟、登入網站、整理資料，就算你關掉 App、闔上筆電，它還在背景繼續做，只有需要你決定的時候才回來找你。

用比喻來說，聊天機器人像一位隨問隨答的顧問，個人代理人則像一位能自己跑腿的助理。助理越能幹，你交給他的權限就越多，所以這一波產品比的除了能力，還有一件事：你敢不敢把信箱、行事曆和信用卡交出去。

目前市場上的主流產品可以分成三個陣營：

1. **雲端代管的個人代理人**：Meta Muse、ChatGPT Dots、Claude Duet、Grok Bot、Gemini Tasks。開箱即用，門檻低，但受地區和平台規則限制。
2. **企業級代理人**：Gemini Minis、Microsoft Autopilot。跑在公司的 Google Workspace 或 Microsoft 365 裡，由 IT 管理，代理人有自己的企業帳號。
3. **開源自架代理人**：Hermes Agent、OpenClaw。軟體免費，跑在自己的電腦或伺服器上，資料自己掌握，但安全也要自己扛。

## 名稱釐清：這些產品各是什麼

這一波產品的名字很容易混淆，先把幾個常見誤會講清楚。

Muse 是 Meta 的代理人產品，背後的模型叫 Muse Spark，兩者不同；Meta AI 則是另一個聊天助理。Grok Bot 是 SpaceXAI（原 xAI，2026 年併入 SpaceX，以下統稱 SpaceXAI）與 Cursor 團隊合作開發的工作代理人，跟 X 上的 Grok 聊天機器人是不同產品。Dots 是 OpenAI 放在 ChatGPT 裡的常駐代理人，一個代理人叫一個 Dot。Claude Duet 是 Anthropic 獨立於 Claude 主程式之外的代理人 App，跟在你電腦上協作的 Claude Cowork 不同。

Google 的名稱變動最多。5 月推出的 Gemini Spark 已在 11 月 17 日正式改名為 Tasks（任務），就是 Gemini 輸入框下方的「對話／任務」切換；12 月 9 日推出的 Gemini Minis 則是另一個產品，給 Google Workspace 企業用戶使用。12 月 14 日（美國時間）Google 又推出新版 Gemini agent，放在 Gemini App 新增的「Agent」分頁，是 Spark、Tasks 之後的第三代個人代理人，官方預告之後對話與任務會逐步整合。Microsoft Autopilot 原名 Scout，是 Microsoft 365 Copilot 裡的常駐代理人。Hermes 也有兩個意思：Nous Research 的開源模型家族，以及同一個實驗室推出的開源代理人 Hermes Agent，本文指的是後者。

## 規格總表：雲端代管的個人代理人

| 比較項目 | Meta Muse | ChatGPT Dots | Claude Duet | Grok Bot | Gemini Tasks |
| --- | --- | --- | --- | --- | --- |
| 推出時間 | 2026 年 9 月 8 日 | 2026 年 9 月 29 日 | 2026 年 10 月 21 日研究預覽，12 月 10 日結束預覽 | 2026 年 8 月 11 日 beta，11 月 11 日 1.0 | 2026 年 5 月以 Spark 推出，11 月 17 日改名 |
| 核心定位 | 生活秘書：購物、旅遊、訂位、信件與行事曆 | 跨頻道的常駐助理，工作與生活都做 | 專業人士與小企業的工作幕僚 | 多個分工的數位員工團隊 | Google 生態系的任務管家 |
| 底層模型 | Muse Spark 系列 | GPT-6 Astra | 可自選，選項依方案而定；Claude Opus 5.6 與 Sonnet 5.6 陸續加入 | 自動選擇，介面不顯示模型 | Gemini 4 Hydrogen |
| 執行環境 | 每位用戶一台獨立 Secure VM | 自有雲端電腦加 Chrome | 自有雲端 VM，目前無法看它操作瀏覽器 | 同一帳號的所有 Bot 共用一台雲端電腦 | 每位用戶一台硬體隔離的 VM |
| 主要入口 | Muse App、muse.ai、WhatsApp | ChatGPT、Slack、Teams、電子郵件（陸續開放） | Duet App（iOS、Android）、claude.ai | 桌面 App、手機、X、Slack、Teams | Gemini App、網頁版 |
| 連接器與技能 | Meta 生態系、Gmail、行事曆與在地電商旅遊夥伴 | 數千個外掛，可調用 Codex | 6,000 多個連接器，沿用 Claude 帳號的記憶與技能 | 外掛加上示範教學（錄製最多 10 分鐘操作，存成技能） | 深度整合 Gmail、文件、試算表 |
| 高風險動作 | 結帳必須核准，購物用一次性卡號 | 獨立的自動審查系統把關 | 寄信、付款、簽約、刪除前必須核准；證券交易與轉帳一律禁止 | 預設先做，再由 Auto Review 攔下高風險步驟 | 購物與付款前必須確認 |
| 價格（美元／月） | 免費（每週額度）、Power 20、Maximum 100 | 含在 Plus 20、Pro 100 起 | 含在 Claude Pro 20、Max 100 起，與聊天共用額度 | 綁 X 訂閱：Premium 30、Super 100、Ultra 200 | 12 月起擴大至 190 個國家與地區免費（歐洲未開放） |

價格與功能幾乎每月變動，訂閱前請以官方頁面為準。

Google 12 月 14 日推出的新版 Gemini agent 尚未列入上表。它在 Gemini App 的 Agent 分頁，用單一持續對話處理提問與背景任務，免費提供，整合 Gmail、行事曆與雲端硬碟，可追蹤價格並用 Google Pay 結帳（僅限美國），也能代打電話給商家（僅限美國、加拿大、澳洲與紐西蘭）。同步升級的 Gemini Live 代理功能則支援掛斷後繼續在背景執行任務。開放地區見下方「台灣可用性與價格」表。

## 企業級 AI 代理人：Gemini Minis 與 Microsoft Autopilot

前面五個產品主要是個人訂閱。如果公司已經用 Google Workspace 或 Microsoft 365，要特別注意這兩個企業級產品，它們在治理設計上跟個人代理人有一個根本差別：代理人有自己的企業帳號。

| 比較項目 | Gemini Minis | Microsoft Autopilot |
| --- | --- | --- |
| 推出時間 | 2026 年 12 月 9 日（預覽） | 2026 年 9 月 25 日發表，11 月 17 日公開預覽 |
| 適用對象 | Google Workspace Business 與 Enterprise 方案 | 已有 Microsoft 365 Copilot 授權、參加 Frontier 計畫的美國企業 |
| 代理人身分 | 個人 mini 用你的帳號；團隊 mini 有自己的 Workspace 帳號、信箱、Drive、行事曆和雲端電腦 | 每個 Autopilot 有自己的 Entra 身分，代你做事時套用你的權限 |
| 預設權限 | 團隊 mini 一開始零權限，只看得到你分享的東西 | 預設關閉，由管理員依群組開放 |
| 治理工具 | 代理人登錄表、指定負責人、新的管理主控台；工具呼叫記在代理人名下 | Agent 365 統一管理代理人的觀察、治理與花費 |
| 模型 | Gemini 4 Neon 為主，管理員可選用 Claude Opus 5.5 與 Sonnet 5.5，OpenAI 模型即將加入 | 未公開完整清單 |
| 跨平台 | 可接 Microsoft 365 與 Slack | Teams、Outlook 與 Microsoft 365 文件 |
| 價格 | 尚未公布，Team Standard 提供 5 個席位 30 天試用 | 依用量計費 |

兩者都還在預覽階段，但官方文件已經透露不少治理細節，後面的評分卡會詳細說明。

## 開源自架代理人：Hermes Agent 與 OpenClaw

| 比較項目 | Hermes Agent | OpenClaw |
| --- | --- | --- |
| 開發者 | Nous Research，2026 年 2 月 25 日推出，MIT 授權 | 開源社群，MIT 授權 |
| 核心定位 | 會自己累積技能的長期夥伴 | 以通訊軟體當遙控器的自動化引擎 |
| 模型 | 任選：OpenAI、Claude、Gemini 或本地開源模型 | 任選 |
| 執行環境 | 自己的電腦或伺服器，也可由 Nous 代管；6 月起有桌面版 App | 自己的電腦或伺服器 |
| 主要入口 | CLI、桌面 App、Telegram、Slack、WhatsApp、Discord、Email | WhatsApp、Telegram、Signal、Slack、Discord 等 |
| 招牌功能 | 任務完成後自動把成功做法寫成技能檔，下次直接套用 | 外掛生態最大，社群最活躍 |
| 費用 | 軟體免費；模型費自付，或訂 Nous Portal（20、100、200 美元） | 軟體免費；模型與主機費自付 |
| 主要風險 | 安裝門檻；自動學習可能覆寫你手動調好的設定 | 頻繁更新可能弄壞原本的設定；背景心跳持續消耗 token |

## 四大關鍵差異：執行環境、技能沉澱、安全護欄與成本

### 執行環境：純雲端、共用電腦，還是自己的機器

Muse、ChatGPT Dots、Duet、Gemini Tasks 走純雲端路線，每位用戶一台獨立的虛擬機或雲端電腦。好處是手機關機、筆電闔上，任務照跑，而且跟你自己的電腦物理隔離。缺點是遇到需要登入公司內網，或網站封鎖雲端連線的情況，就無能為力。

Grok Bot 選擇讓同一帳號的所有 Bot 共用一台雲端電腦和瀏覽器登入狀態。研究 Bot 抓完資料，可以直接交給寫稿 Bot 接手，協作非常順，代價是 Bot 之間沒有安全隔離，SpaceXAI 自己的文件也明說不同 Bot 不構成安全邊界。

Hermes 和 OpenClaw 直接住在你的電腦或伺服器裡，可以操作本地檔案、執行指令、存取內網系統，自由度最高，風險也最集中。

### 技能沉澱：誰能越用越懂你

所有廠商都想把人類的工作流程（SOP）變成可以重複執行的技能，但路線不同。

Duet 直接沿用 Claude 帳號裡已有的技能、記憶和連接器，平常在 Claude 裡建好的工作方法，不用重教。Dots 則能調用 Codex 和 ChatGPT 的工作能力。

Grok Bot 走示範教學路線，你在它的電腦上實際操作一遍（最長錄 10 分鐘），它會把步驟轉成可排程的技能，最適合不會寫規則的人。不過官方也提醒，學出來的技能只是草稿，例外情況和核准條件還要自己補上。

Hermes 最有特色。它會在任務結束後自我復盤，把這次成功的做法寫成一份人看得懂的技能檔，下次遇到類似工作直接套用，越用越順。

### 安全護欄：誰最讓人放心交出信箱與信用卡

讓 AI 代理人讀信、結帳，最大的風險是間接提示詞注入（Indirect Prompt Injection）。舉例來說，代理人讀到一封藏有惡意指令的郵件，結果照著指令把機密資料轉寄出去。目前沒有任何一家宣稱完全解決這個問題。

Claude Duet 的防護最保守。寄信、付款、簽約、刪除之前，它都必須把動作攤開給你看，等你按下同意；證券交易、帳戶間轉帳、存取別人的帳號，則是就算你同意也一律不做。它也從來看不到你的密碼、瀏覽器 cookie 和登入憑證。代價是它問得最多，速度也最慢。

ChatGPT Dots 由一套獨立於 Dot 之外的自動審查系統（Auto-review）把關，背景研究在程式層面就限定為唯讀，密碼透過 1Password 或 ChatGPT 的密碼管理器填入。12 月起，Dot 陸續可以有自己的電子郵件地址，在 Plus、Pro 與 Business 方案能代你寄信給別人；內容和收件人只要你已經核准過，它寄出前就不會再問一次。

Meta Muse 有獨立的審查層 Sentinel 管理對外連線和真實憑證，信箱連接器會把一次性驗證碼和重設密碼連結藏起來，不讓代理人看到。技術設計相當完整，但很多使用者心理上仍會猶豫，要不要把生活中所有信件和購物紀錄交給 Meta。Meta 又在 12 月 18 日宣布 Interests 連接器，會把你和 Muse 的對話整理成興趣摘要，分享給 Facebook 與 Instagram，最早 2027 年 3 月 31 日起用於個人化廣告。這項功能在多數地區陸續推出，Meta 帳號裡還有 Facebook 或 Instagram 個人檔案的新用戶會預設開啟，啟用 Muse 時記得檢查這個設定。

Grok Bot 預設先做再擋，由 Auto Review 攔下高風險步驟，你可以設定最多 20 條「先問我」的規則。它用你的登入身分操作，對方系統的紀錄會顯示是你本人做的。Hermes 和 OpenClaw 則完全取決於你自己的設定：資料夾白名單、工具權限、對外動作的核准，任何一項沒設好，本地檔案就暴露在風險中。

### 成本：月費之外，用量才是關鍵

代理人在背景工作的每一分鐘都在消耗用量。Grok Bot 在 11 月初出現用量風波，很多付費用戶發現每週額度一下子就燒光，馬斯克也公開承認服務成本相對營收太高。Dots 和 Duet 的背景工作都計入原本的方案額度，代理人用得多，你自己能聊天的額度就少了。開源方案沒有額度被收緊的問題，但模型費要自己算，OpenClaw 用旗艦模型時，光是背景心跳每月就可能花掉 30 到 100 美元。

還有一筆帳不會出現在帳單上：代理人做錯要重跑，產出要有人複核。月費只是入場券，真正的成本藏在重跑次數和人工檢查的時間裡。

## AI 代理人治理評分卡

一般比較文多半從消費者角度出發：價格多少、能做什麼。企業導入要多問幾個問題。這份評分卡依據我們在 AI 治理系列中使用的三個問題設計：它能碰到什麼、最壞會做什麼、做了能不能撤銷。每一格依官方文件與公開評測整理，不打分數，因為這些產品變動太快，精確的分數反而會誤導。

三個問題和表格欄位的對應如下：

1. **它能碰到什麼**：看代理人身分、權限隔離和憑證保護。
2. **最壞會做什麼**：看高風險動作怎麼攔截。
3. **做了能不能撤銷**：實務上多數對外動作（例如已寄出的信）做了就收不回，所以重點在能不能追查與止損：看活動紀錄，企業級產品另外看緊急停止。

企業管理與成本可預測性兩列，則是企業採購時另外要評估的條件。

### 雲端代管的個人代理人（初版查核：2026 年 12 月 10 日；部分欄位已更新，見更新紀錄）

| 治理面向 | Meta Muse | ChatGPT Dots | Claude Duet | Grok Bot | Gemini Tasks |
| --- | --- | --- | --- | --- | --- |
| 代理人身分 | 用你的帳號 | 用你的帳號，可另設專屬信箱 | 用你的帳號 | 用你的帳號，紀錄顯示是你本人 | 用你的帳號 |
| 權限隔離 | 每人一台 VM | 自有雲端電腦，背景研究唯讀 | 自有 VM | 所有 Bot 共用一台電腦，Bot 之間無隔離 | 每人一台硬體隔離 VM |
| 高風險動作 | 先問再做 | 獨立自動審查 | 先問再做，部分動作永久禁止 | 先做再擋，可設規則 | 購物付款前確認 |
| 憑證保護 | Sentinel 管理，代理人看不到 | 透過密碼管理器填入 | 代理人看不到密碼與登入憑證 | 密碼與兩步驟驗證交回人類 | 透過 Google 密碼管理器（美國） |
| 活動紀錄 | 有活動紀錄 | 有任務檢視 | 每個任務有獨立頁面 | 以對話紀錄為主，稽核紀錄限 Enterprise 方案 | 有任務頁 |
| 企業管理 | 無 | 有 Business 方案 | Team 已開放，Enterprise 可申請封閉測試 | 有團隊與 Enterprise 方案 | 個人產品 |
| 成本可預測性 | 免費額度明確 | 背景工作計入額度 | 與聊天共用額度 | 11 月曾大幅收緊額度 | 12 月起 190 個國家與地區免費，歐洲除外 |

### 企業級與開源代理人（查核日期：2026 年 12 月 10 日）

| 治理面向 | Gemini Minis | Microsoft Autopilot | Hermes 與 OpenClaw |
| --- | --- | --- | --- |
| 代理人身分 | 團隊 mini 有自己的企業帳號 | 有自己的 Entra 身分 | 依你的部署方式 |
| 預設權限 | 團隊 mini 零權限起步 | 預設關閉，管理員開放 | 依你的設定 |
| 稽核紀錄 | 工具呼叫記在代理人名下，有代理人登錄表 | 由 Agent 365 統一管理 | 紀錄留在你自己的主機 |
| 緊急停止 | 預覽期沒有一鍵停止所有代理人的開關 | 管理員可依群組控管 | 自己關機即可 |
| 合規認證 | 預覽期 ISO、SOC 認證不涵蓋代理人；Vault 無法保留代理人紀錄；DLP 不掃描提示與產出 | 預覽期需另行評估，部分安全功能仍在有限預覽 | 無，由你自己負責 |
| 資料駐留 | 2027 年初陸續提供 | 依 Microsoft 365 租戶 | 完全自己掌握 |

看完這兩張表，可以發現一個趨勢：企業級產品開始讓代理人擁有自己的身分。這件事很重要，因為代理人用你的身分做事，出了錯，紀錄上就是你本人做的；代理人有自己的帳號，權限可以單獨設定、單獨收回，稽核時也分得清楚是人做的還是代理人做的。

## 台灣可用性與價格

| 產品 | 台灣能否使用 | 備註 |
| --- | --- | --- |
| Meta Muse | 可以，12 月 9 日至 10 日陸續在台灣 App Store 與 Google Play 上架 | 台灣定價：免費版；強力方案每月新台幣 650 元；極致方案每月新台幣 3,300 元。首波合作夥伴包括 momo、PChome、蝦皮購物、長榮航空、KKday、inline 等 |
| ChatGPT Dots | 可以，12 月 2 日起 Plus 方案全球開放 | ChatGPT Wallet 代結帳僅限美國 |
| Claude Duet | 可以，需有付費的 Claude 方案 | Anthropic 已在 12 月 10 日取消候補名單，對 Pro、Max、Ultra 與 Team 用戶開放 150 多個國家；台灣在 153 個開放國家與地區之內，帳單地區在台灣的付費方案即可使用，Duet 不另外加價 |
| Grok Bot | 可以，訂閱對應的 X 方案 | 在 X 訂閱下，Grok 聊天、Grok Bot 與 Cursor 的第一方用量共用同一個每週額度池 |
| Gemini Tasks | 12 月起擴大免費至 190 個國家與地區，台灣是否在內請以 App 實際顯示為準 | 代打電話、Google Pay 代結帳僅限美國 |
| 新版 Gemini agent | 尚未開放，首波為美國、加拿大、澳洲與南韓；升級版 Gemini Live 的代理功能已全球免費推出（不含英國與歐洲經濟區） | 報導稱 2027 年初擴大，台灣沒有確切時間 |
| Gemini Minis | 隨 Workspace 方案全球推出中 | 預覽階段，實際開通以管理主控台為準 |
| Microsoft Autopilot | 尚未開放 | 目前僅限美國 Frontier 計畫的企業 |
| Hermes Agent、OpenClaw | 不受地區限制 | 需要基本的安裝與設定能力 |

## 真實使用心得與常見問題點

### Meta Muse：最好上手，但辦事成功率參差

多數試用者對 Muse 的第一印象是好上手、設計細緻。Lenny's Newsletter 的 Claire Vo 認為它是她用過設計最好的個人代理人，但她請 Muse 上網買球鞋，結果不理想，改訂電影票就順利得多。Android Authority 的作者用了一週，請 Muse 定時搜尋二手商品，第一批結果很差，調整幾輪篩選條件後才變得好用。

信任是最大的門檻。TechRadar 的作者把信箱交給 Muse 後，它從郵件拼湊出一份他的生活側寫，他覺得那是一幅扭曲的畫像。另外，Amazon 在 9 月 20 日封鎖了 Muse，理由是 Muse 瀏覽時沒有表明自己是 AI 代理人。這提醒我們，代理人能不能完成任務，也取決於網站願不願意讓它進去。

### ChatGPT Dots：能力全面，但核准太頻繁

Dots 在 Claire Vo 的四方實測中，是唯一會主動反問演講邀約有沒有酬勞、是不是遠距的代理人，判斷力很像一位幕僚長。抱怨則集中在確認流程：有早期用戶訂一趟接駁車，要分三次按同意。個別記憶也無法查看或修改，想重設只能整個 Dot 刪掉。

### Claude Duet：最謹慎，也最慢

Duet 每隔幾小時檢查一次你連接的帳號，整理成晨間簡報，只有需要你決定時才出聲。在四方實測中，它找到了其他代理人沒發現的程式錯誤，但速度一直最慢，請求核准的次數也最多。Anthropic 自己也承認，它還是可能讀錯討論串、誤判事情的急迫性。

### Grok Bot：執行力最強，用量最讓人頭痛

Claire Vo 的四方實測中，Grok Bot 以 93% 的總分勝出，贏下 Figma 設計、信件分類和購物三項任務，她認為它是工作上最強的全能代理人。少數派一位作者建了 4 個分工的 Bot，最喜歡角色之間的記憶完全分開，但寫作 Bot 的產出還不理想，多半只拿來參考。最大的問題是用量：11 月有同時跑 50 個 Bot 的用戶說，同樣的工作突然要用掉 4 倍的用量；也有人說原本能撐 7 天的 200 美元方案，中度使用 14 小時就用完。

### Gemini Tasks：串接 Google 服務最省事

數位時代用 Google AI Pro 帳號實測 Tasks，請它讀取電子郵件規劃出差行程，並設定每週自動彙整產業新聞。跟一般對話模式相比，Tasks 會自己拆解步驟、搜尋並比較資料，還能把結果直接整理成 Google 試算表，關掉 App 後任務也會在雲端繼續跑。對整天用 Gmail、Google 文件和試算表的人來說，這是最不用額外設定的選擇。要注意的是，代打電話詢價、用 Google Pay 代結帳等進階功能目前只有美國能用。

### 新版 Gemini agent、Gemini Minis 與 Microsoft Autopilot：剛推出，實測還很少

新版 Gemini agent（12 月 14 日）和 Gemini Minis（12 月 9 日）都剛推出，公開資料仍以官方說明與報導為主。Microsoft Autopilot 的負責人 Omar Shahine 分享過自己的用法：他的 Autopilot 一次準備了 40 封回信草稿，依優先順序排好，放在私人佇列裡等他審閱，草稿不會自動寄出。我們會在台灣開放及實測資料增加後持續更新。

### Hermes 與 OpenClaw：開發者社群的兩派

社群的普遍看法是，想快速用通訊軟體遙控電腦做自動化，OpenClaw 外掛最多、上手最快；想把代理人當成長期夥伴，讓它自己累積技能與知識，Hermes 的記憶設計更穩。不少老手兩個一起用：OpenClaw 負責規劃和派工，Hermes 負責重複執行的任務。

## 選型決策表：個人與企業該怎麼選

### 個人與小團隊

| 你的情境 | 首選 | 理由 |
| --- | --- | --- |
| 一般上班族，想先免費試用 | Meta Muse | 台灣已上架，有免費額度，購物、旅遊、訂位最順手 |
| 重度使用 ChatGPT、Slack 或 Teams 的工作者 | ChatGPT Dots | Plus 方案即可啟用，工作與生活都能處理 |
| 重度依賴 Gmail 與 Google 文件的人 | Gemini Tasks | 與 Google 服務原生整合；12 月起擴大免費，台灣請確認 App 是否已顯示 |
| 中小企業老闆，不容許 AI 亂發信、亂刷卡 | Claude Duet | 核准設計最保守；台灣已開放，需有付費的 Claude 方案 |
| 行銷、電商與成長團隊，需要分工的重複流程 | Grok Bot | 多 Bot 分工與示範教學最強；要預留用量預算，並避免讓 Bot 碰到高風險帳號 |

### 企業與合規敏感產業

| 你的情境 | 首選 | 理由 |
| --- | --- | --- |
| 已用 Google Workspace 的企業 | Gemini Minis | 代理人有自己的企業帳號，IT 可以集中管理；預覽期合規缺口要先評估 |
| 已用 Microsoft 365 的企業 | Microsoft Autopilot | 與 Teams、Outlook 深度整合，納入 Agent 365 治理；目前僅限美國 Frontier 計畫 |
| 資料不能離開公司、需要地端部署 | Hermes Agent 或 OpenClaw | 跑在自己的伺服器，可接本地模型；需要技術人員負責安裝、更新與權限控管 |
| 金融、醫療等受監管產業 | 暫不建議全面導入 | 各家的合規認證都還沒涵蓋代理人行為，建議先做資安評估，從唯讀任務小規模試行 |

## 導入建議：先唯讀、再草稿、最後才放權

不論選哪一款，都不建議第一天就交出主信箱的寄信權和付款授權。比較穩健的做法分三步：

1. **先唯讀**：只連接一個帳號，並選擇唯讀權限，讓它整理、摘要、提醒，觀察它的判斷是否可靠。
2. **再草稿**：開放它擬稿，但所有對外信件、訂單都停在草稿，由你確認後才送出。
3. **最後才放權**：觀察一到兩週，確認幻覺頻率和判斷邊界都可接受，再逐步放寬，而且付款、刪除、對外發布這三類動作，建議永遠保留人工核准。

企業導入還要多做一件事：記錄每個任務實際花掉的用量、重跑次數和人工檢查的時間，用整體成本判斷值不值得，而不是只看月費。

## 評分方法與更新紀錄

本文資料來自各家官方公告、說明文件、科技媒體報導與公開的使用者評測，初版基準時間為 2026 年 12 月 10 日，後續變動見下方更新紀錄。治理評分卡依官方文件描述的設計整理，並非實際滲透測試結果；使用者心得多為單一評測者的經驗，僅供參考。目前沒有任何廠商公布官方任務完成率，也沒有大規模、條件一致的獨立評比。

本文每月更新一次，遇到重大產品變動會即時更新。

**更新紀錄**

1. 2026 年 12 月 10 日：初版發布。涵蓋 Meta Muse（含 12 月台灣上架）、ChatGPT Dots、Claude Duet、Grok Bot、Gemini Tasks、Gemini Minis、Microsoft Autopilot、Hermes Agent、OpenClaw。
2. 2026 年 12 月 13 日：更新 Claude Duet 的開放狀況（取消候補名單、台灣開放、Team 方案已開放）。
3. 2026 年 12 月 19 日：新增 Google 12 月 14 日推出的新版 Gemini agent 與升級版 Gemini Live；更正 Gemini Tasks 已擴大至 190 個國家與地區免費。

## 參考資料

1. Meta，Introducing Muse：<https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/>
2. 聯合新聞網，Meta 個人 AI 代理 Muse 台灣上線：<https://udn.com/news/story/7270/9931240>
3. TechRepublic，Amazon Blocks Meta's Muse AI Agent：<https://techrepublic.com/article/news-amazon-blocks-meta-muse>
4. TechRadar，I tried Meta's new Muse AI agent：<https://www.techradar.com/ai-platforms-assistants/i-tried-metas-new-muse-ai-agent-its-incredibly-useful-but-handing-it-my-digital-life-felt-deeply-uncomfortable>
5. Android Authority，I tried Meta Muse for a week：<https://www.androidauthority.com/meta-muse-one-week-later-hands-on-3718233/>
6. Lenny's Newsletter，How I AI：Grok vs Dot vs Muse vs Duet：<https://www.lennysnewsletter.com/p/how-i-ai-grok-vs-dot-vs-muse-vs-duet>
7. Android Headlines，ChatGPT Dots 開放 Plus 用戶：<https://androidheadlines.com/2026/12/openai-chatgpt-dots-plus-mobile-app-update.html>
8. eesel，OpenAI Dots review：<https://www.eesel.ai/blog/openai-dots-review>
9. Anthropic，Introducing Claude Duet：<https://www.claude.com/resources/articles/claude-duet>
10. Anthropic，Claude Duet Safety, Privacy, and Security：<https://claude.com/resources/articles/claude-duet-safety-privacy-and-security>
11. SpaceXAI，Introducing Grok Bot：<https://x.ai/blog/introducing-grok-bot>
12. eesel，Grok Bot review：<https://www.eesel.ai/blog/grok-bot-review>
13. 少數派，Grok Bot 使用心得：<https://sspai.com/post/116250>
14. TechNews 科技新報，馬斯克承諾改善 Grok Bot：<https://technews.tw/2026/11/10/elon-musk-pledges-to-improve-grok-bot/>
15. 數位時代，Gemini Tasks 完整教學：<https://www.bnext.com.tw/article/93269/gemini-tasks-tutorial>
16. CNBC，Google Gemini minis：<https://www.cnbc.com/2026/12/09/google-gemini-minis-ai-agents.html>
17. Sulat，Google adds minis to its Gemini agent：<https://news.sulat.com/2026/12/10/gemini-minis/>
18. The New Stack，Copilot agents identity and runtime：<https://thenewstack.io/copilot-agents-identity-runtime/>
19. Microsoft Tech Community，Autopilot：Meet your trusted personal teammate：<https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/autopilot-meet-your-trusted-personal-teammate/4572611>
20. Kilo，OpenClaw vs Hermes Agent：What Reddit Says：<https://kilo.ai/articles/openclaw-vs-hermes-what-reddit-says>
21. Atlas Cloud，Grok Bot 價格與使用限制說明：<https://www.atlascloud.ai/zh-TW/blog/tips/grok-bot-pricing-and-usage-limits-explained>
22. CNBC，Google overhauls its Gemini AI agent to better compete with Muse and Dots：<https://www.cnbc.com/2026/12/14/google-gemini-ai-agent-redesign.html>
23. 免費資源網，Gemini Agent 台灣能用嗎：<https://free.com.tw/gemini-agent/>
24. Android Headlines，Gemini Tasks 免費擴大至 190 個國家與地區：<https://www.androidheadlines.com/2026/12/google-gemini-tasks-free-expansion-190-countries.html>
