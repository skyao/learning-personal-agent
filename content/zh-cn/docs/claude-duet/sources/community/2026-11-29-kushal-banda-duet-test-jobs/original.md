来源：https://medium.com/@kushalbanda/claude-duet-finishes-the-jobs-that-end-in-a-test-ea8725434202
取文：2026-12-03，浏览器抓取全文（原站直接下载返回 403，Wayback 无快照）；文中配图未能下载存档

**Claude Duet Finishes the Jobs That End in a Test**

## How I set it up as a developer, an open source fix to LiteLLM, and three workflows from other early users worth copying

Claude Duet opened in India on 25 November, and I got access soon after. I build and ship with Claude Code every day, so I had one question going in: where does an always-on agent fit next to the setup I already have?

My Claude Duet thread on Sunday evening: a calendar chore at 5 PM, and my evening plan at 8 PM, with this article on it.

That screenshot is from the evening I wrote this. On my way home I asked Duet what my night looked like. This article was the first item.

After using it daily, I have a short answer. Duet is very good at noticing things. It is weak at finishing them. The exception is a job that ends in a check it can run. This post is how I got there.

## An open source fix to LiteLLM

The clearest example came from an open source contribution. It’s a small one, and I’m sharing it because small fixes are how most of us get into a big project.

LiteLLM’s dashboard has a workspace switcher. When you hover the Lens item, its small “Beta” badge disappears. The text turns the same dark color as the pill behind it. I measured the contrast at 1.01:1. WCAG AA asks for 4.5:1.

The Lens item hovered, from my PR. Before the fix the badge text vanishes into the pill. After it, “Beta” reads clearly.

I sent it on the night of 26 November, a few hours before Duet arrived in my account, the way I’d want to receive it as a maintainer:

1. An issue with what I did, what happened and how to reproduce it.
2. A fix scoped to one problem. The shared dropdown and select styles stop recoloring badges on focus. The rest of the row still highlights as before. 67 lines added, 5 removed, across 3 files.
3. A Playwright test. It opens the switcher, hovers Lens and checks that the badge text clears 4.5:1.

Before the fix, the test fails at 1. After it, the test passes at 16.98:1, and 14.36:1 in dark mode. The PR also explains why the test is a browser test: the app stylesheet doesn’t load under jsdom, so a unit test would never see the bug.

A maintainer approved my PR about an hour later.

Duet’s first message the next morning already knew: my mail showed “a litellm fix approved last night.” Greptile, the review bot, had left a note asking for a regression test, so I asked Duet whether the PR needed anything. It said two things would clear it: add the test, and reply to the bot’s comment. I said go.

Duet wrote a unit test that checks the badge is left out of the focus color rule. It asked before installing the dashboard’s packages on its cloud machine. Then it ran the test on my branch and on main, and handed me a patch and the test output.

Duet’s report after running its test on my branch and on main.

Then it stopped. I asked it to post the reply on the PR, and it couldn’t. It could reach my fork, but its request for access to the LiteLLM repo was refused. I posted it myself. In the end the PR kept my Playwright test, not Duet’s unit test.

Where it stopped. Duet could reach my fork, not the LiteLLM repo.

Two days later, the team merged a PR of its own that carries my fix and test, with me as co-author on the commit. A bot closed mine because the issue was fixed on main. Duet’s morning brief told me before I’d checked. I’m grateful to the LiteLLM team for the fast review.

The next morning’s brief. I’ve cut out my other task.

## What Claude Duet is

For anyone who hasn’t tried it yet, here is the short version.

Duet is Anthropic’s proactive agent app, in research preview since 21 October. It runs on Opus 5.5 in its own cloud machine with its own browser. It keeps working after you close your laptop. It sends a morning brief, checks your connected apps every few hours, and messages you when something needs you. It asks before it sends, pays, signs or deletes anything.

In India, Pro, Max and Ultra users join a waitlist. Team plans get a public beta, and Enterprise a private one. There is no extra price during the preview, but it uses your plan’s limits. I’ll come back to that.

## How I set mine up

I kept it small on purpose. Duet shares connectors with the rest of my Claude account, so it picked up the six I already had: GitHub, Gmail, Google Calendar, Atlassian, and two for web search.

My Duet connections. Connecting one here connects it everywhere in Claude.

Besides the main thread, I have a to-do channel. Here is what Duet does for me now:

1. A morning brief at 8:15 AM, after quiet hours end. Since I connected Atlassian, it includes my Jira ticket updates next to my mail and calendar. Three check-ins a day after that.
2. Mail drafts in my style, learned from 9 emails I sent. Each one waits for me to press Send. I haven’t turned off the approval step, and I don’t plan to.
3. My to-dos, planned each morning at 6:52, so I stop keeping them in my head.
4. Calendar chores. I move my day around by voice, and it moves the events. When I couldn’t find the setting to change my default reminder from 30 to 15 minutes, it offered to switch every recurring event for me.
5. GitHub, which is how it followed the LiteLLM review.

That’s the whole list. Everyone I read who used Duet for more than a week ended up giving it fewer jobs than they started with. I started there.

## Where it shines: Noticing

Before writing this, I read every public review and X thread I could find from people running Duet on real work. I’m thankful so many shared their setups openly. The best moments all have the same shape. Duet sees something across two sources that a person missed.

1. The promise check. Aaron Makelky said in a meeting that he’d send some follow-up links. Duet read the transcript, checked his sent mail, saw nothing had gone out, and offered to send them. He had other agents doing the same “only because I built in cron jobs and Web hooks.” Duet did it with no setup.
2. A deploy linked to a support email. Dheeraj Sharma put a page behind Cloudflare Turnstile, and it broke a tool his paid members use. When a member wrote in, Duet linked her message to the change he had just shipped. It was sorted within minutes.
3. The invoice redo. Reo Arai, a lawyer in Japan, was asked to fix the addressee on every invoice he’d sent one client. Duet found 8 in his mail, changed only the name, rebuilt the PDFs and drafted the email. By his estimate it took 5 seconds to ask and 30 to check, against about 30 minutes by hand.

None of these is hard work. They’re the kind of thing you only catch when you’re holding three tabs in your head at once.

## Where it stalls: Websites

The failures have a shape too.

Sid Saladi ran it on 10 real jobs for six days: “it spent 10 hours on my job applications and sent one.” In his summary, it “struggles to finish anything that runs through a website: logins, uploads, codes and forms.” Ahad Amdani handed it ten open tasks. “It wasn’t able to go from start to finish, but it was really good at nudging.”

## Why Duet finished the test and not the comment

Compare the two halves of my LiteLLM task.

The test had a definition of done a machine could check. Run it on my branch and on main, then count. 9 passing on one and 2 failing on the other leaves no room for opinion. When the check fails, the agent knows to try again. When it passes, the agent knows to stop and hand over.

Posting the comment had no check. It needed a permission on someone else’s repo, and when that was refused, there was nothing for Duet to retry.

A job application form has the same problem. There is a login it can’t hold, an upload that fails without a message, a confirmation page it can’t see. Anthropic says you can’t watch or take over Duet’s browser yet, so you can’t step in at the one moment it’s stuck.

This is the rule I use now. I give Duet two kinds of jobs:

1. Watching jobs, where noticing is the whole job: promises, replies, clashes, stale tickets.
2. Jobs that end in a check it can run: a test, a total that has to match, a file that has to exist.

Everything else I treat as help with drafts.

## The cost: One shared meter

Duet has no allowance of its own. Morning briefs and check-ins draw on the same 5-hour and weekly limits as Claude chat and Claude Code. For anyone who codes with Claude, this is the real cost.

Here is what other users report. All of it is self-reported, and none of it is a controlled test:

1. One morning brief came to about 2% of a Pro week.
2. “Yesterday I made 3 dashboards with Duet and it spent over 70% of my Pro account usage,” one user wrote on r/ClaudeDuet.
3. One user’s Duet chose to check email every five minutes and used 40% of a Max week overnight.
4. On the light end, Mustafa Ergisi’s 13 or so background tasks came to roughly 6% of a week.
5. The one that matters most for engineers: “when I hit the limit in code, duet becomes unavailable too.”

During the preview, Anthropic adds limit resets. My Pro account shows four, and the first expires on 11 December. Two days into my current week, with Duet running next to my usual Claude Code work, I’m at 19%.

My usage on Sunday night, two days into the week.

## Setup advice that held up

A few habits repeat across the people who kept using it:

1. Talk in one place. Ronnie Parsons does all his talking in the main thread and lets Duet route the work into six channels. Follow-ups on about 10 deals took him 45 to 60 minutes, against an expected 2 to 3 hours.
2. Keep channels few. Riley Brown made about ten and kept three.
3. Write a rule only after you repeat yourself. In Parsons’ words: “A rule you write before you need it is usually a guess.”
4. Use fewer checks and narrower sources. Two check-ins a day on three inboxes beats hourly checks on everything. Checks run on a schedule, not when mail arrives, so keep a calendar alarm for any deadline that can’t slip.

## What’s still missing

It lives in a separate app from Claude and Claude Code. It can’t see files on your laptop or your local Claude Code sessions. It supports Google Calendar only, with one account per connector. You can’t open its browser. Timour Kosters put the common wish well: “I want to use it as an orchestrator, not a personal assistant that has its own work area.”

Karan Ahuja, Duet’s head of product, replied that a “global orchestrator across chat, Cowork, Claude Code, local threads and more” is the team’s vision. He expects to close most gaps “by end of next week.” That’s a claim, not a ship date. If it lands, parts of this section will be out of date soon, and I’ll update it.

## What to do on Monday

If you have access, here is where I’d start:

1. Connect only what you’d check yourself every morning. For me that’s Gmail, GitHub and Jira.
2. Give it one watching job. Replies you’re waiting on, or promises you made in meetings.
3. Give it one job that ends in a test. A small bug with a failing test is the best way I’ve found to see what it can do.
4. Check your usage after two days, before you add anything else.

Happy to share my setup in more detail if you’re trying Duet too. I write about how AI tools work under the hood, one teardown at a time, and I’m looking forward to seeing what the next update changes.

## Sources

For anyone who wants to go deeper. The other users’ numbers are their own, not tested by me.

1. My LiteLLM fix: issue #54730, PR #54731, merged in #54987
2. Anthropic: Introducing Claude Duet and Get started with Claude Duet (limits)
3. India rollout: Karan Ahuja on X and India Today
4. Early users: Aaron Makelky, Reo Arai, Ronnie Parsons, Timour Kosters, Sid Saladi, and The AI Maker for Dheeraj Sharma and Ahad Amdani
5. Usage reports: Feedback Bench
