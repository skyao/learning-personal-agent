来源：https://nz365guy.com/blog/set-up-copilot-autopilot
取文：2026-12-09，直接下载

I waited 189 days for Copilot Autopilot. Meet Ray

Today I got Copilot Autopilot. I have set it up, and I am quite excited to finally have it.

I have waited 189 days, counting from the day Microsoft first announced it.

I called mine Ray. Ray is starting to understand my work and my day.

## From Scout to Autopilot

Autopilot started out as Scout. Autopilot is the version of Scout that Microsoft has made available in Microsoft 365.

| Date | What happened | Days from the announcement |
| --- | --- | --- |
| 2 June 2026 | Microsoft announces [Scout](https://www.microsoft.com/en-us/copilot/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) at [Microsoft Build](https://techcrunch.com/2026/06/02/microsoft-launches-scout-an-openclaw-inspired-personal-assistant/) | 0 |
| 25 September 2026 | Scout becomes [Autopilot](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/), part of the new Copilot | 115 |
| 17 November 2026 | Autopilot starts [rolling out](https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/) to Frontier customers at Microsoft Ignite | 168 |
| 8 December 2026 | Autopilot arrives in my tenant | 189 |

Underneath, the architecture [is OpenClaw](https://ignite.microsoft.com/en-US/sessions/BRK212), the open source software for running your own AI agent.

That is why it excites me. I have spent the last year experimenting in depth on OpenClaw, including building [a team of agents](https://nz365guy.com/blog/building-devops-team-ai-agents-openclaw) on it.

On Saturday I wrote that most people in New Zealand [could not use Autopilot yet](https://nz365guy.com/blog/copilot-autopilot-limits). Three days later, I have it.

## The new Copilot navigation

Copilot in the web browser also has new navigation today. Chat, Cowork, Code, and Autopilot now sit side by side at the top left.

![The new Copilot navigation in a web browser. The pointer selects Chat, Cowork, Code, and Autopilot in turn, and each one opens out to show its name.](images/img-01-196b8a.webp)

|  | What it is for | What you give it |
| --- | --- | --- |
| Chat | Quick questions, summaries, and first drafts | A question |
| Cowork | A job with several steps that ends in finished work | The result you want |
| Code | An app, tracker, or dashboard you keep using | A description in plain words |
| Autopilot | Work that carries on for days or weeks | A goal and its limits |

Say you are running a customer event.

- Ask Chat what was agreed in the last planning meeting.
- Have Cowork turn those notes into a run sheet and [draft the invitations](https://learn.microsoft.com/en-us/copilot/cowork/cowork-faq).
- Use Code to [build a tracker](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/) for who is coming.
- Give Autopilot the goal of keeping the event on track until the day.

Chat, Cowork, and Code work on what you ask them for. Autopilot [keeps going](https://learn.microsoft.com/en-us/copilot/autopilot/overview) between conversations. I have a longer guide to [choosing between them](https://nz365guy.com/blog/chat-cowork-code-or-autopilot).

## Setting up Autopilot

This first setup was unbelievably simple.

### 1. Create your Autopilot

Select Autopilot, then **Create your Autopilot**. If you still have Home and Code at the top, look for Autopilot [under Home](https://learn.microsoft.com/en-us/copilot/autopilot/get-started), in the list on the left.

![The Autopilot start page in Copilot, with the heading Keep your work moving with Autopilot and a Create your Autopilot button.](images/img-02-da5cd9.webp)

### 2. Choose a name and a look

I typed in Ray. You can also have Copilot suggest a name, shuffle the appearance, or edit it.

Your colleagues will see this name and picture, so pick something you are happy for them to see.

![The First impressions page. It explains that Autopilot has a workplace identity separate from yours. The appearance is a purple character and the name is Ray.](images/img-03-39d7e8.webp)

### 3. Pick the first routines

A routine is work Autopilot runs on a schedule. These are the ones it offers to start with:

| Routine | What you get | When it runs |
| --- | --- | --- |
| Start my day prepared | A brief on your priorities, meeting preparation, and calendar capacity | Weekday mornings |
| Flag changes that matter | Updates on meaningful changes to your commitments and meetings | Hourly during weekday working hours |
| Help me reply | Suggested replies to messages that need your response | Weekday afternoons |

Help me reply only suggests. Nothing is sent or saved as a draft.

Untick any you do not want, then select **Create Autopilot**.

![Start with these routines. Start my day prepared, Flag changes that matter, and Help me reply are all ticked, above a Create Autopilot button.](images/img-04-459f26.webp)

### 4. Let it set up

This can take [10 to 30 minutes](https://learn.microsoft.com/en-us/copilot/autopilot/faq). You can leave the page. You get an email and a Teams notification when it is ready.

![Copilot showing the message We're setting up Ray. This may take a while. The PowerPoint, Word, Teams, Outlook, OneDrive, and Excel icons circle the character.](images/img-05-34795f.webp)

### 5. Say hello

Ray now has its own place in my Copilot navigation, and it introduced itself.

In our private chat, Ray can use the work information I am authorised to access. In shared conversations, what it can access and share is more limited.

![Ray open in Copilot. Ray is in the left navigation, its first message is in the middle, and a panel on the right has Overview, Activity, Routines, and Settings.](images/img-06-96cd2e.webp)

### 6. Let it learn your work

Ray then went through my calendar, email, and Teams messages to find useful ways to help.

Autopilot shows you the people, responsibilities, and recurring commitments it has worked out from your recent work. Select **Looks good**, or correct [anything it got wrong](https://learn.microsoft.com/en-us/copilot/autopilot/get-started).

![Ray's first message, and below it the line Went through your calendar, email, and Teams messages, then ran a command.](images/img-07-a905d4.webp)

## What Ray has

- **An email address.** The setup created an email account for Ray by itself. Ray is known at my company as my Autopilot, so people can tell its work from mine.
- **Memory.** Ray remembers things about me and our work from one conversation to the next. You can ask yours "What do you remember about me?" and tell it to correct or forget something. Memory [cannot be turned off](https://learn.microsoft.com/en-us/copilot/autopilot/faq) in this release.
- **Permissions.** Ray does not ask me about every step. An action that matches what I asked for can go ahead. Anything else waits for me, and so does every payment.
- **Routines.** I can set up more of these for Ray to run.
- **Activity.** I can see what Ray has been doing over time.
- **Overview.** This shows me the chats and channels Ray is in.

## Getting Autopilot

Autopilot is part of Frontier, Microsoft's early access programme, and it is [rolling out over time](https://learn.microsoft.com/en-us/copilot/autopilot/requirements). You need a work or school account with a Microsoft 365 Copilot licence.

It is off by default. Your administrator has to enrol you in Frontier, turn on Autopilot for you, and cover you with a spending policy, because Autopilot is billed on usage.

## Ray's next few weeks

This is the start. Over the coming weeks I plan to give Ray more and more tasks, and more and more liberty in what it can do, as it starts to become my executive assistant at Cloverbase.

If yours arrives today, start the same way. Give it a job where nothing gets sent and nothing shared gets changed:

Output

```
Summarise this week's discussion about [project] and draft an agenda for the next meeting. Do not send any messages or change any calendar events.
```

Check what comes back against what you know. Then give it the next job.
