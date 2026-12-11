来源：https://vanja.io/claude-duet/
取文：2026-12-10，直接下载

The Agent That Speaks First

Claude Duet left research preview today and can now hand work to Claude Code. A first session you can follow, how the Claude Code link works, where Anthropic's own docs disagree, and where to fence it in a custom harness.

![A laptop with glowing code on a dark desk at night beside a floating cloud computer with an amber core, circled by mail, calendar and chat icons, sending a glowing message bubble forward.](images/img-01-4633c7.webp)

[视频：Claude Duet 发布影片（1 分 36 秒）](https://storage.ghost.io/c/fc/64/fc6494bc-dca3-43d9-aa38-8924d76cc047/content/media/2026/12/claude-duet-97c197cb19b2.mp4)

Claude Duet: Work has a new rhythm by Anthropic (2026). One workday with Claude Duet: a morning brief, a weekly update it drafted unasked, a voice brain dump on the walk to the office, and a prototype it keeps building in the background.

Every agent I run waits for me. I open a terminal, type a prompt, and a Claude Code session goes to work. Claude Duet starts the other way around: it reads your mail, calendar and chats from its own computer in the cloud, decides what needs you, and writes first. The launch film above opens on exactly that, a phone notification in the morning.

On December 10, Anthropic took Duet out of research preview. It's open, with no waitlist, on Pro, Max, Ultra and Team plans in more than 150 countries. The same release lets Duet start Claude Code sessions and message the ones already running, in the cloud or on your own machine through Remote Control. That's the part I care about. I run a harness built around Claude Code, and the question isn't whether Duet is clever. It's whether an agent that speaks first belongs in front of one that does the work.

## TL;DR

- **A proactive agent with its own computer.** Duet runs on a cloud machine with its own browser, checks your connected apps "every few hours," sends a morning brief and keeps working when your laptop is closed. Opus 5.5 by default.
- **Out of preview, not "generally available."** Anthropic's pages don't use that phrase. Enterprise is still a private beta, Mac computer use is beta and off by default, and the EEA, the UK and Switzerland are still excluded.
- **No extra price, same pool.** Duet uses the same limits as Claude and Claude Code. Its background check-ins count toward your weekly limit, not your five-hour one.
- **It can drive Claude Code, and only Duet says so.** It starts cloud sessions and messages running ones, including Remote Control sessions on your computer. Claude Code's changelog and docs never mention Duet, and Anthropic's two descriptions of the approval step disagree.
- **Your harness doesn't come along.** Nothing documents Duet loading your local MCP servers, skills or hooks. It reaches your Claude Code tools only by messaging a session that has them.
- **My verdict:** let Duet notice work in mail, calendars and chat; let Claude Code, with its hooks and review gate, do the work.

## Start here

|  |  |
| --- | --- |
| 🧭 | **Your first session with Claude Duet.** Two apps, one task, one Claude Code session.  **1. Check that you can get it.** You need Pro, Max, Ultra or Team, billed in one of the 153 supported countries (not the EEA, the UK or Switzerland). On Team, an owner turns it on in Organization settings > Products > Claude Duet; otherwise it usually switches on by itself on December 17. On Team and Enterprise, Remote Control is a Claude Code setting that's off by default, so ask your admin.  **2. Open it.** Get the iPhone, Android or Mac app from the Duet product page, or use claude.ai/duet in a browser. The Mac app needs Apple silicon and macOS 26.5 or later. Sign in with your Claude account.  **3. Connect two apps and stop.** Email and calendar are enough. Apps you already connected to Claude carry over, so read the list before you add more: switching an app off in one place switches it off in both.  **4. Give it one bounded task.** Anthropic's own example works: "Pull together a brief on this company before my 2 pm meeting." Before a sensitive action, it shows a card with the action, the destination and the content. Pick "Allow once." Don't set standing rules yet.  **5. Let it see Claude Code.** Open Change Claude's access (web: Settings > General; Mac: Settings > Connections > Other Claude apps) and allow it to work with your Claude Code sessions.  **6. Open one session for it.** In a terminal, in a repository you'd let a colleague touch, run `claude remote-control --name duet-inbox --permission-mode default`.  **7. Hand it a read-only task.** In Duet, type: "Ask my Claude Code session duet-inbox to run the tests and summarize what fails. No edits." Expect Duet to ask before it messages the session, and maybe to ask you to limit the chat to your trusted devices. Approve once, then watch the terminal: the session works as usual, and Duet reports back in its thread.  **8. Finish, and know the brakes.** Stop Remote Control in the terminal. To stop what it runs on a schedule, use "Pause all scheduled tasks." Scheduled tasks don't always ask before they act.  No terminal? Skip step 6 and type: "Start a Claude Code session on my repository to [task]." It runs in Anthropic's cloud. |

The steps follow Anthropic's help articles [Get started with Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) and [Install and use Claude Duet for Mac](https://support.claude.com/en/articles/18942477-install-and-use-claude-duet-for-mac), both updated December 10. The `claude remote-control` options come from the CLI's own help in Claude Code 2.1.341. The exact prompts are mine: I haven't run them in Duet (more on that below).

## What shipped, and when

Duet [launched](https://claude.com/resources/articles/claude-duet) on October 21 as a research preview by waitlist, "starting with US Pro and Max subscribers." Ultra was added by mid-November, and India, Indonesia, Brazil and Japan by early December, judging by archived copies of the product page. Today's [announcement](https://claude.com/resources/articles/claude-duet-waitlist-lifted) says it "is now out of research preview and available in more than 150 countries for Pro, Max, Ultra, and Team plans, with no waitlist."

Read the wording. Anthropic's pages don't call Duet "generally available." The [changelog entry](https://claude.com/changelog/claude-duet-out-of-research-preview) carries no stage label at all, while the October entries were tagged Beta. Out of research preview is a weaker claim than GA, and some coverage will blur the two.

| Question | Answer |
| --- | --- |
| Plans | Pro, Max, Ultra and Team, "at no additional cost." Not Free. Enterprise can request a private beta. |
| Where | 153 countries, by the country your plan is billed in. Not the EEA, the UK or Switzerland yet. |
| Apps | iPhone, Android, Mac (Apple silicon, macOS 26.5+) and claude.ai/duet. No Windows app is mentioned. |
| Model | Opus 5.5. On Pro and Team Standard you can't change it. Max, Ultra and most Team Premium seats can switch to Fable 5.2 or pick an effort level. |
| Limits | The same pool as Claude and Claude Code. Background work counts toward the weekly limit, not the five-hour one. |
| At the limit | The morning brief and check-ins pause. Routines keep going only with usage credits on. |
| Team | Usually turns on by itself on December 17 unless an owner keeps it off. |
| Promotional credit | $500 a week, up to $3,500, through January 8, 2027, only for select US accounts that had Duet and a paid plan before November 23. It doesn't cover Claude Code sessions Duet starts. |

## How it works

**It has its own computer.** "Claude Duet has its own computer and browser in the cloud, so it can keep working while you're away." You can now watch that browser, take over, and hand it back after a step like signing or paying. On a Mac you can also let it use apps (beta, off by default) or read folders you pick. With your permission it can switch to your own Chrome.

**It checks, it doesn't watch.** It "checks your connected apps every few hours, moves work along, and follows up on threads that have gone quiet." The October article gives the reason: checking nonstop "would use up your plan's limits much faster." The price is that an urgent message may wait for the next check.

**It talks first, in one thread.** Every morning it sends "a short brief, which may include your priorities, overnight updates, and prep for the day's meetings." The film shows one: a thread to weigh in on, interview follow-ups with invites already drafted, an afternoon meeting it offers to move, and a weekly update it noticed was missing, approved by voice. It's a product manager's day, not an engineer's. Everything else lives in one continuous thread, plus channels that share the same memory, a Tasks tab for active, saved and past work, and a Make tab for finished output.

**It uses your Claude account.** Memory, skills, plugins and connected apps carry over. Anthropic counts "over 15,000 connectors and plugins in the Claude Marketplace," up from 6,000 in October. Some connectors, Slack among them, have limited features in Duet.

**It asks, mostly.** Before it sends a sensitive message, pays or deletes, it's designed to show "the action, the destination, and the content, including every recipient," and wait. A separate check runs beside important actions, "built on the auto mode classifier from Claude Code and extended for Claude Duet." You can approve once, or tell it once which steps it may take without asking. Paying, sending money, deleting an order and creating an account never fall under such a rule. In October, Duet promised to wait for approval before it sent, paid, signed or deleted. The same article now says "it won't always ask first, for example when it runs a task you've scheduled," and today's release asks "about a third less often" before email, calendar and document work.

**Some things stay off.** Trading securities, moving money between accounts and accessing someone else's account are refused even with your approval. Passwords go through a separate sign-in form, and a proxy outside the agent's machine inserts tokens only as a request is made, so the model is designed never to see them.

**It can be wrong.** Anthropic's own caveats: it "might misread a thread or miscalibrate what's urgent," and against prompt injection, "no defense is perfect."

## Duet and Claude Code

From today's announcement: "You can now start a project or Claude Code session from the app, and choose what it can read and act on." Anthropic's developer account, [@ClaudeDevs](https://x.com/ClaudeDevs/status/2131092474659541373), is more direct: Duet "can start new sessions and message the ones already running, in the cloud or locally through Remote Control. Just tell it to hand a bug report over to Claude Code, or check how your refactor is going."

That gives two official routes:

- **Cloud.** Duet starts a Claude Code session on Anthropic's machines. Your laptop can stay closed.
- **Your machine.** You start Remote Control in a repository, and Duet messages that session. The code runs locally, under your permissions and hooks.

**Anthropic describes the approval step two ways.** The announcement says Duet "can message your Claude Code sessions and projects without a permission card each time, and Auto mode checks each one." The [help article](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) says it's "designed to ask before it messages a session, task, or project, unless you choose to always allow it." My reading: it asks by default, and "always allow" removes the cards while the classifier keeps checking. Anthropic hasn't said that, so plan for a card the first time. On Team, admins decide whether Duet may work with each user's chats, projects, Claude Code sessions and Cowork tasks.

**It's one-sided.** Every official word about this integration comes from outside Claude Code's docs: claude.com, the help center and @ClaudeDevs. The Claude Code changelog and docs don't contain the word "Duet." There's no Duet command, flag, setting, hook or plugin in Claude Code, and no version that added support. A few Claude Code changes sit nearby without naming it. Since 2.1.166, messages relayed from other Claude sessions "no longer carry user authority" and receivers refuse relayed permission requests. Since 2.1.326, Claude's messages to a session on another machine are refused when "your session uses an API key, auth token, profile or workload identity beside a saved claude.ai login." Whether Duet's messages travel that cross-session path, and obey its `crossSessionInbound` setting, is undocumented. If you run sessions with API keys, test before you rely on it.

**What Duet itself doesn't reach.** It uses your claude.ai account's connectors, skills and plugins; nothing documents it loading your local MCP servers, skills or hooks. On the Mac, added folders are read-only, and "You can't add system or source code folders." Hooks don't fence it there either: "Using hooks to restrict computer use or folders isn't supported." Turning off auto mode or Cowork for an organization doesn't turn off Duet.

**Community routes, before today.** A third-party relay, [Crosswalk](https://crosswalk.to/agents/claude-duet-and-claude-code), has had both agents post to a shared MCP thread since November, with every message passing through that third party. A Japanese [guide on note.com](https://note.com/df_bayesian3761/n/nc5c8de5a7fd6), dated December 4, started Remote Control in Claude Code and asked Duet to talk to the session, approving each message with "Allow once." It found the official path six days early. One trap: the `claude-duet` package on npm is unrelated. It shares one Claude Code session between two developers.

## Four prompts for engineers

My suggestions, not Anthropic's, and not yet tested in Duet. The first two build on Anthropic's own examples.

**A bug report from a channel.** Duet follows channels you're in, flagging what's time-sensitive "even when you weren't tagged." Slack support is limited, so keep the ask narrow.

```
Read today's thread in
the bugs channel. Sum up
the report in five lines.
Then ask my duet-inbox
session to reproduce it
and write a failing test.
No commits, no pushes.
```

**The overnight check.**

```
Check my Claude Code session
on the auth refactor. Tell
me what changed, what
failed and what it needs
from me. Ask before you
reply to it.
```

**The quiet review.** Duet follows up on threads that have gone quiet.

```
Check my inbox for review
comments on my open PRs.
If I haven't answered one
in a day, remind me and
draft the reply. Don't
send it.
```

**The walk.** The film shows a brain dump on the way to the office turning into a task. The same move works for code:

```
Turn what I just said into
a plan for a cloud Claude
Code session. Send me the
plan before it starts.
```

## Does it fit a custom Claude Code harness?

My setup: a wrapper command that launches every session, many sessions in parallel, skills, hooks that guard git and record what each session does, headless `claude -p` loops that run until a verifier passes, and an isolated review gate before anything ships. Every interactive session already [starts on Remote Control](https://vanja.io/the-phone-is-just-another-tab/), so Duet could reach all of them on day one, which is the first thing I'd change.

**Where Duet adds something real.** A harness is excellent at work you've already defined. It's blind to work that hasn't reached the terminal: the bug buried in a channel, the reviewer who went quiet, the update I promised and forgot. Checking exactly those inputs, from a machine that doesn't need my laptop open, is Duet's whole purpose. The morning brief and the voice brain dump could make a better front door than a terminal on a phone.

**Where it overlaps.** Starting a cloud session or steering a Remote Control session is something the Claude app's [Code tab](https://vanja.io/claude-code-mobile-tabs/) already does. Duet's routines overlap with scheduled loops, and its own cloud coding tasks overlap with cloud Claude Code sessions. In each case the harness version is the one with my hooks and review gate. Duet's coding tasks have neither, so anything that touches a repository stays in Claude Code.

**Where it costs.** Duet draws on the same pool, and the help center warns that background work can bring the weekly limit sooner. A harness that already runs loops near that limit now shares it with an agent that checks in on its own. I found no setting for how often it checks; the closest brake I found is "Pause all scheduled tasks."

**Where it needs a fence.** Duet reads untrusted text all day, from email, chat and documents, and can then type into a session on my machine. That's the textbook prompt-injection path. Anthropic runs its classifier on those messages, and Claude Code distrusts relayed permission requests, if Duet's messages even arrive as relayed ones. I wouldn't rely on either alone. In Claude Code I fence behavior with hooks and permissions I wrote; in Duet I get cards, standing rules and a classifier. That's fine for email, not a substitute for my review gate.

How I'd combine them:

- **One door, not all of them.** Give Duet one named Remote Control session in its own worktree, and run your other sessions without Remote Control while Duet has access: Anthropic doesn't document per-session access.
- **Never bypass.** Start that session with `--permission-mode default` or `acceptEdits`. It's a normal local session, so your hooks apply; keep the git guards on.
- **Duet asks, the harness decides.** Every Duet-to-session message should ask for a summary, a failing test or a draft, never a merge or a publish. The review gate stays where it is.
- **One owner per schedule.** Don't run Duet routines that duplicate your loops.
- **Keep approval cards on** until you've watched a week of what it sends to Claude Code. Then write standing rules that name exactly what's allowed.

**My verdict.** Duet doesn't replace any part of a Claude Code harness, and it shouldn't run one. It earns a place if your bottleneck is noticing work rather than doing it, and if much of your backlog starts in mail and chat rather than in the repository. If your weekly limit is already the constraint, or your plan is billed in the EEA, the UK or Switzerland, skip it for now.

## What I could test, and what I couldn't

I haven't run a Duet session. What I checked on my own Mac today:

- **Claude Code has no Duet surface.** `claude --version` reports 2.1.341. Its help lists no Duet command, and its cached changelog mentions Duet zero times. A byte search of the binary found only a pattern that matches an app named "Claude Duet."
- **The desktop app knows about it.** The Claude desktop app for Mac carries routes for Duet invites and a Duet password-manager page, plus a check for a "ClaudeDuet" user agent in the connector sign-in callback. My inference: Duet is its own client that shares Claude's connector sign-in.
- **No hands-on session.** No Duet app is installed, and I didn't sign in for this piece, so everything about Duet's behavior here comes from Anthropic's pages.

## What Anthropic hasn't said

- **A training statement for Duet.** I found no Duet-specific line on model training. My assumption: your plan's normal terms apply, Consumer Terms on Pro, Max and Ultra and Commercial Terms on Team.
- **How it reaches Claude Code.** No doc says which channel a Duet message uses, which Claude Code settings govern it, or which version first supported it.
- **An API.** No Duet API or SDK, and no plans announced. Its credential design "follows the design we use for Claude Managed Agents," which is a design note, not an interface.
- **Compliance.** "Claude Duet chats, including screenshots and text from files, aren't in the Compliance API yet."

## Three guesses

Mine, dated so I can check them:

- **The Claude Code docs or changelog mention Duet by name by March 31, 2027 (65%).** An integration documented on one side only is hard to support, and Anthropic's December 17 webinar promises guidance on using Duet "alongside other Claude products."
- **Duet reaches the EEA, the UK or Switzerland by June 30, 2027 (55%).** Anthropic says it's working on it and gives no date.
- **Anthropic ships a public Duet API or SDK by December 31, 2027 (25%).** Duet is built for professionals and small business owners, and nothing Anthropic has published points to a developer surface.

## The last word

Claude Code made doing the work cheap. What's left is noticing it: the message you skimmed, the review you owe, the test that went red overnight. Duet is a serious answer to that, from a machine that keeps working while you're away. Use it as a dispatcher. Until Claude Code documents its side of the conversation, treat every message Duet sends to a session as an untrusted request that your harness still has to approve.
