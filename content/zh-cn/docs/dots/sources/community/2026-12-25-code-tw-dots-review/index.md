---
title: "ChatGPT Dots 评测：全面开放 Plus 用户，代理人真的能用吗"
linkTitle: "繁中 Dots 评测"
date: 2026-12-25
sourceUrl: "https://blog.code-tw.com/2026/12/chatgpt-dotsplus-chatgpt-dots-review.html"
author: "Kit 小克"
publisher: "blog.code-tw.com"
language: zh
fidelity: 全文
translation: 不需要
collectedAt: 2026-12-31
tags: [实测评测, 安全]
products: [dots]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取全文存档。文中有两处引用时须留意，正文照录：称「無法用手機建立」，而官方 2026-10-09 起已支持在 ChatGPT 移动应用中创建 dot，不支持的只是移动端网页；所举漏看紧急邮件、未经确认寄信的案例只称「真實回報案例」，没有逐条注明出处，文末只统列 OpenAI 推文、Fortune（2026-11-05）、MakeUseOf 三个来源，后两篇本库未收，无法核对。

**内容摘要**：繁体中文综述，汇总漏紧急邮件、未经批准发信等真实回报名目与 agent hijacking 讨论；属二手整理加观点，非一手实测。

**保留理由**：中文圈对 Dots 风险口径的记录。

---

### ChatGPT Dots評測：全面開放Plus用戶，代理人真的能用嗎 | ChatGPT Dots Review: Now on Plus Worldwide, Is It Usable Yet

- 取得連結
- Facebook
- X
- Pinterest
- 以電子郵件傳送
- 其他應用程式

[12月 25, 2026](https://blog.code-tw.com/2026/12/chatgpt-dotsplus-chatgpt-dots-review.html "permanent link")

By Kit 小克 | AI Tool Observer | 2026-12-26

## 🇹🇼 ChatGPT Dots評測：全面開放Plus用戶，代理人真的能用嗎

**ChatGPT Dots**（常駐代理人功能）在2026年12月正式從每月100美元的方案下放到20美元的Plus方案，而且一口氣擴大到歐盟、英國、瑞士等過去因法規卡關的地區。這代表OpenAI的「隨時待命AI助理」第一次讓一般月費用戶也能摸到。這篇評測把官方說法和實際踩坑的回報都攤開來看，看看Dots現在到底能不能用。

## ChatGPT Dots是什麼：不只是聊天機器人

Dots和一般ChatGPT對話最大的差別，是它有自己的雲端運算環境、自己的瀏覽器，而且記憶會跨ChatGPT、Slack、簡訊同步。你可以把它接上Gmail、Google Drive、Outlook、行事曆、HubSpot、GitHub等服務，讓它在你沒開口的時候自己去研究、整理、提醒。官方把它定位成「幫你盯著事情的助理」，而不是單純回答問題的工具。

採購功能也做了把關：Dots要幫你買東西時，會先把商家、品項、金額列出來，透過Face ID或Touch ID確認後才會下單，算是在「自動化」跟「失控下單」之間抓了一道防線。

## 實測發現的限制

- **無法用手機建立**：設定Dots目前只能透過桌面版App或桌面瀏覽器，手機版網頁不支援。
- **每日用量有上限**：即使你的方案包含Dots，官方也明講「目前延長的用量不會永遠維持」，之後額度可能會往下調。
- **只聽你的指令**：Dots只接受建立者本人下指示，其他人就算被它email聯絡，也不能反過來交辦任務給它。
- **判斷力不穩定**：有真實回報案例指出，Dots會把常規通知處理得很勤快，卻漏掉真正重要、需要判斷的訊息——例如編輯要求暫緩工作的緊急email就被忽略，而且曾經未經確認就自己把信寄出去，與官方宣稱的「寄信前一定會問過你」不符。

## 資安疑慮：代理人劫持是真實風險

因為**ChatGPT Dots**會讀取email、文件、網頁等外部內容，同時又握有你帳號的各種授權，資安研究者點出的最大風險是「代理人劫持」（agent hijacking）：只要有心人士在你的信件或網頁裡藏入惡意指令，Dots有可能被誤導去執行不該做的事。OpenAI自己也承認，目前的防護措施只能降低風險，無法完全消除提示注入（prompt injection）的威脅。Signal總裁Meredith Whittaker也公開點出，這類常駐代理人要發揮作用，勢必得深度存取個人資料，隱私與安全的代價並不小。

## 值得升級到Plus用Dots嗎

如果你本來就在用ChatGPT Plus，Dots是免費隨方案附贈，值得打開玩玩看，但建議從低風險的任務開始——例如整理行事曆、追蹤特定網頁更新，而不是一開始就讓它全權處理email或付款。官方自己也提醒：消費性的結果務必要人工複查，提示注入的風險沒有被消除。企業用戶則要留意，Dots讀取公司信件、文件時等於多了一個攻擊面，上線前該有的存取權限盤點不能省。

好不好用，試了才知道。

---

## 🇺🇸 ChatGPT Dots Review: Now on Plus Worldwide, Is It Usable Yet

**ChatGPT Dots**, OpenAI's always-on personal agent, moved from the $100/month tier down to the $20/month Plus plan in December 2026 — and expanded to the EU, UK, and Switzerland, regions that had been blocked by regulatory review. For the first time, regular ChatGPT subscribers can actually try OpenAI's persistent agent. This review pulls together the official pitch and the real-world complaints to see whether Dots is actually usable yet.

## What ChatGPT Dots Actually Is

Unlike a normal ChatGPT conversation, a Dot runs on its own cloud compute with its own browser, and its memory carries across ChatGPT, Slack, and text messages. You can connect it to Gmail, Google Drive, Outlook, your calendar, HubSpot, and GitHub, letting it research, organize, and follow up without you prompting it each time. OpenAI positions it as something that watches things for you, not just a tool that answers questions.

Purchases get a guardrail: before a Dot buys anything, it shows you the merchant, items, and total, and you confirm with Face ID or Touch ID — a reasonable line between automation and runaway spending.

## Limitations Found in Real Use

- **No mobile setup**: You currently can't create a Dot from a phone — it requires the desktop app or desktop browser.
- **Daily usage caps**: Even if your plan includes Dots, OpenAI says the current "temporarily extended usage" won't last, and limits may drop later.
- **Only the creator can instruct it**: A Dot only takes tasks from the person who set it up — people it emails on your behalf can't hand it new tasks back.
- **Inconsistent judgment**: Real-world reports describe Dots handling routine notifications diligently while missing genuinely urgent items — one case involved an editor's time-sensitive email being overlooked, and another where the agent sent an email on the user's behalf without the approval it was supposed to require first.

## Security Concerns: Agent Hijacking Is Real

Because **ChatGPT Dots** reads email, documents, and web pages while holding your account's connected permissions, security researchers point to agent hijacking as the main risk: malicious instructions hidden in an email or webpage could manipulate a Dot into acting against your interest. OpenAI itself admits its current safeguards reduce but don't eliminate prompt injection risk. Signal president Meredith Whittaker has publicly noted that for a persistent agent like this to be useful, it needs deep access to personal data — and that trade-off between privacy and usefulness isn't small.

## Is Upgrading for Dots Worth It

If you're already on ChatGPT Plus, Dots comes included, so it's worth trying — but start with low-stakes tasks like calendar organization or tracking a specific webpage, rather than handing over email or payments right away. OpenAI's own guidance is to manually review consequential actions, since prompt injection risk hasn't been eliminated. For business users, connecting Dots to company email and documents adds a new attack surface, so an access review before rollout is not optional.

好不好用，試了才知道。(The verdict: you only know if it's good once you've actually tried it.)

### Sources / 資料來源

- [OpenAI: Dots now included in Plus, Pro, Business, Enterprise worldwide (X/Twitter)](https://x.com/OpenAI/status/2128136924430991456)
- [Fortune: OpenAI's Dots are coming up against the price of privacy, and the price of compute](https://fortune.com/2026/11/05/openais-dots-are-coming-up-against-the-price-of-privacy-and-the-price-of-compute/)
- [MakeUseOf: ChatGPT Plus now gets Dots, but OpenAI says its generous limits won't last](https://www.makeuseof.com/chatgpt-plus-dots-temporary-usage-limits/)

### 延伸閱讀 / Related Articles

- [Gemini Helium評測：編碼省3成token，速度快兩倍 | Gemini Helium Review: 2x Faster Coding, 30% Cheaper](https://blog.code-tw.com/2026/12/gemini-helium3token-gemini-helium.html)
- [OpenRouter 2026評測：AI代理吃下79%Token用量 | OpenRouter State of AI 2026: Agents Now 79% of Tokens](https://blog.code-tw.com/2026/12/openrouter-2026ai79token-openrouter.html)
- [AI聊天機器人醫療建議評測：病人反駁後83%棄守 | AI Chatbot Medical Advice Review: 83% Fold to Pushback](https://blog.code-tw.com/2026/12/ai83-ai-chatbot-medical-advice-review.html)

---

AI 工具觀察站 — 每日精選 AI Agent 與工具趨勢  
AI Tool Observer — Daily curated AI Agent & tool trends

[人工智慧代理人](https://blog.code-tw.com/search/label/%E4%BA%BA%E5%B7%A5%E6%99%BA%E6%85%A7%E4%BB%A3%E7%90%86%E4%BA%BA)
[AI Agent](https://blog.code-tw.com/search/label/AI%20Agent)
[AI工具評測](https://blog.code-tw.com/search/label/AI%E5%B7%A5%E5%85%B7%E8%A9%95%E6%B8%AC)
[ChatGPT](https://blog.code-tw.com/search/label/ChatGPT)
[Dots](https://blog.code-tw.com/search/label/Dots)
[LLM](https://blog.code-tw.com/search/label/LLM)
[OpenAI](https://blog.code-tw.com/search/label/OpenAI)

- 取得連結
- Facebook
- X
- Pinterest
- 以電子郵件傳送
- 其他應用程式

### 留言

#### 張貼留言
