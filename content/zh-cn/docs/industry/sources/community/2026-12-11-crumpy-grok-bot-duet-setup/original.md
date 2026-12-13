来源：https://crumpy.net/news/grok-bot-vs-claude-duet-is-it-the-same-setup/
取文：2026-12-13，直接下载后用 extract.py 抽取

# Grok Bot vs Claude Duet: Is It the Same Setup?

December 11, 2026 ·
7 min read ·
John Crump

![Neon diagram comparing Grok Bot and Claude Duet: on the left, you talk to a Chief of Staff Bot that manages Inbox, Research and Expenses Bots sharing one cloud computer; on the right, you talk to one Claude in one chat, which starts task helpers and channels, and anything that sends, publishes or pays waits for your yes](images/img-01-92c6ca.webp)

Claude Duet came out of research preview yesterday, December 10, and I’ve started using it as a day-to-day assistant. Grok Bot has been part of my setup for a while: it’s the NOC in the [AI team that runs my homelab](https://crumpy.net/homelab/i-gave-my-homelab-an-ai-team-claude-code-antigravity-and-grok-bot-working-from-one-issue-inbox/). So the first thing I wanted to know was whether Duet is the same setup as Grok Bot: several bots, each one assigned its own task.

The short answer: it’s the same idea, built a different way. With Grok Bot you build and manage the team. With Claude Duet you talk to one Claude, and it brings in its own help when a job needs it.

## The short version

- **Grok Bot:** you create Bots for different jobs. They share one cloud computer, and they can message and trigger each other. A “chief of staff” Bot can oversee the specialists.
- **Claude Duet:** you text one Claude in one ongoing chat. When a job is big, a helper picks it up in the background and it shows on a Tasks page. You never set up or name the helpers.
- **What they share:** both run on their own cloud machine, keep working when your laptop is closed, and come back to you when they need a decision.
- **Approvals:** Grok Bot uses a separate review agent that follows allow and block rules you write in plain English. Claude Duet is built to ask before it sends email or buys something, and some actions are off-limits even if you say yes.
- **Plans:** Grok Bot comes with SuperGrok and Cursor plans and has its own usage allowance. Claude Duet comes with Claude Pro, Max, Ultra and Team plans and shares your plan’s usage with the rest of Claude.

## What Grok Bot is

Grok Bot is from SpaceXAI, which is merging with Cursor, so it’s sold with both companies’ plans. It went into beta on August 11, 2026, and on August 26 it was added to all SuperGrok, Cursor Pro and Cursor Teams plans. SpaceXAI describes it as “your team of always-on agents.”

- **A shared cloud computer:** your Bots share one persistent cloud machine with a browser, a filesystem and a terminal. They remember files, preferences and logins, so you don’t have to re-brief them.
- **Works without APIs:** Bots sign in to the apps and websites you already use and work through the screen, so a site with no API isn’t a dead end. It also supports MCP servers and custom APIs.
- **Teams of Bots:** you can run several at once. One can pull data, another can draft from it and a third can review it before it reaches you. Bots can message each other, trigger each other and share a group chat.
- **Skills you teach it:** walk a Bot through a job once and it saves the steps as a skill. Skills can run on a schedule or when something happens, like a new Slack thread or a GitHub pull request.
- **Where you reach it:** the desktop app on macOS, Windows and Linux, iOS, Slack and X. You can message it, call it or send a voice note. Android is listed as coming.
- **Prebuilt Bots:** a marketplace has ready-made Bots for jobs like brand monitoring and video clipping.

One thing to plan around: because the Bots share one computer, SpaceXAI’s own guide warns that if you sign in to a site with one Bot, every other Bot can reach that site too. Give that some thought before you sign a Bot in to anything sensitive.

## What Claude Duet is

Anthropic opened Claude Duet as a research preview on October 21, 2026, and took it out of preview on December 10, with no waitlist. It’s on iOS, Android and claude.ai. Anthropic describes it as an app “where Claude works as a proactive agent.”

- **One conversation:** you type or talk to Claude in one ongoing thread, so a quick question and a multi-week project start in the same place.
- **Morning brief and check-ins:** each morning it sends a short brief of what matters across your connected apps. During the day it checks those accounts every few hours and only messages you when something needs you.
- **Its own computer:** it runs on its own virtual machine with its own browser, so your phone and laptop don’t need to stay on.
- **Connectors:** it uses the apps you connect to Claude, like Gmail and Slack. Anthropic says more than 6,000 connectors and plugins are available. I connected this WordPress site through a custom connector, so I can manage the blog from my phone.
- **Memory:** your Claude memory, skills and connected apps carry over from your Claude account.
- **Payments:** in the US it can pay through Link and Shop Pay, and you approve each purchase.

Here’s how the multiple-agent part looks from my side, since Anthropic’s announcement doesn’t go into it:

- **Tasks:** when I hand Claude something that takes a while, it gets its own task, and a helper works on it in the background. The Tasks page shows where each one stands, and I can open any task to see the progress or answer a question.
- **Channels:** a long-running subject can get its own chat with its own Claude, so it doesn’t crowd the main conversation.
- **No team to manage:** I never pick, name or configure the helpers. I only talk to Claude.

## So is it the same setup?

Partly. Both hand work to agents running on a cloud machine, both keep going when you walk away, and both can have more than one agent working at once. The difference is who manages the team.

**With Grok Bot, you’re the manager.** You decide which Bots exist, what each one does and how they pass work to each other. That’s exactly what I want in the homelab, where every agent has a fixed role and a lane it stays in.

**With Claude Duet, Claude is the manager.** You talk to one assistant and it decides when a job needs its own helper. You get less say in how the work is split, but there’s nothing to design or maintain.

|  | Grok Bot | Claude Duet |
| --- | --- | --- |
| Who you talk to | Each Bot you create | One Claude |
| Multiple agents | You create them; they message and trigger each other | Claude starts a helper for each bigger task |
| Where it runs | One persistent cloud computer that all your Bots share | Its own virtual machine and browser |
| Where you reach it | Desktop app, iOS, Slack, X | iOS, Android, claude.ai |
| Staying on top of things | Skills that run on a schedule or a trigger | Morning brief and check-ins every few hours |
| Approvals | Review agent with plain-English allow and block rules | Asks before sending or buying; some actions blocked even with a yes |
| Plans | SuperGrok and Cursor plans, with its own usage | Claude Pro, Max, Ultra and Team, sharing your plan’s usage |

## Approvals are where they differ most

If you’re going to let an agent loose on your inbox and accounts, this is the part to read twice.

**Grok Bot** lets you write its permissions in plain English under its agent settings. A separate review agent checks what a Bot wants to do and can allow it, block it or bring it to you. SpaceXAI’s own guide is upfront that you’re trusting the model to follow the rules you wrote. Its examples show drafts left for you to send, like Gmail replies.

**Claude Duet** reads, drafts and prepares work on its own, but it’s built to check with you before important actions like sending an email or making a purchase. Some actions, such as trading securities or moving money between accounts, are off-limits even if you approve them. Anthropic notes it may skip asking for scheduled tasks you’ve set up yourself. In my use, publishing to this blog waits for my yes too.

## Usage and cost

Neither company lists a separate price for its agent. Both come with plans you may already have.

- **Grok Bot** has its own usage allowance, separate from your Grok and Cursor plan usage. On my Cursor plan that allowance resets weekly.
- **Claude Duet** shares your Claude plan’s usage limits. Its background check-ins count toward them, and bigger jobs like building a spreadsheet model or a slide deck use more.

## Which one fits you

- **Pick Grok Bot** if you like building systems, want named agents with fixed jobs, or need agents that live in Slack and X or work on sites with no API.
- **Pick Claude Duet** if you want one assistant to hand your inbox, calendar and errands to, without designing a team first.
- **Run both** if, like me, you already have Grok Bot doing a defined job and want a separate assistant for everything else.

## Sources

- [SpaceXAI: Introducing Grok Bot](https://grok.com/news/introducing-grok-bot)
- [SpaceXAI: Grok Bot in more plans](https://grok.com/news/grok-bot-more-plans)
- [SpaceXAI: Grok Bot 101 guide](https://grok.com/guides/bot/grok-bot-101)
- [Grok Bot docs: overview](https://docs.grok.com/grok-bot/overview)
- [The Next Web: SpaceXAI launches Grok Bot](https://thenextweb.com/news/spacexai-grok-bot-ai-agents-cursor)
- [Anthropic: Introducing Claude Duet](https://claude.com/blog/claude-duet)
