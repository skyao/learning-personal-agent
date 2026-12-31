来源：https://marketermatt.com/blog/grok-bot-review
取文：2026-12-31，直接下载后用 extract.py 抽取

[← Back to blog](/blog)

November 5, 20268 min read

# Is Grok Bot Good? My Review and Whether It's Worth Paying For

[ai](/blog?tag=ai)[grok-bot](/blog?tag=grok-bot)[claude](/blog?tag=claude)[automation](/blog?tag=automation)

Is Grok Bot good? For quick recurring tasks, yes. For running my whole business, it burned my Ultra plan in about 30 hours. My review, with pricing.

**Is Grok Bot good? Quick answers from my testing (prices checked December 22, 2026):**

- **Is Grok Bot good?** Yes. It seems like the most obvious use cases are an extremely quick and simple setup for recurring tasks or checks, and question and answer systems.
- **Is Grok Bot worth it?** It's worth using. But while it can do most things, it's not practical for it to do everything. I burned through my entire Ultra plan in roughly 30 hours trying to run my whole business on it.
- **Is it worth it if you already pay for Claude?** I use both. Setting up a new task is far simpler than it is with Claude, and Grok will log into sites that Claude won't. All of the heavy processing still gets done by Claude.
- **Is it the best AI agent?** For me, so far, yes, out of the three I've tested: Grok Bot, ChatGPT Dots and Claude Duet.
- **What does it cost?** It comes with Premium ($30 a month), Super ($100) or Ultra ($200) on The X Subscription.

The rest of this is my Grok Bot review from my first week. I have about 50 bots now, and how I run them is in [how to use Grok Bot](/blog/how-to-use-grok-bot).

So I started using Grok Bot on Thursday, October 29, and immediately I loved it. The user interface is, in my opinion, by far the best and the most intuitive for talking to AI agents, in terms of segmentation and having a different agent for each thing. It's reminiscent of OpenClaw, though I've never used OpenClaw.

![My Grok Bot app on November 3, 2026: bots grouped by company, with Q, my orchestrator, open. Message previews and the top-row avatars are blurred.](images/img-01-fb13f1.webp)

My Grok Bot app on November 3, 2026: bots grouped by company, with Q, my orchestrator, open. Message previews and the top-row avatars are blurred.

## What is Grok Bot good at?

It seems like the most obvious use cases are an extremely quick and simple setup for recurring tasks or checks, and question and answer systems.

I had previously worked on these types of things with Claude in particular. Some of the jobs would have to get put up on a server, and then have cron jobs run, and then there'd have to be something to monitor the cron job. And I'd have to worry to some extent about the size of the server and the permissions of the server and all of those kinds of things.

Grok just abstracts all of that and makes it all simple. So setting up a new task is far simpler than it is with Claude, especially for non-technical people. For non-technical people, they've done just a brilliant job.

## Grok Bot vs Claude: which one will log into sites for you?

The other thing that's immediately apparent with Grok is that it is not nearly as persnickety about permissions as Claude is. When you try to get Claude to log into a website for you in Chrome, it refuses because it won't touch your password. Grok just asks for the password and then logs into the site. It saves your password the same way Google Chrome would, and you can decide whether you want it used in the future or just this one time.

Likewise, if you ask it to buy something, it asks for the credit card and then gives you a one-button approval. Once you approve, it goes ahead with the purchase.

The other thing, which I didn't think I was going to like, is that it does it all in the background without me seeing it. Initially that was kind of off-putting, because I was used to watching Claude do everything in the browser with the extension, navigating things to make sure it was doing what I told it to do. But on the other hand, it's actually quite nice to have use of my computer and not have to watch every step, especially when I'm working on a bunch of other things. So that is also super nice.

Grok is far more accommodating than Claude when it comes to passwords or credit cards and using them.

## Is Grok Bot worth it for running a whole business?

However, when it comes to using Grok to run my whole business, which is kind of what I started to do out of the gate, I burned through my entire Ultra plan in roughly 30 hours. I started assigning it stuff, and then creating other agents and assigning them stuff, and so on. After that I started paying for usage and was easily spending $100 a day.

![The usage screen on November 3: 100% of the weekly Ultra pool used, resetting in 2 days. This month's add-on spend is blurred.](images/img-02-f8c02d.webp)

The usage screen on November 3: 100% of the weekly Ultra pool used, resetting in 2 days. This month's add-on spend is blurred.

And I quickly found out that while it is convenient to have long-running conversations, it is not necessarily better than any other system, ChatGPT or Claude or whatever, as far as optimizing context or keeping proper memories of what I said. All of the same things I have had to work through in Claude, getting it to save things to the right spot, having durable ways of keeping track of tasks and memories and projects, all of that doesn't just go away with the nicer, newer, shinier interface.

The 1Password connector in Grok was busted also when I tried it in November, so I had to install the 1Password command line tool on the virtual machine so that the agents could use it. (1Password's own help page said then that the Grok Bot connector only fills website logins, and business accounts like mine weren't supported.)

## Is Grok Bot worth it if you already pay for Claude?

It's worth using, and the way I have it integrated with Claude is, I think, mostly working well. The full setup is in [how I use Grok Bot with Claude](/blog/how-to-use-grok-bot-with-claude). Here's how it started.

So one of the things I had been working on in Claude was what I call a response engine. Across my companies, we have support questions that need to get answered in our support desk, emails from leads or customers that need responses, and team members we have to ask for their approval to do something, for example on a customer website. I've been building out that response engine in Claude.

At this point, we're essentially going to have Grok Bot be the front-facing UI of that. Its ability to poll, or to be woken up by webhooks from Slack and everything, is super nice, and just easier to plug and play than trying to get Claude to do it.

So the current plan and implementation is to have Grok Bot be the one that actually deals with communication with team members and with customers, whether that's on Slack or email or WhatsApp or our help desk, whatever. And then all of the heavy processing gets done by Claude.

There are some videos about how to install Claude on the Grok Bot virtual computer, or whatever it's called. So I did that. But doing that doesn't make Grok Bot follow all the processes I had already worked so tirelessly to build out inside of Claude. So we're retracting that, and we've basically built a queue.

![When our usage ran out, I told Q to pause every bot until the reset. Claude keeps working the queue in the meantime.](images/img-03-57763b.webp)

When our usage ran out, I told Q to pause every bot until the reset. Claude keeps working the queue in the meantime.

Jarvis is what we call our Claude setup. It's not that Jarvis couldn't be behind these agents, but Jarvis wouldn't be pushing these things forward or reporting on them. The Grok bots do that, and Jarvis does the work they queue.

## My Grok Bot setup as of November 3

- 22 bots in the Grok Bot app, each with its own job. A few of them: Donna handles my inboxes (email, Slack and WhatsApp), calls and call notes. Alfred works our agency's leads, the brief before each booked call, and proposals. Pepper runs social. Felix watches what other builders are doing and routes it to the bot that owns that work. Q runs how the whole system works, and sets up new bots.
- On November 3, Grok bots owned 101 of our 106 live recurring processes. Jarvis owned 3, and my ChatGPT Dot owned 2.
- The plan from that night: Grok bots own every process, from the checks to pushing it forward and reporting, and Jarvis owns none.
- Planned, not live yet: one account manager bot per client, specialist bots that report to it, and a bot for each of our own products. Q sets up the new ones on Thursday, November 5, and their names aren't final.
- One shared job list. Claude workers on two PCs and a Linux cloud server take jobs from it and run them through our own processes. The other direction, where the list hands work to a Grok bot, is being wired up.
- Grok's code and rule changes go in as pull requests. Since November 2, a separate AI reviews every one before it lands. On one data cleanup change, that review caught 3 blocking problems, including one that would have deleted billing history. All 3 were fixed before it went live.
- Since November 3, each bot's rules say to save what matters from its chats to our own tables, plus a daily summary.
- Our Grok usage ran out on November 2, so the bots were paused until the weekly reset on November 5.

![Who owns our 106 recurring processes, from our own process table on November 3, 2026: Grok bots 101, Jarvis (our Claude) 3, my ChatGPT Dot 2. In the plan, Jarvis owns none and does the work behind the bots.](images/img-04-86e592.webp)

Who owns our 106 recurring processes, from our own process table on November 3, 2026: Grok bots 101, Jarvis (our Claude) 3, my ChatGPT Dot 2. In the plan, Jarvis owns none and does the work behind the bots.

## Is Grok Bot better than ChatGPT Dots or Claude Duet?

For me, so far, yes. Grok is nice because I can have a separate agent for each thing a business needs, and separate agents for each business. Dot is one long chat session, and that doesn't seem more efficient than ChatGPT itself.

I've also been testing ChatGPT's Dot and Claude Duet. Dot I've used, but it's just not as silky smooth, as I like to say, as Grok Bot. With Grok Bot, you can even tell it to update its own avatar, and with Dot there's not even a place to upload one.

Duet I got approved for within less than 24 hours, which I appreciate, but it does definitely feel underdeveloped, especially when compared to Grok Bot.

## How much does Grok Bot cost? Pricing as of December 22, 2026

Grok Bot comes with The X Subscription, which opened to new customers on October 12, 2026. Prices are from the official pricing page.

- Plus, $8 a month: Grok Bot is not included.
- Premium, $30 a month or $300 a year: included, with 4x the Plus usage.
- Super, $100 a month or $1,000 a year: included, with 15x.
- Ultra, $200 a month or $2,000 a year: included, with 50x.

Grok Bot, Grok and the Grok models in Grok Build all draw from one shared pool that resets every week. Past the pool, you buy prepaid top-up credit. If you don't want to pay past the pool, leave Auto Top-up off or set a monthly limit. (On an older Grok Build plan, that setting is called on-demand usage.) With it off, your bots stop when the weekly limit runs out and pick back up at the reset. xAI doesn't publish how big the weekly pool is in tokens or dollars.

## How to sign up for Grok Bot

1. Subscribe to Premium, Super or Ultra on The X Subscription: <https://docs.x.ai/x-subscription/pricing>
2. Download the app from <https://x.ai/bot> (Windows, Mac and Linux, plus iPhone and Android apps).
3. Choose Sign in on the welcome screen and finish in the browser. Grok Bot signs in with a Grok Build account.
4. The app creates your first bot, named "Grok Bot". Add more with the "+" in the sidebar.

## Grok Bot review: FAQ

### How much does Grok Bot cost?

It comes with Premium ($30 a month), Super ($100) or Ultra ($200) on The X Subscription. Past the weekly pool, you buy prepaid top-up credit.

### Is Grok Bot better than Claude?

For setting up recurring tasks and checks, in my opinion, yes. Setting up a new task is far simpler than with Claude, especially for non-technical people. But all of the heavy processing still gets done by Claude.

### Is Grok Bot worth it?

I burned through my entire Ultra plan in roughly 30 hours trying to run my whole business on it, and after that I was easily spending $100 a day. So we use it as the front end and have Claude do the heavy processing.

### Does the Grok Bot 1Password connector work with business accounts?

Not when I tried it in November. 1Password's help page said business accounts weren't supported yet, so I installed the 1Password command line tool on the virtual machine for the agents.

## More from my testing

- [How to Use Grok Bot: How I Actually Run My Bots](/blog/how-to-use-grok-bot)
- [Grok Bot vs ChatGPT Dots vs Claude Duet](/blog/grok-bot-vs-chatgpt-dots-vs-claude-duet)
- [The Official Grok Bot Playbook vs What Actually Happened With My Bots](/blog/grok-bot-best-practices)
- [Grok Bot vs Claude Code: Start in Grok, Then Script It](/blog/grok-bot-vs-claude-code)
- [My Claude Duet review](/blog/claude-duet-review)
- [My ChatGPT Dots review](/blog/chatgpt-dots-review)
- [How to Use Claude Code If You're Not a Developer](/blog/how-to-use-claude-code-not-a-developer)

I'll come back and update this when or if I have more to say while using Grok Bot.

If you want to follow along, [follow me on X](https://x.com/marketermatt), or [get the rules I give my AI agents](#get-the-rules) by email.

-Matt

Free download

## The rules I give my AI agents

So these are the rules my AI agents work under: what they have to ask me before they do it, how much they can spend, and what gets checked before anything is called done. They're files you can drop into Claude Code or a Grok Bot. Leave your email and you get them right here. Unsubscribe any time.
