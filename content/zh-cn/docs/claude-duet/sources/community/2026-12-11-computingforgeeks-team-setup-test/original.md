来源：https://computingforgeeks.com/claude-duet/
取文：2026-12-12，直接下载后用 extract.py 抽取

Claude Duet reads your inbox before you type a word. We signed in, clicked through six onboarding screens, and within a minute it had summarised what the mailbox is mostly about. It also left three suggested tasks built from real threads, including a vendor correction we had not got to yet. That is the pitch of Anthropic’s proactive agent, and it’s the reason to set Duet up on purpose instead of letting it switch itself on.

This guide covers the Team admin switch, the onboarding screens, approval cards and Claude Code sessions started from Duet, including a GitHub error it hit and then misreported. It also covers standing rules, the morning brief, the weekly limit and how to pause or delete what Duet keeps. Every step below was tested on a Claude Team account in the Duet web app in December 2026, the day after Duet left research preview.

## Check your plan and region first

Claude Duet needs a paid plan and a supported country, and it costs nothing on top of the plan. Anthropic’s [Dec 10 changelog](https://claude.com/changelog/claude-duet-out-of-research-preview) opened it with no waitlist on iOS, Android, Mac and the web at claude.ai/duet. The help article puts it in 153 countries, and what counts is the country your paid plan is billed in, not where you sit. Here is who gets it and how it is switched on:

| Plan | Claude Duet | How it turns on |
| --- | --- | --- |
| Free | No | Not available |
| Pro, Max, Ultra | Yes, no extra cost | Open claude.ai/duet or the app |
| Team | Yes, no extra cost | Owner switch; automatic on December 17, 2026 in supported countries unless kept off |
| Enterprise | Private beta | Through the account team or sales |
| Plans billed in the EEA, UK or Switzerland | Not yet | Anthropic says support is in progress |

Duet runs on Claude Opus and picks the effort level itself. On Pro and Team Standard seats you can’t change the model, while Max, Ultra and most Team Premium seats can switch the chats and tasks they start to Claude Fable, which uses limits faster. The FAQ on the Team admin page adds that Duet “does not use your organization’s default model”, and that an org which limits models must give members the two newest Opus versions. Duet’s own settings page says briefs, check-ins and scheduled tasks use Duet’s defaults, although a step that posts in your chat or works on a task can use the model you picked. Our [Opus release notes](https://computingforgeeks.com/claude-opus-5-5-released-features-benchmarks/) cover the model itself.

**Hardware for this setup**Running models on your own hardware? Compare the options in our [Best GPU for LLMs in 2026: Tested Local AI Picks by VRAM](/best-gpu-for-llm/). Our top pick there is [NVIDIA RTX 3090 Founders Edition (24 GB, renewed)](https://www.amazon.com/dp/B09GWB753L?tag=29834000-20).Paid link: we may earn a commission at no extra cost to you. [Details](https://computingforgeeks.com/affiliate-links-disclosure/).

## Turn on Claude Duet for a Team organization

On a Team plan nobody gets Duet until an owner decides, and the decision has a deadline. Opening claude.ai/duet on our owner account showed “Claude Duet is off for your organization. You can turn it on in Organization settings.” The owner’s page is at **Organization settings**, **Products**, **Claude Duet**. It says Duet “will be automatically enabled on December 17, 2026” and offers two buttons, **Enable now** and **Keep disabled**.

Clicking Enable now flips more than one switch. These were the settings on the page right after we enabled it:

- Cloud browser in Claude Duet: on
- Access to other Claude apps (each member’s own past chats): on
- Claude Code sessions, in the cloud and on members’ computers: on
- Cowork tasks: on
- Projects (members’ private projects): off
- Usage credits for proactive work: off

Read the Claude Code line twice. It lets Duet “read, message, stop, rename, archive, and restore each org member’s own sessions”, and it warns that “messages can direct a session to take actions, like running code.” If your team points Claude Code at production repos, settle that toggle before December 17, not after.

![Claude Duet organization settings on a Team plan after Enable now, with Claude Code sessions access on and usage credits for proactive work off](images/img-01-51cdd4.png)

1. 1Claude Code sessions
2. 2Usage credits for proactive work

Usage credits for proactive work stays off by default. When a member hits a limit, their morning brief and check-ins pause until the limit resets. Turn it on only with a spend limit you are happy with, because background work then draws on the organization’s credits.

## Open Claude Duet and finish onboarding

Duet opens at claude.ai/duet, and the first screen pushes you toward your phone (“Claude Duet works best on your phone”) with QR codes for iOS and Android. On a desktop, click **Or continue on the web**. Six screens follow, and two of them deserve more than a click on Next.

The third screen, “How Claude Duet uses your data”, is the honest one. Duet acts while you are away, reads your chats, projects and coding sessions, and can send your information to connectors, websites and people. It is also visible to your organization: “Owners can read Claude’s notes and may see your other Claude Duet data.” On a Team plan that line matters, because your Duet thread is not private from the people who run the org.

![Claude Duet onboarding screen explaining how it uses your data, including acting while you are away and visibility to organization owners](images/img-02-5fac75.png)

The fifth screen lists the connectors already linked to your Claude account, and Duet inherits all of them. Ours listed Gmail as connected before we had approved anything inside Duet, and offered Slack, Calendar and Drive next to it. Under them sat this line: “Claude Duet can read and act in almost every connector without asking, including health or finance ones you’ve connected.” Disconnect anything you do not want an agent reading on a schedule before you finish onboarding. Switching an app off in Claude switches it off in Duet too.

The last screen asks for browser notifications, and then the main thread opens. Duet’s first message landed in under a minute. It described the mailbox correctly in two sentences and left three ideas on the Tasks page: apply corrections a vendor had emailed that day, answer an unread event invite, and send a partner the article stats we had promised.

![Claude Duet Tasks page showing three suggested tasks built from Gmail threads, each with a Start button](images/img-03-400f25.png)

All three were real and current, which is impressive and a little unsettling on day one. None of them run until you press **Start**. Until then they sit under “Suggested, not on your list yet”.

## Hand Duet a task and read the approval card

Anything that leaves your account comes back as a card you approve, and the card is where you check Duet’s judgment. We asked for a reply declining the invite and requesting the press kit, and told it not to send or save anything yet. The draft came back in about 20 seconds. It arrived as an Email card with the recipient, subject and body, plus two buttons, **Edit** and **Send**.

![Claude Duet email draft approval card with Edit and Send buttons, plus a note that nothing was sent or saved in Gmail](images/img-04-22656e.png)

Two details on that card are worth copying into your own habits. Duet confirmed “nothing is sent or saved in Gmail”. It also noticed that a colleague of the sender was copied on the original invite and asked whether to include her, which is the kind of check a rushed human skips. We left the card unsent.

Not every action gets a card, though. The admin FAQ lists what Duet may do on its own while “Always allow” for connector tools is off. That covers creating or editing a doc in Claude Docs, saving an email draft, changing a label and adding a calendar event with no guests. Routines run on their own and won’t always ask first, although auto mode still checks important actions and payments always need approval. Members can also allow some changes for up to 4 hours of a task, and for those the FAQ tells owners: “To keep approvals on these, turn that setting on and off again.” We did not test that toggle.

## Start a Claude Code session from Duet

Duet can open and steer Claude Code sessions, which is the part most developers will care about. We asked it to start a cloud session on one of our public GitHub repos and list every TODO and FIXME comment, read only. About 30 seconds later it posted a card titled “Start a session in ansible?” with three rows you can change before starting:

- Where: Cloud, or your computer for local sessions
- Repository: the GitHub repo, or No repository
- Permission: Auto, Accept edits or Plan

Duet pre-selected **Auto**, which the menu describes as “runs what it judges lower-risk, blocks the rest, rarely asks.” For anything you called read only, switch it to **Plan** (“explores and presents a plan before editing”) before you press Start session. A sentence in your prompt is not a permission boundary. The [Claude Code cheat sheet](https://computingforgeeks.com/claude-code-cheat-sheet/) covers what each mode allows once a session is running.

![Claude Duet card asking to start a Claude Code cloud session on a GitHub repository, with the Permission row and Start session button marked](images/img-05-d726b0.png)

1. 1Permission
2. 2Start session

We switched the card to Plan and pressed Start session. Duet confirmed “Started in the cloud” with an Open session link, and that is where the trouble began.

### Error: “This session’s owner has no working GitHub connection”

The session died at the clone step within seconds. The Claude Code page showed “Clone repository Failed” with this message: `Authentication failed for the repository "c4geeks/ansible": This session's owner has no working GitHub connection. Connect or reconnect GitHub in Claude settings, then start a new session.` Duet had offered the card without checking whether the account had GitHub connected. A failed session cannot be resumed, so you connect GitHub and start a new one.

![Claude Code cloud session started by Claude Duet failing at Clone repository with a GitHub authentication error](images/img-06-adf4b4.png)

The worse part came next. We asked Duet how the session went, and it answered “It’s still getting started, so there’s no list yet,” while its own sidebar already said Couldn’t finish. Only after we pointed that out did it reply “You’re right, and I misread it” and explain the missing GitHub connection. Duet’s limits note warns that it “may misread a thread or misjudge what is urgent”. Treat its status reports on other sessions the same way, and open the session yourself before acting on them.

![Claude Duet reporting a failed Claude Code session as still starting, then correcting itself after being challenged](images/img-07-6824ba.png)

A session that does not need GitHub worked first time. We asked for a cloud session with no repository, in Plan mode, that only prints the OS release, CPU count, free memory and Python version. Less than a minute later Duet posted the result in the thread: Ubuntu 24.04.5 LTS, 4 CPUs, about 15 GiB of free memory with no swap, and Python 3.13.18. The session transcript matched. Plan mode still wrote a small plan file inside the session’s own workspace, so “plan” means no edits to your code, not zero writes.

Local Claude Code sessions show up in Duet’s sidebar marked “Your computer”, and Duet can message those too if the admin toggle allows it. The [Claude Desktop and Claude Code install guide](https://computingforgeeks.com/install-claude-desktop-claude-code-linux/) covers that local side.

## Write standing rules

Rules are how you tighten Duet beyond its defaults, and the quickest way to add one is to say it in the chat. We typed “New rule: always ask me before you RSVP to any event invite, yes or no.” Duet answered with an “Add this rule?” card reading “Claude asks you first: RSVP yes or no to any event invite”, with **Don’t add** and **Add rule**. Nothing changes until you accept it.

![Claude Duet thread showing a finished Claude Code session result followed by an Add this rule approval card](images/img-08-24c1e1.png)

Accepted rules appear under **Settings**, **Rules**, which says rules “tell Claude what not to do and when to ask you.” The page also states the order: “Safety checks come before your rules.” A rule can make Duet ask more often, but no rule lets it skip the checks Anthropic keeps on payments and similar actions. Good first rules for a work mailbox:

- Ask me before replying to anyone outside the company
- Ask me before declining or accepting an invite
- Never message a Claude Code session on my computer
- Don’t email anyone on weekends

## Set the morning brief and quiet hours

The proactive side of Duet is three switches under **Settings**, **Notifications**, and all three were on by default. The morning brief arrives “each morning when quiet hours end” with what needs you that day. Check-ins look for anything that can’t wait during the day. Quiet hours default to 23:00 to 08:00, and Duet took the time zone from the device, so check it if you travel.

![Claude Duet notification settings with morning brief, check-ins, quiet hours from 23:00 to 08:00 and time zone](images/img-09-346caa.png)

Right after onboarding, the Usage page listed the first scheduled runs for the next morning: check-ins at 8:13 AM and the morning brief at 8:43 AM. Both fall inside the first hour after quiet hours end. Browser notifications are a separate switch. Until you click **Turn on** next to “Notifications aren’t on in this browser yet”, the brief waits in the thread instead of pinging you.

## Watch the weekly limit

Duet has no allowance of its own. It shares your plan’s limits with chat, Claude Code and Cowork, and the admin page warns that “it uses more of your plan’s usage than chat.” **Settings**, **Usage** splits your week into Claude Duet and Other products, and lists the scheduled jobs that will draw on it.

![Claude Duet usage page showing three percent of the weekly limit left, split between Claude Duet and other products, with scheduled check-ins and morning brief](images/img-10-9d5ff5.png)

Our account was already down to “3% of your week left” after a week of heavy Claude Code work. After onboarding, an email draft and two Claude Code sessions, the page still read “Nothing from Claude Duet yet” with a 0% Duet share. The meter clearly lags, so do not judge a big job by it. The banner under the thread (“You’ve used 75% of your weekly limit”) also disagreed with the Usage page during the same session. If you run close to the weekly cap, our notes on [cutting Claude Code token usage](https://computingforgeeks.com/reduce-claude-code-token-usage-tools/) matter more once Duet’s background checks share that pool.

## Pause or delete what Duet keeps

Pausing and deleting both live under **Settings**, **Account**, **Turn off Claude Duet**. **Pause all scheduled tasks** stops check-ins, the morning brief and scheduled tasks until you resume them. Chat keeps working, anything already running carries on, and one-time reminders still fire. The page also says “Routines in Claude Code keep running”, so pausing Duet does not stop scheduled work you set up there.

![Claude Duet Turn off page with Pause all scheduled tasks and Delete data options](images/img-11-ff7d65.png)

**Delete data** clears Duet’s own data while “your Claude account stays.” Disconnecting an app does not remove what Duet already read from it either. That information can stay in its chats, tasks and memory, and you can reset what Claude remembers separately, according to Anthropic’s [Duet help article](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet). The same Account page has **Sign Claude out of websites**, which logs Duet’s cloud browser out of every site it signed in to without touching your own devices.

## Lock it down before your team gets it

For a Team owner, December 17 is the date to plan around, because Enable now grants more access than most teams need on day one. Work through this list in Organization settings before then:

1. Pick Enable now or Keep disabled yourself so the date doesn’t decide for you
2. Turn off Claude Code sessions access if members run Claude Code on production repos
3. Leave Projects access off unless a team really coordinates work there
4. Keep usage credits for proactive work off until you have a week of usage data
5. Tell members that owners can read Duet’s notes before they connect a personal inbox
6. Know that deleting the organization’s Duet data needs Duet turned off first, starts after 7 days, can’t be undone, and Duet must stay off for 30 days

For individual users the advice is shorter. Prune your connectors before onboarding, and switch Claude Code cards to Plan for anything read only. Write rules for anything you want Duet to ask about, and open a session yourself before trusting Duet’s summary of it. Plugins you’ve added to Claude show up in Duet as well, so read the [Claude Code plugins guide](https://computingforgeeks.com/claude-code-plugins-guide/) before handing it bigger jobs.
