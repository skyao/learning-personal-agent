---
title: "Claude Duet 實測：用 Claude Code 的人什麼該交給它做？額度怎麼扣"
linkTitle: "Coolkid Duet 实测"
date: 2026-12-11
sourceUrl: "https://www.coolkidlab.com/column/claude-duet-review.html"
author: "Coolkid"
publisher: "Coolkid AI Lab"
language: zh
fidelity: 全文
translation: 不需要
collectedAt: 2026-12-11
tags: [实测评测, 开放与价格, 运行环境]
products: [claude-duet]
dateNote: "繁体中文原文保存"
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取；去掉了站内导航与分享按钮，站内相对链接改为绝对地址。繁体原文原样保存于分隔线下。

**内容摘要**：作者以台湾账号实测一个上午，确认 Duet 12-10 起免候补可用；清 Gmail 垃圾邮件先给选项、做完数分钟后才从促销额度扣 0.59 美元，寄信与改行程均先询问。Duet 开的本机 Claude Code session 中全域 CLAUDE.md、项目 CLAUDE.md、记忆、本地 skill、hooks、自动权限模式均生效，云端对话则读不到本地 skill 与全域 CLAUDE.md；封存仅单向同步、Duet 界面打「/」不跳 skill 清单、建议回覆在 Duet 内缺失。语音听写中文尚可、英文与数字漏听，默认大陆口音与简体输出。

**保留理由**：Duet 去候补后首批中文一手实测，逐项核对了 Duet 与本机 Claude Code 的设置生效边界。

---

專欄 · Claude Duet · 實測與額度

Claude Duet *實測*：用 Claude Code 的人什麼該交給它做？額度怎麼扣

![](images/img-01-316950.webp)[文 / Coolkid](https://www.coolkidlab.com/about.html)發布：2026-12-11閱讀約 12 分鐘

![](images/img-02-4585ce.jpg)

閱讀

中

摘要

Claude Duet 是 Anthropic 推出的個人助理 App，有自己的雲端電腦和瀏覽器，能幫你清信箱、跑任務，也能開一個接回你自己電腦的 Claude Code session（一次對話）。我測了一個早上的結論：日常雜事可以交給 Duet，真正的開發工作，還是電腦上的 Claude Code 比較好用。

- Claude Duet 是會在雲端幫你做事的個人助理，12/10 起不用候補，Pro、Max、Ultra、Team 方案都能用（歐洲經濟區、英國、瑞士除外）。
- 我的台灣帳號用得到。能不能領到促銷額度，以自己的使用量頁為準。
- 雲端對話讀不到電腦裡的設定；從 Duet 開的本機 session 則全部生效，所以開發還是在電腦上做。
- 額度跟 Claude、Claude Code 共用同一份，另有限時促銷額度。我清一次垃圾郵件從促銷額度扣了 0.59 美金，而且是過幾分鐘才扣款。
- 我的感覺是兩個 App 各有 80% 的功能，大部分重疊。使用量和帳戶資訊還是得回原本的 Claude App 看。

## Claude Duet 是什麼？

Claude Duet 是 Anthropic 做的獨立個人助理 App，有自己的雲端電腦和瀏覽器，你離開之後，哪怕個人電腦關機也會繼續做事。

依 [12/10 的公告](https://claude.com/resources/articles/claude-duet-waitlist-lifted)，Duet 每天早上寄一份簡報，告訴你什麼比較急、什麼可以等，預設跑 Claude Opus 5.5，但一樣可以改用 Fable 5.2。[10/21 的原始公告](https://claude.com/blog/claude-duet)也寫了限制：每幾小時才檢查一次連接的帳號，而且可能看錯對話串、判斷錯輕重緩急。

## Claude Duet 台灣可以用嗎？

可以。我的台灣帳號直接就能用，不用候補。

官方 12/10 公告寫的是 150 多個國家的 Pro、Max、Ultra、Team 方案可用，歐洲經濟區、英國、瑞士還沒開放。依同一篇公告，入口有 iOS、Android、Mac 的獨立 App，網頁版在 claude.ai/duet。我主要用手機版，使用量則是手機和網頁都看過。

促銷額度官方說法與我的經驗不同。我的台灣帳號在使用量頁看得到 Duet 促銷額度「已使用 $0 / $500 USD」，但[官方說明頁](https://support.claude.com/en/articles/18518702-claude-duet-promotional-credit)寫的資格是「11/23 前就有 Duet 和付費方案的部分美國帳號」。能不能拿到，以自己的使用量頁為準。

![手機使用量頁：每週限制、Duet 促銷額度，底部是「不計入 5 小時或每週限制」那行說明](images/img-03-2a2970.jpg)

手機使用量頁：每週限制、Duet 促銷額度，底部是「不計入 5 小時或每週限制」那行說明

## 哪些事 Claude Duet 會先問你？

寄信、改行程這類會對外產生動作的事，Duet 會先問；清垃圾郵件則會先給選項讓你選。我測了四件事：清信箱、寄信改行程、開瀏覽器、語音聽寫。

**清 Gmail 垃圾郵件。** 能刪，而且會先給選項，讓我選封存還是丟垃圾桶。做完那一刻，使用量頁額度還是 $0，過了幾分鐘才扣款，最後顯示 $0.59 / $500。

![網頁版使用量頁，扣款後](images/img-04-335a08.jpg)

網頁版使用量頁，扣款後

**寄信、改行程。** 這兩件 Duet 都先問過我。[官方 12/10 公告](https://claude.com/resources/articles/claude-duet-waitlist-lifted)的說法是比研究預覽期少問大約三分之一，需要你決定時會附建議，付款、刪除這類高風險動作仍會先問。我的實測只確認了寄信和改行程會問，沒有量過問的次數有沒有變少。

**雲端瀏覽器。** 可以完全交給 Duet 自己操作，也可以請 Duet 開瀏覽器，讓我即時看畫面、隨時接手。同一篇公告提到簽名或付款這類步驟，可以你做完再交還給它。

**語音聽寫。** 我自己打 90 分。中文還可以，英文和數字會漏聽。台灣帳號可以用，預設的「中文」竟然是普通話的大陸口音，輸出也預設簡體，明明 [Anthropic 的支援地區清單](https://www.anthropic.com/legal/supported-regions)裡沒有中國大陸。能不能改成台灣口音和繁體，目前還沒有找到辦法。

## Claude Duet 跟 Claude Code 差在哪？

Duet 的雲端電腦讀不到你電腦裡的設定，真正吃得到那些設定的，是 Duet 幫你開、接回自己電腦的 Claude Code session。

我先確認了這個 session 的來源。請 Claude 查了這個 session 的資料，來源是 iOS（我從手機發起），執行的地方是接回我自己的 Windows 電腦，不是雲端。

接著我逐項看哪些設定有生效，哪些沒有：

| 項目 | Duet 開的本機 session（我實測） | Duet 雲端對話（Duet 自己的回答） |
| --- | --- | --- |
| 全域 CLAUDE.md（放在電腦上、每次都會讀的個人規則檔） | 生效 | 不起作用 |
| 專案 CLAUDE.md | 生效 | 沒問過 |
| 記憶 | 生效 | 沒問過 |
| 只放在電腦裡的 skill（把常用做法寫成可重複呼叫的技能） | 生效 | 讀不到，只能用帳號裡的和內建的 |
| hooks（在特定時機自動跑的小程式） | 生效，開場與每則訊息都有觸發 | 沒問過 |
| 自動權限模式 | 生效 | 沒問過 |
| 介面 mod（改介面的外掛） | 看不到畫面，無法確認 | 用不到 |

右欄是我在 Duet 雲端對話問「雲端電腦能取代本機到什麼程度」之後，Duet 自己的回答。Duet 說只放在電腦上 skill 資料夾裡的 skill 讀不到、全域 CLAUDE.md 不起作用、電腦上的 mod 用不到，要用這些就得在電腦上開 Claude Code。

![Duet 雲端對話的回答](images/img-05-8d25ba.jpg)

Duet 雲端對話的回答

有一個補充。skill 和 CLAUDE.md 其實也能放進 Duet 雲端，做法是把內容用文字貼進 Duet 主對話。只是這樣等於要維護兩份。

我的結論是，實際工作還是電腦比較好用，Duet 的設計比較像個人助理。信箱、行程、網頁這些雜事交給它，開發留在電腦上。

## Claude Duet 開的 session，為什麼在兩個 App 對不起來？

同一個 session 在 Duet 和桌面 App 裡，有幾個狀態我看到對不起來，用的時候要留意。

好的一面先說：Duet 補上了以前的缺點，現在能在桌面 App 開新 session，而且不用個別設定 Remote Control（讓你從手機或網頁接手電腦上 Claude Code 對話的功能）就看得到舊 session。

還有一個意外：這篇文章的校對台是 Claude 做成的網頁，在桌面 App 會放在側邊打開。我在 Duet 裡點開，一樣顯示得出來，等於桌面 App 側邊的那個瀏覽器，在 Duet 裡也能用。

對不起來的有這幾件：

1. **封存只有單向同步。** 在桌面 App 封存，Duet 那邊馬上消失；在 Duet 封存，桌面 App 的 session 還在。要整理 session，在桌面 App 做。
2. **模型設定沒跟過去。** 我在 Duet 把模型切到 Fable，開新 session 仍是 Opus 5.5。當時「僅限 Fable」的每週限制已用 100%，所以我分不清是額度用完退回 Opus，還是 Duet 開的 Claude Code session 本來就不吃 Duet 的模型設定，要等額度重置後再測一次。
3. **建議回覆兩邊不一樣。** 下一節細講。
4. **打「/」不會跳出 skill 清單。** 從 Duet 開的本機 session 讀得到電腦裡的 skill，但在 Duet 介面打「/」，不會像桌面 App 那樣跳出可用的 skill 清單，要不要用某個 skill 只能靠 session 自己判斷。

我就遇到了：寫這篇文章的 session 裡，我的潤稿 skill 一直都在，session 卻沒有主動載入，是我問「有用那個 skill 嗎」它才補上。

所以在 Duet 裡要用某個 skill，直接在訊息裡點名。

## Claude Duet 沒有建議回覆，這個功能為什麼重要？

建議回覆是 Claude 先替你想好的下一句話，對沒工程背景的人來說，等於幫你指出還缺什麼，也能幫你想到一些暫時沒想到可以做的事。

桌面 App 的輸入框，會用淡色字先接好下一句。我截到的是「好，加入待辦」。

![桌面 App 輸入框的淡色建議](images/img-06-631763.jpg)

桌面 App 輸入框的淡色建議

Duet 的雲端對話沒有接下一句，但回覆下方會出動作按鈕，像是「在電腦上實測一次」。至於 Duet 開的本機 Claude Code session，這兩種我都沒看過有出現。

有一次在桌面 App，建議冒出「做完功能要加錯誤處理」，這句我自己根本沒想到。

我不是工程背景，開發的時候常常不知道還缺什麼，自己問不出下一個問題，這種提示就是在補這個洞。

動手做開發的本機 session 是最需要這個功能的，但在 Duet 裡沒有。

## Claude Duet 額度怎麼算？

Duet 沒有自己的額度，跟 Claude、Claude Code 共用同一份方案額度，複雜任務會用得比一般對話更多。

這是官方的說法。另外還有一筆限時的促銷額度，依[官方說明頁](https://support.claude.com/en/articles/18518702-claude-duet-promotional-credit)，期間是 2026/11/23 到 2027/1/8（美西時間），每週 500 美金，總共最多 3,500 美金。不用領、不用買，在「設定 → Usage」看得到。

規則有幾條：

- 使用量頁上有一行字：「此使用量來自促銷點數，因此不計入您的 5 小時或每週使用量限制」。也就是 Duet 用促銷額度做的事，不會吃 5 小時與每週限制。
- 每週沒用完的會作廢，不累積。
- 先扣促銷額度，扣完才吃方案額度。
- 不涵蓋 Duet 開的 Claude Code session、Cowork、快速模式、Pro 與 Team Standard 的 Fable，以及需要額外額度的長上下文。Max、Ultra 從 12/7 起在 Duet 裡用 Fable 有涵蓋。

這裡有一個我的推論：Duet 開的 Claude Code session 不在促銷範圍，所以在 Duet 裡開本機 session 做事，扣的應該是方案額度。我沒有實際對帳驗過。

另外是延遲扣款。清垃圾郵件做完時還是 $0，過幾分鐘才變成 $0.59。看餘額的時候別以為剛做完的事沒花錢。

## Claude Duet 出了，原本的 Claude App 還要留著嗎？

要留著。我的感覺是兩個 App 各有 80% 的功能，而且大部分重疊。

Duet 的雲端對話可以完全取代聊天版的功能，但看不到使用量、帳戶資訊和個人化設定，這幾件還是得回原本的 App。

官方對為什麼分成兩個 App，說得很少。10/21 的公告寫目前是獨立 App，之後依使用者回饋決定怎麼整合；12/10 的公告寫很多早期使用者喜歡有一個專門協調 Claude 工作的獨立 App。分開會維持多久我不確定，但我認為之後應該會合併成一個。

## Claude Duet 還有哪些地方沒測完？

最主要的兩個是早晨簡報和主動提醒。我只測了一個早上，第一份簡報還沒收到，一天會被提醒幾次、準不準也還沒觀察，測到之後會補進這篇。

- 早晨簡報：還在等第一份。
- 主動提醒：還在觀察次數和準確度。
- Fable 退回 Opus 的原因：要等週二額度重設後重測。
- 語音能不能改成台灣口音和繁體：目前沒辦法，之後看官方會不會更新。

[官方公告](https://claude.com/resources/articles/claude-duet-waitlist-lifted)提過可以設長期規則，例如某個 Slack 頻道直接發不用問，我沒有在用 Slack，所以也還沒測。

## Claude Duet 適合誰？

如果你要的是一個幫你顧信箱、行程、網頁雜事的助理，Duet 的設計就是衝著這個來的。

如果你用 Claude Code 做開發，我的做法是工作留在電腦上，Duet 當遙控器。Duet 能從手機開一個接回自己電腦的 session，全域設定、記憶、hooks 都生效。但建議回覆在那邊沒有，封存也只有單向同步。

想了解另一個會主動做事的助理，可以看[Muse 邀請碼怎麼填？Meta Muse 教學](https://www.coolkidlab.com/column/meta-muse-ai-guide.html)。

Claude Duet 是 Anthropic 推出的個人助理 App，有自己的雲端電腦和瀏覽器。雲端對話讀不到電腦裡的設定；從 Duet 開的本機 session 則全部生效，所以開發還是在電腦上做。額度跟 Claude、Claude Code 共用同一份，另有限時促銷額度，而且是過幾分鐘才扣款。日常雜事可以交給 Duet，真正的開發工作，還是電腦上的 Claude Code 比較好用。

## 名詞解釋

Claude Code
:   Anthropic 推出的 AI 寫程式工具，裝在自己電腦上，有桌面版也有終端機版，能直接讀寫你的檔案、跑指令，把你用中文描述的需求做成真的網站或工具。

session（工作階段）
:   跟 Claude Code 的一次對話，從開啟到結束算一個 session。同一個 session 裡 AI 記得前面講過的內容，開新的 session 就從頭開始。

Remote Control（遠端接手）
:   Claude Code 的功能：電腦上的 Claude Code 對話開著，就能從手機或網頁接手繼續下指令，實際的工作仍在你自己的電腦上執行。

CLAUDE.md（規則檔）
:   放在電腦上的文字規則檔，Claude Code 開對話時會自動讀進來。放在個人設定資料夾的是全域版，所有專案都生效；放在專案資料夾的只管那個專案。

skill（技能包）
:   Claude Code 的知識外掛：一個資料夾放一份說明書（SKILL.md），教 AI 特定領域的做事方法。對到相關任務時 AI 會自己翻出來照著做。

hook（掛鉤）
:   在工具的固定時機（開始對話、寫完檔案、結束回合）自動執行你指定動作的機制。像是幫 AI 設「進門要換鞋」的家規，設一次每次都自動生效。

mod（介面外掛）
:   改 Claude App 介面或行為的外掛，例如換主題、加側邊面板、加狀態列。裝在自己電腦上的 App 裡，只影響那一台電腦。

權限模式
:   Claude Code 決定「哪些動作要先問你」的總開關。2.1.258 版有六種：manual(危險動作才問)、acceptEdits(改檔案免問)、plan(只講計畫不動手)、dontAsk(不問，但沒核准過的直接擋)、auto(交給模型判官逐次決定)、bypassPermissions(全部跳過)。

Fable / Opus / Sonnet / Haiku（Claude 的四種等級）
:   同一家 AI 的四種型號：Fable 是最頂級的，再來是 Opus、Sonnet，Haiku 最快最便宜。量大又簡單的工作丟 Haiku，需要品質的才用 Opus 或 Fable，成本差很多。

fast mode（快速模式）
:   讓同一個模型更快輸出的開關：品質不變、講話變快，但每個 token 更貴，訂閱方案要另外用用量點數付費。它不是省額度模式，也不是降級成小模型；真要省額度，手段是把簡單任務換到小模型。

[全站名詞表 · 172 條 →](https://www.coolkidlab.com/glossary/)

[![Coolkid](images/img-07-6b99e9.webp)

Coolkid

AI Workflow 實踐者 · Build-in-Public 實驗者](https://www.coolkidlab.com/about.html)
[NEXT CHAPTER →
Muse 邀請碼怎麼填？Meta Muse 教學：IG 健檢與裝 skill](https://www.coolkidlab.com/column/meta-muse-ai-guide.html)

相關文章

- [![](images/img-08-188873.jpg)Claude 跟 Claude Code 差在哪？一份訂閱兩邊用](https://www.coolkidlab.com/newbie-pitfalls/claude-vs-claude-code.html)
- [![](images/img-09-d1f4e8.jpg)手機遙控 Claude Code：官方三條路我都用過](https://www.coolkidlab.com/newbie-pitfalls/claude-code-telegram-remote.html)
- [![](images/img-10-f3c469.jpg)Claude 額度幾點重置？當下查法與 5 招](https://www.coolkidlab.com/newbie-pitfalls/claude-code-usage-limits.html)
- [![](images/img-11-5a1a02.jpg)Claude Code Skills 教學：讓 AI 記住你的 SOP](https://www.coolkidlab.com/newbie-pitfalls/claude-code-skills-guide.html)

## 常見問題FAQ

Claude Duet 要付費才能用嗎？

依官方公告，Pro、Max、Ultra、Team 方案可用，用量跟 Claude、Claude Code 共用同一份方案額度。

Claude Duet 台灣可以用嗎？

我用台灣帳號實測，Duet 可以用。官方公告寫 150 多個國家可用，歐洲經濟區、英國、瑞士還沒開放。

Claude Duet 的 500 美金促銷額度，台灣帳號領得到嗎？

官方條款寫的資格是 11/23 前就有 Duet 和付費方案的部分美國帳號。我的台灣帳號在使用量頁看得到「已使用 $0 / $500 USD」，但能不能拿到，以自己的使用量頁為準。

Claude Duet 的額度什麼時候扣款？

我實測清垃圾郵件，做完當下額度還是 $0，過了幾分鐘才扣到 $0.59。看餘額時別以為剛做完的事沒花錢。

Claude Duet 能用我電腦裡的 skill 和 CLAUDE.md 嗎？

雲端對話不行，Duet 自己的回答是只放在電腦裡的 skill 讀不到、全域 CLAUDE.md 不起作用。從 Duet 開的、接回自己電腦的 Claude Code session 則都生效，這是我實測的結果。

還需要原本的 Claude App 嗎？

需要。Duet 的雲端對話能取代聊天版的功能，但看不到使用量和帳戶資訊，這兩件還是得回原本的 App。

不想錯過 Lab 的新文章？

訂閱後有新文章上線，就寄信通知你，點有興趣的進來看就好。

如果內容對你有用就太好了  
隨喜斗內

[請我喝咖啡](https://api.payuni.com.tw/api/uop/receive_info/2/3/U097287310/7mPIpt6sMzlSnBqA8UPuY)