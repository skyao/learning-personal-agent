来源：https://medium.com/@mansi.more943/grok-bot-vs-meta-muse-vs-openclaw-vs-chatgpt-dots-which-ai-agent-2026-ebe0038fd76a
取文：2026-11-30，作者 Medium RSS 全文（原站 Cloudflare 拦截），经与页面抓取文本核对一致

Plus OpenClaw and Hermes Agent. What each AI agent does, what it costs, which one is free, and the one question that tells you which to use.

![Five live in the vendor’s cloud. Two run on hardware you control.](images/img-01.jpg)

Five live in the vendor’s cloud. Two run on hardware you control.

You might have seen a “Types of AI Agent” graphic going around. Seven tiles, seven friendly icons: ChatGPT Dots, Muse, Grok Bot, Claude Duet, OpenClaw, Hermes, and ManusBot. It names them, but it doesn’t explain what any of them actually do.

So I went down the rabbit hole. Three things surprised me.

First, one of the names is off. ManusBot isn’t an official product name. The tile is almost certainly Manus, the general-purpose agent from Singapore’s Butterfly Effect. Its chat-app version is called Manus Agents, and it has lived in Telegram since February 2026.

Second, the four big-lab agents on the list launched within about ten weeks of each other, from the Grok Bot beta on August 11 to Claude Duet on October 21, 2026. Under the hood, they’re strikingly similar.

Third, the idea came from open source first. OpenClaw and Hermes were running “an agent with its own computer that lives in your chat apps” months before the big labs shipped their versions.

So these aren’t really seven types. There’s no industry-standard way to sort agent products yet. The closest I found is [Dealroom’s September market map](https://dealroom.co/charts/personal-ai-agent-startups), and even that misses Duet, which launched later. What works better is asking two questions:

1. Whose computer does the agent run on: the vendor’s cloud, or hardware you control?
2. Who is it built for: you personally, you at work, a small business, or a whole team?

Answer those two and the graphic sorts itself.

![My framing, not an industry standard: where each agent runs, and who it’s built for.](images/img-02.jpg)

My framing, not an industry standard: where each agent runs, and who it’s built for.

## What they all have in common

Before the differences, there was the common thread. Every agent on this list gets a computer of its own, either a virtual machine in the vendor’s cloud or a box you run yourself. That’s what lets it keep working after you close the app, open a browser, fill in forms, and come back hours later with something done.

That’s the real shift from the chatbots we got used to. A chatbot answers. These agents run errands, chase deadlines, and check your inbox while your laptop is closed. It also means they can do real damage when they get something wrong, so the safety details below matter more than the feature lists.

Now, the seven.

## ChatGPT Dots (OpenAI)

![ChatGPT Dots](images/img-03.jpg)

Dots is OpenAI’s always-on agent inside ChatGPT. Think of it as a coworker that keeps going after you log off.

- [Launched at DevDay](https://siliconangle.com/2026/09/29/openai-launches-dots-always-on-ai-agents-in-chatgpt-with-their-own-cloud-computers/) on September 29, 2026.
- Each Dot gets its own cloud computer. You can open it and watch it work.
- Connects to 4,000+ apps through OpenAI’s plugins.
- Message it from ChatGPT, Slack, or Microsoft Teams. Context follows you between them.
- Handles several projects at once, learns from your feedback, and sends progress updates.
- Included in ChatGPT Pro (from $100/month), Business Premium ($125 per seat monthly) and Enterprise, Edu and Healthcare workspaces, [per OpenAI’s docs](https://learn.chatgpt.com/docs/dots). Not on Free, Go, or Plus, and Pro users in the EEA, the UK, and Switzerland still can’t use it.

*My take: the always-on agent for people at work who already pay for Pro.*

## Muse (Meta)

![Muse](images/img-04.jpg)

Muse is Meta’s personal agent, [launched on September 8, 2026](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/), and pitched as “built for everyone.” It’s the most consumer-friendly one here.

- Runs errands: sends email, books travel, browses the web, fills out forms, and even negotiates for you.
- Lives in the Muse app and on muse.ai in the US, Canada, Japan and Singapore. WhatsApp access is still in testing in a few countries.
- Works inside the “Muse Secure VM” on Meta’s Muse Spark model. Meta says the newer [Muse Wonder](https://about.fb.com/news/2026/10/introducing-muse-wonder-models/) will power it soon, starting with subscribers.
- Pays with one-time cards through Link by Stripe, so it never sees your card details. Passwords you share go into secure storage, out of Muse’s view.
- A second agent, Sentinel, has to approve before Muse can reach the internet.
- 10M+ people in the US and Canada set it up in about six weeks, [per Zuckerberg](https://www.cnbc.com/2026/10/21/anthropic-preview-of-claude-duet-personal-ai-agent-take-on-muse-dots.html). That’s setups, not daily users.
- Free for most things, with paid plans for heavy use.

*My take: the everyday errand-runner. The easiest start if you already live in WhatsApp.*

## Grok Bot (xAI + Cursor)

![Grok Bot](images/img-05.jpg)

[Grok Bot](https://x.ai/bot) is the most team-focused of the big-lab agents. You can make a Bot just for yourself, but it’s built around a set of Bots your whole team shares.

- From xAI (now folded into SpaceX) and Cursor. You sign in with your Cursor account. Beta on August 11, 2026, and [version 1.0](https://x.ai/news/grok-bot-1-0) on November 2.
- Each Bot gets one job. Bots work in parallel and pass work along, like an Invoice Bot handing invoices to an AP Bot that checks them against purchase orders.
- Signs in to tools like Zendesk and Linear and learns a workflow when you show it.
- Works in Slack and Teams and can join Google Meet, Zoom, or Teams calls on Team, Enterprise, and Ultra plans.
- Not the Grok chatbot, and not the Grok account that replies on X.
- From $30/month (Premium), then $100 (Super) and $200 (Ultra). Shared Team Bots need a Team or Enterprise plan. The computers are hosted in the US.
- Heads-up: Musk reportedly said in early November that it costs too much to serve, and some paying users hit their weekly limit early.

*My take: AI coworkers for a whole team.*

## Claude Duet (Anthropic)

![Claude Duet](images/img-06.jpg)

Duet is Anthropic’s proactive agent, [announced on October 21, 2026](https://claude.com/blog/claude-duet). It doesn’t wait for tasks. It messages you first.

- Built for professionals and small-business owners.
- Sends a short brief every morning, checks your connected apps every few hours, and pings you only when something needs you.
- Separate app on iOS, Android, and claude.ai, but it shares your Claude memory, skills, and connected apps.
- Runs on its own virtual machine with a browser, so your laptop can stay closed. Designed around Claude Opus 5.5.
- 6,000+ connectors and plugins, including Gmail, Slack, QuickBooks, Stripe, Gusto, DocuSign, HubSpot, and Shopify.
- Hard limits: it won’t trade securities or move money between accounts, even if you approve.
- Anthropic says it’s weaker at personal errands like booking tickets, and it can’t show you its browser yet.
- US-only research preview with a waitlist, included in Claude Pro, Max and Ultra.

*My take: a chief of staff for small businesses.*

## OpenClaw (open source)

![OpenClaw](images/img-07.jpg)

[OpenClaw](https://github.com/openclaw/openclaw) is the open-source agent that set the template for everything above. You run it, you own it.

- Started by Austrian developer Peter Steinberger as Warelay in November 2025. After a few renames (CLAWDIS, Clawdbot, Moltbot), it became OpenClaw on January 30, 2026.
- Looked after by the non-profit OpenClaw Foundation. Steinberger joined OpenAI in February, but OpenClaw isn’t an OpenAI product.
- Runs on your own hardware with any model you pick: Claude, GPT, DeepSeek, or a local one.
- Chat with it from WhatsApp, Telegram, Slack, Discord, iMessage, Signal, and 20+ other apps.
- Runs shell commands, drives a browser, and handles email, calendar, and files.
- Free and MIT-licensed, with about 394,000 GitHub stars as of mid-November.
- Security is on you. [Koi Security found](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html) 341 malicious skills out of 2,857 on ClawHub in February 2026, and The Register [criticized OpenClaw 2.0](https://www.theregister.com/ai-and-ml/2026/08/31/openclaw-20-pours-glitter-on-slow-burning-security-dumpster-fire/5293492) for shipping with its sandbox off.

*My take: great if you’re comfortable on the command line. If you’re not, one of its own maintainers* [*warned in January*](https://techcrunch.com/2026/01/30/openclaws-ai-assistants-are-now-building-their-own-social-network/) *that it’s “far too dangerous” to use safely.*

## Hermes Agent (Nous Research)

![Hermes Agent](images/img-08.jpg)

[Hermes Agent](https://github.com/nousresearch/hermes-agent) is OpenClaw’s closest open-source rival, from Nous Research. Not to be confused with Nous’s older Hermes language models.

- Free, MIT-licensed, and self-hosted. Chat with it from Telegram, Discord, Slack, WhatsApp, Signal, or email.
- Nous calls it “the self-improving AI agent.” It writes new skills after hard tasks and refines them as it uses them.
- Searches its own past sessions and builds a picture of you over time.
- Built-in scheduler for unattended jobs, 40+ built-in tools, and MCP support.
- Runs on “a $5 VPS, a GPU cluster, or serverless infrastructure.”
- Imports settings, memories, and skills from OpenClaw, Claude Code, Codex CLI, and Cursor.
- Safety options: isolated backends like Docker, approval before running commands, and approval for new senders. An [independent researcher’s audit](https://github.com/NousResearch/hermes-agent/issues/7826) in April flagged risky defaults, which the maintainers say are documented behavior.
- About 263,000 GitHub stars by mid-November. Nous [raised a $90M Series B](https://techcrunch.com/2026/10/07/nous-research-confirms-it-hit-1-5b-valuation-launches-ai-agents-for-business-users/) at a $1.5B valuation in October 2026.
- Don’t want to run a server? Nous Portal hosts it from $20/month.

*My take: the self-hosted agent gets better the more you use it.*

## “ManusBot” (it’s really Manus)

![Manus](images/img-09.jpg)

ManusBot isn’t an official product name. The tile is Manus, the general-purpose agent from Butterfly Effect. Manus’s help pages do call its Slack and LINE bot “the Manus Bot,” but the product is Manus, and its chat-app version is Manus Agents.

- Butterfly Effect is based in Singapore and was founded in China.
- Manus opened as an invite-only beta in March 2025. Invite codes were reportedly listed for resale at tens of thousands of yuan.
- The bot version, Manus Agents, [launched on Telegram](https://siliconangle.com/2026/02/16/manus-launches-personal-ai-agents-telegram-messaging-apps-come/) on February 16, 2026. You connect by scanning a QR code. It now works in Slack and LINE too.
- Pick a fast mode or a deeper-reasoning mode, then hand it a multi-step job: find an apartment, book a hotel, build a website.
- The chat agent runs on Manus’s servers, so there’s nothing to set up. It mostly builds on other companies’ models, like Claude and Qwen, instead of training its own.
- Not owned by Meta. Meta announced a $2B deal in December 2025, [China ordered it unwound](https://techcrunch.com/2026/04/27/china-vetoes-metas-2b-manus-deal-after-months-long-probe/) in April 2026, and in August Manus [said it would go back](https://www.cnbc.com/2026/08/11/manus-china-meta-acquisition.html) to running as an independent company.
- Free credit-based plan plus paid tiers. Prices change often, so check before you sign up.

*My take: a capable agent in Telegram with zero setup.*

## Open source got there first.

![The pattern started in open source and at a startup. The big labs followed between August and October 2026.](images/img-10.jpg)

The pattern started in open source and at a startup. The big labs followed between August and October 2026.

Lay the launch dates out on one line, and a story appears. Manus opened in March 2025. OpenClaw showed up in November 2025. Manus’s Telegram agents and Hermes Agent arrived in February 2026. Then the big labs shipped one after another: the Grok Bot beta in August, Muse in early September, Dots at the end of September, and Duet in October.

The big labs didn’t invent the always-on, chat-native agent with its own computer. Open-source builders and a startup proved people wanted it, and the labs followed with hosting, guardrails, and billing wrapped around the same idea.

## The safety trade-off

All four big labs start from similar rules. The agent works on a cloud machine; it signs in without seeing your passwords, and risky steps like paying or sending can be held for your approval. How strict that is varies a lot:

- Muse has Sentinel, a separate agent that must approve its internet access.
- Dots’ app connections are read-only when it explores on its own initiative, and a monitoring system can pause or stop it. An auto-review decides what needs your OK, and you can tell it to act without asking.
- Duet has hard bans on trading and moving money that hold even with your approval.
- Grok Bot’s approvals depend on rules you set, and all of one person’s Bots share a single cloud computer, so xAI says not to treat separate Bots as a security boundary. Bots can’t share what they’ve learned across a team until an owner or manager approves it.

With OpenClaw and Hermes, those decisions are yours to make. That’s the real trade. You get full control of the agent, its memory and its credentials, and you also inherit the job of locking it all down.

## So which one should you use?

Here’s how I’d pick:

- If you want help with life admin and you already live in WhatsApp, try Muse. It’s free to start.
- If you want something that works on your projects all day and you already pay for ChatGPT Pro, Dots is the natural pick.
- If you run a small business and your day disappears into Gmail, QuickBooks, and Stripe notifications, get on the Claude Duet waitlist.
- If you want AI coworkers for a whole team, especially in Slack and meetings, look at Grok Bot.
- If you’re technical, want to own everything and pick your own model, try Hermes Agent or OpenClaw, and be careful with third-party skills.
- If you want a capable agent in Telegram with zero setup, that’s Manus.

All prices and availability here are as of November 13, 2026, and I’d bet some of them change before the year is out. Running an agent around the clock is expensive. Musk’s reported cost complaint, OpenAI’s U-turn on Pro usage limits, and Duet drawing from Claude’s normal usage limits all point the same way. The next round of differences between these agents probably won’t be about what they can do. It’ll be about what they cost and who’s allowed to use them.

And the next time someone shares the graphic, you can tell them ManusBot is just Manus.

**Happy Building!! 🚀**
