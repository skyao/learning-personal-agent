来源：http://windowsforum.com/news/microsoft-365-copilot-autopilot-rolls-out-to-frontier-always-on-ai-agent-with-entra-id-and-metered-billing.452839/
取文：2026-11-28，浏览器抓取（原站对直接下载返回 403；头图地址已取得但同样返回 403 未能下载，保留原图 URL）

Microsoft has started giving Copilot a delegate that keeps working after you close the laptop. It's called **Autopilot**, and it was announced at Ignite 2026 in San Francisco. According to TestingCatalog, it is a personal AI teammate for Microsoft 365 that works across Teams and Outlook on behalf of individual users. Microsoft's own Copilot blog says Autopilot is beginning to roll out to Frontier customers today. The Ignite Book of News calls it Microsoft's first enterprise-grade, long-running agent for personal productivity.

First, the naming problem. This has nothing to do with **Windows Autopilot**, the device-provisioning service that admins have used for years to set up new PCs. The new product shares the name and nothing else. It is a Copilot agent that takes on goals in your Microsoft 365 work. It does not enrol laptops in Intune. Expect a few confused help-desk tickets anyway.

![A friendly AI assistant floats among digital task cards above a laptop in a moonlit, blue-lit workspace.](https://windowsforum.com/attachments/windowsforum-microsoft-365-copilot-autopilot-rolls-out-to-frontier-always-on-ai-agent-with-en-webp.191356/)

## What Autopilot actually is

Microsoft's product page describes Autopilot as an always-on, cloud-based personal agent. You give it a name and a goal. It then works in the background across your email, meetings, chats and files, flags what needs attention, prepares the next step and follows through within limits you set. You configure it in the Copilot app and then work with it there, in Teams and in Outlook. Microsoft says it learns your priorities, preferences and working style over time.

TestingCatalog adds a few details. Users give Autopilot a name, a role and a goal, and each instance reportedly gets its own identity, persistent memory, workspace and remote computer. It runs in the cloud, so it keeps working while your machine is off. The outlet also says Autopilot is built on Microsoft IQ, which grounds it in Outlook, meetings, files, chats and the people around the user without any manual setup of connections. In his keynote, Satya Nadella described the underlying context layer as Work IQ, which covers an organization's people, relationships, documents, email, meetings, chats and projects.

Microsoft has confirmed the identity part, which matters most to IT. Its Copilot blog states that each Autopilot has its own Microsoft Entra Agent ID and a named manager. IT can scope its access and block it anytime. The Book of News adds that Agent ID for Microsoft cloud agents, in preview, will extend Agent ID to Microsoft Autopilot agents, so admins can secure their identity and access to resources. So the agent is not acting as you under your account. It is a separate, auditable identity with a named human responsible for it.

The "remote computer" claim is less clear. Microsoft's Autopilot pages don't describe how that works. Separately, the Book of News says Windows 365 for Agents will support persistent Cloud PCs in Frontier (in preview), helping IT admins deploy, manage and secure always-on personal agents. That may well be the mechanism, but Microsoft hasn't explicitly linked the two in the material reviewed here, so treat it as likely rather than confirmed.

**Section summary:** Autopilot is a persistent, cloud-hosted Copilot agent with its own Entra Agent ID and a named manager. It works across the Copilot app, Teams and Outlook.

## Chat, Cowork or Autopilot: which is which?

Copilot now has several modes, and Microsoft's FAQ separates them like this:

| Mode | Best for | How it behaves |
| --- | --- | --- |
| **Copilot Chat** | Quick answers and drafts | Responds when you ask |
| **Cowork** | One specific multi-step task | You ask, it completes the task end to end |
| **Autopilot** | Goals and commitments that run for days or weeks | Works in the background and brings you decisions, not notifications |

Microsoft's newsroom puts it this way: Autopilot can manage recurring tasks and move projects forward without being prompted at every step. In other words, it's a standing assignment rather than a prompt-and-response chat.

## What it can do, according to the demos

TestingCatalog reports several examples from Microsoft. Microsoft's own Autopilot pages don't repeat them, so treat them as demo material rather than guaranteed behaviour:

- **Calendar work:** blocking time for travel, and removing selected occurrences of a recurring meeting without deleting the series.
- **Catching up on Teams:** preparing 40 draft replies to unanswered conversations, sorted by priority in a private review queue. The replies stay as drafts until the user decides what to send.
- **Acting as its own identity:** sending emails that people can reply to directly, handling colleagues' scheduling requests in Teams using the owner's preferences, and picking up tasks when added to group chats and channels.
- **Routines:** one-off requests plus recurring jobs, such as a weekly summary email every Sunday.

Omar Shahine, who leads the Autopilot team, posted that his agent "Sebastian" was already tracking his expenses for Ignite travel. TestingCatalog also describes a longer-term goal: handing off an entire conference trip, including flights, hotel, registration, meetings, follow-ups and the expense report. That is an ambition, not a feature you can switch on today.

According to TestingCatalog, Microsoft is also bringing the same capabilities to other agents. Sales Development Agent, and agents built on supported platforms such as Copilot Studio, can reportedly get their own email address and secured Microsoft 365 resources. The official material reviewed here doesn't confirm those details yet.

## Who can get it, and what it will cost

This is not a switch every Copilot user will see tomorrow. Microsoft's FAQ lists these requirements:

- **Frontier program participation.** Microsoft Learn says you must join the Frontier preview and accept its participation terms.
- **Microsoft Copilot**, plus an **Agent 365** subscription.
- **A usage-based billing policy.**
- **Admin enablement.** Once your organization has access, an admin turns Autopilot on in the Microsoft 365 admin center.
- **User setup.** In the Copilot app, users create and name their Autopilot and give it a goal.

On first run, Autopilot reads the last 30 days of email, meetings, chats and files the user already has access to. Microsoft says it doesn't send or change anything during this step. After that, you work with it like a colleague: send it a message, @mention it, or bring it into Teams chats and meetings.

Billing is through **Copilot Credits**, so cost grows with the work the agent does. Admins can see usage and set budgets. Microsoft says final pricing and packaging will be announced before general availability. It hasn't given a per-credit rate or a GA date. Microsoft Learn also warns that preview features may have limited functionality and may never reach general availability.

The timeline shows how fast this has moved. In late September, Microsoft said Autopilot is expanding to private preview at the end of the month. Now, at Ignite, it is the Frontier rollout. Coming next, teams will be able to bring their personal Autopilot into Workspaces, so humans and agents can collaborate in one space, but that isn't shipping yet.

**Section summary:** Access depends on Frontier, Copilot, Agent 365, usage-based billing and an admin switch. Pricing is metered and still provisional.

## The governance question

An agent that sends email under its own name, reads your last month of work and keeps going overnight raises obvious questions for IT and compliance teams. Microsoft's answer has several layers:

- **Identity:** each Autopilot has its own Entra Agent ID and a named manager, and IT can scope its access or block it.
- **User-set limits:** Autopilot works within approval rules and boundaries the user defines. Microsoft Learn's training module focuses on writing a brief that says what matters and what needs approval, and on granting the right amount of authority.
- **Accountability:** the same module states plainly that accountability stays with the user.
- **Organization-wide oversight:** Agent 365 lets organizations see how Autopilot is used, govern its access, assess risk and measure value. Nadella's keynote also introduced Agent 365 Business Analytics for tracking AI spending.

Microsoft frames all of this as "secure by design," but its public material doesn't yet list specific audit events, policy templates or default approval thresholds. That's the gap admins should keep an eye on. Before a pilot, a sensible checklist is:

- Decide which users go into Frontier first.
- Set Copilot Credit budgets before enabling the feature.
- Review what data each pilot user can already access, since the agent inherits that access.
- Agree what the agent may send without a human approving it.

## Analysis: a big swing with fine print

TestingCatalog's own take is enthusiastic. It says Microsoft has caught up with OpenAI and Anthropic, may have overtaken Google, and that Autopilot is "a huge win" for Windows users. That's opinion, and some of it is premature. This is a gated enterprise preview with metered pricing, not a consumer launch, and most Windows users won't see it soon.

The case in Microsoft's favour is real, though. Competitors can match models. Matching a tenant's mail, calendars, Teams history and Entra identity setup is much harder. Giving every agent its own Agent ID with a named manager also answers the first question any security team asks: who did this, and who is responsible? That is more than many agent products offer today.

Some questions remain open:

- How much will a busy Autopilot cost per month in Copilot Credits?
- How often will draft-first workflows turn into "just send it" in practice?
- How will recipients know, and feel, when an agent is the one emailing them?

The preview should answer some of these. Until then, Autopilot looks like Microsoft's clearest step yet from AI that answers questions to AI that holds an ongoing job.

**Bottom line:** Autopilot is a real, gated preview of a persistent Copilot agent with its own identity, metered billing and organizational controls. Frontier tenants should test it carefully, with budgets and approval rules set before they enable it.

---

## Update: Microsoft details Autopilot's access and internal rollout (November 19, 2026)

Microsoft says it is expanding Autopilot across its own workforce in phases after a voluntary pilot. Each agent in its tenant has an Outlook mailbox and OneDrive storage, and appears as a direct report of its employee sponsor.

**Contrary to the earlier description that the agent inherits the user's access**, Microsoft says an Autopilot's separate identity starts without access to resources; its sponsor or an administrator grants what it needs. Microsoft also distinguishes one-to-one interactions, where the agent can use its sponsor's context, from group settings, where it is limited to the shared space's context and a narrower set of tools.

For IT teams, Microsoft says managing agents at scale involves provisioning, access reviews, auditing and retirement. Some controls are still being developed, and the company has used temporary internal solutions during its pilot. Those workarounds should not be assumed to be available to customers.

Microsoft plans to share a deployment guide in early 2027.

---

## Update: Demonstration shows browser tasks and additional admin controls (November 20, 2026)

In a Microsoft Mechanics demonstration published November 20, Autopilot worked with a browser-based business application to prepare an expense report, according to Redmondmag.com. The agent reportedly gathered receipts from an employee's inbox, filled out the report and requested approval before submitting it.

Redmondmag.com also reports that IT-approved plugins can extend Autopilot beyond Microsoft applications. In another demonstration, the agent prepared a document about a potential shipping delay and scheduled a meeting with the relevant employees.

For administrators, Redmondmag.com reports that the Microsoft 365 admin center includes controls for restricting agent sessions to the cloud or allowing them to run locally on managed devices. Other settings reportedly govern automatic approval of certain actions.

The outlet also describes reporting on adoption, spending, session activity, and the AI models and tools agents use. These controls could help IT teams assess both the cost and behavior of a pilot, though the report does not establish which settings are available to every Frontier tenant or their defaults.
