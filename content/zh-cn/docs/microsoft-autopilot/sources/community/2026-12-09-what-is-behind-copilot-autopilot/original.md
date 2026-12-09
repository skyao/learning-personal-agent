来源：https://nz365guy.com/blog/what-is-behind-copilot-autopilot
取文：2026-12-09，直接下载

My Copilot Autopilot could not tell me what files it has. Its side panel listed 12

I asked Ray, my Copilot Autopilot, whether it had a personality file. Ray could not confirm it.

So I opened a second chat with Ray, in the panel on the right of the same page. That one listed 12 files.

I [set Ray up](https://nz365guy.com/blog/set-up-copilot-autopilot) on 8 December. The same day I went looking for what is behind it: the files that shape how it behaves, its account, its storage, and what an administrator can see.

## Ray's instructions

I want Ray to be a proactive right-hand partner who also keeps the details in order.

When I have a decision to make, I want Ray to research the options first and come back with a recommendation. I do not want to have to tell it to go and find out what it can before it asks me.

Where do I put those instructions?

In OpenClaw, which Autopilot is [built on](https://openclaw.ai/blog/microsoft-autopilot-openclaw/), I know the answer. An OpenClaw agent reads a set of plain text files that say who it is, how it works, and who it works for. Change the files and you change the agent.

I wanted to know if Ray has the same files.

## Ray's answers

In the main chat I typed "do you have a SOUL.md". That is the OpenClaw personality file.

Ray said its personality and tone are customisable, and that it could save guidance on how I want it to behave. It could not confirm the names of its internal files.

Then I went to the panel on the right, which is called **Manage Ray** for me and will have your Autopilot's name for you. I selected **New chat** and asked for a list of the files it could actually open.

![Ray open in Copilot. In the main chat, Ray says it cannot confirm internal configuration filenames. In the panel on the right, a second chat confirms that 12 files exist and starts to list them.](images/img-01-ffcef0.webp)

I went back to the main chat and asked again. Ray said it could not give me a list of its instruction files, where they are, or how they load.

I opened another new chat in the panel. It named the same seven core files again.

I do not know why the answers differ. The two chats may have different tools or different instructions, and nothing on the screen says. If your Autopilot tells you it cannot do something, ask again from a new chat in the panel.

## The files

![Ray's answer in the panel. A table lists SOUL.md, AGENTS.md, USER.md, IDENTITY.md, MEMORY.md, TOOLS.md, and HEARTBEAT.md as existing, and BOOTSTRAP.md as absent.](images/img-02-c749af.webp)

This is how [OpenClaw](https://docs.openclaw.ai/concepts/agent-workspace) uses the main ones:

| File | What OpenClaw keeps in it | When OpenClaw loads it |
| --- | --- | --- |
| `SOUL.md` | Personality, tone, and boundaries | Every session |
| `AGENTS.md` | Operating instructions | Every session |
| `USER.md` | Who you are and how you like to work | Every session |
| `MEMORY.md` | Long-term memory | The main private session only |

Ray also listed `IDENTITY.md`, `TOOLS.md`, `HEARTBEAT.md`, an onboarding briefing, a people index, two daily notes, and an old setup file in the trash.

One of the daily notes is dated 7 December, the day before I set Ray up. Ray's account was created at 7:39 am on 8 December in New Zealand, when it was still 7 December in Coordinated Universal Time. My guess is that Ray's diary runs on that clock.

I cannot yet say that Microsoft loads these files the way OpenClaw does. Ray was upfront about that too. It told me `MEMORY.md` says it is loaded "at the start of every main session", then said it had not verified that.

![Ray's explanation of what it can verify. It read the files during the inspection, MEMORY.md says it is loaded at the start of every main session, and Ray has not independently verified that timing.](images/img-03-8c1ef6.webp)

To look at yours, open a new chat in the panel and paste this. It tells your Autopilot not to change anything:

Output

```
List the personality, operating-instruction and user-context files you can actually access in your workspace. For each, say what you checked and what you can verify about when it is loaded. Do not create, edit or delete files. Distinguish what you observed from what you cannot verify.
```

## Changing a file

I asked the panel chat to show me `USER.md`. The activity line said `Read ~/.openclaw/workspace/USER.md`. That is the OpenClaw folder, by name, inside Microsoft Copilot.

My date of birth was not in the file. I gave it to Ray and asked for it to be added. Ray said it had added one line and left the rest alone.

Then I opened a fresh chat in the panel and asked it to read the file. The date was there.

So one chat can save something and another can read it back. I am still taking Ray's word for it, because I have not opened the files myself.

A saved instruction is also no use until Ray follows it. This is how I am going to test that, and you can do the same:

1. In the panel, ask for one instruction to be saved. Mine will be "When you need a decision from me, research the options first and give me a recommendation."
2. Open a new chat in the panel and ask it to show you the saved instruction, word for word.
3. Go to the main chat and bring it a real decision. Do not mention the instruction.
4. Check the next routine that runs, and see if it follows the instruction there.

There is also a way to check what your Autopilot has remembered about you. In the panel, go to **Settings**, then **Memory**, then [Review what Ray knows](https://learn.microsoft.com/en-us/copilot/autopilot/memory), with your Autopilot's name in place of Ray. You can correct or remove things there.

## Ray in Microsoft Entra

Microsoft Entra is where an organisation manages its accounts and sign-ins. Ray has a user account and an agent identity in there.

The user account has the email address Ray was given during setup. Reset password is greyed out, because an agent's account [has no password](https://learn.microsoft.com/en-us/entra/agent-id/agent-users).

![Ray's user account in the Microsoft Entra admin centre. It is labelled Agent's user account, it is enabled, and the Reset password button is greyed out.](images/img-04-c104eb.webp)

The agent identity is linked to that account. I am its owner and its sponsor. It was made from something called Project Lobster Blueprint.

![Ray's agent identity in Microsoft Entra. It is active, Mark Smith is sponsor and owner, the blueprint is Project Lobster Blueprint, and it shows 0 permissions and 0 Entra roles.](images/img-05-80a6e3.webp)

It shows 0 permissions and 0 roles. Do not read that as no access. Ray can also work [on my behalf](https://learn.microsoft.com/en-us/copilot/autopilot/faq), using my access to my email, calendar, and files.

If you look after Conditional Access, the rules for who can sign in and how, check them before you turn Autopilot on. A policy aimed at "All users" [does not include](https://learn.microsoft.com/en-us/copilot/autopilot/admin-configure) agent accounts. You have to cover them explicitly.

## Ray in the Microsoft 365 admin centre

I went to **Agents**, then **All agents**, and searched for Ray. Nothing.

Ray is one level down. Open **Autopilot (Frontier)** and select **Instances**. There it was, with me as the owner, four sessions, and zero risks.

![The Autopilot (Frontier) Instances tab in the Microsoft 365 admin centre. Ray is listed as available, with 0 risks, 4 sessions, and Mark Smith as owner.](images/img-06-b66128.webp)

Next I tried **Data & tools**, to see what Ray uses and where it keeps things. It is empty.

![The Data and tools tab for Autopilot (Frontier). The only message is This product's information isn't available in the registry yet.](images/img-07-12e3eb.webp)

## Ray's storage

Ray's account [has its own OneDrive](https://learn.microsoft.com/en-us/copilot/autopilot/known-issues). I searched the active sites in the SharePoint admin centre for Ray's name and email address and got no match. I have not found it yet.

Ray's memories and sessions are in my OneDrive, in a file called [lobster.repo](https://learn.microsoft.com/en-us/copilot/autopilot/memory). I found it here:

Output

```
Documents/Copilot/lobster.repo
```

Windows shows it as zero bytes, so it looks like junk. Leave it alone. Do not delete it, move it, or rename it.

Microsoft has an [export tool](https://github.com/microsoft/autopilot-resources/blob/main/workspace-export/README.md) for Windows that downloads a readable copy of what is in there, with its full history. I have not run it yet.

## Ray in Microsoft Purview

Microsoft Purview is where an organisation looks after data security and compliance. I opened the classic version of Data Security Posture Management for AI.

The notice at the top said it would be retired on 30 November 2026. This was 8 December, and it opened fine.

![The classic Data Security Posture Management for AI page in Microsoft Purview, with a notice that it will be retired on November 30, 2026.](images/img-08-09f778.webp)

Read the notice before you move to the new version. Mine said the move would turn on data loss prevention and Insider Risk Management analytics.

The new version counted 517 cloud agents in my tenant. I searched them for Ray and got nothing back.

![The AI observability page in Microsoft Purview. It counts 517 cloud agents, and a search for Ray in the Name filter returns no match.](images/img-09-9c91bb.webp)

Autopilot is still in preview. If you are responsible for compliance, these are [the current limits](https://learn.microsoft.com/en-us/copilot/autopilot/admin-configure):

- Autopilot does not appear in Data Security Posture Management for AI or Activity explorer.
- eDiscovery, retention, and legal hold do not cover Autopilot conversations.
- Autopilot's activity is in the unified audit log. When it reads a file or an email on your behalf, that is recorded under your account, with no agent identifier.

If someone in your organisation is under a legal hold, think hard before you give them an Autopilot.

## Next for Ray

I am going to work through a 20-question interview. The answers will become Ray's personality, its operating instructions, and a short account of who I am and how I work.

My brand voice will go in separately, as a [skill](https://learn.microsoft.com/en-us/copilot/autopilot/plugins) Ray uses when it is writing for me.

Then I will run the export and check the files against what Ray told me.
