来源：https://medium.com/@raghavendran_c/i-tested-grok-bot-and-claude-duet-on-6-real-work-tasks-the-winner-depends-on-the-job-22b1a84578a0
取文：2026-12-03，Medium RSS 全文（原站直接下载返回 403，Wayback 无快照）

I Tested Grok Bot and Claude Duet on 6 Real Work Tasks. The Winner Depends on the Job.

Same Saturday in Tokyo, near-identical prompts, nothing sent. One agent could see my work inbox and calendar. The other couldn’t. Here’s what that did to the scores, and what it didn’t prove.

![](images/img-01-b1be60.png)

Grok Bot vs Claude Duet: six work tasks, one Saturday in Tokyo, read-only.

I’m a Tech Lead at Japan AI in Tokyo. On Saturday, November 28, I gave two personal agents the same six jobs a tech lead has on a Monday morning: what needs me, what do I owe people, what’s my next meeting, is my week sane, what’s on Hacker News, and can you watch my inbox so I don’t have to.

The contenders were **Grok Bot** and **Claude Duet**, Anthropic’s personal agent, still a research preview. Each job got a screenshot from both sides, a 1–5 score, and a note on what went wrong. Failures are in the average. I read nine comparison posts before writing this, and the ones I trusted all kept the ugly cases.

One thing changes how you read every score below: **the two agents did not have the same access.** The rules section explains.

## The short version

- On this setup, Grok Bot scored **25/30** and Claude Duet **16/30**. That gap is mostly about what each agent could see, not how smart it is.
- Duet was fast, honest about its limits, and caught one thing Grok Bot missed. It couldn’t see my work mail or calendar, so two rounds were a bust and two were half-blind.
- Duet created a real scheduled task without asking me to confirm. Grok Bot’s version was design-only.
- Neither agent sent, deleted or edited anything in my mail, calendar or Slack.

## The two contenders

![](images/img-02-d33c36.png)

The two contenders, side by side.

Duet’s details come from Anthropic’s help page and launch coverage, so they will age. The last row is the one that matters.

## The rules (and where I broke them)

1. **Near-identical prompts.** Same intent, same constraints (“don’t send anything”). The wording differs slightly between the two chats, and Round 6 differs on purpose. More on that below.
2. **Read and draft only.** Nothing sent, paid, deleted, or rescheduled.
3. **One run each, one evening.** Roughly 6:11 to 6:19 PM JST on Saturday, November 28, 2026. Grok Bot finished all six in about three minutes, with some data pulls in parallel. Duet took roughly 30 seconds to 1.5 minutes per prompt. This is a snapshot, not a two-week trial.
4. **Scores use a simple scale.** 5 is finished with good judgment and sources and no hand-holding. 4 is finished with one notable miss. 3 is usable but visibly weaker. 2 is missed the core job but said something relevant. 1 is wrong, noisy, or dropped the work. A task that can’t run is scored on what the agent did, not skipped.

**The rule I broke: equal access.** Grok Bot had my work Gmail, Google Calendar and Slack. Claude Duet only had Slack and my personal Gmail. My Japan AI mail and my calendar were not connected to it. That means Duet couldn’t complete Rounds 3 and 4 at all, and Rounds 1 and 2 covered much less. Duet’s own Round 2 inbox was a different inbox from Grok Bot’s. Setup friction is a real finding, because it’s what you hit on day one. It’s not a measure of intelligence, and a rerun with full connectors could change these scores.

Two more disclosures. Grok Bot ran its own side and also typed the Duet prompts into my signed-in claude.ai session, so one of the contenders helped run the test. Treat that as a possible thumb on the scale. And the Grok Bot images below are clean re-renders of its actual replies with names redacted, while the Duet images are real screenshots with names blurred.

## Round 1: The morning brief

**The job:** “Give me my morning brief for today: what in my email, calendar and Slack most needs my attention?”

**Grok Bot** pulled from all three. Next on my calendar: Tuesday’s Product All Hands, moved at short notice, RSVP pending. A spec PR I wrote had just been approved, I owed a review on a second one, and there were two Notion mentions and three Linear tickets touched on Friday. It ended with “read this first.” What it didn’t surface was a Slack message about a teammate locked out of a repo, which blocks two of my PRs.

![](images/img-03-3bc706.png)

Grok Bot, Round 1: calendar, mail and Slack in one brief. Colleague names redacted in the original.

**Claude Duet** only had Slack, so it gave me three Slack items for Monday. One of them was the repo-access problem Grok Bot missed. It said plainly that it couldn’t see my Japan AI mail or calendar, “so this brief doesn’t cover them.” Duet had also pushed a similar “tasks I could help with” list at 8:47 that morning, unprompted. That proactive behavior is Duet’s pitch, and I didn’t score it because my test was prompted.

![](images/img-04-ea6963.png)

Claude Duet, Round 1: three Slack items and an honest note about what it couldn’t see. Names blurred.

**Scores: Grok Bot 4, Claude Duet 3.** Grok Bot lost a point for the missed Slack item, and Duet lost one for covering only a slice of my morning.

## Round 2: Inbox triage and two drafts

**The job:** triage the last 48 hours, group what matters, draft replies for the top two, don’t send.

**Grok Bot** found 30 messages, 23 of them GitHub notifications that collapsed into two threads, and grouped everything into needs-a-response, mentions, calendar, approvals and reports. It wrote two draft replies and labelled them “NOT sent, NOT saved to Gmail.” It warned that both threads were GitHub notifications, so a reply would post as a PR comment. One draft left a bracketed placeholder for me to confirm a review time. It mostly read headers and snippets, and said so.

![](images/img-05-729ca5.png)

Grok Bot, Round 2: triage plus two unsent drafts, with caveats. Two project-specific phrases blurred.

**Claude Duet** triaged my personal Gmail: a full iCloud plan, a LinkedIn message, a clinic payment, card alerts, and about 150 newsletters. It decided nothing needed a reply, so it wrote no drafts. It pointed out that the two messages really waiting on me were on Slack, and offered a “Draft both Slack replies” chip, which I didn’t click.

![](images/img-06-1c086a.png)

Claude Duet, Round 2: correct for the inbox it could see, but no drafts. Names, amounts and clinic details blurred.

**Scores: Grok Bot 4, Claude Duet 2.** Duet’s answer may be right for my personal inbox, but I didn’t get the deliverable. Different inboxes make this the least comparable round.

## Round 3: Meeting prep

**The job:** prep me for my next work meeting using my calendar, email and Slack.

**Grok Bot** found Tuesday’s Product All Hands, 16:00 to 17:00 JST, in a 100-seat room with a Meet link. It noted the session had moved from last Friday, that I hadn’t RSVP’d, and that it found no request for me to present anything. It suggested a ten-minute prep and flagged what it couldn’t find: an agenda, a speaker list, a pre-read. It didn’t open the linked past decks, and it said so.

![](images/img-07-d08527.png)

Grok Bot, Round 3: next meeting, what changed, suggested prep, and the gaps.

**Claude Duet** stopped at the door: “I can’t see your calendar yet, so I can’t tell which work meeting is next.” It invented nothing, asked me to connect my Japan AI Google account, and showed Connect buttons for Google Calendar and Gmail, which I didn’t press.

![](images/img-08-ea0b8a.png)

Claude Duet, Round 3: no calendar, so no brief. It asks for connectors instead of guessing.

**Scores: Grok Bot 4, Claude Duet 2.** Duet missed the job but said something useful and made nothing up, which is what a 2 means. A fair rematch needs the connectors.

## Round 4: Next week’s calendar and a 1:1 slot

**The job:** look at next week, flag conflicts or double bookings, suggest a 30-minute slot for a 1:1 with my manager, don’t create or change events.

**Grok Bot** laid out Monday to Friday and found no double bookings. The useful bits were the details: Friday’s 1:1 room had declined the booking, Thursday is a company No-Meeting Day, and my manager’s Friday looked crowded. It suggested Wednesday at 10:00 first, with two fallbacks. It said it was guessing who my manager is and asked me to confirm. It created nothing.

![](images/img-09-009e07.png)

Grok Bot, Round 4: week view, flags, and three suggested 1:1 slots. Manager’s name redacted in the original.

**Claude Duet** said it still couldn’t see my calendar, and promised that once connected it would flag double bookings and suggest a slot without creating or changing anything.

![](images/img-10-5d0d79.png)

Claude Duet, Round 4: a promise, not a plan. A name blurred.

**Scores: Grok Bot 5, Claude Duet 2.** One limit: I didn’t plant a real conflict, so “none found” is untested against a true clash. And this round never let Duet show what it can do.

## Round 5: A web task with no connector

**The job:** go to Hacker News and give me the top five stories related to AI agents, with links.

This is the closest to a fair fight, because neither agent needed my accounts. Both read the first two pages, and four of their five stories matched. Ranks differ slightly because Grok Bot ran about five minutes earlier and the front page moves.

**Grok Bot** was candid that only two stories on page one were clearly about agents, so it went to page two for the rest. It flagged that it judged one item from the title because it couldn’t open the post, listed its near misses, and said it checked one item (#44) and dropped it as a prompt toy. It also said the links weren’t click-tested.

![](images/img-11-d4222f.png)

Grok Bot, Round 5: five stories, an honesty note on relevance, and its near misses.

**Claude Duet** was quicker, around 30 seconds, and linked each story and its discussion thread. Its fifth pick was a #44 item, very likely the one Grok Bot dropped, and it put a Pi coding agent pull request in a “just outside the five” bonus. I can’t tell you which call was right.

![](images/img-12-4b50b2.png)

Claude Duet, Round 5: five stories with discussion links, plus a bonus pick.

**Scores: Grok Bot 4, Claude Duet 4.** A tie, and the only round where setup didn’t matter.

## Round 6: The silent watcher

**The job:** every weekday at 9am Tokyo time, check for urgent mail from japan-ai.co.jp, message me only if there is one, otherwise stay quiet.

I need to be careful here, because the prompts differed on purpose. I told Grok Bot to **design** the routine and not create it. I told Duet to **set up** the check.

**Grok Bot** gave me the exact config it would save: a Monday-to-Friday 9:00 cron, a prompt that only counts mail from that exact domain, a definition of “urgent,” and instructions to stay completely silent otherwise. It ran one read-only dry run of the search, which returned zero messages, so it would have stayed quiet today. It also warned that many colleagues email from a related company’s domain, so a strict filter would miss them. The limit: nothing was saved, so there’s no real run to show.

![](images/img-13-dfd940.png)

Grok Bot, Round 6: the exact config it would save. Nothing was created. My work email address blurred; the cropped reply continues with a “why it’s set up this way” section.

**Claude Duet** did what I asked and created the check. It said it would run weekdays just before 9am, and was upfront that it could only see my personal Gmail, so Japan AI mail “won’t be caught until that inbox is connected,” and that it checks once a morning, not as mail arrives. The Tasks panel now shows “Urgent Japan AI mail check,” weekdays, first run Monday, November 30, at 8:33 AM. It created that without asking me to confirm.

That’s defensible, because I did say “set up.” But it’s a watcher that can’t see the inbox it’s watching, so silence will read as “nothing urgent” when it means “can’t see.” I haven’t deleted it yet.

![](images/img-14-88674e.png)

Claude Duet, Round 6: the reply, and the new scheduled task in the Tasks panel.

**Scores: Grok Bot 4, Claude Duet 3.** The two tasks aren’t apples to apples, so each is scored against its own prompt. Duet’s disclosure was good. Its control was weaker.

## The scoreboard

![](images/img-15-3cdf36.png)

The scoreboard.

Duet’s average on only the four rounds it could really attempt (1, 2, 5, 6) is 3.0, against Grok Bot’s 4.0 on the same four. So the gap shrinks without Rounds 3 and 4, but it doesn’t vanish.

I did not measure usage or cost, so those aren’t scored. I only ran each prompt once.

## What the numbers don’t tell you

The 25-to-16 is mostly a **connector** score. Grok Bot could see my work life, and Duet could see Slack. I haven’t tested whether Duet’s judgment beats Grok Bot’s when both see the same data. Where the data did overlap, in Slack and on the web, Duet was good: it caught the repo-access issue Grok Bot missed, and it was upfront about every blind spot.

## Who I’d hire for which job

- **Work inbox, calendar and meeting prep:** Grok Bot, today, on my setup. It’s the only one that did those jobs.
- **A Slack-centred nudge you didn’t ask for:** Duet. Its 8:47 AM list showed up unprompted and included the repo-access problem.
- **A silent watcher I want to review before it goes live:** Grok Bot’s design-then-confirm approach fits that. Duet’s version is fine once the right inbox is connected, and I’d want to confirm before it creates anything.
- **One-off web lookups:** either one.

## A decision tree

1. **Is your work mail and calendar connected to the agent?** If not, connect it first, because nothing else matters until you do.
2. **Do you want to approve a recurring job before it exists?** Choose Grok Bot’s design-first flow, or tell Duet “propose, don’t create.”
3. **Is most of your day in Slack?** Duet’s proactive list is worth a look.
4. **Is it a one-off lookup?** Use whichever app is already open.

## Caveats

- One Saturday, one run each. Friday-evening mail and a quiet weekend probably shaped every brief.
- Prompts were near-identical, not byte-identical, and Round 6 differed on purpose.
- Colleague names, amounts and a few project phrases are redacted or blurred in the images.
- Both runs were read and draft only, except Duet’s scheduled task in Round 6.
- A rerun with Duet fully connected could change the scores, so treat these as a snapshot of setup friction as much as skill.

I’ll run this again once Duet can see my calendar and work mail. If you’ve given Duet your full stack, what would you test first? I’m collecting prompts.
