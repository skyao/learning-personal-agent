来源：https://medium.com/@sergio.reis/i-spent-10-hours-testing-claude-duet-heres-what-happens-when-ai-stops-waiting-for-your-prompts-5baeda9f5fd6
取文：2026-12-31，Medium 官方 RSS 取得全文（正文 HTML 转为 Markdown）

# I Spent 10 Hours Testing Claude Duet — Here’s What Happens When AI Stops Waiting for Your Prompts

For the last few years, working with AI has followed a predictable, exhausting rhythm: open a tab, write a prompt, wait for an answer, copy-paste the output, repeat. Even the smartest models sat completely idle until you typed something.

![](images/img-01-527af6.jpg)

With the global rollout of **Claude Duet** — Anthropic’s proactive AI agent that just exited research preview across more than 150 countries — that dynamic flips on its head. Instead of waiting for you to open a chat, Duet messages *you* first. Powered by Claude Opus 5.5 and equipped with its own cloud-based virtual machine and browser, it monitors your connected tools, drafts work in the background while your laptop is closed, and pings you when something needs your sign-off.

I spent 10 hours putting Claude Duet through a real workday — connecting my calendar, email, Slack, and project tools to see whether it actually feels like an “AI chief of staff” or just a noisier inbox. Here is what I discovered.

## 1. Setup Takes Seconds Because It Inherits Your Brain

Most autonomous agents fail at step one because teaching them who you are takes forever. Duet sidesteps this entirely. Because it runs on your existing Claude account (available on Pro, Max, Ultra, and Team plans), it immediately pulls in your saved memory, custom skills, and existing integrations from the Claude Marketplace.

Within two minutes of opening the standalone app, Duet already knew my active projects, writing style, and connected workspace tools without a single onboarding prompt.

## 2. The “Morning Brief” Actually Catches Blind Spots

The defining feature of Duet is its proactive check-in. Instead of a blank text box, my session started with a curated **Morning Brief**: a single summary of overnight Slack threads, urgent emails, and prep notes for my upcoming meetings.

The standout moment happened around hour three. Duet flagged a scheduling conflict I had completely missed — an external call booked right up against a travel block — and had already drafted a polite rescheduling email waiting in my approval queue. It didn’t just summarize my calendar; it cross-referenced context across apps to spot friction before it happened.

## 3. Background Execution Changes How You Delegate

Traditional AI forces you to babysit the browser tab while it thinks. Duet runs on a persistent cloud computer with its own browser. Around hour five, I gave it a messy, multi-step assignment: audit three supplier invoices in my email, cross-check the line items against a spreadsheet, and build a clean summary dashboard in the **Make** tab.

Then I closed my laptop and went to lunch.

Forty minutes later, my phone buzzed with a notification. Duet had navigated the files, reconciled the numbers (with clickable citations linking straight back to the source emails), and left the finished dashboard waiting for me. And for websites without an official API connector, you can literally watch Duet click through its cloud browser — and hit **“Take Over”** at any moment to handle a login or two-factor prompt yourself before handing the wheel back.

## 4. The Approval Guardrails Hit the Right Balance

Giving an AI permission to read your inbox and use a browser sounds terrifying on paper. Anthropic’s solution is a strict human-in-the-loop boundary:

* **What it does alone:** Reads threads, researches, organizes tasks, drafts replies, and builds spreadsheets or prototypes.
* **Where it stops:** Sending external emails, deleting files, signing documents, or making purchases (which run through isolated one-time virtual cards via Link or Shop Pay).

Before taking any consequential action, Duet surfaces an approval card explaining what it plans to do and why. In 10 hours, it never once sent a message behind my back, yet it eliminated roughly 80% of the blank-page prep work.

## 5. Where It Still Hits Friction (Read This Before Heavy Use)

As impressive as the workflow shift is, 10 hours surfaced three very real limitations:

* **It burns through usage limits fast:** Because Duet defaults to Opus-class reasoning and runs background checks every few hours, heavy delegation eats into your shared Claude plan limits noticeably faster than standard chat. You have to be intentional about which background routines you leave running.
* **It is not real-time:** To preserve compute, Duet checks your connected accounts periodically rather than every second. If a crisis hits your inbox at 2:05 PM, Duet might not surface it until its next scheduled sweep.
* **Notification tuning takes patience:** Out of the box, it occasionally flags low-priority threads that don’t actually require action. You have to spend a few hours telling it what to ignore before its judgment feels calibrated to your priorities.

## The Verdict After 10 Hours

Claude Duet isn’t a better chatbot — it’s the end of the chatbot interface as the default way we work with AI. Moving from *“Here is a prompt, go do this”* to *“Here is what happened while you were away, approve my drafts”* is the biggest ergonomic leap in personal productivity tools since cloud syncing.

If you live inside your inbox, calendar, and spreadsheets, it will easily save you an hour a day — provided you keep an eye on your usage meter while it works.
