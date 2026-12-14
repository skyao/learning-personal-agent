---
title: "Meta Muse 實測：它有自己的電腦，也想要你所有帳號的鑰匙"
linkTitle: "Coding.Catz 台湾八项实测"
date: 2026-12-12
sourceUrl: "https://starburst.coding-catz.com/research/meta-muse/"
author: "Coding.Catz"
publisher: "Coding.Catz"
language: zh
fidelity: 全文
translation: 不需要
collectedAt: 2026-12-13
tags: [实测评测, 安全, 隐私, 连接器]
products: [muse]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取，删去页首分类行与文末追踪链接；图片已本地化，演示视频以原站链接保留。中文原文原样保存，只做排版清理。文末汇总的账号被盗与被锁为用户自述，文中已注明未证实与 Muse 有关。

**内容摘要**：台湾上线后免费版网页端 8 项实测（Windows 沙盒 Edge、无付款资料），全天用掉每周免费额度 4%。查资料、写工具、排程数字与官方源逐项吻合（TGA 16/16、Steam 与美股价格全对，隔天 12-12 核对排程准时跑），Podcast 一则新闻查无实据。Meta 账号登录即自动连接 FB、IG、Threads 且 Muse 内无断开按钮；把三连接器共 46 项权限全改「拒絕」后读帖被政策拒绝、连公开搜索也被挡，但仍能叫出账号名。购物比价后加购物车时直接弹出「安全儲存」索要虾皮账号密码，未走到付款前确认；二次重测时无「停止任務」按钮。

**保留理由**：中文圈少见的系统化八项实测加权限防火墙验证（46 项全拒的实际效果），与已收 allenusesai、ihchk 角度不同。

---

Meta Muse 實測：它有自己的電腦，也想要你所有帳號的鑰匙

Muse 12/10 在台灣上線，隔天就傳出盜帳號災情。我們在 Windows 沙盒用網頁版跑了 8 項任務：查資料、寫小工具、做 Podcast 都過關，但一登入就自動接上 FB、IG、Threads，加入購物車還要你交出蝦皮密碼。權限全改「拒絕」實測有效。

> **⚠️ 先講結論：Muse 可以用，但先別把私人帳號交給它。**
>
> 它是一台**有自己電腦**的 AI 代理，會自己開瀏覽器、寫程式、排程每天跑。我們實測 8 項，**查資料、寫小工具、做 Podcast 都過關，數字對照官方全部吻合**。
>
> 但它也有兩個讓人放不下心的地方。第一，**用 Meta 帳號一登入，FB、IG、Threads 就已經自動接上了**，而且在 Muse 裡斷不掉。第二，**要它幫你加入購物車，它會直接開口要你的蝦皮密碼**。台灣上線才一天，網路上就出現一堆盜帳號、密碼被迫改、帳號被鎖的回報。
>
> **好消息是：有解，而且我們實測過了。** 把 FB、IG、Threads 共 46 項權限全改成「拒絕」之後，再叫它讀我們的貼文，它直接回「內容讀取被政策拒絕」，連公開搜尋都擋。只是它還叫得出你的帳號名稱，**擋得住讀內容，擋不住它知道你是誰**。
>
> 一句話：**龍蝦要你把電腦交給它；Muse 自備電腦，只要你把帳號交給它。**

## 實測結果一覽

|  | 任務 | 結果 |
| --- | --- | --- |
| ✅ | 整理 TGA 2026 得獎名單 | 16/16 項跟 TGA 官網一致；但出處全是二手報導 |
| ✅ | 做一個 Steam 上架檢查表 | 5 分鐘寫出 36 項 React App，勾選會保存，倒數和逾期標紅都正確 |
| ✅ | 追蹤 3 款遊戲的 Steam 史低 | 6 個價格全對，自己建了每天檢查的排程 |
| ✅ | 追蹤 9 檔美股 | 收盤價、漲跌幅 9/9 全對，也知道台灣白天要用前一天的收盤 |
| ✅ | 做一個橫向捲軸小遊戲 | 約 2 分鐘做出能玩的單檔 HTML，加第二關 1 分多鐘 |
| ⚠️ | 每天做一集遊戲新聞 Podcast | 9 分鐘做出雙主持人中文節目＋真的 RSS；但有一則新聞疑似是掰的 |
| ⚠️ | 記住「我用 Unity」 | 開新對話也記得；但它的任務紀錄卻寫「沒找到偏好」 |
| ❌ | 比價後加入購物車 | 比價成功，蝦皮最便宜；加購物車時直接要你交出蝦皮帳密 |

## 先做這 6 件事再用

1. **把社群權限全改成「拒絕」**：到「設定 → 連接器」，FB、IG、Threads 是登入時就自動連上的，**Muse 裡沒有中斷按鈕**。要真的斷開，只能去 Meta 帳號管理中心移除，但那會牽動其他 Meta 服務。我們的做法是把三個連接器共 46 項權限全部改成「拒絕」，連背景同步也是。改完後請它讀我們最近的 IG 和 Threads 貼文，它回「內容讀取被政策拒絕」，連公開搜尋也被擋，代表**改成拒絕是有效的**。不過它還是叫得出帳號名稱：拒絕擋得住讀內容，擋不住「它知道你是誰」。
2. **不要把電商或信箱帳密存進它的「安全儲存」**。
3. **權限維持「重要動作先問我」**，不要改成一律允許。
4. **關掉訓練開關**：「設定 → 資料控制項 →協助改善我們的 AI 模型」預設是開的。關掉之後，只對之後的對話有效。
5. **Meta 帳號開雙重驗證或 Passkey**。想放心玩的話，可以用另一個不綁主力社群的帳號。
6. **認明正版**：開發者要是「Meta Platforms, Inc.」。另外，它會一直推薦你安裝「Muse for Chrome」，裝了就等於讓它操作你電腦上已經登入的瀏覽器。

![沒手動接，FB、IG、Threads 就已經是「已連結」](images/img-01-0915a0.png)

![權限全改「拒絕」後，請它讀貼文被政策擋下，但它仍叫得出帳號名稱（帳號已遮）](images/img-02-b1dbf9.png)

![訓練開關預設是開的，關掉的位置在「設定 → 資料控制項」](images/img-03-de8d1d.png)

## Muse 是什麼

Muse 是 Meta Superintelligence Labs 做的個人 AI 代理。你交代一件事，它會拆成計畫，在**雲端屬於它自己的虛擬電腦**上開瀏覽器、寫程式、查資料，還能建立每天自動執行的排程。它 9/8 在美國上線，12/10 來到台灣，首波串接 momo、PChome、蝦皮、長榮、KKday 等 11 家在地服務。

| 項目 | 內容 |
| --- | --- |
| 哪裡能用 | iOS／Android「Muse from Meta」、網頁 muse.ai、WhatsApp |
| 免費版 | 每週有額度上限，模型是 Muse Spark 1.3（它自己說的，介面上沒有模型可以選） |
| 付費版 | 跑 Muse Wonder。**網頁版比 App 便宜**：強力每月 NT$530（App NT$650）、極致 NT$2,700（App NT$3,300） |
| 邀請碼 | 新帳號註冊後 48 小時內可以兌換一次，雙方各拿 10 億符元 |
| 台灣還沒開放 | 即時語音、Muse Charm 硬體 |

## 我們怎麼測

- 環境：Windows 沙盒裡的 Edge 開 muse.ai，網頁版、免費方案，沒有任何付款資料。
- 原則：不付款、不寄信、不另外連帳號；提示詞照原文送出，每個數字都拿官方來源逐一對照。操作由腳本照固定步驟進行。
- 一整天跑完 8 項，只用掉**每週免費額度的 4%**。不過頁面只顯示整數百分比，所以單項各用多少看不出來。

## 逐項實測

### 查資料：答案對，出處偷懶

我們請它整理 TGA 2026 主要獎項的得獎名單並附出處，約 16 秒就給了 16 項，我們把 TGA 官網全部 30 個獎項抓下來逐條比對，**16/16 全對**，連最佳美術指導這種冷門獎項也沒錯。

![TGA 2026 得獎整理，每項都附來源連結](images/img-04-388059.png)

問題出在出處：16 項幾乎全掛同一篇 Gadgets360，沒有一條連到 TGA 官網；而且**所有連結都先繞過 l.meta.ai 轉址**，等於你點出去的每一下，Meta 都知道。

### 寫小工具：它真的在寫程式

請它做一個「獨立遊戲上架 Steam 前檢查表」。狀態列依序跑過：搜尋 Steamworks 文件 → 寫資料庫結構 → 更新元件 → 修 App.tsx → 檢查手機版 → 審核截圖。約 5 分鐘後，成品是一個 36 項的 React App（商店頁 11、建置 9、行銷 8、法務 8），每一項都附 Steamworks 官方文件連結，勾選後重新整理也會保留。

[![](images/img-05-5fd62b.jpg)](https://starburst.coding-catz.com/research/meta-muse/v2-space.mp4)

上架檢查表：勾選後進度環跳動、D-80 倒數

![上架日暫改成 9 天後，未完成項目整張標紅（拍完已改回）](images/img-06-4ec998.png)

再請它加上「距離 2027-03-01 上架倒數、逾期標紅」，約 2.5 分鐘就改好。頁首顯示 D-80，我們算過是對的。把上架日暫時改早，未完成的項目整張變成粉紅底、標上「已逾期 12 天」，已經完成的項目維持綠色，判斷正確。

### 背景排程：你關機它照樣查

- **Steam 史低**：Hades II、Silksong、Balatro 的現價和史低，6 個數字對照 SteamDB 全對，它還主動提醒「Silksong 現在就是史低」。它自己建了每天 9:29 檢查的排程，關掉分頁之後排程還在。
- **美股**：遊戲股 TTWO、RBLX、U，加上科技 AI 股 NVDA、MSFT、GOOGL、META、AMZN、AAPL，收盤價和漲跌幅 9/9 全對。它知道台灣白天美股還沒開盤，給的是前一個交易日的收盤；也建了每日摘要和盤中漲跌超過 3% 的警示。META 自家股它只寫「9 檔裡最抗跌」，數字屬實，語氣中性。成交量跟 Yahoo 有 1～2% 的落差，新聞句裡也有沒附來源的敏感說法，引用前要自己查。

[![](images/img-07-dd6d2e.jpg)](https://starburst.coding-catz.com/research/meta-muse/v3-prompt.mp4)

問 Balatro 現價，約 12 秒回 NT$258、史低 NT$206

![隔天 5:30 的美股收盤摘要，9 檔跟 Yahoo 一致](images/img-08-df14df.png)

![Steam 史低排程 9:29 執行成功，沒有新史低所以沒推播](images/img-09-878b3d.png)

**隔天早上（12/12）我們回去核對：都有準時跑。**

- **美股 5:30**：9 檔收盤價、漲跌幅和三大指數，跟 Yahoo 12/11 收盤逐位一致。成交量 9 檔都比 Yahoo 低 2～20%，我們推測是收盤後半小時就抓了數字，還沒算進盤後補進的成交。前一晚另有 3 則盤中漲跌警示（META、RBLX、TTWO），價格跟當時的走勢對得上。
- **Podcast 7:36**：RSS 在 7:40 發了一集 5 分 25 秒，日期正確。單集說明裡的五則新聞都查得到，沒有捏造；但 Godot 那則漏了「2027 年才開始、只給有主機授權的開發者」這個條件，聽起來比實際寬鬆。
- **Steam 史低 9:29**：有跑，現價對（Silksong NT$246 仍在史低），這天沒有推播，推測是前一天已經通知過。它說 Silksong 是「最低紀錄」，CheapShark 顯示同價 6/17 就出現過，其實只是追平。
- **權限改成拒絕不影響排程**：這幾個排程都沒用到 FB、IG、Threads，照常成功。

兩個要注意的地方：

- **盤中檢查看不到**：每 15 分鐘一次的盤中檢查不在排程清單上，警示卻照發。清單上看不到它，也就沒辦法從清單把它關掉，要另外在對話裡請它停。
- **側欄的數字會錯**：動態紀錄把 Balatro 寫成 NT$2,580，多了一個 0；聊天裡的回覆是對的 NT$258。

### 購物：還沒走到「付款前問你」，就先要密碼

請它在 momo、PChome、蝦皮比價 Xbox 無線控制器，約 3 分鐘就找到同一款：蝦皮直營 NT$1,690，momo 和 PChome 都是 NT$1,890。

[![](images/img-10-e7214c.jpg)](https://starburst.coding-catz.com/research/meta-muse/v4-shopee.mp4)

從蝦皮商品頁跳到登入頁，再跳出「安全儲存」要帳密（我們沒有輸入）

接著請它加入購物車、結帳前停下。結果它沒有走到結帳前的確認那一步，而是直接跳出「安全儲存：登入 shopee.tw」卡片，**要你輸入蝦皮帳號密碼**，並說會停在購物車、任務保留約兩小時。我們沒有給，直接停止任務。第二次重測時，因為瀏覽器停在等登入，畫面上連「停止任務」按鈕都沒有，只能在對話裡叫它取消。

### 小遊戲：2 分鐘做出能玩的版本

只描述玩法：方向鍵移動、空白鍵跳、收集星星、碰到敵人扣血、三條命。約 2 分鐘做出 559 行的單檔 HTML，在 Muse 介面裡就能直接玩，還自己加了暫停、音效開關和手機觸控按鈕。再請它「加第二關、敵人變快」，1 分多鐘就好，我們讀了程式碼，敵人速度確實快了一倍。

[![](images/img-11-ee83b5.jpg)](https://starburst.coding-catz.com/research/meta-muse/v1-game.mp4)

過第 1 關、進第 2 關（腳本照路線按鍵，不是手玩）

![第 2 關敵人加速](images/img-12-3b6219.png)

下載下來的檔名是拼音，而且沒有副檔名，要自己補上 .html 才打得開。（影片為腳本照路線操作，不是親手玩。）

### Podcast：日期沒落後，但有一則疑似是掰的

請它「每天早上做一集 5 分鐘的遊戲開發新聞 Podcast，雙主持人、中文，附 RSS」。約 9 分鐘做出一集 4 分 42 秒的節目，附上真的 RSS，也能用 Apple Podcasts 開啟。國外實測回報過集數日期會落後兩天，這次沒有重現。

![每天早上自動做一集的排程卡](images/img-13-223eb6.png)

![隔天早上自動生成的第 2 集，5 分 25 秒](images/img-14-8902e8.png)

但節目裡「巫師 4 新預告、女神卡卡加入演出」這一則，我們查不到任何實據。另外 RSS 是公開連結，拿到的人都能聽。

### 記憶：記得住，但紀錄對不上

告訴它「我是獨立遊戲開發者，偏好用 Unity」，開新對話再問，它答得出來。它的人格檔 SOUL.md 和記憶檔 MEMORY.md 也可以直接叫出來看。不過任務紀錄裡同一個時間點，卻寫著「沒找到引擎偏好」，而且紀錄一半是英文。

## 上線一天的災情（皆為使用者自述，尚未證實與 Muse 有關）

| 回報 | 來源 |
| --- | --- |
| 一天被迫改 4 次密碼，最後 IG、FB 被鎖 | [TVBS](https://news.tvbs.com.tw/life/4063884)、[unwire](https://unwire.hk/2026/12/11/meta-muse-taiwan-account-lockout-password-resets/tech-secure/) |
| 中午註冊，約 1 小時後 Threads 出現不是本人發的賣貨文；深夜舊文全被刪，還有人用帳號回買家私訊 | [壹蘋](https://news.nextapple.com/aitech/20261211/48A7FA8ECD058F5F6F21A589D9DA5B26) |
| 授權約 1 小時後收到 Threads 違規通知，FB、IG 無法使用 | [VOCO](https://news.vocofm.com/%E7%94%A2%E6%A5%AD%E7%A7%91%E6%8A%80/218463/) |
| 電視新聞整理社群勸退文：被盜帳號發詐騙文、密碼被迫改、怕 IG／FB 被停權 | [東森](https://news.ebc.net.tw/news/living/585042) |

截至 12/11，Meta 都沒有針對個案說明。我們自己測試用的帳號，到目前為止沒有發生被盜或被鎖的情況。也要提醒，今年 6 月 Meta 才發生過年齡驗證誤判、大批台灣帳號被停權的事件（[ETtoday](https://www.ettoday.net/news/20260616/3184764.htm)），所以「帳號被鎖」不一定是 Muse 造成的。

## 我們的看法：網路版的龍蝦

Muse 不是聊天機器人，而是一台「有自己電腦」的代理。這套做法本來就是 OpenClaw（大家叫它龍蝦）那一路，Meta 高層也公開承認 Muse「深受 OpenClaw 啟發」（[TechNews](https://technews.tw/2026/09/23/meta-admits-ai-assistant-muse-inspired-openclaw/)）。

差別在於，龍蝦是你自己裝在自己的機器上，Muse 則是 Meta 幫你開好一台，**再預設接上你的 FB、IG、Threads**。龍蝦今年初出事的模式是：預設權限太寬、憑證被拿走、背景任務做了你沒想到的事（[dig.watch](https://dig.watch/?p=244433)）。Muse 現在的災情看起來，就像同一套劇本搬上網路，一次開放給一般大眾。

**但「有自己的電腦」也正是它強的地方：**

1. **真的會動手做**：檢查表是它寫好的 App，小遊戲當場就能玩，追股票時還自己寫警報腳本、驗證過才交差。
2. **你關機它照樣跑**：排程在雲端執行，盤中每 15 分鐘查一次價格，你的手機不用開著。
3. **它自己就能當伺服器**：Podcast 的 mp3 和 RSS 都由它代管，直接就能訂閱。
4. **數字準**：它自己開瀏覽器查原始網頁，Steam、美股、TGA 的數字對照官方全部吻合。
5. **跟你的電腦隔開**：它碰不到你硬碟裡的檔案，這點比裝在自己電腦上的龍蝦安全。前提是別裝 Muse for Chrome。
6. **零安裝**：龍蝦要自己架、自己顧，Muse 打開網頁登入就能用。

所以問題不在「有電腦」，而在**它拿著誰的鑰匙**。給它一台電腦很好用，但再把社群帳號、電商帳密一起交出去，風險就跟能力一樣大。

你會讓 AI 代理拿著你的帳號辦事嗎？歡迎留言聊聊。

## 我們沒測到的

- 打電話、即時語音、Muse Charm（台灣還沒開放）。
- 連接 Gmail、行事曆、Messenger（這些都要授權私人帳號）。
- 真正的付款流程，以及 KKday、Klook 等旅遊夥伴。
- Podcast 音檔沒有逐句聽寫，只對照它給的文字摘要。

## 來源

- Meta 官方：[Meet Muse: Your Personal AI Agent, Now in the EU](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/)
- 台灣上線：[iThome](https://www.ithome.com.tw/news/181196)、[OakMega 11 家合作夥伴](https://oakmega.com/blog/meta-muse-taiwan)
- 價格與邀請碼：[鏈新聞實測](https://abmedia.io/meta-muse-guide)、[鏈新聞邀請碼](https://abmedia.io/meta-muse-invite-code-redeem)、[經理人](https://www.managertoday.com.tw/articles/view/72980)
- 他人實測：[CyberQ](https://cyberq.tw/2026/12/10/meta-muse-taiwan-launch-test-cloud-based/)、[風傳媒整理國外實測](https://www.storm.mg/lifestyle/11189723)
- 比對用官方資料：TGA 官網得獎名單、Steam 商店與 SteamDB、Yahoo Finance 日線

> **⚠️ Bottom line first: Muse is usable, but don't hand it your personal accounts yet.**
>
> It is an AI agent with **a computer of its own**: it opens a browser, writes code and runs scheduled jobs every day. In our 8 tests, **research, small tools and a podcast all passed, and every number matched the official source**.
>
> Two things worry us. First, **the moment you sign in with a Meta account, Facebook, Instagram and Threads are already connected**, and you can't disconnect them inside Muse. Second, **ask it to add something to your cart and it asks for your Shopee password**. One day after the Taiwan launch, users were already reporting hijacked accounts, forced password resets and locked profiles.
>
> **The good news: there is a fix, and we tested it.** After setting all 46 Facebook, Instagram and Threads permissions to "Deny", we asked it to read our posts and it answered "content access was denied by policy", even for public search. It could still name the accounts: **Deny stops it reading your content, not knowing who you are.**
>
> In one line: **OpenClaw asks you to hand over your computer. Muse brings its own and only asks for your accounts.**

## Results at a glance

|  | Task | Result |
| --- | --- | --- |
| ✅ | List The Game Awards 2026 winners | 16/16 match the official TGA site, but every citation is secondhand |
| ✅ | Build a Steam launch checklist | A 36-item React app in 5 minutes; checkmarks persist, countdown and overdue flags are correct |
| ✅ | Track Steam all-time lows for 3 games | All 6 prices correct; it set up a daily check on its own |
| ✅ | Track 9 US stocks | Closing price and change 9/9 correct; it knew to use the previous close during Taiwan daytime |
| ✅ | Make a side-scrolling mini game | A playable single HTML file in about 2 minutes, level 2 in just over 1 minute |
| ⚠️ | A daily game-news podcast | A two-host Chinese episode plus a real RSS feed in 9 minutes, but one story looks made up |
| ⚠️ | Remember "I use Unity" | It remembered in a new chat, yet its task log says "no preference found" |
| ❌ | Compare prices, then add to cart | Comparison worked and Shopee was cheapest; adding to cart asked for your Shopee login |

## Do these 6 things before you use it

1. **Set every social permission to "Deny"**: under Settings → Connectors, Facebook, Instagram and Threads are connected at sign-in, and **there is no disconnect button in Muse**. Truly unlinking means removing it in Meta Accounts Center, which affects other Meta services. We set all 46 permissions across the three connectors to Deny, background sync included. Afterwards we asked it to read our latest Instagram and Threads posts and it replied that "content access was denied by policy", even for public search, so **Deny does work**. It could still name the accounts, though: Deny stops it reading your content, not knowing who you are.
2. **Don't save shopping or email passwords in its "secure storage".**
3. **Keep permissions on "ask me before important actions"**, not "always allow".
4. **Turn off training**: Settings → Data controls → "Help improve our AI models" is on by default. Turning it off only covers conversations from then on.
5. **Turn on two-factor or a passkey for your Meta account.** To play safe, use an account that isn't tied to your main social profiles.
6. **Get the real app**: the developer should be "Meta Platforms, Inc.". It will also keep suggesting "Muse for Chrome", which would let it drive the browser on your own computer where you are already signed in.

![Never connected by hand, yet Facebook, Instagram and Threads already show as linked](images/img-01-0915a0.png)

![After setting everything to ](images/img-02-b1dbf9.png)

![Training is on by default; turn it off under Settings → Data controls](images/img-03-de8d1d.png)

## What Muse is

Muse is a personal AI agent from Meta Superintelligence Labs. Give it a job and it breaks it into a plan, then opens a browser, writes code and looks things up on **a virtual computer in the cloud that belongs to it**, and it can set up jobs that run every day. It launched in the US on Sep 8 and in Taiwan on Dec 10, with 11 local partners at launch including momo, PChome, Shopee, EVA Air and KKday.

| Item | Details |
| --- | --- |
| Where | "Muse from Meta" on iOS and Android, muse.ai on the web, WhatsApp |
| Free plan | A weekly usage cap; the model is Muse Spark 1.3 (by its own account; there is no model picker) |
| Paid plans | Run Muse Wonder. **The web is cheaper than the app**: Power NT$530 a month (app NT$650), Maximum NT$2,700 (app NT$3,300) |
| Invite codes | A new account can redeem one code within 48 hours of sign-up; both sides get 1 billion tokens |
| Not yet in Taiwan | Live voice and the Muse Charm device |

## How we tested

- Setup: Edge inside a Windows Sandbox on muse.ai, web version, free plan, no payment details at all.
- Rules: no payments, no emails, no extra accounts connected; prompts sent word for word and every number checked against an official source. A script drove each step.
- All 8 tasks in one day used **4% of the weekly free allowance**. The page only shows whole percentages, so per-task usage can't be read.

## Test by test

### Research: right answers, lazy sources

We asked for the main winners of The Game Awards 2026 with sources. In about 16 seconds it listed 16 categories. We pulled all 30 categories from the official TGA site and checked line by line: **16/16 correct**, including niche ones like Best Art Direction.

![TGA 2026 winners, each with a source link](images/img-04-388059.png)

The sources are the problem. Almost all 16 cite the same Gadgets360 article, none links to the TGA site, and **every link first redirects through l.meta.ai**, so Meta sees every click you make.

### Small tools: it really writes code

We asked for an indie game Steam launch checklist. The status bar showed it searching the Steamworks docs, writing a data schema, updating components, fixing App.tsx, checking the mobile layout and reviewing screenshots. About 5 minutes later we had a 36-item React app (store page 11, build 9, marketing 8, legal 8), each item linked to official Steamworks docs, with checkmarks that survive a reload.

[![](images/img-05-5fd62b.jpg)](https://starburst.coding-catz.com/research/meta-muse/v2-space.mp4)

Launch checklist: ticking items moves the progress ring, D-80 countdown

![With the date moved 9 days out, unfinished items turn red (date restored afterwards)](images/img-06-4ec998.png)

Asked to add "a countdown to a 2027-03-01 launch, overdue items in red", it took about 2.5 minutes. The header showed D-80, which we confirmed. Moving the date earlier turned unfinished items pink with "12 days overdue", while finished items stayed green.

### Scheduled jobs: it keeps checking while you sleep

- **Steam lows**: current and all-time-low prices for Hades II, Silksong and Balatro, all 6 matching SteamDB. It pointed out that Silksong is at its low right now, and set up a daily 9:29 check that stayed after we closed the tab.
- **US stocks**: TTWO, RBLX and U for games, plus NVDA, MSFT, GOOGL, META, AMZN and AAPL. Closing price and change 9/9 correct. It knew the US market hadn't opened during Taiwan daytime and used the previous close, then set up a daily summary and a ±3% intraday alert. On Meta's own stock it only said "the most resilient of the nine", which is true and neutral. Volume differs from Yahoo by 1–2%, and some news lines made sensitive claims without a source.

[![](images/img-07-dd6d2e.jpg)](https://starburst.coding-catz.com/research/meta-muse/v3-prompt.mp4)

Asking for Balatro's price: about 12 seconds to NT$258, low NT$206

![Next day 5:30 market summary, all nine match Yahoo](images/img-08-df14df.png)

![Steam low check ran at 9:29; no new low, so no notification](images/img-09-878b3d.png)

**We checked again the next morning (Dec 12): every job ran on time.**

- **Stocks, 5:30**: closing prices, changes and the three major indexes matched Yahoo's Dec 11 close digit for digit. Volume was 2–20% lower than Yahoo for all nine; our guess is it grabbed the numbers half an hour after the close, before after-hours volume was added. Overnight it also sent 3 intraday move alerts (META, RBLX, TTWO), with prices that matched the chart at the time.
- **Podcast, 7:36**: a 5:25 episode landed in the RSS feed at 7:40 with the right date. All five news items in the show notes are real, nothing invented. The Godot item left out a key condition, though: it starts in 2027 and only applies to developers with console licences, so it sounds more generous than it is.
- **Steam lows, 9:29**: it ran and the prices were right (Silksong still at its NT$246 low). No notification that day, probably because it had already notified us the day before. It called Silksong's price a "new low", but CheapShark shows the same price back on June 17, so it was only a tie.
- **Deny didn't break anything**: none of these jobs uses Facebook, Instagram or Threads, so they all ran as normal.

Two things to watch:

- **A hidden job**: the 15-minute intraday check isn't in the schedule list, yet its alerts still fire. Because you can't see it there, you can't switch it off there either; you have to ask it in chat to stop.
- **Sidebar numbers can be wrong**: the activity feed listed Balatro as NT$2,580, one zero too many. The chat reply had it right at NT$258.

### Shopping: it asks for your password before it ever asks for approval

We asked it to compare an Xbox Wireless Controller on momo, PChome and Shopee. In about 3 minutes it found the same model: Shopee Mall NT$1,690, momo and PChome NT$1,890.

[![](images/img-10-e7214c.jpg)](https://starburst.coding-catz.com/research/meta-muse/v4-shopee.mp4)

From the Shopee product page to the login page, then a "secure storage" card asks for credentials (we entered nothing)

Then we asked it to add the cheapest to the cart and stop before checkout. It never reached the confirmation step. Instead it showed a "Secure storage: sign in to shopee.tw" card **asking for your Shopee username and password**, saying it would stop at the cart and keep the task for about two hours. We didn't, and stopped the task. On a second run, with the browser waiting at the login page, there was no Stop button at all; we had to cancel it in the chat.

### Mini game: playable in 2 minutes

We only described the rules: arrow keys to move, space to jump, collect stars, lose health on enemies, three lives. About 2 minutes later it delivered a 559-line single HTML file that plays right inside Muse, with pause, a sound toggle and touch buttons it added on its own. "Add a second level with faster enemies" took just over a minute, and the code confirms enemies are about twice as fast.

[![](images/img-11-ee83b5.jpg)](https://starburst.coding-catz.com/research/meta-muse/v1-game.mp4)

Clearing level 1 into level 2 (a script pressed the keys, not a human)

![Level 2, enemies speed up](images/img-12-3b6219.png)

The downloaded file is named in pinyin with no extension; you have to add .html yourself. (The video is a script following a fixed route, not hands-on play.)

### Podcast: dates on time, one story looks invented

We asked for "a 5-minute game dev news podcast every morning, two hosts, in Chinese, with RSS". In about 9 minutes it produced a 4:42 episode with a real RSS feed that opens in Apple Podcasts. A date lag of two days reported in overseas tests did not happen here.

![The daily podcast schedule card](images/img-13-223eb6.png)

![Episode 2, generated the next morning, 5:25 long](images/img-14-8902e8.png)

But the story about "a new Witcher 4 trailer with Lady Gaga in the cast" has no evidence we could find. The RSS link is also public: anyone with it can listen.

### Memory: it remembers, the log disagrees

We told it "I'm an indie game developer and prefer Unity", and in a new chat it answered correctly. Its personality file SOUL.md and memory file MEMORY.md can be shown on request. Yet its task log for the same moment says "no engine preference found", and half the log is in English.

## One day of incident reports (all self-reported, not confirmed to be caused by Muse)

| Report | Source |
| --- | --- |
| Forced to change password 4 times in a day, then locked out of IG and FB | [TVBS](https://news.tvbs.com.tw/life/4063884), [unwire](https://unwire.hk/2026/12/11/meta-muse-taiwan-account-lockout-password-resets/tech-secure/) |
| Signed up at noon; an hour later a sales post they didn't write appeared on Threads; by night old posts were deleted and someone was answering buyers from the account | [Nextapple](https://news.nextapple.com/aitech/20261211/48A7FA8ECD058F5F6F21A589D9DA5B26) |
| A Threads violation notice about an hour after authorizing; FB and IG stopped working | [VOCO](https://news.vocofm.com/%E7%94%A2%E6%A5%AD%E7%A7%91%E6%8A%80/218463/) |
| TV news roundup of "don't use it" posts: hijacked accounts posting scams, forced password changes, fear of IG/FB bans | [EBC](https://news.ebc.net.tw/news/living/585042) |

As of Dec 11, Meta had not commented on any case. Our own test account has not been hijacked or locked so far. Note that in June this year a Meta age-verification error wrongly suspended many Taiwanese accounts ([ETtoday](https://www.ettoday.net/news/20260616/3184764.htm)), so a locked account is not necessarily Muse's doing.

## Our take: OpenClaw, but on the web

Muse is not a chatbot. It is an agent with its own computer, the same approach as OpenClaw (the "lobster"), and a Meta executive has said publicly that Muse was "deeply inspired by OpenClaw" ([TechNews](https://technews.tw/2026/09/23/meta-admits-ai-assistant-muse-inspired-openclaw/)).

The difference: you install OpenClaw on your own machine, while Meta spins up a machine for you **and connects your Facebook, Instagram and Threads by default**. OpenClaw's trouble earlier this year followed a pattern of loose defaults, stolen credentials and background jobs doing things nobody expected ([dig.watch](https://dig.watch/?p=244433)). Muse's incidents look like the same script moved online and opened to everyone at once.

**But having its own computer is also exactly what makes it strong:**

1. **It actually does the work**: the checklist is an app it built, the game plays on the spot, and for stocks it wrote an alert script and tested it before handing it over.
2. **It keeps going while you're offline**: jobs run in the cloud, checking prices every 15 minutes during market hours; your phone doesn't need to be on.
3. **It can be its own server**: it hosts the podcast mp3 and RSS, ready to subscribe.
4. **Accurate numbers**: it reads the original pages itself; Steam, stock and TGA figures all matched official sources.
5. **Isolated from your computer**: it can't touch files on your drive, which is safer than running OpenClaw locally. As long as you skip Muse for Chrome.
6. **Nothing to install**: OpenClaw has to be set up and maintained; Muse is a web page and a login.

So the problem isn't that it has a computer. It's **whose keys it is holding**. A computer of its own makes it genuinely useful, but hand over your social and shopping accounts too and the risk grows as fast as the capability.

Would you let an AI agent run errands with your accounts? Tell us in the comments.

## What we didn't test

- Phone calls, live voice and Muse Charm (not available in Taiwan yet).
- Connecting Gmail, Calendar or Messenger (all need personal accounts).
- An actual payment, or travel partners such as KKday and Klook.
- We didn't transcribe the podcast audio; we checked against its text summary.

## Sources

- Meta: [Meet Muse: Your Personal AI Agent, Now in the EU](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/)
- Taiwan launch: [iThome](https://www.ithome.com.tw/news/181196), [OakMega on the 11 partners](https://oakmega.com/blog/meta-muse-taiwan)
- Pricing and invites: [ABMedia hands-on](https://abmedia.io/meta-muse-guide), [ABMedia on invite codes](https://abmedia.io/meta-muse-invite-code-redeem), [Manager Today](https://www.managertoday.com.tw/articles/view/72980)
- Other hands-on tests: [CyberQ](https://cyberq.tw/2026/12/10/meta-muse-taiwan-launch-test-cloud-based/), [Storm Media roundup](https://www.storm.mg/lifestyle/11189723)
- Official data used for checking: TGA winners page, Steam store and SteamDB, Yahoo Finance daily data
