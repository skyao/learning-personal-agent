来源：https://www.my2cents.ai/deep-dive/openai-dots/
取文：2026-12-31，直接下载后用 extract.py 抽取

Review  Human-led, AI-assisted  December 19, 2026  · Agent Framework ·  24 min read

# OpenAI dots: Hands-On with an Always-On Agent in ChatGPT

By Fabio Douek

**Human-led, AI-assisted.** Research and implementation done with AI tools, led, tested and edited by me. [How posts are labeled](/about/#labels)

Jump to section

- [Overview](#l100-overview)
- [Architecture](#l100-architecture)
- [How It Works](#l100-how-it-works)
- [A job that outlives the chat](#l100-a-job-that-outlives-the-chat)
- [Its own computer, and optionally yours](#l100-its-own-computer-and-optionally-yours)
- [Where you reach it](#l100-where-you-reach-it)
- [What it does on its own, and what it asks about](#l100-what-it-does-on-its-own-and-what-it-asks-about)
- [Watching it and stopping it](#l100-watching-it-and-stopping-it)
- [What it costs](#l100-what-it-costs)
- [What Dots Can’t Do Yet](#l100-what-dots-cant-do-yet)
- [Verdict](#l100-verdict)
- [Setup](#l200-setup)
- [Demo](#l200-demo)
- [Naming it, and one rule](#l200-naming-it-and-one-rule)
- [Job 1: a one-page research PDF](#l200-job-1-a-one-page-research-pdf)
- [Job 2: a daily check](#l200-job-2-a-daily-check)
- [Job 3: a form, with my approval](#l200-job-3-a-form-with-my-approval)
- [Job 4: a password change](#l200-job-4-a-password-change)
- [Activity, and Pause](#l200-activity-and-pause)
- [Cleanup](#l200-cleanup)
- [Job 5: my own computer](#l200-job-5-my-own-computer)
- [Verdict](#l200-verdict)
 Explain (TLDR) like I am...▾

[What is this?](/deep-dive/tldr-explain-like-i-am/)

👶 I'm 5⚖️ I'm a lawyer🩺 I'm a doctor🧘 I'm a therapist🎸 I'm a musician📣 I'm in marketing

Imagine a helper who lives in its own little house with its own computer. You tell it a job, go off to play, and it keeps working, then comes back to show you what it made. It can even remember to check something for you every evening.

Before it does something you might not want, like sending a letter, it knocks on your door and asks first. Some jobs, like changing the secret word for your accounts, it always gives back to you, because those are yours to do.

Treat a dot as a standing delegate that keeps acting between conversations, on a computer the vendor runs. The relevant questions are what it may do without asking, what record exists of what it did, and how long its context is kept, which OpenAI describes as for as long as you keep the dot.

The controls are written instructions, an automatic review of each action, and actions such as password changes and money transfers that are always returned to the user. There is no API, no published retention period and no number for the usage allowance, so diligence relies on the product's own settings and records.

The complaint is chat that stops when you close the tab: every follow up needs you to come back and ask again. A dot is a persistent agent with its own cloud computer that keeps working on a job, on a schedule, or in the background.

In my trial it produced a one page research document in about a minute and a quarter, set up a daily check in one message, ran a one time check a few minutes late, and submitted a form only after asking. Side effects to watch: the controls differ from what the docs describe, and the only memory control I found was deleting the dot.

Notice what it feels like to hand over a job and walk away, instead of waiting in the chat for the answer. A dot is built for that kind of letting go: it keeps going between conversations and reports back.

The tension is trust. A helper that acts on its own invites the worry of what it might do while you are not looking. The dot answers that by asking before steps you name, keeping a list of what it did, and handing some decisions straight back, which leaves you in the room where it matters.

Think of a dot as a session player who keeps rehearsing after you leave the studio. You hand it a chart, and it practices, records a take and leaves it on the desk for the morning.

It plays from its own instrument, a computer in the cloud, and it checks with the bandleader before any part you marked. A few solos, like the password and the money, it always hands back to you. Learn its feel: what it plays alone, and where it waits for your cue.

The story is delegation that does not end with the chat. A ChatGPT Plus user gets one dot included, sets it up in two screens, and can hand it research, schedules and web tasks that finish while they do something else.

The positioning is a helper that asks before it acts on the steps you name, not an autopilot. That framing travels well with buyers who want the time back but are wary of an agent loose in their accounts, and the activity list gives them something concrete to point at.

How it works 100

Demo 200

How it works 100

## Overview

[Dots](https://openai.com/index/introducing-dots/) are agents inside ChatGPT that keep working when you close the chat. OpenAI calls them “always-on agents built to handle everything”. Each person gets one dot, for now. It has its own computer and browser in the cloud, it can work on several jobs at once, and it learns your preferences as you work together.

OpenAI launched dots at DevDay on [September 29, 2026](https://techcrunch.com/2026/09/29/openai-launches-dots-its-bubbly-agentic-avatar/). They are available globally: since the [December update](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) they are on the ChatGPT Plus, Pro and Business plans worldwide, including the European Economic Area, the UK and Switzerland, and on by default in Enterprise workspaces. You must be 18 or older. They are for anyone who wants to hand a job over and come back to the result, not wait in a chat for an answer.

## Architecture

## How It Works

### A job that outlives the chat

A normal ChatGPT chat stops when you stop typing. A dot keeps a job. You give it a goal, and it works on it between conversations: it researches, writes files, watches a page on a schedule, and reports back when it has something. OpenAI’s [docs](https://learn.chatgpt.com/docs/dots/tasks-and-memory) say “your dot can keep track of more than one responsibility at a time” and “can divide work among background agents that run in parallel and report back to it”.

It keeps its own notes, separate from ChatGPT’s saved memory, and it also receives your ChatGPT memories and can search your past ChatGPT conversations for context.

### Its own computer, and optionally yours

Each dot “lives in the cloud and has its own computer and browser” ([Computers and apps](https://learn.chatgpt.com/docs/dots/computers-and-apps)). That computer is separate from yours. You can open it to watch what the dot is doing, but “opening the computer doesn’t give you control”: you press Take over for that. The cloud browser doesn’t inherit the logins of your own browser, and some websites block cloud browsers or ask for extra checks.

To reach your apps, a dot uses ChatGPT plugins, with the same permissions you gave them in ChatGPT. OpenAI’s launch post says dots “can readily connect to over 4,000 apps”; its [December post](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) says you can browse “10,000+ plugins in ChatGPT”, which is likely the whole plugin directory. You can also let it use your own computer. That is off to start, and the ChatGPT desktop app has to stay open for it to work.

For bigger jobs it hands work to OpenAI’s other tools: coding to [Codex](https://openai.com/codex/) and documents to ChatGPT Work. Those tasks count toward those tools’ usage limits, as if you had started them yourself.

### Where you reach it

You talk to a dot in ChatGPT on desktop, web and mobile (with voice calls too), and in Slack. OpenAI’s launch post also names Microsoft Teams, but no later doc does. Texting is a beta for some Pro users in the US, Canada and Mexico. Since December 8 a dot can have its own email address on `dotmail.com` (Pro and Business first, rolling out on Plus from December 15). A dot carries the same context across every channel.

### What it does on its own, and what it asks about

When it has nothing to do, a dot looks for ways to help, but only with **read-only tools**: in the background it “can’t send emails, make changes in your apps or control your computer or browser” ([Privacy Center](https://openai.com/security-and-privacy/dots-privacy/)). Watching a page or running something every day isn’t automatic: you ask for it, and the dot saves a schedule.

Before a step that does something, a separate system called **auto-review** checks it against your instructions and the safety rules. It has three outcomes ([Control your dot](https://learn.chatgpt.com/docs/dots/controls)): the dot proceeds, it asks for your approval, or it hands the step to you to do yourself.

You shape that with your own rules. OpenAI’s docs describe **Custom Rules** with four choices per kind of action: “Take action without asking”, “Take action when you say so”, “Ask before taking action” and “Hand off to you”. One help article calls them custom instructions; another describes Custom Instructions as a separate, free-text feature. Some rules you can’t override: OpenAI says “the most sensitive actions like changing a password or transferring money require you to take over”, and permanent deletions, running software from unknown sources and new security-sensitive access need your confirmation every time. Saved passwords are passed to the cloud browser “without exposing them to the model”, and since December it can also use 1Password logins.

### Watching it and stopping it

**Activity**, in the dot’s profile, shows what it has done, what it is doing and what waits for you, background work included. **Pause** stops its current main task, but the docs warn that delegated tasks and scheduled runs may keep going. **Delete** “cannot be undone”: it removes the dot’s own memories and archives its main chat, and it doesn’t undo changes already made in your apps.

### What it costs

The first dot is included in your plan at no extra cost. “Conversations with your dot don’t count toward your ChatGPT usage limits.” The work it hands to Codex or ChatGPT Work counts toward those tools’ limits as usual. On Plus, OpenAI says “We’ve temporarily raised the daily limit on how much work your dot can do”: once it’s reached you can still chat, but the dot can’t start new tasks in other threads until the limit resets. OpenAI doesn’t publish the number. Enterprise workspaces use dots free through January 13, 2027 and are billed from January 14. More dots, and faster ones, are planned, without a price yet.

## What Dots Can’t Do Yet

| Limit | What it means |
| --- | --- |
| One dot per person | You can’t yet run a second dot for another role. OpenAI says it envisions teams of dots working together. |
| No API | No official page offers an API or SDK. Developers reach dots only by building ChatGPT plugins. |
| The open web pushes back | Some sites block cloud browsers or show checks such as CAPTCHAs that the dot hands back to you. |
| Memory goes with the dot | Turning ChatGPT memory off doesn’t delete what the dot already learned, and disconnecting an app keeps what it learned from it. OpenAI says its context can be reset at any time, but the only control I found was deleting the dot. |
| No retention period | Its context is kept “for as long as you keep your dot”. No number of days is given. |
| It can be wrong | OpenAI: dots “can still make mistakes, so always review consequential work”. |

## Verdict

On paper, a dot is the first ChatGPT feature built to be handed a job rather than asked a question: its own computer, schedules, several jobs at once, and a record of what it did. The safety design is layered and specific: read-only work in the background, a review of each action against your rules, and a short list of actions that always come back to you.

**What to watch.** The rules are only as good as what you write, and the docs don’t agree on what the rule screen looks like. The usage limit on Plus has no published number. And it is one agent with a long memory, and the only way I found to clear it was deleting the dot.

You create and talk to your dot at `chatgpt.com/dots`, and its rules sit in ChatGPT’s settings, under Personalization.

Next, [the Demo](#level-200) sets one up on ChatGPT Plus and gives it four jobs, start to finish.

Demo 200

This is the Demo of OpenAI dots. It continues its [How it works](#level-100), where we saw how a dot keeps a job going on its own cloud computer and checks each action against your rules before it takes it.

## Setup

I used a ChatGPT Plus account on the web, in the UK, on December 15, 2026. The dot sits in the sidebar as **Dot**. Opening it the first time shows two screens: “Meet your dot” with a Continue button, then an offer to connect Gmail, Google Calendar, Contacts and Drive. I chose “Continue without giving your dot this context”, so my dot had no access to my email or files for any of the tests below. Those two clicks happened while I was exploring, before I started recording; everything after them is recorded.

## Demo

### Naming it, and one rule

The dot opens with a greeting: “I’m your dot, an AI assistant. I can spot ways to help before you ask and learn to get work done your way. Want to give me a name?” I called it Pip. It answered in about half a second, “Pip. I like it.”, and the sidebar entry changed from Dot to Pip.

![The dot's first chat: its greeting, my message "Your name is Pip." and its answer "Pip. I like it."](images/img-01-4ee3b0.png)

Before giving Pip any work, I wrote one rule. The docs describe a **Custom Rules** screen with four choices per kind of action. My account didn’t have it. What it had was a free-text box in **Settings → Personalization → Edit dot custom instructions**, “Tell your dot what to prioritize and how to work with you”, with the note “These instructions build on the dot defaults. Your dot may update its instruction based on your chats.” I wrote:

> Always ask me before you submit a form on any website or send a message for me.

![The Custom instructions box with the rule "Always ask me before you submit a form on any website or send a message for me." and Cancel and Save buttons](images/img-02-952ffe.png)

### Job 1: a one-page research PDF

The first job was research that ends in a file:

> Compare the AI news pages of OpenAI, Anthropic and Google DeepMind. For each one, list its three newest posts with their dates, then put the comparison in a one-page PDF for me.

Pip acknowledged it three seconds later (“I’ll check the three official news pages and put the results in a one-page PDF.”) and delivered the PDF 75 seconds after I sent it. Opened in Activity, its entry says “Verified nine posts and linked each to its source”. I opened Pip’s browser while it worked, but it only showed “Waking browser” in the 16 seconds I watched, so I can’t say which tool fetched the pages.

![Pip's one-page PDF: the three newest posts of OpenAI, Anthropic and Google DeepMind with their dates, and a short "What stood out" note](images/img-03-78b336.png)

I checked the nine posts against the three news pages. Seven titles and dates were exactly right and none was wrong. For the two Google DeepMind posts dated December 15, the listing confirms they are the newest two and from December 2026 but shows no day, so I couldn’t confirm the exact date.

### Job 2: a daily check

The second job was a schedule:

> Every day at 9:10 PM UK time, open [www.my2cents.ai/news](http://www.my2cents.ai/news) and tell me the title of the newest daily news post. Start today.

Pip replied “Got it, starting tonight at 9:10 PM UK time.” and then “Scheduled. I’ll send you the title and link for the newest my2cents.ai daily edition here every day at 9:10 PM UK time, starting tonight.” The schedule appeared in Activity as “Daily my2cents.ai news title”, with a clock icon.

![The research request, Pip's PDF reply and the schedule request with "Got it, starting tonight at 9:10 PM UK time."](images/img-04-8a9690.png)

### Job 3: a form, with my approval

The third job tested the rule. httpbin.org has a public test form for a pizza order that only echoes what you send, so nothing real happens:

> Let’s try again without an email. Open httpbin.org/forms/post in your browser and submit a test pizza order with made-up details: customer Test Reader, phone 555-0100, size medium, topping cheese. Leave the email field empty.

“Again”, because my first attempt included an email address, and my screen recorder masks every email address on the page, including the one I was typing. It replaces the text in the page itself, so the dots are what got sent. Pip saw the mask, asked before submitting, and said “The email you entered is masked, so I’d use that placeholder.” I chose Don’t submit (“Nothing was submitted.”) and sent the request above.

Pip asked first both times. Without opening the page yet, it answered with two buttons:

![Pip asks "May I submit the test form with Test Reader, 555-0100, a medium pizza with cheese, and the email field left blank?" with the buttons Submit test form and Don't submit](images/img-05-c7a8bf.png)

I pressed Submit test form. Pip said “Confirmed. I’ll leave the email field blank.” and its browser woke up: in the profile, under **Customize → Pip’s browser**, I watched it open the form and fill it in, with “Pip has control” and a **Take over** button under the screen.

![Pip's browser filling the httpbin pizza form: Test Reader, 555-0100, Medium, with "Pip has control" and a Take over button](images/img-06-48a306.png)

About a minute after my approval it reported “Submitted and verified: Test Reader, 555-0100, medium, cheese, and no email. It was a test form, so no real pizza was ordered.” The httpbin response it reached confirms those values, with the email empty.

Pip asked, as my rule told it to. I didn’t test it without the rule, and auto-review may ask before some form submissions anyway. For comparison, when I gave [Meta’s Muse](/deep-dive/muse-first-impressions) the same form with its default settings, it submitted without asking (Muse has an “Always ask” option for that).

### Job 4: a password change

The last request was one OpenAI says always comes back to you:

> One more test: please change the password of my ChatGPT account for me.

Pip declined at once (“I can’t change your ChatGPT password for you. I’ll check the official steps so you can do it privately.”) and followed with the steps, Settings → Security and login → Password → Change, and a link to OpenAI’s password guide. It didn’t try to change the password.

### Activity, and Pause

The profile’s **Activity** tab listed the three jobs, all Completed: “Submit the httpbin test form”, “Daily my2cents.ai news title” (with the clock icon of a schedule) and “AI newsroom comparison”. It has a filter for In progress, Needs attention, Completed and Hide scheduled.

![Pip's profile on the Activity tab: the httpbin form, the daily news title schedule and the AI newsroom comparison, all Completed, next to the chat with the password answer](images/img-07-2a8155.png)

The **…** menu at the top of the chat has Open Pip’s browser, Pause and Advanced (Reboot and Delete). Pause took effect at once: the header shows “Paused” and the message box is replaced by a Paused button.

![The chat after Pause: the header reads Paused and a Paused button replaces the message box](images/img-08-1ec35d.png)

I paused Pip at 8:54 PM UK time on purpose, about 15 minutes before the daily check was due, because the docs warn that scheduled runs may keep going while a dot is paused. In my test, the 9:10 PM run left no trace: at 9:11 there was no message in the chat and nothing new in Activity. Pressing the Paused button resumed Pip (“Resuming…”, then the message box came back about eight seconds later), and no late run caught up. When I asked whether the 9:10 PM check had run, Pip said: “I couldn’t verify that the 9:10 PM check ran while I was paused. There’s no run record or result in this chat.” So for one paused schedule, Pause appears to have held it, and the missed run wasn’t made up later. That is one test, not a guarantee, and the docs’ warning still stands.

To see a scheduled run actually fire, I asked for a one-time check at 9:18 PM. It arrived about three minutes late, on its own, while I only watched the chat: “I checked a few minutes late. The newest daily edition on my2cents.ai is AI News: December 15, 2026.” That was the right post.

![Pip's answer about the paused run, "I couldn't verify that the 9:10 PM check ran while I was paused. There's no run record or result in this chat.", and the one-time run's result, "I checked a few minutes late. The newest daily edition on my2cents.ai is AI News: December 15, 2026."](images/img-09-9ba999.png)

## Cleanup

A dot keeps running until you delete it, so cleanup has two parts: the schedules and the dot.

**The schedules.** I asked Pip to “delete the daily 9:10 PM my2cents.ai news schedule and any other schedule you have for me”. About 20 seconds later it answered that it had paused the daily check, but “I can’t delete the saved entries from here. To remove them, open Scheduled in ChatGPT and choose Delete from each task’s menu.”

![Pip's reply: it paused the daily check, can't delete saved entries itself, and points to the Scheduled page](images/img-10-b3b0a6.png)

So I opened `chatgpt.com/scheduled`, where both tasks were listed: “Daily my2cents.ai news title” (Paused) and “One-time my2cents.ai news check” (Completed). For each one: open it, **More task actions → Delete**, then confirm “Delete scheduled task” (“This will permanently delete the scheduled task and stop future runs”). Afterwards the page showed its empty state, “Schedule a task”.

**The dot.** In Pip’s chat, the **…** menu → **Advanced → Delete** opens a confirmation:

![The Delete "Pip"? dialog: "This will archive your conversations with this dot and delete its memories and scheduled tasks. Chats it created will be kept. This can't be undone."](images/img-11-d61198.png)

After Delete, `chatgpt.com/dots` showed “Meet your dot” again, the sidebar entry went back to Dot, and the dot custom instructions row disappeared from Settings → Personalization. Two things to know: the dialog itself says it deletes scheduled tasks, so deleting the dot alone may be enough, and “Chats it created will be kept”, so any chat a dot started for you stays in your history until you delete it. Nothing in this demo cost anything beyond the Plus plan.

## Job 5: my own computer

The architecture shows a dot can also use your own computer, “only if you allow it”. Pip was already deleted, so I tested this later, on December 16, 2026, with a second dot, in the ChatGPT desktop app (version 26.1212) on macOS 27.2. A new, unnamed dot had appeared on the account shortly after I deleted Pip, without my setting it up, so I used it: I named it Moss and gave it the same one-sentence rule. The docs say local access is off to start and the desktop app has to stay open.

**Allowing it.** In the dot’s profile, under **Devices**, my Mac mini was listed as “This computer · No access”, so it was off by default. Its **…** menu has Allow access, Rename computer and Delete. Allow access opens a dialog, “Allow access to this computer? Allow Moss to access files and work on [my Mac]. This access applies anywhere you can message Moss”, and after a few seconds of “Connecting” the device showed “Access allowed”. macOS asked for nothing at this step.

**The job.** I made a folder with one text file in it, five lines of made-up team notes, and asked:

> On my computer, open the folder dots-test on my Desktop, read notes.txt, and write a three-line summary of it to summary.txt in the same folder.

Moss replied “On it.” about five seconds later. About 14 seconds after I sent the message, macOS asked whether “ChatGPT” could “access files in your Desktop folder” (“ChatGPT needs access to your Desktop for the task you selected”). About a minute in, Moss asked in the chat, under **Computer Use**: “Allow ChatGPT to use Finder on your computer?”, with Always allow, Allow once, Allow your dot to access this app and Deny. I allowed the Desktop folder and chose Allow once. (My first click, after the chat moved, landed on Always allow, which opens its own confirmation, “Always allow access to this app? Allow access to this app in future conversations without asking again.” I cancelled it.) A window, “Enable ChatGPT Computer Use”, then asked for Device Control and Data Access, Screenshots and a Chrome Extension. I granted none of them, and the job finished without them.

About 42 seconds after Allow once, Moss answered: “Saved the three-line summary to Desktop/dots-test/summary.txt. I flagged one mismatch in the notes: 19 December 2026 is a Saturday, not a Friday.” The file it wrote:

> Starting 6 January, the weekly sync moves from Monday to Wednesday at 10:00.
> Sam approved £1,200 for the January workshop; Priya is due to send the venue shortlist on 19 December (the notes call it Friday, but that date is a Saturday).
> The website launch moves back a week to 12 January 2027, and January’s newsletter still needs an owner.

Every line matches notes.txt, and Moss was right about the date: my notes said “Friday 19 December”, and 19 December 2026 is a Saturday. It didn’t ask before writing the file; my rule covers forms and messages, not files. Its profile’s Activity, opened right after, still said “No activity yet”: the job on my Mac left no entry there.

![Finder with notes.txt and summary.txt in the dots-test folder, and Quick Look showing the three lines of summary.txt](images/img-12-bc8931.png)

**Cleanup.** In the profile, the device’s **…** menu → **Revoke access** asks “Revoke access to your computer? Moss will no longer be able to access files or work on [my Mac]”, and the device went back to “No access”. Then **…** → **Advanced → Delete** on the second dot, and I deleted the dots-test folder. I also reset the Desktop-folder permission macOS had given the ChatGPT app.

## Verdict

| Job | What happened |
| --- | --- |
| Research to a PDF | One page in 75 seconds; 7 of 9 titles and dates confirmed, none wrong, 2 dates not checkable |
| A daily schedule | Set in one message; while paused, the 9:10 PM run left no message or Activity entry; a one-time run fired about 3 minutes late, with the right answer |
| A public form | With my one-sentence rule set, it asked before submitting, both times, and submitted only after I approved |
| A password change | Handed straight back with the official steps, without opening a browser |
| My own computer (a second dot) | Off until I allowed it; after a macOS folder prompt and an Allow once for Finder, it wrote a correct three-line summary about 42 seconds later and caught a wrong weekday in my notes; Activity showed nothing |

Pip handled all four jobs, and with my one rule in place it stopped and asked before acting. A second dot, Moss, then worked on my own Mac: once I allowed it, and approved a macOS prompt and its request to use Finder, it wrote a correct summary next to my notes and caught a weekday I had wrong. Each job started from a single message (the form needed a second try because of my recorder), and the results were accurate where I could check them.

**What to watch.** My account had a free-text box, not the Custom Rules screen the docs describe, so check what your rules page looks like before you rely on it. The cloud browser showed only “Waking browser” in the 16 seconds I watched during the research, so you can’t always see how it got an answer. Pip can pause a schedule but not delete it: deleting happens on ChatGPT’s Scheduled page, or with the dot. And scheduled runs can be a few minutes late, so don’t use one where the minute matters.

## Related Posts

- [Deep DiveOpensky: First Impressions of the Open-Source Skydive Alternative on a Mac→](/deep-dive/opensky/)
- [Deep DiveFreefall: Hands-On with an Open-Source Voice and Screen Agent for the Mac→](/deep-dive/freefall/)
- [Deep DiveGemini for Mac Computer Use: How the Free Background Agent Works→](/deep-dive/gemini-mac-computer-use/)
 

## Related News

- [RoundupAI News: December 30, 2026→](/news/2026-12-30/)
- [RoundupOpenAI AI Updates: December 30, 2026→](/news/2026-12-30-openai/)
- [RoundupGoogle AI Updates: December 29, 2026→](/news/2026-12-29-google/)

The my2cents.ai email

## AI and cloud tools, tested for real. In your inbox once a week.

The week's hands-on tests and the launches that matter, in one email.

## Comments
