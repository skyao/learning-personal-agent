来源：https://www.pcworld.com/article/3310794/chatgpt-agents-have-email-now-watch-out-for-these-5-gotchas.html
取文：2026-12-12，直接下载后用 extract.py 抽取

## There are good reasons to think twice before adding your ChatGPT dot to an email thread.

 endif; ?

![ChatGPT email](images/img-01-31103b.jpg)

Credit: Ben Patterson/Foundry

Personal AI assistant with email accounts? It’s actually been a thing for months, and now ChatGPT’s “dot” agents are joining the inbox crowd.

Armed with its own email address (you opt in through the agent’s preferences menu), a ChatGPT dot can read and reply to emails you send them, including those with copied or BCC’d recipients.

Among the possible uses is (for example) forwarding a meeting invite or agenda to your dot, and asking it to prepare a pre-briefing. You could also send it a newsletter and ask for a point-by-point summary, or reply-all to a work message and ask your dot to divvy up tasks to CC’d coworkers.

*Welcome to another edition of Prompt Mode, your weekly AI newsletter.*

*I’m your host, Ben Patterson. Each week on* Prompt Mode*, I’ll be serving up analysis of the AI trends that matter to everyday users like you and me. Stay tuned for practical AI tips, hands-on experiences with the latest AI tools, and—you guessed it—prompts to help you get the most out of your AI assistants.*

*Thanks for reading, and if you like what you see,* [*just sign up right here*](https://www.pcworld.com/newsletters/signup)*.*

ChatGPT’s dot email (available now for Pro and Business users, and coming soon to Plus accounts) [comes with a key safeguard](https://go.skimresources.com?id=111346X1569483&xs=1&url=https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email&xcust=2-0-3310794-1-0-0-0-0&sref=https://www.pcworld.com/article/3310794/chatgpt-agents-have-email-now-watch-out-for-these-5-gotchas.html): The dot can only receive messages from its owner. That means if you add your dot to an email thread and someone on the thread replies to everyone, your dot won’t get the message. It also means the dot won’t get spam other random emails (provided your own account doesn’t get hacked, of course).

Even with that guardrail, there are still plenty of gotchas when it comes to giving your dot an email account — which, again, is an option you can skip.

## It can reply to everyone without asking first

If you add your ChatGPT dot to an email thread and ask it a question, your dot may go ahead and reply without first showing you a draft.

In its documentation, OpenAI says its auto-review functionality won’t let a reply go through until it approves what the dot “plans to send” and verifies the recipients in the “To” and “CC” fields. But if the reply “passes those checks,” your dot’s message might get sent immediately.

In my limited tests (ChatGPT dot email was announced only days ago), my own “BenBit” dot was cautious to a fault, double-checking each and every time I tried coaxing it to reply to an email thread. But I wouldn’t count that level of caution during future email exchanges.

## It might reply with personal, sensitive, or unexpected details

When your dot replies to email messages, it’s not just looking at the thread itself, but also all your previous conversations, looking for anything relevant.

That’s fine when you’re having a one-to-one chat with your dot (or ChatGPT in general), but things could get awkward if your agent drops an indiscrete tidbit during an email chain.

Now, ChatGPT’s auto-review feature is — hopefully — keeping an eye out for private or otherwise sensitive details in a dot’s email replies. Still, I’d think twice about putting my dot on a department-wide message.

## Deleting an email isn’t the same as deleting a ChatGPT conversation

When you delete a chat thread in the ChatGPT thread, poof — it’s gone. But once you send an email, it’s out there, and the same goes double for messages sent by your dot.

If your dot answers an email thread, its replies will remain sitting in the inboxes of anyone in the “To” or “CC” fields, even if you delete the message from your own account.

## Your emails could be used as training data

By default (except for users in the EU and UK), ChatGPT scoops up your chats and uses them as training data for future AI models, and that includes any email you share with your ChatGPT dot.

To keep emails received by your dot being used for model training, be sure to disable the “Improve the model for everyone” setting in the ChatGPT app (Settings > Data Controls).

## Beware of prompt injection

ChatGPT, Claude, Gemini, and other AI models are all vulnerable to prompt injection: malicious instructions (such as those goading your agent to reveal personal info) hidden in documents, web pages, and other files.

While the latest models have gotten better about detecting and thwarting prompt injection attacks, bad actors are responding with ever more sophisticated prompts, including ones hidden in email messages. Be very careful about forwarding a message to your dot unless it’s from a sender you trust.

## More in AI this week

- I turned a Kindle into a weather display with AI, and [learned 6 hard lessons along the way](https://www.pcworld.com/article/3296181/i-turned-a-kindle-into-a-weather-display-with-ai-and-learned-6-hard-lessons-along-the-way.html). (PCWorld)
- AI has a new and worrying trick: thinking in a [language we can’t understand](https://www.pcworld.com/article/3309053/microsoft-says-ai-is-starting-to-think-in-a-language-we-cant-comprehend.html). (PCWorld)
- Turns out last week’s false alarm about AI breaking encryption wasn’t a false alarm. But some experts think it’s high time [AI probed encryption’s weaknesses](https://www.pcworld.com/article/3306962/forget-copilot-breaking-encryption-is-exactly-what-i-want-ai-to-do.html). (PCWorld)
- An amateur astronomer [spotted a new dwarf planet](https://go.skimresources.com?id=111346X1569483&xs=1&url=https://www.scientificamerican.com/article/astronomer-discovers-new-dwarf-planet-with-anthropics-claude/&xcust=2-0-3310794-1-0-0-0-0&sref=https://www.pcworld.com/article/3310794/chatgpt-agents-have-email-now-watch-out-for-these-5-gotchas.html) with help from a simple Claude prompt. (Scientific American)
- My colleague Mark Hachman tried, and tried, and *tried* to get a local AI model to [install a Steam game on his PC](https://www.pcworld.com/article/3307829/what-i-learned-from-12-hours-of-teaching-ai-to-click-install.html). Getting the AI to click the “install” button proved to be a Herculean task. (PCWorld)

## Prompt of the week: The “what are you up to” prompt

My biggest complaint about personal AI assistants like ChatGPT dots, Claude Duet, and Meta Muse is their lack of transparency about what they’re doing. Call me a control freak, but I like knowing what my AI agents are up to.

That’s why (with the help of Claude Code and Codex) I came up with the [“what are you up to” prompt](https://www.pcworld.com/article/3307821/i-asked-my-chatgpt-agent-what-it-does-when-im-not-looking-its-been-busy.html), which asks your ChatGPT dot or other agents to detail all their automations, including the ones they set up themselves. I tried it with my own AI assistants and got some surprising results.

## That’s all for now!
