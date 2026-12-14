来源：https://kartalio.com/kartaworld/pulse/openai-dotmail-email-address-agents-2026
取文：2026-12-08，直接下载

OpenAI gave ChatGPT dots their own dotmail.com addresses on Dec 8. Email turns an assistant into something you can hand work to asynchronously, with rules that only let its owner give orders.

![Your Assistant Just Got a Mailbox](images/img-01-6813ef.jpg)

**An email address is not another integration. It is a place to send work.**

On December 8, OpenAI began handing out email addresses to dots — the always-on assistants inside ChatGPT that keep working between conversations, on their own cloud computer, while your laptop is shut. A dot you own can now be reached at a handle of your choosing on dotmail.com, and it answers from that address. Pro and Business accounts got it first, Plus is queued behind them, and Enterprise admins can switch it on during a preview.

The easy reading is "one more surface." The useful one is that email is the first place a ChatGPT assistant becomes addressable: something a colleague can copy on a thread, a supplier can reply to, an expense receipt can be forwarded into, without you opening an app. The assistant's abilities barely changed this week. The way work can be handed to it changed a lot.

![OpenAI's own demo: a dot named Felipe claims felipe@dotmail.com, then checks a forwarded remodel invoice and flags a duplicate charge.](images/img-01-6813ef.jpg)


[OpenAI Help Center: set up and use your dot's email](https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email)

## 1 · What Actually Shipped

Strip away the launch copy and three decisions define the product: the shape of the address, who is allowed to give orders, and who gets to see the answer. Each looks like a settings screen. Each is really policy — the difference between a helpful colleague and a stranger who can write in your name.

### The Address Itself

Personal accounts get name@dotmail.com; workspace accounts get name@acme.dotmail.com. On Enterprise the handle is assigned from your work email rather than chosen by you. Handles run 1-30 characters of lowercase letters, numbers, hyphens and periods. You get exactly one address per dot and you cannot change it later, which makes that first keystroke more permanent than most things in ChatGPT. Turning email off does not hand the address back: it stays reserved for that dot, waiting.

### The Permission Model, In Plain Terms

Only the owner can hand a dot work. Instructions must arrive from the email address on the ChatGPT account that owns the dot; anyone else who writes gets a polite dead end, and a dot will not read or act on other participants' replies in a thread. Replies are the opposite case: they go to everyone in To and Cc, including people outside your workspace. An automated review checks what the dot plans to say and whether the recipients match the addresses you included. Pass both, and it sends without asking.

> **Sending is the default, review is the exception**: | If a customer should not read a sentence before you do, forward the thread to your dot alone and write "draft a reply, don't send it." The normal path is send-then-log: Recent emails shows what went out, after the fact. - 2 · Why Email, and Why Now | Every chat product is optimized for the moment you are present. Dots were built for the opposite case — work that continues while you are in a meeting, asleep, or on a plane — but until this week the only ways to reach one were opening ChatGPT or connecting your whole mailbox and letting it operate as you. Email closes that gap with almost no new surface area, because the routing layer already exists in every company on earth. - The Missing Piece Was Routing | Letting an assistant read a thread used to mean handing over OAuth access to an inbox: read everything, send as you, revoke everything and lose the history when you get nervous. Forwarding one message is a far smaller contract, and it matches how work already moves — someone sends a PDF, you add one line, you send it on. The dot reads what you forward and nothing else. That is a genuine security argument, and also the reason a business can say yes to this at all. :::compare "Tw

### Where the Risk Actually Sits

The address is public by design: once a supplier or client has it, they can write to it whenever they like. They still cannot instruct the dot, but forwarded mail carries text written by strangers, and an assistant that reads an attachment and then sends a reply is the exact shape of an indirect prompt-injection problem. OpenAI's answer is structural rather than clever: owner-only instructions, no inbox access, recipient matching, and an AI disclosure line stapled to every message. Inside the EU that line cannot be removed; elsewhere, where the setting exists, it can be.

![The launch card: a dot gets an inbox of its own instead of borrowing yours.](images/img-02-4f1237.jpg)

The launch card: a dot gets an inbox of its own instead of borrowing yours.

## 3 · Who Can Use It, and How It Rolls Out

The plan table is the most honest statement of how confident OpenAI is. Pro and Business are open. Plus, which only received dots on December 2, is next in line. Enterprise is the tell: email sits off by default during a preview with no stated end date, and afterwards OpenAI plans to turn it on for eligible workspaces unless an admin opts out — an opt-out that will live on a settings page most admins never open.

### Plan by Plan

Two exclusions matter more than any row in that table: team dots cannot have email, and neither can dots that run only on your computer. Archived dots lose it. In plain terms, this is a feature for personal, cloud-running agents — the ones that keep working after the lid closes, and the only ones worth giving an address.

| Plan | Email status | Setup |
| --- | --- | --- |
| Pro | Live now | You pick the handle |
| Business | Live now | You pick the handle |
| Plus | Coming soon | Not yet available |
| Enterprise | Admin preview, off | Handle from work email |

### Before You Claim a Handle

Choose a role rather than a nickname: quotes@ or invoices@ still makes sense after this particular dot is deleted. Claim early, because handles are first-come and permanent, and "alex" will not be free next week. Decide your review posture before the first external thread arrives — private forward for anything a client will read, CC only where speed beats polish. Then watch Recent emails for a week, remembering that "Sent" means the mail server accepted the message, not that a human opened it.

## 4 · The Real Test Comes Later

If email holds up, the argument for every next surface writes itself: calendars an agent can hold, ticket queues it can own, procurement threads it can chase. None of that needs a better model. It needs addresses, permissions and an audit trail — the unglamorous plumbing that decides whether agents become colleagues or stay curiosities.

### The Question Nobody Has Answered

What happens when a colleague's dot emails your dot? Today, nothing. Instructions travel only from a human owner, so two agents cannot negotiate a meeting between themselves, and a dot cannot begin a conversation with anyone but you. That restriction is what keeps the system legible, and also what keeps it an excellent assistant rather than a participant. Whoever relaxes it first will be making a much larger decision than the one OpenAI made this week.

### Primary Sources

[OpenAI's announcement post](https://x.com/ChatGPT/status/2130424188087533570)

[TestingCatalog's report, including early claiming errors](https://x.com/testingcatalog/status/2130433146789490770)

[ChatGPT release notes, December 8, 2026](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)

[9to5Mac: how to set it up](https://9to5mac.com/2026/12/08/openai-rolls-out-dotmail-email-addresses-for-chatgpt-dots-heres-how-to-set-it-up/)

## 中文导读：你的 AI 助手，现在有自己的邮箱了

12 月 8 日，OpenAI 给 ChatGPT 的 dot 配上了 @dotmail.com 邮箱。邮件让助手从聊天窗口变成能被异步投递任务的智能体，但只有账号主人能下指令。

## Primary Sources & References

1. [x.com](https://x.com/ChatGPT/status/2130424188087533570)
2. [x.com](https://x.com/testingcatalog/status/2130433146789490770)
3. [help.openai.com](https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email)
4. [help.openai.com](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
