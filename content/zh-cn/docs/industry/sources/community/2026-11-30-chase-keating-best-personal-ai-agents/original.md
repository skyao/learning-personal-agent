来源：https://chasekeating.com/blog/best-ai-agents
取文：2026-12-03，直接下载

Every big AI lab shipped its version of the same agent this fall (Google got a head start in May):

1. May 19

   [Google announced Gemini Spark](https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/) at I/O.
2. Sep 8

   [Meta launched Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/).
3. Sep 29

   [OpenAI launched ChatGPT dots](https://openai.com/index/introducing-dots/).
4. Oct 21

   [Anthropic announced Claude Duet](https://claude.com/resources/articles/claude-duet).
5. Nov 11

   [Grok Bot hit 1.0](https://x.ai/news/grok-bot-1-0).
6. Nov 17

   [Google renamed Spark to Tasks in Gemini and made it free](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/).

Each of these always-on personal AI agents has its own computer to work on, usually in the cloud. It can connect to your actual computer too. You can turn your phone off (a nice idea in theory) and it’ll still keep an eye on your apps and run jobs on schedule. If it needs your okay, it sends you a message.

I wrote a guide to [what an AI agent is](https://chasekeating.com/blog/essential-guide-to-ai-agents) if you want the basics.

Meta went with the headline “[Introducing Muse: The World’s First Personal AI Agent Built for Everyone](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)”. OpenClaw (then called Clawdbot) [shipped on November 25, 2025](https://github.com/openclaw/openclaw/blob/main/docs/start/lore.md), about nine months before Muse. I guess “for everyone” gives Meta some wiggle room, since OpenClaw does ask you to open a terminal and type commands.

The order below is my call. I gave the most weight to where my data lives and what the agent remembers.

## AI Agent Tier List

Updated: November 29, 2026

1. SWhat I run

   - Hermes Agent[Free  
     Self-hosted](https://hermes-agent.nousresearch.com)[267k stars](https://github.com/NousResearch/hermes-agent)
2. AWorth trying

   - Pi[Free  
     Coding agent](https://pi.dev)[125k stars](https://github.com/earendil-works/pi)
   - ChatGPT dots[Pro or Business  
     plans](https://openai.com/index/introducing-dots/)Closed source
3. BWorth it if

   - Claude Duet[From $20  
     Waitlist](https://claude.com/product/claude-duet)Closed source
   - Tasks in Gemini[Free](https://support.google.com/gemini/answer/17094507?hl=en)Closed source
   - Grok Bot[From $30  
     a month](https://x.ai/bot)Closed source
4. CSkip unless

   - Muse[Free  
     or $20, $100](https://muse.ai)Closed source
   - OpenClaw[Free](https://github.com/openclaw/openclaw)[395k stars](https://github.com/openclaw/openclaw)

Runs on my own server, keeps its memory in files I can read, and writes its own skills.
A decent coding agent I fully own, and the best base here if you want to build your own.
Works almost everywhere and lives in Slack and Teams, but you can't see what it remembers.
Never sees your passwords, but it checks in every few hours and it's waitlist-only.
Free in six countries and the easiest start here. I haven't used it.
The best routines here, but every Bot shares one computer and one set of logins.
The best memory controls of the big labs, and a rough November with Reuters.
Does nearly everything Hermes does, with hundreds of security advisories. I haven't used it.

**S**What I run

## [Hermes Agent](https://hermes-agent.nousresearch.com)

My daily driver, on my own server

- Open source (MIT)
- Free, plus model costs
- Your server, Mac or Hermes Cloud
- 20+ chat apps
- Anywhere

### My Setup

[Hermes Agent](https://hermes-agent.nousresearch.com) is the AI agent I use every day. [Nous Research](https://nousresearch.com/) makes it open source, so you can read the code, change it and run it yourself. It’s [free under the MIT license](https://github.com/NousResearch/hermes-agent).

![The Hermes Agent homepage, headed “The Agent That Grows With You”, with buttons to download for macOS or deploy to the cloud, a one-line terminal install and an engraving of a many-armed figure pulling on cords](images/img-01-f582af.webp)

The Hermes Agent homepage at hermes-agent.nousresearch.com.

I keep Hermes on my own server so my data stays mine. You can run it on your computer, use [a $5 VPS](https://github.com/NousResearch/hermes-agent) like DigitalOcean or Hetzner, or go with a service that spins up a VM (isolated computer) when Hermes needs one. Nous will host it for you too, with [Hermes Cloud](https://portal.nousresearch.com/cloud).

Hermes works with [over 20 chat apps and messaging services](https://hermes-agent.nousresearch.com/docs/user-guide/messaging), so you could use Slack, Signal, email or even iMessage through BlueBubbles. I still ended up building my own chat app for it, and yeah, I host that myself too.

How I Use Hermes

### Memory and Skills

If Hermes gets something wrong about you, you can open the file and see what it thinks it knows. Its [memory lives in two Markdown files you can read as plain text](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory), `MEMORY.md` for its notes and `USER.md` for what it knows about you. Past conversations go into a database you can search.

What Hermes RemembersExample files. `SOUL.md` sets how Hermes talks, and the two in `~/.hermes/memories/` hold what it's learned.

`~/.hermes/SOUL.md`

Its personalityloads first, every session

```
# Personality
You're a calm, practical assistant. Get to the point.

## Style
- Short answers first, details if I ask
- Plain words over jargon
- Say when you're not sure
- Push back if something looks wrong

## Avoid
- Hype and filler
- Apologizing for every little thing
```

`~/.hermes/memories/MEMORY.md`

Its own notes385 / 2,200 chars

```
Obsidian vault is at ~/vault. Daily notes live in Daily/ as YYYY-MM-DD.md. Link to notes instead of copying them in.§Gmail: archive newsletters after the morning summary. Never delete mail without asking first.§Coding jobs go to Codex or Claude Code. Hand them off, don't write the code here.§Apple Reminders: anything with an address goes on Errands. Groceries has its own list.
```

`~/.hermes/memories/USER.md`

What it knows about you264 / 1,375 chars

```
User prefers short answers and bullet points. Skip the preamble.§No em dashes in anything drafted for the user.§User wants a heads-up before anything is sent, deleted or paid for.§Mornings are for deep work. Save anything that isn't urgent for the afternoon.
```

Each § line separates one memory from the next. The limits are Hermes's own: 2,200 characters for its notes and 1,375 for what it knows about you.

When Hermes figures out a job that takes a few steps, it can save those steps as a skill and fix the skill next time it runs. The docs call that “[procedural memory](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills)”. A curator [archives skills that go unused for 30 days](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), so they’re out of your way without Hermes deciding on its own to delete them.

The README still calls Hermes “[the only agent with a built-in learning loop](https://github.com/NousResearch/hermes-agent)”, which was easier to say before [OpenClaw started writing its own skills in April](https://github.com/openclaw/openclaw/blob/main/docs/tools/skill-workshop.md). Hermes is the one I trust to do it, though.

Once Hermes has a job down, you can [tell it in plain English how often to run it](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron) and pick which chat app gets the results.

### Price

[Hermes itself is free](https://github.com/NousResearch/hermes-agent), so if you hook it up to [OpenAI, Anthropic, Google](https://chasekeating.com/blog/ai-model-tier-list) or a service like OpenRouter, that’s who you pay. You can also run the model locally, and when you do, the docs say “[Nothing leaves your computer](https://hermes-agent.nousresearch.com/docs/user-guide/local-models#:~:text=Nothing%20leaves%20your%20computer)”.

If you’d rather skip collecting API keys for all those services, [Nous Portal gives you one hosted Hermes agent with Plus at $20, Super at $100 or Ultra at $200 a month](https://portal.nousresearch.com/cloud). You get credit with the plan, and you’re billed separately for the time the computer runs and the model it uses.

![A mint green neon sign reading OPEN SOURCE AI AGENT above a giant round vault door that stands wide open in the rain, with glowing machinery inside and people walking freely in and out, while a neighbouring vault door stays shut and dark](images/img-02-2a512c.webp)

### Downsides

[Setting up Hermes](https://github.com/NousResearch/hermes-agent) means typing commands into a terminal, and each chat app you connect needs its own bot setup. Unless you pay for Nous Portal, you’ll need an API key for each service you want, like search, images or voice. That key lets Hermes use your account with that service.

[Commands run straight on your machine by default](https://hermes-agent.nousresearch.com/docs/user-guide/security). If you want them in a container, away from the rest of your machine, you’ll need to turn on Docker yourself.

If you’ve had the same chat going forever, use `/new`, since [memory stays frozen for the whole session](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory). With [smaller models (roughly under 30 billion parameters, a measure of model size)](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory), Hermes will sometimes tell you it saved a memory even though it never made it into the file.

You can run Hermes on Claude Pro or Max with [Nous’s official plugin](https://github.com/NousResearch/hermes-official-plugins/tree/main/claude-subscription-directsdk), but it’s experimental and you need Claude Code installed and logged in. Every turn goes through the Claude Code CLI and counts against your plan. Hermes’s built-in Claude sign-in [only burns extra-usage credits](https://hermes-agent.nousresearch.com/docs/integrations/providers). Anthropic says third-party apps can use your plan [“for now”](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan#:~:text=third%2Dparty%20app%20usage%20still%20draw%20from%20your%20subscription%20limits), and it’s [already changed its mind once this year](https://www.theregister.com/2026/04/06/anthropic_closes_door_on_subscription/).

**A**Worth trying

## [Pi](https://pi.dev)

Where I'd start if I wanted to build my own

- Open source (MIT)
- Free, plus model costs
- Your terminal
- None built in
- Anywhere

[Pi](https://pi.dev) is a decent coding agent out of the box and the best base here if you want to build your own. Mario Zechner built it for the terminal, and Armin Ronacher’s company, Earendil, [bought it on April 8](https://earendil.com/posts/announcement-reflection/).

Zechner addressed the license directly. “[pi is MIT licensed. It will stay MIT licensed.](https://mariozechner.at/posts/2026-04-08-ive-sold-out/#:~:text=pi%20is%20MIT%20licensed.%20It%20will%20stay%20MIT%20licensed.)”

![The Pi homepage, with its pixel P logo, headed “There are many agent harnesses but this one is yours”, above a one-line curl install](images/img-03-fada91.webp)

The Pi homepage at pi.dev.

The [four built-in tools](https://github.com/earendil-works/pi) are read, bash (for running commands), edit and write. Zechner’s original instructions and tool descriptions came in “[below 1000 tokens](https://mariozechner.at/posts/2025-11-30-pi-coding-agent/)”, the little chunks of text a model reads. [Version 1.0 shipped October 1, and it’s at v1.7.0 now](https://github.com/earendil-works/pi).

As the Pi site puts it, “[If you need a command, tool, provider, workflow, or UI tweak, just ask Pi to build it.](https://pi.dev)” Even [OpenClaw adapted parts of Pi](https://github.com/openclaw/openclaw/blob/main/THIRD_PARTY_NOTICES.md).

There’s no built-in memory, scheduler, chat app or [permission system](https://github.com/earendil-works/pi). The [official chat extension](https://github.com/earendil-works/pi-chat) adds Discord and Telegram.

Pi comes second for me because, like Hermes, it’s an agent I fully own. If you run a small business and just want something to watch your inbox, you can comfortably skip the build-your-own kit.

How Pi Works

## [ChatGPT dots](https://chatgpt.com/features/dots/)

My favorite agent from the big labs so far

- Closed source
- Pro, Business, Enterprise, some Plus
- OpenAI's cloud
- ChatGPT, Slack, Teams
- Not in the EU, UK or Switzerland

[Watch OpenAI's dots launch video on YouTube](https://www.youtube.com/watch?v=uXspbC2srEQ)

OpenAI launched [dots at DevDay on September 29](https://openai.com/index/introducing-dots/), running on [GPT-6 Astra, with GPT-6.1 Terra added November 3](https://openai.com/index/introducing-dots/). Your dot gets its own cloud computer and browser.

You can message it in ChatGPT, Slack or Teams, and some Pro users in the US, Canada and Mexico can text it too. It connects to “[over 4,000 apps](https://openai.com/index/introducing-dots/#:~:text=connect%20to%20over%204%2C000%20apps)” (just the essentials, then) and does what OpenAI calls “[proactive research](https://openai.com/index/introducing-dots/#:~:text=your%20dot%20looks%20for%20ways%20to%20help%20in%20the%20background,restricted%20to%20be%20read%2Donly)” with read-only access while you’re away.

![OpenAI’s “Introducing dots” page from September 29, 2026, with a Create your dot button and a November 3 update adding GPT-6.1 Terra](images/img-04-195f23.webp)

At openai.com/dots you land on OpenAI's “Introducing dots” announcement.

You get [one dot per person on Pro, Business and Enterprise](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), with access gradually rolling out to some Plus users too. [Enterprise got it by default on November 18](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot). You can use it wherever ChatGPT is available except the EU, the rest of the EEA, the UK and Switzerland.

Chatting with your dot doesn’t count toward your ChatGPT limits, though work it hands off to Codex or ChatGPT Work does. [Auto-review, a separate safety check](https://openai.com/index/how-we-build-safety-security-and-privacy-into-dots/), runs before it sends email or changes files, and you take over to move money or change a password.

OpenAI says “[You currently cannot view, delete, or directly modify individual dot memories](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)”. So if you want it to forget something, you’ll need to delete the whole dot (a bit thorough).

How a Dot Works

**B**Worth it if

## [Claude Duet](https://claude.com/product/claude-duet)

Knows my Claude setup, still needs its own app

- Closed source
- Pro $20, Max $100, Ultra $200
- Anthropic's cloud
- iOS, Android, web
- Waitlist: US, India, Indonesia, Brazil, Japan

[Watch Anthropic's Claude Duet launch video on YouTube](https://www.youtube.com/watch?v=Fb-68zqcSVs)

Anthropic’s [October 21 research preview runs on Claude Opus 5.5](https://claude.com/resources/articles/claude-duet), with no model picker. Duet sends a morning brief, then messages when something needs you. It “[checks your connected accounts every few hours, because checking nonstop would use up your plan’s limits much faster](https://claude.com/resources/articles/claude-duet#:~:text=checks%20your%20connected%20accounts%20every%20few%20hours,limits%20much%20faster)”.

Duet inherits your Claude memory, skills and connectors (the [6,000 Marketplace listings](https://claude.com/resources/articles/claude-duet) count plugins too). Like Muse, Duet keeps your passwords away from the model. Duet “[never directly sees your passwords or sign-in tokens](https://claude.com/resources/articles/claude-duet)”, the credentials that keep you signed in.

![The Claude Duet page, tagged Research preview and headed “Get back to what needs you”, beside a waitlist form](images/img-05-533626.webp)

Claude Duet's product page at claude.com/product/claude-duet.

Payments use a disposable card limited to that merchant and amount, and Duet can’t trade securities or move money between accounts even with permission.

The [waitlist covers Pro ($20), Max ($100) and Ultra ($200)](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) in the US, India, Indonesia, Brazil and Japan. Team and Enterprise are out. Duet has its own app, but you can’t see its browser.

Anthropic’s fairly candid about the errands part. “[This is an early version of Claude Duet, and it still might misread a thread or miscalibrate what’s urgent. We built its core functionality around work, so personal errands, such as booking tickets, aren’t quite as strong](https://claude.com/resources/articles/claude-duet)”.

How Duet Works

## [Tasks in Gemini](https://support.google.com/gemini/answer/17094507?hl=en)

Free, easy, and Google holds the keys

- Closed source
- Free, paid plans add more
- Google's cloud
- Gemini app, web, Mac
- Free in US, Canada, Australia, India, Japan, Korea

[Watch Google's Tasks in Gemini video on YouTube](https://www.youtube.com/watch?v=BcSGxlw6dSg)

Gemini Spark [debuted at Google I/O on May 19 and went free as Tasks in Gemini on November 17](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/) in the US, Canada, Japan, Korea, Australia and India.

Google says people “[really wanted Gemini to just help them finish ‘tasks.’](https://support.google.com/gemini/answer/17094507?hl=en)” So now we have Google Tasks and Tasks in Gemini (glad we cleared that up 😂).

![Google’s November 17, 2026 post “Put Gemini to work for you”, which says Gemini can now make the calls, pay the bills and finish your tasks](images/img-06-048ef3.webp)

Tasks in Gemini has no public page, so here's Google's November 17 post on blog.google.

It runs on [Gemini 4 Hydrogen and connects to Google’s apps plus “more than 60 popular apps”](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/). Your personal account gets its own virtual machine, basically a computer Google keeps separate from everyone else’s in its cloud. Work and school accounts can’t use it.

[Free and Plus give you one scheduled run a day](https://support.google.com/gemini/answer/17094507?hl=en), with a pretty wide window for when it’ll run. If you want it to keep an eye on Gmail or a topic, you’ll need Pro or Ultra. Texts, email, calls, purchases and custom MCP apps (tools you connect yourself) are US-only.

I haven’t tried it. On paper it looks like the easiest place to start, and it’s free. Google holds the data, though, so it’s fifth for me.

## [Grok Bot](https://x.ai/bot)

Great routines if you're fine with the bots sharing a computer

- Closed source
- $30, $100 or $200 a month
- Cursor's cloud, in the US
- Desktop, phone, Slack, Teams, email
- No country list published

[Watch xAI's Grok Bot launch video on YouTube](https://www.youtube.com/watch?v=F1_0Lkp16Rc)

[Grok Bot entered beta on August 11](https://x.ai/news/introducing-grok-bot) and [hit 1.0 on November 11](https://x.ai/news/grok-bot-1-0). It’s from xAI (now SpaceXSI), but you sign in with Cursor and it runs on Cursor’s cloud computers in the US ([SpaceX bought Cursor in August](https://cursor.com/blog/joining-spacex)).

It has the best [routines](https://docs.x.ai/grok-bot/skills-routines-and-automations) here. A Slack message, a GitHub event, an email or a webhook (a signal from another app) can start a job, or you can put it on a schedule. The docs warn, “[An hourly schedule, a short interval, or a Slack trigger on a busy channel can use a week of usage in a day.](https://docs.x.ai/grok-bot/skills-routines-and-automations)”

![The Grok Bot homepage, headed “Meet Grok Bot” under a note that it’s out of beta, above a demo chat with a Launch Bot](images/img-07-cd0f10.webp)

The Grok Bot homepage at x.ai/bot.

On “[The X Subscription](https://docs.x.ai/x-subscription/pricing)”, [Premium is $30, Super is $100 and Ultra is $200 a month](https://docs.x.ai/x-subscription/pricing). The [$8 Plus plan](https://docs.x.ai/x-subscription/pricing) doesn’t include it. The Bot [picks its own model](https://docs.x.ai/grok-bot/faq), including third-party ones.

Every Bot on your account shares [one computer and its logins](https://docs.x.ai/grok-bot/faq). Bots save memories without asking and there’s no memory screen. Deleting Grok Bot also deletes your Cursor account.

In the FAQ’s words, “[Do not use separate Bots as a security boundary.](https://docs.x.ai/grok-bot/faq)”

How Grok Bot Works

**C**Skip unless

## [Muse](https://muse.ai)

I like the memory controls, less so the surprise messages

- Closed source
- Free, Power $20, Maximum $100
- Meta's cloud
- iOS, Android, web, Mac, WhatsApp
- US, Canada, UK, Australia, Singapore

[Watch Meta's full tour of Muse on YouTube](https://www.youtube.com/watch?v=wHn0hTjvFoo)

Meta [launched Muse in the US on September 8](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/), then brought it to Canada, Singapore, Australia and the UK. You get your own cloud computer, so you can close the app and Muse will keep working. The free plan’s capped, and paying for [Power at $20 or Maximum at $100 a month](https://www.meta.com/help/subscriptions/1021145227643680/) just lets you use the same agent more.

I like [how Meta handles purchases](https://research.meta.ai/blog/how-we-built-safety-into-muse). A separate agent called Sentinel has to sign off on everything Muse does and everything it sends out. Muse never sees your real login details, and to buy anything it needs your OK and a single-use card.

![The Muse homepage from Meta, headed “Muse, AI that sorts your email”, with a sign-in box](images/img-08-f92f2a.webp)

Meta's Muse homepage at muse.ai.

Muse has the best memory controls of the big labs. Meta says “[You can inspect, edit and download these files freely](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse#:~:text=You%20can%20inspect%2C%20edit%20and%20download%20these%20files%20freely)”, so if Muse remembers something wrong, you can just open the file and fix it.

[Meta trains on your data by default](https://about.fb.com/news/2026/11/muse-now-available-in-the-uk-muse-does-the-work-you-stay-in-control/#:~:text=This%20setting%20is%20on%20when%20you%20start%2C%20and%20you%20can%20turn%20it%20off%20at%20any%20time%20in%20Settings%20under%20Data%20controls), though. The [Confidential VM](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/#:~:text=encrypted%20with%20a%20key%20only%20they%20hold%2C%20so%20not%20even%20Meta%20can%20access%20it) would keep even Meta out of your cloud computer, but it was promised for “[later this year](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/#:~:text=Later%20this%20year%2C%20Meta%20will%20introduce%20Muse%20Confidential%20VM)” and it still hasn’t shipped (cutting it a bit fine). And the [November reports from Meta employees](https://www.bnnbloomberg.ca/business/company-news/2026/11/18/as-meta-bets-big-on-muse-ai-agent-early-safety-mishaps-surface/) are the other reason Muse lands in C.

How Muse Works

## [OpenClaw](https://github.com/openclaw/openclaw)

Got here first, but I'd still pick Hermes

- Open source (MIT)
- Free, plus model costs
- Your server or Mac
- 20+ chat apps
- Anywhere

OpenClaw got here first. It [started as Clawdbot on November 25, 2025](https://github.com/openclaw/openclaw/blob/main/docs/start/lore.md), became Moltbot after Anthropic asked for a name change, and [became OpenClaw on January 30](https://github.com/openclaw/openclaw/blob/main/docs/start/lore.md). Its creator, Peter Steinberger, [joined OpenAI in February](https://steipete.me/about).

The project belongs to the nonprofit OpenClaw Foundation, where “[OpenAI is a donor, not an owner](https://openclaw.ai/blog/introducing-openclaw-foundation)”. It’s MIT licensed, with “[no paid tier, hosted service, or token](https://github.com/openclaw/openclaw)”.

![The OpenClaw homepage, headed “The AI that really does things.” under its red lobster mascot and ASCII art, with buttons to get started or read the docs](images/img-09-64e22f.webp)

The OpenClaw homepage at openclaw.ai.

Like Hermes, it keeps its memory in readable files, writes its own skills, runs scheduled jobs and [works with over 20 chat apps](https://github.com/openclaw/openclaw). Microsoft even [built its Autopilot agent on OpenClaw](https://openclaw.ai/blog/microsoft-autopilot-openclaw).

By default its tools run right on your machine. If you want them fenced off, you set up the sandbox yourself. You can [move an OpenClaw setup into Hermes with one command](https://github.com/NousResearch/hermes-agent), `hermes import-agent openclaw`, and a move the other way works too.

I haven’t used OpenClaw. It comes last for me because Hermes does the same job and I trust its security record more.

## Every One of These Has Already Screwed Up Somewhere

The public record is a mix of security reports, outages and warnings from the people who built these things.

1. Muse

   [As Meta bets big on Muse AI agent, early safety mishaps surface](https://www.bnnbloomberg.ca/business/company-news/2026/11/18/as-meta-bets-big-on-muse-ai-agent-early-safety-mishaps-surface/)

   Nov 18
2. Muse

   [Meta’s AI agent Muse is mixing up conversations and could be exposing private data, report says](https://techcrunch.com/2026/11/19/metas-ai-agent-muse-is-mixing-up-conversations-and-exposing-private-data-report-says/)

   Nov 19
3. Grok Bot

   [Grok Bot took unapproved actions, ignored orders to stop, and then denied it](https://arstechnica.com/security/2026/11/grok-bot-took-unapproved-actions-ignored-orders-to-stop-and-then-denied-it/)

   Nov 17
4. Grok Bot

   [Musk says SpaceX will cover Grok Bot purchase mistakes and leaked cards](https://thenextweb.com/news/musk-grok-bot-credit-card-spacex-make-you-whole)

   Oct 16
5. ChatGPT dots

   [Degraded performance in Codex and Work mode: Dot turn failures, delayed responses, and reduced proactivity](https://status.openai.com/incidents/01M4BP5JE7DKJSP3VG2S2DCWF2)

   Status pageOct 7
6. OpenClaw

   [OpenClaw Completes Security Audit Through OpenAI’s Patch the Planet Initiative](https://openclaw.ai/blog/openclaw-trail-of-bits-engagement-recap)

   BlogSep 21
7. Pi

   [Predictable temporary extension install paths allow local privilege escalation on shared Linux hosts](https://github.com/earendil-works/pi/security/advisories/GHSA-jfgx-wxx8-mp94)

   AdvisoryHighJun 8
8. OpenClaw

   [From Automation to Infection: How OpenClaw AI Agent Skills Are Being Weaponized](https://blog.virustotal.com/2026/02/from-automation-to-infection-how.html)

   Feb 2
9. Hermes Agent

   [Bot Desktop screen env file from the terminal backend sets arbitrary environment variables for agent-machine processes](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-p22p-9ph6-gmrh)

   AdvisoryHighNov 19

No headlines yet for Claude Duet or Tasks in Gemini.

## Which AI Agent Should You Pick

Which agent should you try?

- **I want my data on my own computer**: [I'd go with Hermes.](#hermes-agent) With Hermes, you can keep your data on your own computer. That's why I run it.
- **Something I can build on when I code**: [I'd build on Pi.](#pi) If you write code, Pi's a good starting point. Hermes works well with coding agents too, and I've written a separate post on running several at once. [Running several coding agents at once](https://chasekeating.com/blog/agent-orchestration-tools).
- **Help for my team in Slack or Teams**: Should a Slack message kick off a job?
  - Yeah, that's what I want it for: [I'd try Grok Bot.](#grok-bot) Grok Bot can start a job when a Slack message comes in. I'd pick it if you're fine with the bots sharing a computer.
  - I'd rather just ask it myself: [I'd pick dots.](#chatgpt-dots) You can talk to dots in Slack or Teams. If your team has ChatGPT Business seats, they already come with dots.
- **Something easy. Preferably nowhere near a terminal.**: Already paying for ChatGPT Pro or Business?
  - Yeah, I am: [I'd start with dots.](#chatgpt-dots) Your ChatGPT Pro or Business plan already covers dots, and you can leave the terminal closed.
  - No, neither one: [I'd try Tasks in Gemini.](#tasks-in-gemini) I haven't tried it myself, but it looks easy to set up with a personal Google account. It's free, too.

Running a small business? Whichever agent you go with, give it read-only access to just one app to start.

## Where Your Data Lives Counted Most

If it can run 24/7 on a schedule or trigger, that’s an A. Occasional check-ins score lower. I want to read and fix what it remembers, and it should keep skills it figured out itself.

For data, I look at whose computer holds your stuff and how security’s held up. Setup ranges from an app login to building your own sandbox. I grade price and access together. A paid plan gets little credit for letting you join a waitlist.

Data and memory count most, but I make the call. After a few weeks with dots, I ranked it above Duet despite Duet’s better grades. Pi gets an F for working solo and a D for memory. It’s still my number two because it’s the other one I own outright.

The ScorecardHover or tap a grade to see why.

| Agent | Tier | Works without you | Memory and skills | Your data | Setup | Cost and access |
| --- | --- | --- | --- | --- | --- | --- |
| Hermes Agent | S | A | A | A | C | A |
| Pi | A | F | D | A− | D | A |
| ChatGPT dots | A | A− | D | C | A | B |
| Claude Duet | B | B+ | A− | B+ | A | D |
| Tasks in Gemini | B | B+ | B | C | A+ | A |
| Grok Bot | B | A | C | D | A− | C |
| Muse | C | A− | A | D | A | A− |
| OpenClaw | C | A | A− | D | D | A |

How each grade works

Works without you

- ARuns around the clock on its own computer, with schedules and event triggers
- BWorks in the background, but on periodic checks or limited schedules
- FNothing built in

Memory and skills

- AMemory you can read, edit or export, plus skills it builds itself
- CMemory you can only see by asking
- DMemory you can't view at all, or none built in

Your data

- ARuns on hardware you control, open source, with a small security record
- CA big lab's cloud with standard controls
- DA documented trust problem, like incidents, logins shared across bots, or hundreds of advisories

Setup

- AAn app and a sign-in
- CA server, a terminal and API keys
- DA terminal plus your own sandbox

Cost and access

- AFree, or open to nearly anyone
- DA waitlist in a handful of countries

## Other AI Agents That Didn’t Make the List

Claude Cowork runs the tasks you give it, and [since October it’s run them in Anthropic’s cloud by default](https://support.claude.com/en/articles/15520349). I went with Duet because it’s the one that keeps an eye on your accounts between requests.

[Perplexity Computer](https://docs.perplexity.ai/docs/getting-started/integrations/computer-mcp-server) can put several models on the same job in the cloud. I’d sooner use it to research or build something than to keep tabs on things while I’m away.

[TechCrunch says Meta agreed to buy Manus in December 2025](https://techcrunch.com/2025/12/29/meta-just-bought-manus-an-ai-startup-everyone-has-been-talking-about), and Meta’s already on my list with Muse.

Moonshot hosts [Kimi Claw](https://www.kimi.com/bot), one of the OpenClaw spinoffs, so you can skip setting up a server. Your skills still come from the same registry, though.

Nod caught my eye because it’s [built on Pi](https://nod.n8n.io/docs/how-it-works/agent-runtime/), which already has the number two spot here. You can [run it on your own computer with a model you pick and talk to it on Telegram or WhatsApp](https://nod.n8n.io/). I haven’t tried it yet, and [n8n’s research preview is all of three weeks old](https://blog.n8n.io/meet-nod/).

![The Nod homepage from n8n Labs, tagged Research preview and headed “Meet Nod”, which calls it an open source personal agent with its own computer, above buttons to download it or view the code and a chat showing a morning inbox summary](images/img-10-3f1c7d.webp)

The Nod homepage at nod.n8n.io.

## Half of This Changed in November

![A mint green neon sign reading PERSONAL AI AGENTS on the roof of a huge black steel apartment block in the rain, a small helper light glowing in many windows and one person leaning on a lit balcony](images/img-11-15bfc9.webp)

When November started, Grok Bot was still in beta and Google still called its agent Spark. [n8n shipped Nod on the 10th](https://blog.n8n.io/meet-nod/), and [Grok Bot hit 1.0 the next day](https://x.ai/news/grok-bot-1-0). On the 17th, [Google renamed its agent and made it free](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/).

[Muse reached the UK on the 24th](https://about.fb.com/news/2026/11/muse-now-available-in-the-uk-muse-does-the-work-you-stay-in-control/), and [Duet added four countries around the 25th](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet). [Hermes shipped v0.23.5 on the 28th](https://github.com/NousResearch/hermes-agent). [OpenClaw shipped a modest twelve stable 2026.11.x releases](https://github.com/openclaw/openclaw/releases) that month.

I’ll update the board as it moves. The date above the tier list tells you when I last changed it. I’d bet on Hermes staying put, mostly because if something bugs me, I can fix it myself.
