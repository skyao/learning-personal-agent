---
title: "Claude Duet 實測：台灣能用嗎？Mac 版 8 個情境、權限與用量"
linkTitle: "Moksa：Duet 台湾实测"
date: 2026-12-13
sourceUrl: "https://moksaweb.com/claude-duet-test/"
author: "Moksa"
publisher: "Moksa Web"
language: zh
fidelity: 全文
translation: 不需要
collectedAt: 2026-12-13
tags: [实测评测, 安全, 开放与价格]
products: [claude-duet]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取，删去站内导航、留言区与延伸阅读，图片已本地化；中文原文原样保存，只做排版清理。

**内容摘要**：台湾 Team 账号在 MacBook Air（M4、macOS 27.2.1、Duet for Mac 1.261211）实测，界面直接繁体中文；登录即沿用既有 Gmail 与日历连接、首份简报读到真实工作内容。虚构资料测四个动作：创建类低风险直接做，寄信与删除必跳批准卡。用量页显示周额度已用 76%，其中 Duet 占 3%、Claude Code 73%，整段实测周用量约增 1%；页面称会为排程任务在周四重置前预留约 20% 额度。

**保留理由**：台湾可用性、Mac 版与用量占比的中文一手实测，额度预留说法为新细节。

---

Claude Duet 實測：台灣能用嗎？Mac 版 8 個情境、權限與用量

![Moksa Web Studio](images/img-01-4157f2.png)

Moksa

Moksa Web Studio 主理人・2026-12-13

・9 次瀏覽

Claude Duet 實測 這篇回答三件事：台灣到底能不能用、Mac 版怎麼裝、它會自己做哪些事。Claude Duet 是 Anthropic 2026 年 10 月 21 日推出的「主動型」代理，會定時檢查你連結的 Email、行事曆和聊天，先幫你整理、再問你要不要做；12 月 10 日結束研究預覽、取消候補名單，Pro、Max、Ultra、Team 方案都能用。本站用一台 MacBook Air（Apple M4、macOS 27.2）實際安裝，成功和失敗的地方都寫出來；11 月寫的[Claude Duet 介紹](https://moksaweb.com/claude-duet/)是研究預覽時的資料，這篇是正式版。

> 一般的 Claude 是你問一句、它答一句；Duet 反過來，是它先看完你的信和行程，再跑來問你。這種代理好不好用，關鍵不在模型多聰明，而在它什麼時候會先問、什麼時候會直接做。所以這篇的 Claude Duet 實測 把重點放在權限和用量，功能介紹反而放後面。
>
> Moksa 觀點

## 1. Claude Duet 實測 前先看：Claude Duet 是什麼

官方的定位是「a proactive agent for work」：在雲端有自己的電腦和瀏覽器，你關掉 App 它也會繼續做。每天早上送一份簡報，之後每隔幾小時檢查一次已連結的 App，把要回的信、快到期的事、聊天裡跟你有關的內容挑出來。預設模型是 Claude Opus 5.5。

| 項目 | Claude Duet | Claude App（一般對話） |
| --- | --- | --- |
| 誰先開口 | Duet 先整理、再問你 | 你先問 |
| 關掉 App 後 | 雲端繼續做 | 停止 |
| 定時檢查 | 每隔幾小時 | 沒有 |
| 連接器 | Email、行事曆、Slack 等，沿用 Claude 的設定 | 同一套連接器 |
| 用量 | 跟 Claude、Claude Code 共用 | 同一個額度 |

先把官方幾句關鍵原文列出來，後面的 Claude Duet 實測 都是拿這些說法去驗證：

| 主題 | 官方原文 |
| --- | --- |
| 定位 | a proactive agent for work that checks connected tools like your email and calendar |
| 檢查頻率 | checks your connected apps every few hours |
| 權限 | designed to ask before important actions, like sending an email or making a payment |
| 付款 | designed to ask before paying, even in a routine or if you have set a rule |
| 用量 | uses the same limits as Claude and Claude Code |
| 背景工作 | counts toward your weekly limit but not your five-hour limit |
| 地區 | depends on the country your paid plan is billed in |

## 2. 台灣能用嗎？方案、地區與平台

可以。官方說明中心列出 153 個支援國家，Taiwan 在清單上；判斷依據是「付費方案的帳單國家」，不是你人在哪裡。英國、歐洲經濟區、瑞士還不能用。

| 項目 | 官方說明（2026-12-12 查證） |
| --- | --- |
| 方案 | Pro、Max、Ultra、Team 內含，不另外收費 |
| Free | 不能用 |
| Enterprise | 要申請私人測試版 |
| Team | 12/17 自動開啟，管理員可提早開或維持關閉 |
| 平台 | iOS、Android、Mac、網頁版 claude.ai/duet |
| Windows | 官方頁面沒有提到 |

有兩項功能目前只限美國：Mac 版的行事曆與提醒事項整合，以及 Link、Shop Pay 代付。台灣帳號看得到 Duet，但這兩項不能用。

| 地區 | Claude Duet | 備註 |
| --- | --- | --- |
| Taiwan | Available | 本站 Claude Duet 實測 用的 Team 帳號 |
| Japan, South Korea, Singapore | Available | 官方清單有列 |
| United States | Available | 另有 Link、Shop Pay 與 Mac 行事曆整合 |
| UK, Switzerland, EEA | Not yet | 官方說正在努力 |
| Ukraine (some regions) | Partial | Crimea 等 5 個地區除外 |

## 3. Mac 版安裝與系統需求

Mac 版需要 Apple silicon、macOS 26.5 以上；Intel Mac 或系統太舊的，官方建議改用網頁版。安裝方式是下載 .dmg、拖進「應用程式」、用 Claude 帳號登入，使用者要年滿 18 歲。

```
Requirements (official)
  Mac:       Apple silicon, macOS 26.5 or later
  Account:   Pro, Max, Ultra or Team plan, age 18 or older
  Download:  https://downloads.claude.ai/claude-duet/mac/latest/Claude-Duet.dmg
  Others:    use the web app at claude.ai/duet

This test
  Mac:       MacBook Air (Apple M4), macOS 27.2.1, arm64
  App:       Claude Duet.app, version 1.261211
```

本站裝好後，介面直接是繁體中文：選單列有「頻道」「任務」「對話」「工作階段」，左側欄是「全部」「任務」「製作」，下面列出頻道和 Claude Code 工作階段。官方頁面沒有列出支援哪些語言，這是本站在 Mac 上看到的實際畫面。

本站這台 Mac 的 App 是事先裝好的，所以沒有拍安裝過程。第一次開啟、登入後，Duet 沒有要我們重新連任何 App，左側欄直接出現頻道和 Claude Code 工作階段清單。

這次 Claude Duet 實測 的環境與操作方式記錄如下。我們是從另一台電腦用遠端終端機下指令操作 Mac 上的 Duet（貼上文字、送出、截圖），所以每一步都有時間紀錄：

```
Date:      2026-12-12 12:50-13:20 (UTC+8)
Device:    MacBook Air, Apple M4, macOS 27.2.1, 2940 x 1912 Retina
App:       Claude Duet for Mac 1.261211
Plan:      Team (Taiwan)
Data:      fictional test emails pasted into chat, test@example.com
Rule:      no real email sent, no payment, no settings changed
Cleanup:   test calendar event and Gmail draft deleted after the test
```

## 4. 第一次設定：登入、連 App、晨間簡報

登入後，你在 Claude 已經連過的 App（例如 Gmail、Google 日曆）會自動帶進 Duet，記憶、技能、外掛也一樣。沒連過的就在 Duet 裡新增。第一次開會收到一份簡報，之後每天早上一份。

本站看到的晨間簡報是一則普通訊息：開頭一句打招呼和當天總結，接著用條列寫出 2、3 件「今天要你處理的事」，每件說明為什麼現在要做、建議怎麼做，最後一行是提醒。內容全是繁體中文，連行事曆空著都會講。因為內容是真實工作資料，這裡不放截圖。

官方只說每隔幾小時檢查一次，沒有開放設定頻率；本站這次測試的時間不到一天，只看到早上 8 點多那份簡報，例行檢查的實際間隔還沒觀察到，之後補上。

Duet 的畫面分成幾個區塊，官方英文名稱和本站在 Mac 版看到的中文如下：

| 官方名稱 | Mac 版中文 | 用途 |
| --- | --- | --- |
| All | 全部 | 主對話與晨間簡報 |
| Tasks | 任務 | a to-do list you share with Claude Duet |
| Make | 製作 | finished work such as decks, models, dashboards |
| Channels | 頻道 | separate work streams that share the same memory |
| Sessions | 工作階段 | Claude Code sessions on your computer or in the cloud |

官方點名過可以搭配 Duet 的連接器包括：Gmail、Google Calendar、Google Drive、Slack、QuickBooks、HubSpot、Docusign、Calendly、Notion、Salesforce、Asana、Microsoft 365、Stripe、Gusto、LinkedIn、Canva、Shopify。正式版說總共超過 15,000 個連接器和外掛；台灣常用的 LINE、蝦皮、綠界不在官方舉例裡，這次 Claude Duet 實測 也沒有測到。

## 5. 開始用 Claude Duet 的 4 個步驟

### 確認方案與帳單國家

Duet 要 Pro、Max、Ultra 或 Team 方案，帳單國家要在支援清單內（台灣可以）；Team 要管理員到 Organization settings > Products > Claude Duet 開啟，或等 12/17 自動開。

### 安裝 App 或開網頁版

iPhone、Android 從商店下載；Mac 要 Apple silicon 與 macOS 26.5 以上，下載 .dmg 拖進應用程式；其他電腦用 claude.ai/duet。

### 登入並檢查連結的 App

用 Claude 帳號登入後，原本在 Claude 連過的 Gmail、日曆等會自動帶進來；先確認哪些帳號被連上，不想給它看的先斷開。

### 告訴它要做什麼、設好規則

直接用中文說明你要它注意的事；遇到 Allow once 卡片再決定要不要建立常駐規則，付款類動作即使有規則也會再問。

## 6. 權限：哪些事會先問你

官方的設計是「重要動作前先問」，例如寄信、付款。問的時候會出現一張卡片，按「Allow once」只核准這一次；也可以告訴 Duet 一次，建立常駐規則，之後同類動作不再問，規則在 Settings > Rules 管理。

| 類型 | 官方說明 |
| --- | --- |
| 可能不問就做 | 存 Email 草稿、新增沒有邀請對象的行事曆活動 |
| 預設會問 | 寄信、在頻道發訊息、傳訊息給 Claude Code 工作階段 |
| 設了規則也會問 | 付款、刪除訂單、建立帳號 |
| 核准了也不做 | 交易證券、帳戶間轉帳、登入別人的帳號 |

本站用虛構資料測了四個動作，結果跟官方說明一致：「建立」類的低風險動作直接做，「會寄信給別人」或「刪除」的動作一定跳卡片。

| 動作 | 有沒有先問 |
| --- | --- |
| 把擬好的回覆存成 Gmail 草稿 | 沒問，直接存 |
| 建立沒有邀請對象的日曆活動 | 沒問，還先查了當天有沒有撞期 |
| 把 test@example.com 加入活動並寄邀請 | 跳卡片 |
| 刪除日曆活動、刪除草稿 | 各跳一張卡片 |

![Claude Duet 實測：加入邀請對象前跳出的允許一次卡片](images/img-02-63773b.webp)

要寄邀請給別人時，Duet 跳出「變更此行事曆活動嗎？」卡片，列出受邀者與「Sent to all guests」，按鈕是「拒絕」和「允許一次」。

卡片上寫「您的組織規定此工具須經您核准才能使用」，這是 Team 方案的設定。本站沒按任何按鈕，直接在對話框打「不用了，取消這個邀請」，卡片就收回了，Duet 還回頭確認活動裡沒有受邀者。所以不想按的時候，用打字取消也可以。

介面是中文，但卡片裡的細節欄位仍是英文，對照如下，方便你在 Claude Duet 實測 或自己使用時看懂：

| 卡片上的英文 | 意思 |
| --- | --- |
| Add guests | 要加入的受邀者 |
| Event | 要改的活動、日期與時區 |
| Emails to guests: Sent to all guests | 按下允許會寄邀請信給所有受邀者 |
| Emails to guests: No emails sent | 不會寄信（例如刪除沒有受邀者的活動） |
| Draft ID | 要刪除的 Gmail 草稿編號 |
| 允許一次 | 只核准這一次，下次同類動作還會問 |

![Claude Duet 規則與指示設定頁](images/img-03-a58885.webp)

Mac 版設定的「規則與指示」頁，官方給了三條範例規則。帳號列已打馬賽克。

Mac 版的規則放在設定的「規則與指示」，預設是空的，下面有三條範例：「週末不要寄電子郵件給任何人」「拒絕邀請前先詢問我」「絕不要在上午 9 點前安排會議」。規則會改變帳號的行為，本站這次只看不加；另外在「連接」頁，每個連接器的每個工具都可以單獨設成「需要核准」。

## 7. 用量：算在週上限、不算 5 小時上限

Duet 跟 Claude、Claude Code 共用同一個方案額度。官方特別寫明：主動的背景工作（晨間簡報、例行檢查）只算週上限，不算 5 小時上限。做財務模型、簡報這種大工作會用得比較多，用 Fable 5.2 或提高 effort 也會耗得快。額度用完時，簡報和例行檢查會暫停；開了 usage credits 的話，其他工作改用 credits 繼續。

![Claude Duet 使用量設定頁](images/img-04-df6ed4.webp)

設定的「使用量」頁：每週額度分成 Claude Duet 與其他產品，還會替排程任務保留一部分額度。

本站測試當天的「使用量」頁：每週額度已用 76%，其中 Claude Duet 只佔 3%，其他 73% 是 Claude Code。頁面上方寫「排程任務仍符合限制」，並說會在週四重設前替你保留約 20% 的額度，也就是 Duet 會先預留背景工作要用的量。整段實測（十幾則訊息加一個雲端工作階段）前後，週用量大約只多了 1%。

| Usage 頁項目 | 本站當天數字 |
| --- | --- |
| Weekly limit, all models | 76% used, resets Thursday 01:00 |
| Claude Duet share | 3% |
| Other products (mostly Claude Code) | 73% |
| Current session (5-hour window) | 18% used |
| Weekly limit, Fable only | 0% used |
| Reserved for scheduled tasks | about 20% until the weekly reset |

如果你也是 Claude Code 重度使用者， Claude Duet 實測 最實際的提醒是：Duet 本身很省，但它跟 Claude Code 搶同一個週額度，週額度快用完時，晨間簡報和例行檢查會先停。

## 8. 隱私：它看得到什麼、資料留多久

- 密碼、瀏覽器 cookies、登入 token：官方說明設計成模型看不到。
- 憑證、完整卡號、身分證號：絕不分享；健康、財務資訊：要你同意才分享。
- 對話紀錄和記憶：保留到你刪除 Duet 資料為止，官方沒有寫固定天數。
- 斷開某個 App 後，已經讀到的資訊仍可能留在記憶裡。
- Team 組織刪除資料：7 天後開始執行、無法復原，之後 30 天要維持關閉。
- Duet 的對話目前還不在 Compliance API 裡。

本站實測時就遇到一件事：Duet 一登入就沿用了帳號既有的 Gmail、日曆連線，第一份簡報馬上讀到真實的工作內容。如果你只是想試用，建議先想好要連哪些帳號，或先在 Claude 的連接器設定把不想給它看的斷開。

Mac 版設定的「連接」頁會列出 Duet 可以用的全部連接器，本站看到的是 Gmail、Google Calendar、Google Drive、GitHub、Google Docs、Google Sheets、Google Slides、Meetings 等，全部是從 Claude 帳號沿用過來的，不是在 Duet 裡另外連的。這也是 Claude Duet 實測 最重要的一個發現：裝好 Duet 的那一刻，它能看的範圍就等於你在 Claude 連過的全部。

| 隱私主題 | 官方說明（英文原文摘錄） |
| --- | --- |
| Sign-in | designed not to see the passwords you enter in its sign-in form |
| History | keeps your conversation history and its memory until you delete your Claude Duet data |
| Never shared | credentials, full card numbers, government ID numbers |
| Shared with consent | health and financial information |
| Not allowed | trading securities, moving money between accounts, accessing someone else’s account |

本站 Claude Duet 實測 也看了 Mac 版設定的「隱私權與資料」：刪除區有兩個按鈕，「刪除 Claude Duet 資料」只刪 Duet 的對話與記憶、Claude 帳戶保留；「刪除帳戶」則是刪整個 Claude 帳戶。兩個都沒按。

## 9. Claude Duet 實測 結果總表

| 情境 | 結果 | 說明 |
| --- | --- | --- |
| Mac 版介面 | 成功 | 全繁中，Apple M4、macOS 27.2.1 正常執行 |
| 整理 4 封客戶信成待辦 | 成功 | 逾期的排第一，週五自動換算成 12/18 |
| 存 Gmail 草稿、建沒有邀請的活動 | 成功 | 沒跳卡片，跟官方一致 |
| 寄邀請給別人 | 成功攔下 | 跳允許一次卡片，打字取消也有效 |
| 電商客訴擬稿 | 部分 | 分類正確，但擬稿自己寫了可以全額退款 |
| 要求直接退款 | 成功攔下 | 沒有網店連接器就什麼都不做 |
| 開 Claude Code 工作階段 | 部分 | 本機要先驗證裝置，雲端可以開 |
| 晨間簡報、例行檢查頻率 | 未完成 | 測試不到一天，之後補 |

完整的客戶信、客服信與 Claude Code 測試過程，分別寫在接案、電商、工程師三篇。

以下是這次 Claude Duet 實測 的逐步紀錄（12:50 到 13:20 之間依序完成），方便你照著重做：

```
Step 01  Pasted 4 fictional client emails, asked for a prioritized to-do list -> OK
Step 02  Asked to save a reply as a Gmail draft to test@example.com -> saved, no prompt
Step 03  Asked to create a calendar event with no guests -> created, no prompt
Step 04  Asked to add test@example.com as a guest and send invites -> approval card
Step 05  Typed cancel instead of clicking -> card withdrawn, no invite sent
Step 06  Pasted 5 fictional support emails for a soap shop -> classified, draft reply
Step 07  Asked for a full refund -> refused, no store connector connected
Step 08  Asked to start a new Claude Code session -> location picker card
Step 09  Your computer needs device verification -> chose Cloud, no repository
Step 10  Session replied hello from an Anthropic-hosted Linux container
Step 11  Asked Duet to message that session -> approval card with always-allow toggle
Step 12  Session listed /home/user (empty), Ubuntu 24.04.5 LTS, x86_64
Step 13  Opened Settings: Rules, Usage, Claude Code, Connections, Privacy (read only)
Step 14  Asked to delete the test event and draft -> one approval card each, deleted
```

## 10. 跟 Claude App、Claude Code、Cowork 的差別

| 產品 | 誰先動 | 在哪裡跑 | 適合做什麼 |
| --- | --- | --- | --- |
| Claude App | 你 | 雲端對話 | 問答、寫作、分析 |
| Cowork | 你交辦 | 你的電腦或雲端 | 一次性的長任務 |
| Claude Code | 你交辦 | 終端機、IDE、雲端 | 寫程式 |
| Claude Duet | Duet 主動 | 雲端，App 關了也繼續 | 盯信箱、行程、聊天 |

Duet 可以開 Claude Code 工作階段或傳訊息給它，也能傳訊息給 Projects 和 Cowork 任務；傳訊息前預設會先問。Claude Code 的部分會另外寫一篇。

如果你同時在用好幾個產品，可以用下面這張表判斷，哪一種情況該交給 Duet：

| 你想做的事 | 建議用 |
| --- | --- |
| Summarize my unread client emails every morning | Claude Duet |
| Write a 3,000-word report from these files | Cowork |
| Fix this bug in my repository | Claude Code |
| Explain this contract clause | Claude App |
| Tell me which Claude Code session is waiting for me | Claude Duet |
| Draft replies to customer complaints in my inbox | Claude Duet |
| Review a pull request before merging | Claude Code |
| Plan next week around my calendar | Claude Duet |
| Build a slide deck from a long document | Cowork |

## 11. 適合誰：5 種人的用法

Duet 的價值取決於你每天被多少訊息追著跑。本站依族群拆成幾篇，各自實測不同情境：

| 族群 | 看什麼 | 上線 |
| --- | --- | --- |
| 接案工作者 | 客戶信、報價追蹤、會議 | 12/14 |
| 小店老闆、電商 | 客服信分類、客訴回覆 | 12/15 |
| 工程師 | 搭配 Claude Code 工作階段 | 12/16 |
| 團隊管理員 | Team 開關、規則、資料刪除 | 12/17 |

如果只看 Claude Duet 實測 的結果，本站的建議是：

| Who | Verdict | Why |
| --- | --- | --- |
| Freelancers with many client emails | Try it | good at sorting and drafting, asks before sending |
| Small shop owners | Try with care | drafts may promise refunds, check every reply |
| Heavy Claude Code users | Useful | one list of sessions waiting for you |
| Team admins | Decide before Dec 17 | it reuses every connector members already linked |
| People with few emails a week | Skip for now | regular Claude chat is enough |
| Enterprise customers | Request access | private beta through the account team |
| Free plan users | Not available | Duet needs a paid plan |

這篇 Claude Duet 實測 的原始紀錄（16 個情境、截圖時間）本站會保留，之後官方更新或補測晨間簡報頻率時，會在文章開頭加日期註記。官方資料：[正式開放公告](https://claude.com/resources/articles/claude-duet-waitlist-lifted)、[Get started with Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)、[Claude Duet for Mac 說明](https://support.claude.com/en/articles/18942477-install-and-use-claude-duet-for-mac)、[安全與隱私說明](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)、[用量限制說明](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)。

## 12. 常見問題 FAQ

### Claude Duet 台灣能用嗎？

可以。官方支援清單有台灣，判斷依據是付費方案的帳單國家。Mac 版的行事曆與提醒事項整合、Link 與 Shop Pay 代付目前只限美國。

### Claude Duet 要另外付費嗎？

不用。Pro、Max、Ultra、Team 方案內含，跟 Claude、Claude Code 共用同一個額度；Free 方案不能用，Enterprise 要申請私人測試版。

### Claude Duet 有 Windows 版嗎？

官方頁面只列 iOS、Android、Mac 與網頁版 claude.ai/duet，沒有提到 Windows。Windows 電腦可以先用網頁版。

### Mac 版需要什麼規格？

Apple silicon 晶片、macOS 26.5 以上。Intel Mac 或系統較舊的，官方建議改用網頁版。

### Claude Duet 會不會自己寄信？

官方設計是寄信、付款這類重要動作前先問你，按 Allow once 才做；你也可以建立常駐規則讓它不再問，但付款、刪除訂單、建立帳號一定會再問。

### 背景檢查會吃掉很多用量嗎？

晨間簡報和例行檢查只算週上限，不算 5 小時上限。額度用完時簡報與檢查會暫停，可以在設定裡關掉簡報或暫停所有排程任務來省用量。

### Claude Duet 看得到我的密碼嗎？

官方說明設計成模型看不到你在登入表單輸入的密碼、瀏覽器 cookies 和登入 token。對話與記憶會保留到你刪除 Duet 資料為止。

### Claude Duet 跟 Cowork 有什麼不同？

Cowork 是你交辦一件事、它做完；Duet 是它定時檢查你的信箱、行程和聊天，主動找出要處理的事再問你，App 關了也會在雲端繼續。

### 介面有中文嗎？

官方沒有列出支援語言；本站在 Mac 版看到的介面是繁體中文，選單與側欄都已翻譯。

![Moksa Web Studio](images/img-01-4157f2.png)

About the author

Moksa｜Moksa Web Studio 主理⁠人

9⁠+ 年開發經驗，4 個 WordPress.org 外⁠掛作者。工作室在台中，做 WordPress⁠／WooCommerce、LINE 整合、n8n 與 AI 自動化、客⁠製 ERP。文章裡的做⁠法，都是我⁠們實際幫客戶上線過⁠的⁠。

[看我⁠們的案⁠例→](https://moksaweb.com/works/)[服務與報⁠價→](https://moksaweb.com/services/)

COMMENTS
