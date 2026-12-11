---
title: "Meta Muse 台灣上線｜與 Grok Bot、Dots 比較"
linkTitle: "Muse 台灣上線比較"
date: 2026-12-10
sourceUrl: "https://klab.tw/2026/12/meta-muse-taiwan-guide/"
author: "Kyle"
publisher: "klab.tw"
language: zh
fidelity: 全文
translation: 不需要
collectedAt: 2026-12-10
tags: [运行环境, 实测评测, 开放与价格, 安全]
updatedAt: 2026-12-11
products: [muse]
---

{{< source-info >}}

**收录说明**：中文资料，直接下载后用仓库脚本 extract.py 抽取，原文排版清理后放在分隔线下；删去作者与日期行、字号调整提示与文末浏览量，横幅图替代文本去掉邀请码部分，邀请码教学视频改为占位行。原题含邀请码，本页标题已去掉该部分；作者在文中附自己的邀请码并说明邀请人与新用户各得 10 亿符元，存在利益关系，邀请码不写入本页标题与摘要。

**内容摘要**：klab.tw 整理 Muse 于 2026 年 12 月 10 日开放台湾使用：iPhone 与 Android 可下载 App、亦可用 muse.ai，App Store 年龄分级 18+、介面支援繁体中文；代拨电话只开放美国用户、Muse Charm 只在美国贩售，首波 11 家合作服务包括 momo、PChome、蝦皮购物、91APP、华硕、长荣航空、Agoda、KKday、Klook、FunNow 与 inline。台湾价格为强力（Power）网页月费 NT$530、App 内购 NT$650，每週 5 亿符元；极致（Maximum）网页 NT$2,700、内购 NT$3,300，每週 30 亿符元，两者均在 Muse Wonder 上运行，加购符元无使用期限。作者于 12 月 10 日在台湾免费方案云端电脑上实测：4 vCPU（AMD EPYC 9D25）、记忆体 7.8 GiB、Swap 1 GiB、家目录磁碟 150 GiB、Ubuntu 24.04、KVM 加 systemd-nspawn 容器，并与 Grok Bot、ChatGPT Dots 比较助理数量、电脑规格与价格。安全方面，文中说明对外动作由独立的 Sentinel 放行、真实凭证 Muse 看不到，互动内容预设用于训练模型，可在「设定」的「资料控制项」关闭。

**保留理由**：台湾上线的系统整理加免费方案云端电脑规格实测（CPU、记忆体、磁碟、虚拟化），并与 Grok Bot、Dots 做同表比较，是运行环境细节的出处。

---

![Meta Muse 台灣上線｜與 Grok Bot、Dots 比較](images/img-01-dbdc2b.webp)

**Muse** 是 Meta 在 2026 年 9 月推出的個人 AI Agent，2026 年 12 月 10 日開放台灣使用。交辦工作後，Muse 會在 Meta 分配給每位使用者的雲端電腦上使用瀏覽器、執行程式，完成多步驟工作，關掉 App 後仍會繼續，寄信、下單等重要動作前會先請使用者核准；免費方案也有這台雲端電腦。

以下整理 Muse 在台灣可用的平台、首波合作服務、與美國版的功能差異、免費與付費方案的每週用量，以及如何關閉預設開啟的模型訓練，並在免費方案的雲端電腦上實際量測 CPU、記憶體與磁碟，最後與 [Grok Bot](https://klab.tw/2026/10/grok-bot-guide-2026/) 、 [ChatGPT Dots](https://klab.tw/2026/09/chatgpt-dots-guide/) 比較助理數量、電腦規格與價格。

## Meta Muse 是什麼

Muse 是 Meta 推出的個人 AI Agent，2026 年 9 月 8 日先在美國推出，之後陸續開放新加坡、澳洲與歐盟等地。和只在對話中回答問題的聊天機器人不同，Muse 收到任務後會自己規劃步驟，用瀏覽器查資料、填表單，也能在雲端電腦上寫程式處理檔案。 [Meta 的發表文章](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) 寫著，需要較長時間的任務，在使用者關閉 App 後仍會繼續執行。

![Muse App 的「開始使用 Muse」歡迎畫面：你的個人 AI 代理，可將收件匣排序和訂位等任務交給 Muse 處理；完全由你掌控，代理在獲得核可後才會在已連結的應用程式中傳送訊息、購買或採取行動](images/img-02-ce3f00.webp)

歡迎畫面強調交辦任務與核可後才行動

這台雲端電腦官方稱為 Muse Secure VM。 [Muse 官網](https://muse.ai/) 說明每位使用者都會分配到一台，是持續保存、與他人隔離的 Linux 電腦，裝有完整的瀏覽器，使用者可以隨時打開畫面接手操作。對外連網與連接第三方服務的權限，則由另一個獨立的 Sentinel 代理管理。

### Muse 與 Muse Spark、Muse Glimmer 的關係

Muse 是產品名稱，Muse Spark、Muse Glimmer、Muse Image 則是 Meta 同一系列的模型。Muse 使用 Meta Superintelligence Labs 開發的 Muse Spark， [官方的安全設計說明](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse) 寫的版本是 Muse Spark 1.3。Meta 在 2026 年 10 月發表新模型 Muse Wonder 時，表示會先開放給 Muse 的訂閱者，台灣 App 的訂閱畫面也寫著兩個付費方案在 Muse Wonder 上執行。可以下載到自己電腦執行的開放權重模型 Muse Glimmer，介紹見 [Muse Glimmer 30B 發表](https://klab.tw/2026/08/meta-muse-glimmer-30b-local-ai-agent/) ；生圖的 Muse Image 則在 [Muse Image 發布](https://klab.tw/2026/08/meta-muse-image-video/) 有更詳細的介紹。

## Muse 在台灣的開放範圍

Muse 2026 年 12 月 10 日起在台灣開放，iPhone 與 Android 可以下載「Muse from Meta」App，也能直接使用網頁版 muse.ai，以 Meta 帳號登入。 [App Store 台灣](https://apps.apple.com/tw/app/id6760173601) 的年齡分級是 18+，介面支援繁體中文；訂閱付費方案同樣要年滿 18 歲。Meta 說明中心另有 Mac App 與 Chrome 擴充功能的使用說明，Chrome 擴充功能讓 Muse 在側邊面板用使用者已登入的 Chrome 瀏覽網站；這兩項在台灣的開放情況，說明中心沒有寫明。

### 有地區限制的功能

2026 年 12 月台灣上線時，確定不能使用的是代撥電話與 Muse Charm 隨身裝置：代撥電話在 [說明中心](https://www.meta.com/help/superintelligence/4532990443643263/) 寫明只開放美國用戶，Muse Charm 依 [Meta 的公告](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/) 只在美國販售。聲音模式與代為購買，說明中心只寫依國家／地區或所在地點而不同，沒有列出台灣。

| 功能 | 官方寫的開放範圍 |
| --- | --- |
| 代撥電話給商家 | 美國用戶 |
| 聲音模式 | 部分國家／地區 |
| 代為購買與付款 | 依所在地點與商家而不同 |
| Muse Charm 隨身裝置 | 只在美國販售 |

### 台灣首波合作服務

依 [中央社報導](https://www.cna.com.tw/news/ait/202612100045.aspx) ，Meta 在台灣上線時公布 11 家首波合作服務：購物類有 momo、PChome、蝦皮購物、91APP 與華碩，航空與旅遊規劃有長榮航空、Agoda、KKday 與 Klook，生活與餐飲預訂有 FunNow 與 inline。下單或訂位前，Muse 同樣會先請使用者確認。Meta 在新加坡與澳洲上線時的公告寫到，連接器功能會陸續開放，部分服務要在上線後才能使用。

## Muse 的方案與價格

Muse 可以免費使用，每週有用量上限，官方沒有公布免費額度的數字。用量以「Muse 符元」計算，額度用完可以等每週更新、升級付費方案，或一次性加購符元。依 [Meta 說明中心](https://www.meta.com/help/subscriptions/1021145227643680/) ，付費方案有 Power 與 Maximum 兩種，台灣的中文名稱是「強力」與「極致」，差別在每週額度，兩者都在 Muse Wonder 模型上執行。在 muse.ai 網頁訂閱比 iPhone App 內購便宜，強力每月差 NT$120，極致差 NT$600。

| 方案 | 網頁月費 | App 內購月費 | 每週 Muse 符元 |
| --- | --- | --- | --- |
| 免費 | 免費 | 免費 | 未公布 |
| 強力（Power） | NT$530 | NT$650 | 5 億 |
| 極致（Maximum） | NT$2,700 | NT$3,300 | 30 億 |

2026 年 12 月 muse.ai 網頁與 iPhone App 的訂閱畫面

說明中心另列出 Power 每天 10 次、Maximum 每天 20 次代撥電話，但代撥電話只開放美國用戶，台灣 App 的訂閱畫面也沒有列出通話。訂閱每月自動續訂，在 App Store 或 Google Play 訂閱的，要回到同一個平台管理與取消。

加購符元有四個級距，加購的額度沒有使用期限，用完為止，除非法律另有規定，不能轉讓或退款。

| Muse 符元 | 網頁價格 | App 內購價格 |
| --- | --- | --- |
| 5 億 | NT$270 | NT$330 |
| 20 億 | NT$670 | NT$830 |
| 50 億 | NT$1,300 | NT$1,650 |
| 120 億 | NT$2,700 | NT$3,300 |

2026 年 12 月 muse.ai 網頁與 iPhone App 的加購價格

### Muse 邀請碼

2026 年 12 月時，從 [muse.ai/join](https://muse.ai/join) 加入 Muse 後，在 **48 小時內**到「設定」的「兌換推介代碼」輸入邀請碼 `IO69UC`，邀請人與新加入的使用者各自都能獲得價值約 NT$600 的額外 10 億 Muse 符元，是強力方案兩週的額度。邀請碼的使用有數量限制，活動內容以 Meta 官方公布為準。

![從 App 設定兌換邀請碼的步驟](images/img-03-7cab95.webp)

[视频：從 App 設定兌換邀請碼的步驟](https://klab.tw/wp-content/uploads/2026/12/meta-muse-invite-code-tutorial-v2.mp4)

從 App 設定兌換邀請碼的步驟

兌換後的 10 億符元會列在「設定」的「額外符元」，和每週重設的免費額度分開計算，畫面上標示永不過期。

![Muse App 設定畫面：免費方案每週上限會於 12 月 17 日重設、已使用 0%，下方額外符元已使用 0%、剩餘 10 億個符元，標示永不過期](images/img-04-ef23ad.webp)

邀請碼的 10 億符元列在「額外符元」

## Muse 與 Grok Bot、ChatGPT Dots 的差別

Muse、Grok 開發商 SpaceXSI 推出的 Grok Bot，以及 OpenAI 的 ChatGPT Dots，都是有自己雲端電腦、能在背景持續工作的 AI 助理。三者當中只有 Muse 的免費方案就能使用：Grok Bot 要 X 的整合訂閱 The X Subscription 中每月 30 美元的 Premium 以上；Dots 原本只開放 Pro 與企業方案，依 [ChatGPT 版本說明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) ，2026 年 12 月 2 日起在支援地區開放給 18 歲以上的 Plus 用戶，並逐步推出，免費方案不含。 [OpenAI 的說明文章](https://help.openai.com/en/articles/20001530) 也寫到，2026 年 12 月暫時提高了 Dots 每天可處理的工作量，之後可能調降。

| 項目 | Muse | Grok Bot | ChatGPT Dots |
| --- | --- | --- | --- |
| 推出時間 | 2026 年 9 月 | 2026 年 8 月 | 2026 年 9 月 |
| 台灣開放 | 2026 年 12 月 | 可使用 | 可使用 |
| 助理數量 | 1 個 | 可建立多個 | 1 個 |
| 雲端電腦 | 每位使用者 1 台 | 所有 Bot 共用 1 台 | 每個助理各 1 台 |
| 對話管道 | App、網頁 | App、X、Slack | ChatGPT、Slack、Teams |
| 最低方案 | 免費 | Premium | Plus |

2026 年 12 月的狀況，Dots 的 Plus 用戶為逐步開放

### 助理數量與副聊天室

2026 年 12 月實測，一個帳號只有一個 Muse，不能像 Grok Bot 那樣建立多個助理。要分開不同專案或話題時，**可以開多個副聊天室**：每個副聊天室有獨立的主題與對話脈絡，但共用同一份長期記憶，頭像、名稱與設定也和主聊天室相同；想讓某個副聊天室用不同的性格回應，只能在那個副聊天室的對話中指定。

![一個 Muse 與多個聊天室的示意圖：長期記憶、頭像、名稱與設定由所有聊天室共用；主聊天室是預設對話、不能刪除，副聊天室各有獨立脈絡，可以封存或刪除](images/img-05-7d8bf2.webp)

副聊天室各自獨立，共用同一份記憶與設定

依 Muse 自己的說明，副聊天室能做的事和主聊天室大致相同，一樣可以聊天、查資料、處理檔案、安排提醒或交辦工作，在副聊天室開始的工作，結果通常會回到同一個副聊天室。副聊天室可以封存或刪除；主聊天室是預設的主要對話，不能刪除。

### 建立副聊天室的方式

在 iOS App 開啟左側選單，點下方搜尋框右邊的編輯圖示，就能建立副聊天室；建立後的副聊天室會列在同一個選單的「副聊天室」區塊。

![Muse iOS App 的左側選單：上方是主要聊天室、動態消息等頁籤，最下方搜尋框右邊的編輯圖示以紅圈標示](images/img-06-6e0ff5.webp)

iOS 版從左側選單的編輯圖示建立副聊天室

### 雲端電腦規格實測

三家都沒有公布雲端電腦的硬體規格，Muse 官方只寫這台電腦有足夠的儲存空間、CPU 與記憶體處理實際工作。Muse 欄位是 2026 年 12 月 10 日在台灣免費方案帳號的雲端電腦上以 Linux 指令量測的結果；Grok Bot 欄位是 2026 年 10 月量測，ChatGPT Dots 欄位是 2026 年 12 月量測，詳細結果見兩篇各自的介紹。數字可能隨帳號、方案與電腦更新而變動。

Muse、Grok Bot 與 ChatGPT Dots 雲端電腦的記憶體與磁碟

Muse 記憶體最少，磁碟最大

| 項目 | Muse | Grok Bot | ChatGPT Dots |
| --- | --- | --- | --- |
| CPU | 4 vCPU（AMD EPYC） | 8 vCPU（Intel Xeon） | 9 vCPU（Intel Xeon） |
| 記憶體 | 7.8 GiB | 15.6 GiB | 9.7 GiB |
| Swap | 1 GiB | 無 | 無 |
| 磁碟 | 150 GiB | 128 GiB | 63 GiB |
| GPU | 未偵測到 | 未偵測到 | 未偵測到 |
| 作業系統 | Ubuntu 24.04 | Debian 13 | Debian 13 |
| 虛擬化 | KVM＋容器 | KVM | 未查 |

Muse 的 CPU 是 AMD EPYC 9D25，4 個 vCPU、每核心 1 執行緒，CPU 數量與記憶體都是 Grok Bot 的一半左右。系統顯示記憶體 7.8 GiB，量測當下可用量只有約 680 MiB，但實際配置 3 GiB 時這些佔用會被釋放，配置可以成功；另有 1 GiB Swap，是三家中唯一有 Swap 的。磁碟分成兩部分：使用者家目錄是 150 GiB 的磁碟，量測時可用 149 GiB，系統根目錄另有 7.5 GiB，可寫入的大空間在家目錄。作業系統是 Ubuntu 24.04.5 LTS，kernel 為 7.0；工作環境是 KVM 虛擬機裡的容器（systemd-nspawn）。

### 價格差異

**下方圖表與表格的「入門」「中階」「高階」「最高級」只代表價格階段**：每家都把最便宜的付費方案排為「入門」，再依月費由低到高往上排，同一級距的方案提供多少用量無法直接比較。

Muse、Grok Bot 與 ChatGPT Dots 各級距台灣月費

級距是各家方案由低到高的價格順序

| 價格級距 | Muse | Grok Bot | ChatGPT Dots |
| --- | --- | --- | --- |
| 免費 | 免費 | 不含 | 不含 |
| 入門 | 強力 NT$530 | Premium NT$1,040 | Plus NT$690 |
| 中階 | 極致 NT$2,700 | Super NT$3,560 | Pro 100 NT$3,300 |
| 高階 | 無 | Ultra NT$7,025 | Pro 200 NT$6,990 |
| 最高級 | 無 | 無 | Pro 500 NT$16,500 |

三家各價格級距的台灣月費

Muse 是 2026 年 12 月 muse.ai 網頁的價格，在 iPhone App 內購為強力 NT$650、極致 NT$3,300；Grok Bot 是 2026 年 10 月台灣網頁結帳加 5% 營業稅的價格；ChatGPT Dots 是 App 內購價。

Grok Bot 與 ChatGPT Dots 的月費也包含其他服務：The X Subscription 包含 Grok App、Cursor 與 X 的付費功能，ChatGPT 方案包含 ChatGPT 與 Codex；Muse 的方案只用在 Muse。這兩家的方案內容與用量計算，可以參考 [Grok Bot 介紹](https://klab.tw/2026/10/grok-bot-guide-2026/) 與 [ChatGPT Dots 實測](https://klab.tw/2026/09/chatgpt-dots-guide/) 。

## 個性、記憶、技能與排程任務

Muse 可以自訂名稱、個性、語調與溝通風格，也有可以更換的頭像與標語。記憶方面，可以直接要求 Muse 忘記某件事，也能查看它在雲端電腦上保存的 `MEMORY.md` 等檔案，了解它記住了什麼； [說明中心](https://www.meta.com/help/superintelligence/995796179982326/) 也提供從其他 AI 助理匯入記憶的方式，上傳 .zip 檔即可。

技能是 Meta 內建在 Muse 裡的做事方法，例如製作 Podcast、生成圖片、彙整研究、撰寫文件、建立主控板與瀏覽網路，會自動啟用，不必另外安裝。任務需要的工具還不存在時，Muse 可以在雲端電腦上自己寫一個。

排程方面，Muse 可以設定一次性提醒與依地點觸發的提醒，也能安排每日、每週或自訂間隔的重複任務，重複任務會持續執行到使用者取消為止。

### 連接 App 與專屬信箱

Facebook、Instagram 與 Threads 若在同一個 Meta 帳號管理中心，會自動連結；Google 等其他服務要另外授權連接，目錄裡沒有的服務，可以要求 Muse 建立自訂連接器。Apple 健康與 Android 簡訊的存取權則在手機的系統設定中管理。

Muse 也可以有自己的 @muse.ai 電子郵件地址，和使用者的個人信箱分開。驗證自己的信箱後，可以把信轉寄給 Muse 交辦工作；Muse 寄信前同樣要使用者核准。2026 年 12 月時，說明中心沒有列出這項功能開放哪些地區。

## 權限與資料安全

Muse 本身沒有對外連網與操作第三方服務的權限，這些都由同一台電腦上另一個獨立的 Sentinel 代理決定：Muse 提出要做的動作，只有 Sentinel 能放行。登入第三方服務的真實憑證只在網路出口由 Sentinel 換上，Muse 看不到實際的 token，核准畫面也由 Sentinel 直接送到使用者的 App，不經過 Muse 的對話。

![Sentinel 管控 Muse 對外動作的示意圖：同一台雲端電腦裡，Muse 規劃步驟並提出動作，但看不到真實憑證；Sentinel 是唯一的放行權限，向使用者 App 要求核准，放行時換上真實憑證，再連線到網站與連接器](images/img-07-a89003.webp)

Muse 的對外動作都要經過 Sentinel 放行

依 [說明中心](https://www.meta.com/help/superintelligence/1385290430137537/) ，寄送電子郵件等重要動作，預設不會在未經使用者核可的情況下執行。連接器的權限可以設為「要求採取一些動作」，在每個寫入動作與重要的讀取動作前詢問，或改成一律詢問。核准時可以選擇允許一次、允許此任務、允許此網站、一律允許或拒絕。寄出的電子郵件無法收回；重設 Muse 會永久刪除所有資訊、聊天紀錄、檔案與進行中的任務，無法復原。

### 關閉模型訓練的方法

**Muse 的互動內容預設會用於訓練 Meta 的模型**，首次使用時這項設定就是開啟的。 [說明中心](https://www.meta.com/help/superintelligence/1047255454427887/) 寫到用於訓練前會移除姓名、電子郵件與電話等資訊；不想提供時，可以到「設定」的「資料控制項」關閉「協助改善我們的 AI 模型」，關閉後也適用於先前的互動。Meta 表示不會把 Muse 的對話與雲端電腦資料分享給廣告系統。

![Muse App 的資料控制項畫面：「協助改善我們的 AI 模型」開關以紅框標示，下方說明允許 Meta 使用與 Muse 的互動資料來開發和改善 Meta AI](images/img-08-d6d526.webp)

在資料控制項關閉「協助改善我們的 AI 模型」

## 常見問答

### Muse 免費嗎？

免費方案就能使用，也有自己的雲端電腦，但每週有用量上限，官方沒有公布數字。需要更多用量時，可以在 muse.ai 網頁訂閱每月 NT$530 的強力或 NT$2,700 的極致方案，或一次性加購 Muse 符元。

### Muse 符元就是 token 嗎？

名稱上是。Muse 符元的英文是 Muse tokens，是 Muse 計算用量的單位；Meta 沒有公布 1 個 Muse 符元和模型實際處理的 token 如何換算，所以每週 5 億、30 億這些數字適合用來比較 Muse 自己的方案，無法換算成其他服務的 token 用量。

### 使用 Muse 一定要用社群帳號登入嗎？

不用。Muse 以 Meta 帳號登入，可以直接用 email 或手機號碼註冊，不必先有 Facebook 或 Instagram 帳號。Meta 帳號和 Facebook、Instagram、Threads 在同一個帳號管理中心時，這些帳號會自動連結到 Muse；不想讓 Muse 連到社群帳號的話，可以另外用 email 或手機號碼註冊。

### 關閉 App 後 Muse 還會繼續工作嗎？

會。工作在 Muse 的雲端電腦上執行，關閉 App 後仍會繼續，需要核准或做決定時才會通知使用者。

### Muse 可以建立多個助理嗎？

不行。2026 年 12 月實測一個帳號只有一個 Muse，但可以開多個副聊天室分開不同話題，各自有獨立的對話脈絡，並共用同一份長期記憶。

### 台灣可以用 Muse 代撥電話嗎？

2026 年 12 月時不行。Meta 說明中心寫明代撥電話給商家的功能只開放美國用戶，付費方案列出的每日通話次數也屬於這項功能。

### Muse 的對話會被拿去訓練模型嗎？

預設會。可以到「設定」的「資料控制項」關閉「協助改善我們的 AI 模型」，這個選項預設是開啟的，關閉後先前的互動也不再用於訓練。

### Muse 和 Muse Glimmer 有什麼不同？

Muse 是在 Meta 雲端電腦上工作的 AI Agent 產品，使用 Muse Spark 模型，付費方案改用 Muse Wonder；Muse Glimmer 是可以下載到自己電腦執行的開放權重模型，兩者都屬於 Meta 的 Muse 系列。

## 參考來源

- [Meta: Introducing Muse: The World’s First Personal AI Agent Built for Everyone](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) (Muse 發表)
- [Muse: How We Built Safety Into Muse](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse) (Muse 的安全設計)
- [Meta 說明中心：關於 Muse 訂閱服務](https://www.meta.com/help/subscriptions/1021145227643680/)
- [Meta 說明中心：Muse 如何處理你的隱私、網路安全和帳號安全](https://www.meta.com/help/superintelligence/1047255454427887/)
- [OpenAI Help Center: ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) (ChatGPT 版本說明，Dots 開放 Plus)
