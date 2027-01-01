来源：https://labhounds.com/claude-duet-review/
取文：2027-01-01，直接下载

Claude Duet, the short version: skip it for now. It did good work. It read pricing pages correctly and caught a price difference we had missed. But small tasks cost too much credit. Three short jobs used $9.39. One message to set up a daily price check used about $3.14. And the credit kept going up while we sent it just one message: $13.26 in 25.8 hours, of which about $10 came from background and scheduled runs. We will test it again if Anthropic changes the pricing.

**Update, December 18, 2026:** we retested the idle spend. After we stopped Duet’s scheduled tasks, the credit did not move for about 26 hours: $58.10 used before, $58.10 after. So the idle spend came from scheduled and background runs, not from Duet simply being open. The verdict stays the same, because the jobs themselves still cost too much. [Details below](#retest-stopping-the-scheduled-tasks-stopped-the-spend).

*Last tested on December 18, 2026 (idle retest; main tests December 14 to 15) by [Ahmad Hassan](https://labhounds.com/author/ahmad-hassan/) · Disclosure: this article has no affiliate links. If we ever add any, we will say so here, and they never change our verdict.*

## Quick verdict

|  | Claude Duet |
| --- | --- |
| Verdict | **Skip for now.** Small tasks cost too much credit to be worth it |
| What it did well | Read pricing pages correctly, showed screenshots as proof, said what it could not verify |
| What went wrong | Credit rose with no messages from us. It set up two daily tasks we didn’t create. It changed our scheduled time without asking |
| Cost of our 3 jobs | $9.39 of credit ($4.72, $1.79, $2.88) |
| Cost with no messages sent | $7.19 in about 20.7 hours (Dec 14 6:32 PM to Dec 15 3:12 PM). $0 in about 26 hours once its scheduled tasks were stopped (Dec 17 to 18) |
| What we paid | $0 of our own money. All of it came from a promotional credit of $500 a week, valid until Jan 8, 2027 |
| Best for | People who want routine web checks run for them, such as price monitoring, and accept it acting on its own |
| Skip if | You are close to your Claude plan limit, or you keep client or private material in your Claude conversations |

**The money was not ours.** Every dollar in this review came out of the promotional credit Anthropic gave our account. That changes how much it hurt, but it doesn’t change what each task cost.

## What Claude Duet is (as far as we saw it)

This section describes only what we saw in the browser version and on its usage page. Where we use Anthropic’s own pages elsewhere in this review, we say so.

- **Where it lives:** at claude.ai/duet in a web browser, with its own chat box (“Message Claude Duet”). We also have the Claude mobile app installed.
- **Tasks:** jobs you give it become tasks. The Tasks panel has three tabs: All, Suggested and Scheduled. Each task has its own thread with a “Reply to task” box.
- **Cloud browser:** it reads web pages in its own browser, not yours. It can attach screenshots of what it saw.
- **Posts on its own:** it greets you, sends “Tool of the day” cards and asks you to connect work apps, such as a calendar.
- **Its own credit:** Settings > Usage shows a “Claude Duet credit” line. On our account: $500 a week, with a $75 limit per 24 hours. It resets Friday at 11:00 PM.

The usage page says the credit “covers most Claude Duet work” for eligible accounts, until January 8, 2027 at 11:59 PM PST. Unused credit expires each week. It also says this credit doesn’t count toward the 5-hour or weekly limit of your Claude plan.

We used it on Claude Pro, which costs us about Rs 5,881 a month from Pakistan. Claude’s pricing page lists Pro at $20 a month billed monthly, or $17 a month billed yearly ($200 up front), checked December 15, 2026. We connected no apps to Duet during the test. The “Connect calendar” prompt was still showing on December 15.

![Claude Duet's usage panel before our first job on Dec 14, 2026: the $500 weekly credit, the $75 24-hour limit and the promotional terms](images/img-01-005e04.webp)

## What we tested

We tested Duet on December 14 and 15, 2026, from Lahore, Pakistan, in a web browser at claude.ai/duet. We gave it three jobs and one scheduled task. We read Settings > Usage before and after each one, then kept reading it while we sent nothing.

1. **Job 1:** a pricing table for the cheapest paid plans of Zapier, Make, n8n Cloud and Activepieces.
2. **Follow-up:** re-check Make, with a screenshot, without telling it our figure.
3. **Job 2:** Make’s Core plan at three credit levels.
4. **Scheduled task:** check n8n Cloud’s cheapest paid plan every day at 8:00 PM.

## What it did for us

### Job 1: a pricing table for four automation tools

We sent the job at 6:02 PM on Dec 14. Duet worked for about 2 minutes in its cloud browser and returned a table.

Three of the four prices matched our own check from Dec 12: Zapier $29.99, n8n Cloud $24 and Activepieces $20 a month. Make was the odd one. Duet said Make Core was $16 a month. From Lahore, we saw $10.59.

It also listed what it could not verify: currency by region, tax, Zapier’s live chat tier and the starting tiers. It said it did not sign up, log in or buy anything. We liked that.

Cost: **$4.72** of credit.

![Duet's answer to job 1: a price table for Zapier, Make, n8n Cloud and Activepieces, followed by its list of what it could not verify](images/img-02-f30680.webp)

![Duet's cloud browser open on n8n's pricing page while it built the job 1 table](images/img-03-3ce22d.webp)

### Follow-up: Duet was right, and we were looking at a different price

We thought Duet had misread Make. At 6:22 PM we asked it to check again, with a screenshot, and didn’t tell it our number. It kept $16 and showed the page: monthly billing, 10,000 credits, Core $16, Pro $28, Teams $51. It then listed all four source links and the date.

Duet had read its page correctly. **Make shows different prices to different viewers.** From Lahore, Make showed us $10.59, $18.82 and $34.12 a month. Duet’s cloud browser showed $16, $28 and $51. We have since updated our [Make pricing explainer](https://labhounds.com/make-pricing/) with both readings.

Cost: **$1.79** of credit.

![Make's pricing page in Duet's cloud browser on Dec 14, 2026: Core $16, Pro $28 and Teams $51 a month at 10,000 credits, billed monthly](images/img-04-5b4049.webp)

### Job 2: Make Core at three credit levels

We asked for Make Core at 10,000, 40,000 and 80,000 credits a month.

| Credits a month | Duet’s browser: monthly / yearly (per month) | Lahore: monthly (Dec 12 check) |
| --- | --- | --- |
| 10,000 | $16 / $12 | $10.59 |
| 40,000 | $51 / $38 | $34.12 |
| 80,000 | $97 / $72 | $64.71 |

*Duet’s prices read Dec 14, 2026. It could not tell which country its browser was in (US dollars, UTC clock).*

It attached six page screenshots. All six Core prices matched its table when we checked them by eye. It said again that it did not sign up or buy.

This one mattered to us. Running one of our [Make vs Zapier](https://labhounds.com/make-vs-zapier/) workflows 10,000 times a month needs Make’s 80,000-credit level. At $97, Make costs more than n8n Cloud Pro ($60). At the Lahore price we had published ($64.71), Make also cost more, but only by $4.71, not $37.

Cost: **$2.88** of credit.

![Duet's job 2 answer: Make Core at 10,000, 40,000 and 80,000 credits a month, with six screenshots of Make's pricing page as proof](images/img-05-a9c737.webp)

### The scheduled task: a daily n8n price check

At 3:25 PM on Dec 15 we sent one message:

> “Every day at 8:00 PM, check the n8n Cloud pricing page and tell me the price of the cheapest paid plan, with the date you checked.”

Setup took one message and about 3 minutes. Three things surprised us.

- **It went into the wrong thread.** The message landed in the open “Compare cheapest paid plans” task thread, not the main chat.
- **It said no, then did it anyway.** Duet first said it could not set up a routine from inside that task. Then, in the same reply, it created one: “n8n Cloud price check”, under Tasks > Scheduled. There was no confirmation step.
- **It changed the time without asking.** It picked 7:41 PM, not 8:00 PM, so that “busy server traffic on the hour” doesn’t delay it. It said we could ask for exactly 8:00 PM.

It said the check reads n8n.io/pricing with monthly billing, posts the cheapest paid plan, price and date in the main chat, and flags any move from Starter at $24. It also said it never signs up, logs in or buys.

At 7:41 PM it ran and posted: “n8n Cloud Starter is still the cheapest paid plan, at $24/mo billed monthly, as of 15 Dec 2026. That’s the same plan and price as yesterday.” The task panel showed the run as “Resolved”, with the next run the following day at 7:41 PM.

So the check worked. The cost is the problem: see below.

![Our 8:00 PM request and Duet's reply, setting the daily n8n Cloud check for 7:41 PM instead](images/img-06-dfcf54.webp)

![Duet's 7:41 PM post on Dec 15, 2026: n8n Cloud Starter still the cheapest paid plan at $24 a month](images/img-07-7741a1.webp)

![The n8n Cloud price check run marked Resolved at 7:41 PM, next run the following day at 7:41 PM](images/img-08-0c3866.webp)

## What it cost: every usage reading

All readings are from Settings > Usage, Lahore time. “Total used” is the weekly Claude Duet credit. The 24-hour figure resets at 8:11 PM each day. We also watched our plan’s weekly limit; it is shared with Ahmad’s other Claude work, so we do not count its moves against Duet.

| When (Lahore) | Total used of $500 (24-hour figure, of $75) | What happened before this reading |
| --- | --- | --- |
| Dec 14, 5:59 PM | $18.75 ($6.85) | Before our testing. Earlier use unknown |
| Dec 14, 6:17 PM | $23.47 ($11.56) | Job 1 (+$4.72) |
| Dec 14, 6:25 PM | $25.26 ($13.35) | Follow-up (+$1.79) |
| Dec 14, 6:32 PM | $28.14 ($16.24) | Job 2 (+$2.88) |
| Dec 14, 9:42 PM | $28.69 ($0.55 since the 8:11 PM reset) | No messages from us (+$0.55) |
| Dec 15, about 1:00 AM | $30.58 ($2.43) | No messages from us (+$1.89) |
| Dec 15, 3:12 PM | $35.33 ($7.18) | No messages from us (+$4.75) |
| Dec 15, 3:33 PM | $38.47 ($10.32) | Our scheduling message (+$3.14) |
| Dec 15, 8:20 PM | $41.40 ($0.26 since the 8:11 PM reset) | First n8n check and the 8:10 PM check-in (+$2.93) |
| Dec 17, 7:47 PM | $58.10 ($7.33) | No messages from us for about 47.5 hours, scheduled tasks still on (+$16.70). We then stopped them |
| Dec 18, 9:40 PM | $58.10 ($0) | No messages from us, scheduled tasks stopped (+$0.00 in about 26 hours) |

*Readings taken Dec 14 to 18, 2026. The move in our plan’s weekly limit from 77% to 83% came while a Claude Code session and other Claude work were running.*

The readings are also in a file you can download from our [test data page](https://labhounds.com/test-data/).

What each task cost, as far as we can split it:

| Task | Credit used | How sure we are |
| --- | --- | --- |
| Job 1: four-tool pricing table | $4.72 | Read before and after |
| Follow-up: re-check Make with a screenshot | $1.79 | Read before and after |
| Job 2: Make Core at three levels | $2.88 | Read before and after |
| One message to set up the daily check | about $3.14 | Only if nothing else ran between 3:12 and 3:33 PM. We sent Duet nothing else in that window. |
| One run of the daily n8n check | up to about $2.67 | Shares a window with other runs. We cannot split them exactly |

The $3.14 may be inflated. Our message went into a long thread that held several screenshots, and that may have raised the cost. We have not verified this. To see how input and output tokens add up to a price per task, try our free [AI token cost calculator](https://labhounds.com/tools/token-calculator/). Our [Claude API pricing guide](https://labhounds.com/claude-api-pricing/) lists the rates.

![Usage at 3:33 PM on Dec 15, 2026: $38.47 of $500 used, $3.14 more than 21 minutes earlier, after one scheduling message](images/img-09-a47dab.webp)

![Usage at 8:20 PM on Dec 15, 2026: $41.40 of $500 used and $0.26 in the new 24-hour window, after the first scheduled n8n check](images/img-10-d00f90.webp)

## The idle spend: what we can and cannot explain

After job 2 at 6:32 PM on Dec 14, we sent Duet nothing until 3:25 PM the next day. The credit still rose $7.19 in about 20.7 hours. That is about $0.35 an hour.

Some of it has a likely cause. Under Tasks > Scheduled we found two daily tasks we did not create:

- **Check-in:** daily at 8:10 AM, 2:10 PM and 8:10 PM
- **Morning brief:** daily at 8:40 AM

Duet’s chat shows posts at 8:42 AM and 2:11 PM on Dec 15, which fit those times. The $0.55 after the 8:11 PM reset on Dec 14 fits the 8:10 PM check-in.

| Window | Credit added | Likely cause |
| --- | --- | --- |
| Dec 14, 6:32 to 9:42 PM | $0.55 | 8:10 PM Check-in |
| Dec 14, 9:42 PM to Dec 15, about 1:00 AM | $1.89 | **Not explained.** No scheduled run was listed for this window, and the chat showed nothing new |
| Dec 15, about 1:00 AM to 3:12 PM | $4.75 | 8:10 AM Check-in, 8:40 AM Morning brief, 2:10 PM Check-in. The split is unknown |
| Dec 15, 3:12 to 3:33 PM | $3.14 | Our one scheduling message |
| Dec 15, 3:33 to 8:20 PM | $2.93 | 7:41 PM n8n check and 8:10 PM Check-in. The 8:10 PM check-in posted nothing we could see |

**We cannot explain every dollar of the idle spend.** The schedule explains some of it. It does not explain the $1.89 overnight. We did not check other places, such as activity views, so we can’t say where that went.

Across the whole stretch, 6:32 PM Dec 14 to 8:20 PM Dec 15, the credit rose $13.26 in 25.8 hours. Our one message accounts for about $3.14. That leaves about $10 for background and scheduled runs, including the n8n check we asked for.

![Tasks > Scheduled on Dec 15, 2026, listing Check-in and Morning brief, two daily tasks we did not create](images/img-11-e77183.webp)

![Duet's main chat on Dec 15, 2026 with an 8:42 AM greeting and a 2:11 PM "Tool of the day" card that we did not ask for](images/img-12-2a34e8.webp)

### Retest: stopping the scheduled tasks stopped the spend

Between our Dec 15 evening reading and Dec 17, 7:47 PM, we sent Duet nothing. The credit still rose $16.70 in about 47.5 hours, about $8.44 a day. Its two daily tasks and our n8n price check were all still on.

On Dec 17 at 7:48 PM we stopped them. Tasks > Scheduled then showed Check-in and Morning brief as “Not running”, and the n8n price check was no longer listed. We sent Duet no messages after that.

On Dec 18 at 9:40 PM, about 26 hours later, the credit was still $58.10, the same as before. The 24-hour figure read $0 of $75.

| Window (Lahore) | Scheduled tasks | Messages from us | Credit added |
| --- | --- | --- | --- |
| Dec 15, 8:20 PM to Dec 17, 7:47 PM (about 47.5 hours) | On | None | $16.70 |
| Dec 17, 7:47 PM to Dec 18, 9:40 PM (about 26 hours) | Stopped | None | $0.00 |

So the idle spend comes from tasks running in the background. Duet sitting open with nothing scheduled used no credit in our test. If you try Duet, open Tasks > Scheduled first and stop anything you did not ask for. We still can’t say what the $1.89 overnight on Dec 14 was.

![Tasks > Scheduled on Dec 17, 2026: Check-in and Morning brief listed under "Not running" after we stopped them](images/img-13-47c3dc.webp)

![Usage at 9:40 PM on Dec 18, 2026: still $58.10 of $500 used and $0 in the 24-hour window, about 26 hours after we stopped the scheduled tasks](images/img-14-af7b29.webp)

## What happens when the promo ends

The usage page says that when the promo credit or the 24-hour limit is used up, Duet uses your plan limits, then usage credits if you have them switched on. The promo runs until January 8, 2027, 11:59 PM PST.

Our reading of that text: after the promo, Duet’s work, including tasks it scheduled itself, would draw on your Claude plan. We have not tested this. We don’t know yet how much of a Pro plan one Duet task would use. Anthropic’s help page says background work such as the brief and check-ins counts toward your weekly limit, not your five-hour limit, and pauses when you hit a limit (checked December 18, 2026). When we stopped its scheduled tasks, the idle spend stopped too: $0 in the next 26 hours. So before the promo ends, check Tasks > Scheduled and stop anything you don’t need.

## Privacy: it already knew about LabHounds

Before our first message, Duet said it could only see our Claude work so far. It then suggested tasks for LabHounds. One suggested task was “Check AI search can reach LabHounds”, with the text “Before LabHounds opens to Google…”. That was out of date. The site had been live since December 14.

We never told Duet about LabHounds. The most likely cause is the Claude mobile app. Ahmad believes that when he installed it, it scanned his past conversations, and Duet most likely learned about the site from there. We have not verified this. Anthropic’s own Duet page (claude.com/blog/claude-duet, read December 15, 2026) says Duet brings over your memory, skills and connected apps from your Claude account. That is another likely route, and we cannot tell which one it was.

If your Claude conversations hold client work or private material, assume Duet can draw on it.

![Duet's Tasks panel with a suggested task, "Check AI search can reach LabHounds", that we never asked for](images/img-15-823f07.webp)

## Other things Duet did on its own

- It posted from Friday onward, before we used it: an intro, morning greetings and “Tool of the day” cards. We did not test whether those posts use credit.
- It offered a scheduled task on its own. One card said “each Monday”, but the schedule it offered was “Every Sunday at 6 PM”.

![Duet offering a scheduled task on its own, before we had sent it a message](images/img-16-127086.webp)

## How to use Claude Duet (the steps we took)

1. **Read your credit first.** Open Settings > Usage and note the Claude Duet credit and the 24-hour figure. Do it again after each job.
2. **Give it a job in plain words.** Type in the main chat box (“Message Claude Duet”). It becomes a task in the Tasks panel.
3. **Check its sources.** Ask for a screenshot and the source links. Don’t tell it your own figure, so you can see what it really read.
4. **For a schedule, watch which box you type in.** Inside a task, the box says “Reply to task”. Our scheduling request went there, not to the main chat. We have not tested whether the main chat behaves differently.
5. **Check the time it set.** Open Tasks > Scheduled. Ours was set to 7:41 PM, not the 8:00 PM we asked for. Ask for the exact time if it matters.
6. **Look for tasks you didn’t create.** Ours had Check-in running three times a day and Morning brief once a day. Stop the ones you don’t want. We stopped ours on December 17 and saw no idle spend over the next 26 hours. Anthropic’s help page also lists a “Pause all scheduled tasks” option in Duet’s settings that stops scheduled tasks, check-ins and the morning brief (checked December 18, 2026). We did not test that switch.

## What we liked

- It read pricing pages correctly, even when we thought it was wrong.
- It attached screenshots as proof, and its numbers matched them.
- It listed what it could not verify, and said it did not sign up, log in or buy.
- The scheduled check ran on time and posted a clear one-line answer.

## What could be better

- Small tasks cost $1.79 to $4.72 of credit each.
- The credit rose with no messages from us, and not all of it is explained.
- It set up two daily tasks we didn’t create.
- It changed our scheduled time and created the task without asking first.
- It knew about our site without being told.

## Who it suits, and who should skip it

**It suits** people who want routine web checks run for them, such as price monitoring, and are fine with it acting on its own.

**Skip it if** you are close to your Claude plan limit. After the promo, Duet draws on your plan. Also skip it if you keep client or private material in your Claude conversations.

**Our verdict:** skip for now. Small tasks cost too much credit to be worth it. We won’t use it with this cost. If Anthropic changes the pricing, we will test it again and judge whether the price is worth it per task.

For workflow tools we have tested with real runs and real costs, see our [AI automation hub](https://labhounds.com/ai-automation/) and our [free tools](https://labhounds.com/tools/). More tested reviews are in [Reviews](https://labhounds.com/reviews/). Related reading: our [ElevenLabs review](https://labhounds.com/elevenlabs-review/) covers another AI tool priced in credits. For a one-off job Claude did on an exported file, see our [Claude for Google Ads test](https://labhounds.com/claude-google-ads/).

## FAQ

### What is Claude Duet?

It is an assistant that Anthropic describes as its own app on iOS, Android and claude.ai (claude.com/blog/claude-duet, updated December 10, 2026). We used the claude.ai version. You give it jobs in a chat, it works in its own cloud browser, and it can run tasks on a schedule. It also posts on its own, such as greetings and “Tool of the day” cards.

### How much does Claude Duet cost?

On our Claude Pro account it ran on a promotional credit of $500 a week, with a $75 limit per 24 hours, until January 8, 2027. Our three jobs used $4.72, $1.79 and $2.88. One message to set up a daily check used about $3.14. After the promo, the usage page says Duet uses your plan limits, then usage credits if they are on.

### Does Claude Duet use credit when you’re not using it?

Only while scheduled tasks run, in our test. With no messages from us, the credit rose $7.19 in about 20.7 hours, mostly in line with two daily tasks Duet had scheduled itself (we could not explain $1.89 of it). After we stopped those tasks on Dec 17, it used $0 in the next 26 hours.

### How do I schedule a task in Claude Duet?

Ask in plain words, for example “Every day at 8:00 PM, check the n8n Cloud pricing page and tell me the price”. Then open Tasks > Scheduled and check the time it set. Ours moved from 8:00 PM to 7:41 PM without asking.

### Is Claude Duet worth it?

Not for us, yet. It did accurate work, but small tasks cost too much credit. We will retest if the pricing changes.

## How we tested

Ahmad Hassan tested Claude Duet on December 14 and 15, 2026, from Lahore, Pakistan, in a web browser on a Claude Pro plan. On December 17 and 18 he retested the idle spend with the scheduled tasks stopped. All costs come from Settings > Usage readings, listed with their times above. We checked Duet’s Make prices against our own Make reading from Lahore. Screenshots are cropped, and personal details are blurred.

We use AI to help research, write and edit. Every test, result and recommendation comes from hands-on work by Ahmad Hassan.
