来源：https://medium.com/@ugale.kunal/grokbot-versus-meta-muse-the-inbox-test-that-flipped-my-expectations-b8f9323cb23c
取文：2026-12-14，Medium 官方 RSS（https://medium.com/feed/@ugale.kunal）的 content:encoded 全文，页面直接下载 403；配图从 cdn-images-1.medium.com 下载

![](images/img-01-83b8db.png)

On paper, Meta’s Muse is designed for everyday personal management like email triaging, while xAI’s Grokbot is touted as an execution-heavy tool built on persistent cloud VMs.

So, I gave both AI agents the exact same prompt:

> “Can you take care of my Gmail, reading emails and proposing replies? I will review before giving you a go ahead to send.”

The actual test results completely flipped the theoretical expectation — though both stumbled on some edge cases.

Here is what happened:

![](images/img-02-cb2f0c.png)

### 💬 Small-Talk Sidetracks and Capped Inboxes

* **The Experience:** Instead of doing the job, Muse immediately got sidetracked trying to run a “Get to Know Me” profile-building questionnaire pulled from my Google history.
* **The Result:** After pushing it back on track, it handled the tasks as intended but missed critical unreplied emails.
* **Where it Failed:** It prioritized conversational “relationship building” over task execution, resulting in higher friction, poor pagination, and lower overall draft accuracy.
* **Self-Admitted Post-Mortem:** When pressed on why it missed a key legal follow-up, Muse admitted its triage logic was flawed: it only checked a hardcapped “first 20 unread” and “first 20 recent” messages without paging further or filtering for unanswered inbound threads.

![](images/img-03-a45b52.png)

### ⚡ Focused Execution & Velocity

* **The Experience:** The moment the Google account connected, Grokbot skipped the small talk and went straight to work.
* **The Result:** It parsed the inbox, identified actionable messages, drafted proposed replies for approval, and even extracted key insights about an upcoming appointment.
* **Where it Did Better:** Zero sidetracks, zero conversational fluff, and fast execution. It acted like a focused executive assistant executing a clear instruction set.

### 👻 The Shared Blindspot: Ghost Replies

⚠️ **Both bots failed on one identical email**, proposing a draft reply to a message I had already answered hours earlier.

The cause turned out to be the same for both. Each agent read the inbound message on its own and never checked whether the last message in that thread, or in my Sent folder, was my own reply.

> *🤔* ***Note:*** *Was this a bot failure, or a missed requirement? I never explicitly told either bot to check my Sent folder before proposing a reply. A human assistant would probably assume that, but these bots took “propose replies” literally.*

### 💡 Key Takeaways

#### 👤 Non-Technical Takeaways (Product & User Experience)

* **Execution beats personality every time:** Users want task completion, not an interview. AI products like Muse that over-index on “getting to know you” frustrate users who just want to cross tasks off their list.
* **Always maintain Human-in-the-Loop (HITL):** The fact that *both* top-tier AI agents flagged an already-replied email — and Muse completely missed an active follow-up — proves why fully autonomous email agents remain dangerous. Human review is mandatory.
* **Clarification should be intentional:** Agents should confirm ambiguous or high-impact decisions, not ask unnecessary questions before every action.
* **Speed is part of the experience:** Across the entire inbox test, Grokbot’s responses came back noticeably faster than Muse’s. I didn’t time it with a stopwatch, but noticeable for a daily assistant task.
* **Upsell through relevance, not advertising:** A good agent should recognize opportunities to add value. After completing a task, it could ask: “Would you like me to run this task automatically every morning?” That’s a useful, context-aware upsell, not a random product pitch.
* **Don’t judge an AI by its marketing label:** Tools marketed toward “developers” aren’t just for coding — Grokbot’s focus on direct action and strict execution made it far more usable for daily admin tasks than a consumer-facing bot.

#### ⚙️ Technical Takeaways (Architecture & State Management)

* **Context matters as much as execution:** An agent must understand the complete task context, including what has already happened. Checking the Inbox without checking Sent is an incomplete workflow.
* **Agents must infer intent, not depend on expert prompts:** These agents are meant for everyday users, not prompt engineers. Most people won’t spell out steps like “check my Sent folder first”, so agents need sensible defaults that fill in the obvious requirements a human assistant would assume. Asking for perfect prompts isn’t a substitute for good built-in judgment.
* **Silent failures are worse than visible limitations:** If an agent checks only 20 emails, it should tell you what it didn’t check. Transparency about execution limits is essential. Muse admitted only after being questioned, fetching a hardcoded cap (e.g., top 20 unread or top 20 recent) is a naive approach to triage. True inbox triage requires windowed date queries and recursive pagination.
* **Thread-state parsing requires sequential validation:** Checking simple UNREAD flags isn't enough. Agents must parse full thread arrays sequentially to verify that the terminal message in the chain isn't an outbound reply from the user.
* **System prompts must prioritize execution over meta-goals:** Consumer agents suffer from high-priority system prompts directing them to extract user profiles or build rapport. In real-world workflows, these meta-goals induce goal drift and compromise execution quality.

> **My biggest takeaway:** An AI agent isn’t truly autonomous just because it can use tools. It becomes useful when it can understand, execute, verify, and report back reliably.

### 🧠 The Real Test: Who Remembers?

Both bots were told about the flaw, and both acknowledged it. Now I’m going to track which one actually keeps that lesson in memory and doesn’t repeat the same mistake.

> I’m not picky, I’m just the QA department these bots didn’t know they hired! *😜*

### 🎯 Bonus Observation: Who Remembers the Original Goal?

After the inbox test, I spent a while with both bots polishing this very post. As soon as the post was done, Grokbot steered back to my original ask and offered to set up scheduled inbox check-ins. Muse finished the post too, but never circled back to the daily Gmail assistant I’d asked for in the first place. It’s one more small data point, but it fits the pattern: keeping the user’s real goal in view matters as much as finishing the task right in front of you.

> I didn’t ask for a digital friend, I asked for a digital employee, and apparently that’s still a controversial requirement. *🫠*

### ⚖️ The Verdict

This was one hands-on test on one real inbox, not a benchmark, so take it as a snapshot rather than a final ranking. On this task, **Grokbot came out ahead** by skipping the conversational detour and getting to work as soon as it had access.

Both are early products that are evolving fast; this is just my first perspective 😉

Have you run into any such interesting cases? Drop them in the comments 👇
