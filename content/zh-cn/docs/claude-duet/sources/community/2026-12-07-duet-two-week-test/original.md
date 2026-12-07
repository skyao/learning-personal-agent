来源：https://medium.com/@shaneduan/two-weeks-running-an-ai-staff-with-claude-duet-857fe49d4f7d
取文：2026-12-07，Medium 原站返回 403，取自作者 Medium RSS（https://medium.com/feed/@shaneduan）的 content:encoded 全文，并与浏览器读取的正文逐段核对一致

# Two Weeks Running an AI Staff with Claude Duet

When I got the invitation from Anthropic to join the Claude Duet beta, I jumped in with both my personal and work accounts. I have read about the glory and horror stories with OpenClaw, ChatGPT Dot, and Grok bot. I have been extremely skeptical about Meta Muse for multiple reasons. But the change with AI is real. So if I am going to dip my toes in the water, what is the best tool other than the one from Anthropic, whose Claude products have impressed me with their quality?

Onboarding was smooth as expected from Claude but it quickly went into a mess. Duet scanned my email and concluded that there were about 5 things I needed to work on. None of them mattered that much in my life, but it started setting the deadline and reminder for me nevertheless. The notifications are all over the place. It will notify me that it is “working on my request”, only later tell me that I need to look up on this or that place to download information to it, which is something that I was expecting it to be able to take care of. The thread management is also messy, such that you can have one channel talking about 8 different things at the same time with no easy way to figure out what is what. To add insult to injury, it sometimes uses words or expressions that I am not familiar with, so I had to ask for clarifications. I liked the learning but it just adds more mental load while trying to follow all these threads in the channel.

Through trial and error, I set up a structure that cut the noise. In Duet, a channel is a chat I can keep coming back to. I turned my “Everything” channel into my chief of staff, the one agent that coordinates all the others. Three rules did most of the work: agents send notes to each other directly, the chief of staff decides what actually needs me, and dense work goes to Claude Code.

![](images/img-01-2c0c4a.jpg)

Slowly, it starts paying off and I have been enjoying the new way of managing my tasks.

First of all, the reminders and scheduled check-ins worked really well. Duet runs on the cloud and monitors incoming messages on my behalf. Following my priority, it lets me know when an email needs my attention or action, and quietly takes notes for the other agents it manages. I also felt comfortable sharing some medium and low priority projects for it to be aware of. Once in a while, I’d check with it to get an overview on all the things in play in priority groups.

Once I figured out how to have different sessions talk to each other directly, with me in the loop, everything clicked.

Here is an example. In the middle of a Claude Code session, I noticed something worth putting in this post. I told the coding agent to send it to my blog worker. It sent the note with its context, and we kept going on with the task at hand. I never opened the blog channel or lost my momentum.

When an agent on a session thinks it needs my attention, it reaches out to let the chief of staff know, and the chief of staff will decide which ones I need to see. This has reduced a lot of noise from the past when all the sessions are pinging me all the time. When I had an instruction with an agent on how it should have done better, I asked it to confirm and have a discussion with the chief of staff on the rule updates. The chief of staff will then confirm the conclusion with me, and upon my approval, share the updates to all the agents. I ended up taking quite a few things out of Claude’s memory and putting them into the rules file used by the chief of staff, and my agents consistently learned to work with me smoothly.

And there are still some ugly spots that make it less productive. Duet gets confused more easily than Cowork or Code. Once, right after I’d spent a day working with one of my agents, it reminded me that the same agent was ready to work with me. With Claude Cowork or Code, I have established a way to allow it to effectively explain its logic when things don’t look right, and more often these days, that helps me figure out why I got confused. This turned out to be another lesson in communication, a journey I’ve been on with Gen AI for the last three years. Duet seems to be too agreeable, such that when you are in a fast-moving session, it quickly gives up instead of responding with concrete evidence it sees somewhere in the context. I am moving high-density sessions back to Claude Code these days because it has a direct connection to Duet and can handle tasks a lot better.

The threads and notifications are managed and still produce noise on a daily basis. I just have to learn to ignore them.

Tips:

* Really keep an eye on the threads in a Duet channel, and be proactive in using tasks, new channels, and Code sessions to break off the thread to a dedicated place.
* Set up a rule to decide where an FYI notification is to be surfaced: the sub-session, the main session, or the chief of staff.
* Consolidate all reminders and check-ins to be through a main agent, in my case the chief of staff. Provide priority updates to it.
* Turn on Remote control in the Claude Code session and onboard it with the chief of staff.

After two weeks, I am keeping the chief of staff for reminders and triage, and moving dense work back to Claude Code. I still double-check its work when the stakes are high. The biggest win of all was deciding what is most important in my life, and AI can help me with that.

P.S. As I am writing this, I have just onboarded my ChatGPT Dot to my chief of staff agent, to see if I can get the two of them working together. I am still working out how the two of them can pass notes to each other within their permissions. I also found the “Call” feature in Dot a lot more natural than I expected. It feels just like you text someone on and off, and then at some point you are able to have a call to exchange lots of information in a short few minutes. I hope Claude Duet adopts this soon.
