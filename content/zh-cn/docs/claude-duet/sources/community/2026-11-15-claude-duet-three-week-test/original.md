来源：https://airegeneration.substack.com/p/always-on-agents-claude-duet-the
取文：2026-12-09，Substack API（api/v1/posts/<slug> 的 body_html 抽取，与页面正文逐段核对一致）

[Always-on agents] Claude Duet: the agent that’s got your back

On November 12, I had planned a Microsoft Teams meeting with a potential client, but when I tried to connect, I got an endless loading screen. Microsoft was dealing with [a global outage](https://www.aljazeera.com/news/2026/11/13/microsoft-hit-by-global-outages-what-happened-and-why) impacting Outlook and Teams in more than 70 countries.

That same day, interestingly, Anthropic started rolling out [Claude Meetings](https://claude.com/resources/articles/claude-meetings#:~:text=join%20your%20video%20calls%20as%20a%20visible%20participant), which lets Claude join a video call and work on documents and whiteboards during the conversation. Two days earlier, Anthropic had also announced [Claude Sheets and Claude Whiteboards](https://claude.com/resources/articles/sheets-whiteboards-data), taking a direct shot at the Microsoft Office suite.

The timing might be a coincidence, of course, but I find it interesting that, on the same day, we saw the incumbent go through a major disruption and the challenger start to reveal a whole new business suite.

In any case, I think that tools like **Claude Duet**, and similar AI agents, will undoubtedly be part of that new “business suite” (it’s already part of mine). Duet is Anthropic’s always-on agent. It’s a persistent agent that is available 24/7, that can work in the background even when the user is not connected, and that keeps track of long-running tasks. It [came out on October 21](https://claude.com/resources/articles/claude-duet) as a research preview (with a waitlist), with little press coverage, but I would argue that it’s a major event of the past few months.

My take after testing Duet for the past 3 weeks: **every AI company is looking for the right form factor to collaborate with always-on agents and to fully delegate work to AI, and Anthropic might have cracked it with Duet.**

Reading time: about 15 minutes.

(If you’re new to this series, [Part 1](https://airegeneration.substack.com/p/always-on-agents-part-1-a-guide-to) explains what always-on agents are, but you don’t need it to follow this article.)

## A quick tour of Claude Duet

Duet is a separate app from Claude. It’s available on iPhone, on Android, on the web at claude.ai/duet and in the Claude desktop app (the screenshots in this article come from the web version).

For now, Duet is a research preview, included in Anthropic’s individual paid plans (Pro, Max and Ultra) through a waitlist. Anthropic says it [plans to bring Duet to Team and Enterprise plans](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet#:~:text=It%20isn%27t%20available%20on%20Team%20or%20Enterprise%20plans%20yet%2C%20and%20we%20plan%20to%20bring%20it%20to%20those%20plans%20later.%20Access%20opens%20in%20waves%2C%20and%20features%20can%20change%20during%20the%20research%20preview.) later.

Duet uses your Claude account, so the memory, the skills and the connected apps you already have in Claude (email, calendar, Slack, and so on) are available from the first message, without any additional setup.

**The concept behind Duet is simple, but kind of genius.** Instead of adding a layer of complexity, Anthropic chose to create a separate app, with a clean interface, while leveraging your existing Claude context. Since it has access to everything that’s already connected to Claude, Duet knows enough about me and my work to be effective from day one.

This is also where the proactivity of those agents shines: Duet is able to suggest relevant new tasks, based on what it knows about me. I can then select the tasks that are helpful, and Duet works on them in the background, on its own computer in the cloud. It then reports back or asks me for direction in a panel dedicated to each task, where I can give feedback or mark the task as done.

The screenshot below shows what this looks like. My channels are on the left (1), the conversation with Duet is in the middle (2) and the Tasks panel is on the right (3).

[![](images/img-01-03222a.jpg)](https://substackcdn.com/image/fetch/$s_!BGRO!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8079239a-a8d0-4ef6-82d4-2e0e0fc8b7c9_3200x2214.png)

*Duet on the web (names blurred).*

When I ask Duet to do something, it creates a task, which is a new conversation thread. All these threads show up in the Tasks panel, sorted by status, so it’s easy to see what Duet has finished, what it’s still working on and where it’s waiting for my answer. The tasks I’ve parked for later are under “To do”, and further down, the panel lists the tasks of each channel.

Instead of creating several agents, as you would with Grok Bot (xAI’s always-on agent), you create **channels**, just like in Slack, for each project or area of work. Another unique feature of Duet is that outputs longer than a message come back as **artifacts** (documents, presentations, designs, dashboards or pages) that you can open, edit and comment on.

**Duet doesn’t just wait for me to ask, either.** Every morning, it sends a short brief on what matters across my tasks and connected apps, then it checks those apps again every few hours. When something new comes up (an email, a Slack message, a change on a website it monitors), Duet reacts and suggests new tasks.

In Part 2, I used the “human in the loop” image to [describe three ways](https://airegeneration.substack.com/p/always-on-agents-part-2-putting-always#:~:text=the%20agent%20does%20the%20work%20and%20you%20are%20only%20consulted%20at%20key%20moments) of working with an AI agent.

When I work in the loop, I do the work with the AI, step by step. This is how I use Claude Cowork, Anthropic’s desktop agent, which I covered [in a previous guide](https://airegeneration.substack.com/p/working-with-claude-part-3-claude). When I’m out of the loop, the agent works entirely on its own, and I only read its report afterwards.

Duet is made for what I call working **near the loop**. The agent does the work and comes back to me only at key moments, when it needs a decision or has a result to show.

For some tasks, Duet even works with humans out of the loop. Scheduled tasks, for instance, run on their own, and Duet simply notifies me when they are done.

The visual below illustrates some of my own tasks on these three levels.

[![](images/img-02-5cf71a.jpg)](https://substackcdn.com/image/fetch/$s_!w-Re!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F76a8dc7b-ccdd-4d8f-a542-8f2fbf9aa12b_3200x2222.png)

*Some of my tasks, placed by how involved I am. Duet covers the two outer rings.*

## What I love about Duet

Duet feels different from the other always-on agents I’ve tried. If I had to describe it in a few words, I would say tasteful, delightful, aware and capable. Here is what I like most about it:

- **It understands what matters.** Claude Opus 5.5 powers Duet, and it shows. I’ve been impressed by the relevance of what Duet flags and by the tasks it offers to take on. I keep thinking “yes, that makes sense”, which wasn’t the case with what previous AI tools suggested. At times, Duet even feels smarter than Opus 5.5 in the regular Claude app.
- **Short messages, on point.** Duet writes in a natural tone. It feels like talking to a smart, trustworthy peer. (The short messages are partly my doing, since I add “less is more” to my instructions.)
- **A minimalistic interface.** I find the app pleasant to use, almost “zen”. Duet has a browser, its own computer, connectors and skills, but most of these knobs are hidden from the main interface, which makes Duet more user-friendly and less “crowded” than Claude Cowork.
- **Nothing gets lost.** As we’ve [discussed before](https://airegeneration.substack.com/p/lets-talk-about-context-debt), human attention is now the bottleneck, as agents produce outputs faster than we can review them. Duet is the first interface that addresses this. It keeps finished tasks in a “Ready for review” list until I mark them as done, and it even reminds me of the tasks I haven’t reviewed yet.

[![](images/img-03-0c738f.jpg)](https://substackcdn.com/image/fetch/$s_!QT4c!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F5e8a0350-3111-44c9-bc13-459697891947_1630x2550.png)

*A morning brief from Duet, followed by tasks it suggests taking on (client names blurred).*

What feels qualitatively different from the other tools I use is Duet’s proactivity.

The first time I really noticed it, I was working on several tasks at the same time, in a few channels. In one of them, Duet told me that I had forgotten to add a participant to a meeting planned for the next day. I had no recollection of the client asking for this, and I hadn’t received any email about it. I thought “aha, it’s probably hallucinating”, and I ignored the message.

A few hours before the meeting, Duet insisted that I needed to invite this person, so I asked what its source was. It turned out that I had never opened a plain Gmail notification saying that the client had accepted my invitation. The client had added a note to that notification, asking me to add the person to the meeting.

Duet was right, and I had missed something. **It was the first time an AI agent had correctly identified a mistake of mine and let me know without me asking anything.** It has happened again a few times since, with some of my other activities.

That’s when it struck me that AI agents might soon be more reliable than humans in the workplace.

More than anything else, this is why Duet feels dependable, like a colleague who’s got your back.

## About 40 hours saved in three weeks

After applying to the waitlist on October 21, I got access to Duet the next day and I’ve used it almost every day since. After three weeks, I wanted to estimate how much time it helped me save, so I asked Duet:

*Estimate how much time you have made me save since I’ve started using Duet (22nd Oct). Be thorough.*

Duet went through everything we had done since the start, in every channel, and came back with this answer:

[![](images/img-04-b28248.png)](https://substackcdn.com/image/fetch/$s_!n56O!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F4176afe5-ff54-4c67-bd11-05f6fa393f23_2308x1752.png)

*Duet’s estimate of the time it saved me in three weeks (client names blurred).*

Duet also counted about 5 hours lost to rework, mainly slides that I rebuilt myself, and it gave no credit to several deliverables.

**In three weeks, Duet did roughly one week’s worth of work that I wouldn’t have had time to do otherwise.** Always-on agents are, de facto, extending the work week beyond the hours we work ourselves.

If you are already using Duet, or another always-on agent, you can try the same prompt.

## Getting started with Duet

This section is a walkthrough of my own setup, in six steps. If you don’t have access to Duet yet, you can read on to see what to expect (several of the tips also apply to Claude in general), or skip to [the drawbacks and my takeaways](https://airegeneration.substack.com/i/224950755/the-drawbacks-and-what-i-still-use-cowork-for) further down.

### 1. Get access

You need a Pro, Max or Ultra plan to join the waitlist, which you’ll find on [Duet’s page](https://claude.com/product/claude-duet). Officially, Duet is only available in the US for now. I’m based in France and somehow got access (I’m not complaining!). **So if you have a paid plan, I’d encourage you to join the waitlist, wherever you are located.**

On November 13, Karan Ahuja, who leads the Duet team, [said](https://x.com/ahuja_karan/status/2121332990836163033) that every US subscriber on the waitlist had been invited, and that more countries should follow “very soon”.

During the preview, Duet is included in these plans [at no extra cost](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet#:~:text=at%20no%20extra%20cost). (Anthropic hasn’t said whether this will still be the case afterwards.)

Duet does use the same usage limits as Claude, though. In my experience, Claude Opus 5.5 doesn’t consume that many tokens for most tasks, but Duet runs in the background several times a day, so it adds up. When you’ve reached 75% of your weekly limit, Duet will warn you.

One quick tip if you have a paid plan and access to Duet: check whether you’ve been given usage limit resets, in Claude, under Settings > Usage. During the preview, Anthropic adds free resets (three on Pro, one on Max and Ultra).

### 2. Connect the right tools

Until Duet, I had been unwilling to connect my Gmail and my calendar to AI, as I preferred to exercise caution regarding what I shared with those tools. But I’ve come to realize that **the usefulness of AI agents is proportional to the amount of context they have**. So I took a leap of faith and decided to connect Claude to my emails, hoping that this tradeoff of privacy for higher capabilities would prove worth it.

Note: Duet doesn’t have connectors of its own. It actually uses the connectors that are set up in Claude (on the web or in the desktop app), so that’s where you can add your accounts to Claude.

Duet can also search your past chats in Claude, as long as they are outside of projects, but it can’t see the files on your computer.

Duet is designed to ask before the most sensitive actions, such as sending a message or making a payment. For everything else, it works unattended and simply confirms when the task is done. This is why, when working near or out of the loop, it is even more important to read the task completion feedback carefully, to ensure Duet didn’t do anything wrong or unexpected.

I don’t expect everyone to be comfortable with this yet. Early adopters (like myself) will probably experiment with this quasi-autonomous (near/out of the loop) way of working first, and stress-test how reliable these agents are, before most people follow suit. In a way, this reminds me of the early days of the internet and e-commerce, when paying online with a credit card was seen as dangerous. It took years, and many safeguards, for it to become a safe and very common thing.

One more tip: you can ask Duet to use the Claude in Chrome extension when it needs to access websites where you are logged in (for instance X or LinkedIn). For this, you need your Chrome browser open and logged in.

### 3. Teach Duet how you work

Duet starts with what’s stored in Claude’s memory, but that’s rarely enough for it to know how you like to work and what a good result looks like for you.

Teaching it is what I call **“seeding”** or “priming” the agent, and I’d recommend taking 10 minutes to do it properly.

In practice, this means giving Duet a few reference documents that explain how to collaborate with you. The main brief I provide is a “How to work with me” document. You can complete it with a “Taste” document, and with a small library of examples that show what good outputs look like (from your previous work with AI).

**You don’t need to write these documents from scratch.** If you’ve used Claude Cowork or ChatGPT for a while, most of the material is already in your past conversations, especially the ones that led to results you were happy with. You can ask the tool to distill them, with a prompt like this one:

*Go through our past conversations and write a concise “How to work with me” brief for another AI agent. Cover how I like answers to be written, my typical feedback, what I correct most often, and a few examples of final results I approved. Quote my own feedback verbatim where you can, and don’t add preferences I haven’t expressed.*

Then read the brief, correct what doesn’t sound like you and share it with Duet.

### 4. Create channels, then delegate

Channels keep Duet organized as the amount of work grows. I created one for each area of work (projects, sales, content, admin, and so on) and I grouped them into three folders: ElevAI, Work and Personal.

What Duet has access to in each channel was not very intuitive to me at first. According to Anthropic, [channels share the same memory](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet#:~:text=they%20share%20the%20same%20memory), but each channel has its own conversation. So Duet doesn’t necessarily know, in one channel, what we’ve just discussed in another. This might change by the time Duet is available to everyone.

If you don’t know where to start, you can ask Duet. Since it already knows a lot about your work, **a good first message is to ask which tasks would be most useful to you**. Then choose a few, and let Duet work on them.

A great perk of working with Duet is that it handles the organization of tasks itself. It’s very smart when deciding whether to start a new task or to continue an existing one, which keeps everything tidy.

### 5. Use artifacts as living documents

Artifacts are, in my opinion, the most underrated part of the Claude ecosystem, and Anthropic keeps investing in them. With Duet, they go from static documents to **living documents** that the agent keeps up to date.

I use artifacts for everything now. My to-do list is an artifact, and so is the dashboard where I follow my open opportunities. A useful tip is to **pin your most important artifacts, then ask Duet to update every pinned artifact on a schedule** (every day or every week).

Giving feedback on an artifact is also much easier than before. In a document, we can now add comments line by line in editing mode, or switch to suggesting mode to collaborate on a text directly with Duet.

With dozens of artifacts, things can get a bit messy. The keyword search works well, but I’d recommend **a naming convention** too. I asked Duet to rename all my artifacts with one scheme (Domain · Kind · Subject). I’d also encourage you to review your artifacts periodically, and to archive the ones you don’t need.

[![](images/img-05-34adce.jpg)](https://substackcdn.com/image/fetch/$s_!OwhG!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F75b78d6a-a140-4464-8aec-c8cf829f599b_2306x2944.png)

*My artifacts after a few days, before the cleanup and the naming scheme (some names blurred).*

### 6. Review everything once a week

What I like about Duet is that nothing disappears, since a finished task stays in the list until I mark it as done. The downside is that the tasks waiting for a review accumulate over time.

This is why I recommend **a weekly review of all open tasks and artifacts**. My main advice would be to archive aggressively anything you probably won’t need anymore, to keep Duet clean and legible.

I start my review with a prompt like this one:

*Let’s do the weekly review of all my open tasks, channel by channel. For each task, tell me in one line what was done and what you still need from me, starting with the most urgent and important ones. I’ll tell you which tasks to close, which ones need more work or more context, and which ones to park for later. Don’t close or archive anything until I confirm.*

After my last review, Duet closed 17 tasks and updated the others. These reviews also help Duet understand over time how I work, and what my constraints and preferences are.

If you get into the habit of closing tasks once they’re done, and make proper use of channels, you’ll end up with a workspace that’s way less cluttered than Claude Cowork.

## The drawbacks, and what I still use Cowork for

As mentioned above, there is a price to pay for all those amazing capabilities, which is **privacy**. The main reason Duet is so useful is that it has access to my tools and my documents.

This is not ideal, and not my comfort zone, as I like to be conservative in what I give AI access to. I generally follow the principle of “least privilege”, which means giving only the permissions that are absolutely necessary, and nothing more. This matters even more after [the recent cybersecurity news](https://airegeneration.substack.com/p/black-october-the-security-basics). My advice would be to connect only the accounts Duet needs for the work you delegate, and to remove a connector if you don’t plan to use it again.

Another drawback, and a big limitation, is **access to local context**. Duet runs fully in the cloud, which is an advantage (it works around the clock) and an inconvenience, because it doesn’t have access to the files on my computer, or to my local conversations in Claude Cowork and Claude Code.

I tried to set up a workaround, where Duet exchanges notes with my local setup through a Google Drive folder that a scheduled Cowork task updates every day. It’s kind of a hack, but it’s the best way I’ve found for now. The Duet team [has also announced](https://x.com/davidsuttonca/status/2118785613436698719) that Duet now works with Claude Code sessions, including the ones running on your computer. I still need to test it, but this might be a better workaround.

The third drawback is the **lack of fine control** over how the work gets done. Duet is better suited to delegation than to close collaboration. When a piece of work needs precise tuning and many rounds of feedback, I still prefer Claude Cowork, which lets me choose the model, the effort level, the skills and the connectors. The slides Duet made for me, for instance, weren’t at the level of what Cowork produces, and Duet’s simplified interface makes it hard to know why I got a subpar result.

This is why I now use both tools. Duet handles the everyday work that can be fully delegated, where its memory, its multitasking and its sense of priorities help the most. I keep Cowork for the work where I want more control, such as highly creative tasks.

Finally, Duet is still in testing. It has a few quirks, which I’d expect to be ironed out by the time it’s generally available.

## A glimpse of the next generation of AI agents for work

I think Duet also shows where Anthropic is heading. Its IPO filing has a section called [“Claude as a Virtual Collaborator”](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/anthropicpbc-sx1.htm#:~:text=Claude%20as%20a%20Virtual%20Collaborator). Duet isn’t explicitly mentioned in the filing, so I’m reading between the lines, but the goal seems to be to create **virtual employees that can join the workforce**, probably as soon as early 2027.

Duet doesn’t replace Claude Code or Claude Cowork (it reuses what is already set up in Claude). I see it as a first glimpse of the interface we’ll use to work with such virtual collaborators.

We’ve seen this kind of shift before, with software development. In November 2025 (yes, only one year ago), AI coding agents such as Claude Code started to actually work. **One year later, with Duet, I have the feeling that “AI coworkers” are really starting to work too.**

For now, Duet is only available as a personal agent. With its channels, Duet already looks a bit like a **Slack for human-AI team collaboration**, so I wouldn’t be surprised if Anthropic intended to make it “multiplayer”. I suspect that the next phase is fleets of agents working with us in the same interface. And Claude Artifacts and Whiteboards definitely show what this interface could look like.

As for me, after three weeks, I could see Duet becoming one of my main work tools.
