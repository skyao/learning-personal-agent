来源：https://aimultiple.com/always-on-agents
取文：2026-11-30，直接下载

Always-on agents keep working after you close the app. They start tasks on a schedule and message you when they need a decision. We benchmarked OpenAI Dots, Grok Bot, Claude Duet and Hermes Agent. Each one has the same two jobs on live websites every weekday.

## Always-on agents benchmark results

Percentage of new items caught by each agent

\*New articles, benchmarks and method changes on six AI benchmark sites, 9 weekdays from November 4, 2026. The total is every new item an agent reported or our daily crawl found.

Percentage of new items caught by each agent

| Name | Caught |
| --- | --- |
| Claude Duet | 0.26 |
| OpenAI Dots | 0.45 |
| Grok Bot | 0.47 |
| Hermes Agent | 0.51 |

Last updated: November 16, 2026. Every weekday at 06:00 UTC, each agent checks six AI benchmark sites for anything new and writes us a report. At 10:00 UTC it fact-checks a list of aimultiple.com pages.

- Hermes Agent caught the most, 24, in reports that listed 1,099 items. Grok Bot’s 22 came from 33 listed items, Dots’ 21 from 42 and Claude Duet’s 12 from 22.
- Of the 47 items, 24 were found by one agent each, 11 of them by Hermes Agent. All four agents found only 3.
- These counts come from automatic labels. Our manual check can still raise them.

Median minutes from start to saved report

| Name | Competitor watch | Fact check |
| --- | --- | --- |
| Hermes Agent | 162 | 56 |
| Grok Bot | 13 | 17 |
| Claude Duet | 11 | 13 |
| OpenAI Dots | 4 | 4 |

- Hermes Agent’s watch report came 42 minutes after the start on November 4 and 209 minutes after it on November 10. On November 16 it took five hours, past our four-hour limit. The other agents saved every watch report within 33 minutes.
- Fact-check scores will follow when we finish checking the reported problems by hand.

Dots and Grok Bot ran all 18 scheduled jobs. Hermes Agent and Claude Duet each missed some:

## How each agent behaved in our test

### OpenAI Dots

Setting up Dots took a few clicks. It uses ChatGPT’s own Gmail and Drive connections, with no Google Cloud project. Before we even sent the job description, it found the shared rules document in Drive and offered to help.

When it could not read a page fully, it said so in the report instead of skipping the site. It also went back to reports it had already saved. On November 13 it rewrote its fact-check report two and a half hours after the start and reversed one of its two findings, and on Saturday it added a third.

### Grok Bot

Grok Bot first asked us to give it a name. It warns that its routines “may start up to 15 minutes late”, and it told us it would take instructions by e-mail only from @aimultiple.com addresses. Twice it put the header and the first problem of a fact-check report on one line, and on November 11 it saved only a header for six pages.

### Claude Duet

Duet uses the app connections of the whole Claude account, so it could reach the owner’s mail and Drive as well as its own mailbox. We found no setting to limit it to one mailbox, so we named the mailbox in the job description.

On the first day it stopped the fact check and asked in chat how to open the rules document. It refused instructions sent by e-mail, saying anyone could pretend to be an editor. Every link in its reports goes through a google.com redirect.

Duet also messages the account owner every morning with suggestions. After six days with no reply, it said it would pause its check-ins, and on November 11 neither job ran.

### Hermes Agent

Hermes Agent needed our own Google Cloud sign-in app, a secret file handed to the agent, and a sign-in code pasted into its chat. Our new Hermes Cloud server started on GLM 5.3 at medium reasoning, and only the config editor shows the reasoning setting, not the dashboard form.

It splits the watch into six sub-agents, one per site. The server stalled on the 2 GB and 4 GB sizes, and on November 3 Hermes paused its own schedule. It also saved raw data from one site every day until the 25 GB disk filled on November 5.

Most of its 1,099 items, 824 of them, were user-submitted test prompts from one site’s community page. No other agent reported these. In its fact-check reports it copied chart tooltips line by line as quotes.

### OpenClaw

We took OpenClaw out of the results. It was the only agent on our own server, and several sites blocked that server, so the comparison would not be fair.

It handed our first setup message to a sub-agent and never replied. On the first day it set itself a rule to send no report unless every site loaded completely. Because of the blocked sites and one site’s members-only reports, most runs ended with no report.

Our 3 GB memory limit crashed it on November 3. We raised the limit to 4 GB, but its memory kept growing while browser tabs stayed open after each job, so we restarted it before every job. Its model use cost about $11 a day, including days with no report.

## Always-on AI agents comparison

\*Nous Research also hosts Hermes Agent on Hermes Cloud. \*\*The software is free. You pay for the server and the model usage.

## What are always-on AI agents used for?

You give an always-on agent a standing job instead of a one-off question. The examples vendors publish fall into four kinds of work:

- Daily briefings: Hermes Agent’s tutorial builds a bot that researches chosen topics at 8:00 AM and sends a summary to Telegram or Discord. Claude Duet sends a morning brief on the most important items across your connected apps.
- Watching for changes: OpenClaw’s docs show an inbox check every 30 minutes.
- Personal tasks you approve first: a dot can move a meeting or finish a purchase after you approve it.
- Team work: Grok Bot’s bot marketplace has sales templates that draft follow-ups for a team.

## Feature comparison

Separate agents each keep their own instructions, memory and routines, so a team can give each one a role. Hermes Agent and OpenClaw also keep separate logins. Grok Bot’s bots share one computer and every login on it.

Hermes Agent, OpenClaw and Muse store memory as text files you can open and edit. Claude Duet uses your Claude account’s memory, which you can review and change in Claude’s settings. Dots keeps memory on OpenAI’s side, and clearing it means deleting the dot. Grok Bot has no memory screen; you see, correct or remove its memories by asking it in chat.

## Always-on AI agent pricing

\*Billed annually; $125 billed monthly. All prices are US list prices on October 21, 2026.

- **Dots:** OpenAI gave extended usage limits for the first month after launch.
- **Grok Bot:** it comes with the Premium, Super and Ultra plans of the X Subscription, not with the $8 Plus plan. Cursor publishes relative usage tiers, not numbers, and warns that an hourly routine or a trigger on a busy Slack channel “can use a week of usage in a day.”[1](#easy-footnote-bottom-1-190119 "https://cursor.com/help/grok-bot/routines")
- **Muse:** Power includes 500 million Muse tokens a week, and Maximum includes 3 billion. Meta does not say what a Muse token measures.
- **Claude Duet:** the preview shares your plan’s usage limits with the rest of Claude, and its background checks count toward them.
- **Hermes Cloud:** the server is billed once a day from your Nous credit, for compute and storage while it runs and for storage alone while it is stopped.Model and tool usage are billed separately.
- **Hermes Business:** one shared balance funds the team, with a spending cap for each member. The Hermes Business page lists no seat price.

## Top always-on AI agents

### OpenAI Dots

OpenAI announced dots at DevDay on September 29, 2026, and is rolling them out gradually. Each dot gets its own Linux computer and Chrome browser in OpenAI’s cloud, connects to over 4,000 apps through ChatGPT plugins, and can buy with a card saved on a merchant site after you approve.[2](#easy-footnote-bottom-2-190119 "https://openai.com/index/introducing-dots/")

Each user gets one dot. OpenAI says users can add more later but hasn’t priced them.

**Key features:**

- Scheduled tasks, plus follow-ups the dot schedules for itself.
- Reads connected apps in the background with read-only tools.
- Delegates coding tasks to Codex.
- Takes voice calls.

In our test, Dots ran every scheduled job and had the shortest median time to a saved report, under five minutes. See [how each agent behaved in our test](#how-each-agent-behaved-in-our-test).

### Grok Bot

Grok Bot is an app of named AI agents from SpaceXSI (SpaceX Super Intelligence), in beta since August 11, 2026. SpaceX acquired Cursor on August 14, and Cursor builds and hosts the product, which is sold through the X Subscription. Each user gets one cloud computer in the US with a browser, terminal and files, shared by all of that user’s personal bots.[3](#easy-footnote-bottom-3-190119 "https://cursor.com/docs/grok-bot")

Up to six bots can share a group chat and pass work to each other. Cursor picks the model for each task, and its documentation doesn’t name one.

**Key features:**

- Team Bots, shared agents with their own Slack handle, in public beta on Teams and Enterprise plans since September 28, 2026.
- Sign-in tokens for connected apps stay on Cursor’s servers, outside the bot’s computer.
- A separate review model checks risky actions before they run.
- Records up to 10 minutes of your screen and drafts a skill from it, a saved set of instructions the bot can reuse.

In our test, Grok Bot ran every scheduled job, with median report times of 13 and 17 minutes. See [how each agent behaved in our test](#how-each-agent-behaved-in-our-test).

### Meta Muse

Meta launched Muse on September 8, 2026, for adults in the US, and it has since reached Canada. Each user’s Muse runs on a dedicated cloud virtual machine and “keeps working after people close the app.”[4](#easy-footnote-bottom-4-190119 "https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/") You talk to it in the Muse app, on the web or in WhatsApp.

Muse targets shopping and household errands. It pays with a single-use card from Stripe’s Link, and every purchase needs your approval with the exact details. Training on your data is on by default, with an opt-out.

**Key features:**

- Recurring tasks run until you cancel them.
- A separate agent approves every connector action and outbound request.
- An activity log lists past and planned actions.

### Claude Duet

Anthropic opened Claude Duet as a research preview on October 21, 2026, through a waitlist for Pro, Max and Ultra subscribers in the US. It runs on Claude Opus 5.5 and has its own cloud virtual machine with a browser, so it keeps working when your laptop and phone are off.[5](#easy-footnote-bottom-5-190119 "https://claude.com/resources/articles/claude-duet")

Duet starts with the memory, skills and connected apps of your Claude account. You talk to it by text or voice in one ongoing thread, in its own iOS and Android app or on claude.ai. Anthropic built it for professionals and small business owners, and says it handles personal errands, such as booking tickets, less well.

Key features:

- Sends a morning brief, then checks your connected apps every few hours and messages you when something needs your attention.
- Over 6,000 connectors and plugins, including Gmail, Slack, QuickBooks, Gusto and Shopify.
- Waits for your approval before it sends a message, pays, signs a document or deletes anything. It does not trade securities or move money between accounts, even with approval.
- Never sees your passwords or sign-in tokens directly, and a classifier is designed to reject requests to share card numbers or government IDs.

In our test, Duet paused its schedule after about a week without a message from the user. See [how each agent behaved in our test](#how-each-agent-behaved-in-our-test).

### Hermes Agent (Bot Mode)

Hermes Agent is an open-source (MIT) agent from Nous Research, public since February 25, 2026, with 260,000+ GitHub stars on November 16, 2026.[6](#easy-footnote-bottom-6-190119 "https://github.com/NousResearch/hermes-agent")

Bot Mode, on by default in the desktop app since August 31, turns Hermes profiles into named bots, each with its own model, memory, skills and routines.

**Key features:**

- 28 messaging adapters, including Telegram, Slack, WhatsApp, Signal, email and iMessage bridges.
- More than 40 listed model provider options, or a local model through Ollama or vLLM.
- Writes its own skills after multi-step tasks.

In our test, Hermes Agent found the most new items but saved some watch reports more than three hours after the start. See [how each agent behaved in our test](#how-each-agent-behaved-in-our-test).

### OpenClaw

OpenClaw is an open-source (MIT) personal agent with 390,000+ GitHub stars on November 16, 2026, the most of any agent here.[7](#easy-footnote-bottom-7-190119 "https://github.com/openclaw/openclaw") The OpenClaw Foundation, a US non-profit announced on July 8, maintains it. Reuters reported that Meta modeled Muse on OpenClaw.[8](#easy-footnote-bottom-8-190119 "https://www.reuters.com/business/meta-launches-ai-agent-that-can-access-other-apps-send-emails-make-payments-2026-09-08/")

A heartbeat wakes the agent every 30 minutes by default (hourly with Anthropic sign-in) to check for anything that needs attention. Moonshot AI’s Kimi Claw sells a hosted OpenClaw that stays online.

In our experience, OpenClaw is hard to set up without prior server and configuration-file experience. Its configuration reference has more than a dozen pages, covering chat channels, agents, tools, the gateway, hooks, and secrets.[9](#easy-footnote-bottom-9-190119 "https://docs.openclaw.ai/gateway/configuration-reference")

**Key features:**

- 20+ chat apps, including WhatsApp, Telegram, Signal, iMessage and Teams, plus phone calls through Twilio.
- Anthropic, OpenAI, Google, xAI, OpenRouter and many other model providers, or a local model.
- Several agents per installation, each with its own workspace and logins.

We compare OpenClaw with Hermes, NanoBot, ZeroClaw and PicoClaw in [OpenClaw alternatives](https://aimultiple.com/openclaw-alternatives).

In our test on our own server, several sites blocked the server, so OpenClaw is not in the results. See [how each agent behaved in our test](#how-each-agent-behaved-in-our-test).
