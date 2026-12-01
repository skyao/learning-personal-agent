来源：https://www.kesslernity.com/guides/microsoft-scout-guide.html
取文：2026-11-30，直接下载

Autopilot, previously called Scout

Microsoft renamed it on 25 September 2026. It is an always-on agent with its own identity.

Autopilot is an autonomous, always-on agent that runs in the background, holds your priorities, and acts without being prompted each time. It is cloud-hosted with its own Entra identity. Microsoft still documents and offers for download the earlier local desktop application, which most of this briefing describes, as Microsoft Scout (Frontier). Either one turns "AI assistant" from a feature into an operational surface IT must manage like infrastructure. This briefing covers what it is, how it differs from Copilot, and what enterprise IT and risk owners need to decide before enabling it.

Status Microsoft Frontier program · preview · no GA date published (17 Nov 2026)

Announced 2 June 2026 · Build 2026

Updated November 18, 2026

Platform Autopilot: cloud · Scout app: Windows 11+, macOS 12+

Built on OpenClaw (per the June 2026 launch)

Published by [kesslernity.com](https://kesslernity.com)

What you need before you start

The Scout desktop app is an **experimental release**, available only to organizations enrolled in the **Microsoft Frontier program**. Microsoft Learn's get-started page now lists the full user-side prerequisite set, and it is longer than most people expect: **Windows 11 or macOS 12 Monterey or later** · a **Microsoft 365 work or school account** (personal Microsoft accounts are not supported) · an active **Microsoft 365 Copilot license** · a **GitHub Copilot Business or Enterprise license** · **local administrator permissions** to install · and, on Windows, the current **Visual C++ redistributable**. On the admin side: **Frontier enrolment**, **Intune policy configuration**, and an **opt-in attestation**.  
**Two licenses, two sign-ins.** Scout asks you to sign in to Microsoft 365 first, then to GitHub. That second sign-in is not cosmetic: model inference reaches Scout through GitHub Copilot, which is why the GitHub license is a hard requirement rather than a nice-to-have, and why the model available to your users is partly a GitHub decision. Plan the entitlement for both.

Where this stands: 17 November 2026

**Now rolling out as a cloud agent.** On 17 November 2026 Microsoft said Autopilot was beginning to roll out to Frontier customers, as a cloud agent in Microsoft Copilot; Microsoft Learn limits availability at first to eligible customers in the United States. The sections below on reach, modes, permissions and deployment describe the Scout desktop app. Microsoft has published no general availability date (pages read 17 November 2026). Treat every capability below as subject to change.

**It is metered.** Autopilot is billed in **Copilot Credits** ($0.01/credit pay-as-you-go, or prepaid capacity), an additive metered layer beside the per-seat license. Microsoft's Copilot Credits Guide (November 2026, section Autopilot) prints a recurring charge of **100 Copilot Credits per agent per month**, with all agent activity billed on consumption. Its prerequisites: Frontier enrollment, a Microsoft Copilot license, usage-based billing, activation by an admin and three required controls. The Credits Guide lists a paid Agent 365 license among four highly recommended security capabilities; Microsoft's Autopilot page says Autopilot is rolling out in the Frontier program for customers with Microsoft Copilot, Agent 365 and a usage-based billing policy. The Scout desktop app is billed another way: Learn says it uses your GitHub account for token billing.

**The app moves faster than the docs.** Microsoft's download page, published 19 October 2026, offers Scout builds 0.23.578 and 0.23.788, while most of the Learn articles for Scout were last updated on 21 August 2026. Release notes report the model picker now surfaces **Claude Sonnet 5** and **Claude Opus 4.8** more prominently and add GitHub Enterprise Cloud sign-in. Read the in-product release notes, not just Learn, and re-check any setting you wrote into a policy.

At a glance

**What it is**  
An always-on autonomous agent ("Autopilot")  
that runs in the background and acts  
without being prompted each time.

**Key difference from Copilot**  
Copilot answers when asked. Autopilot  
follows through, with its own identity,  
within limits you and your organization set.

**Built on**  
OpenClaw (open-source agent framework) at  
launch, wrapped in Microsoft enterprise  
governance. Context comes from Work IQ.

| What Scout does unprompted | Example | Who it helps |
| --- | --- | --- |
| Coordinates meetings | Schedules and coordinates meeting times across time zones | Anyone running cross-region work |
| Surfaces risk early | Flags stalled decisions before they become blockers | Project & program managers |
| Protects deadlines | Identifies upcoming deliverables and blocks calendar time automatically | Individual contributors · leads |
| Prepares you | Flags important meetings and generates prep materials in advance | Executives · client-facing roles |
| Acts on your machine | Reads files, runs scripts/builds/tests, automates the browser (with approval tiers) | Developers · power users |
| Delegates work | Launches specialized sub-agents for parallel research or review | Analysts · technical teams |

## Where Autopilot sits: beside Copilot Chat and Cowork

Microsoft's Autopilot page sets three side by side: Copilot Chat, Cowork and Autopilot. The important shift is from **commanded** agents (you tell them when) to **autonomous** ones (they decide when). That page says Autopilot keeps going in the background without being asked.

| Layer | How it runs | Who triggers it |
| --- | --- | --- |
| Copilot Chat | Quick answers and drafts in the flow of work | You ask, it answers |
| Copilot Cowork | Long-running, multi-step execution inside the M365 boundary | You command or schedule it |
| Autopilot | Autonomous, always-on, cloud-hosted; own identity, memory and workspace in your tenant | It acts on its own, within your policies |

## Scout vs Copilot Chat vs Google's Tasks in Gemini

| Aspect | Copilot Chat | Microsoft Scout | Tasks in Gemini |
| --- | --- | --- | --- |
| Posture | Reactive: answers prompts | Proactive: acts unprompted | Proactive: acts unprompted |
| Where it runs | Cloud | Local desktop app (Win/macOS) | Cloud; locally via Chrome or the Mac app |
| Reach | Web; M365 if licensed | M365 + file system, shell, browser, MCP | Connected Apps, websites |
| Audience | Everyone | Enterprise / workplace | Consumer only: work and school accounts are excluded |
| Availability | GA | Frontier preview | No Google AI subscription needed in six countries, the US included; AI Pro or Ultra in most others; not in the EEA, Nigeria, Switzerland or the UK |

Scout's distinguishing trait is system-level reach: unlike cloud-bound Copilot Chat, it can touch the file system, run shell commands, and drive a browser (via Playwright) on the device. That is also why it demands stricter governance than a chat tool. The comparison is also less like-for-like than it looks: Tasks in Gemini, which Google tested in beta as Spark and has since renamed, is a consumer feature that Google does not offer to work or school accounts, so it is not a shortlist alternative for an enterprise, only a signal of where the category is going. Consumer terms move fast (in May 2026 Google added a $100 AI Ultra plan and cut its top tier from $250 to $200); treat this column as read on 17 November 2026 and verify before quoting it.

## What Scout can reach

The launch announcement framed Teams as the front door. The Scout app Microsoft actually shipped is a **desktop application with its own chat surface**: you install it, sign in twice, and point it at a **workspace directory**, the folder it reads and writes in. Teams is one of the Microsoft 365 sources it connects to, alongside Outlook, OneDrive and SharePoint, not the place you drive it from. That distinction matters for governance: the agent lives on a managed endpoint, so the endpoint is what you are actually approving. This local reach is its power and its risk. Scout operates beyond the M365 boundary by design.

Outlook email & calendar: read, coordinate, prep

Teams chats & messages: read, send, post to channels

OneDrive & SharePoint: files and folders

Local file system: read & act on device files

Shell / terminal: run scripts, builds, tests (tiered permission)

Browser automation: navigate & fill forms via Playwright

MCP servers: extensible to external tools

Sub-agents: delegates parallel work

Bundled skills: Word, Excel, PowerPoint; Loop via browser automation; Web Artifacts Builder

Custom skills: any `SKILL.md` a user drops in the skills directory

Work IQ context: org intelligence; APIs GA 16 June 2026

Model choice: set by your GitHub Copilot admin; Intune can block models

Available in preview

Governed / rolling out

## What "always-on" actually means: the two autonomous modes

"Proactive" is a marketing word. In the Scout desktop app it is two concrete mechanisms, and they are the ones your risk owner will ask about, because both run when nobody is watching.

Heartbeat

Periodic background check-ins that run prompts while you are away. The interval is configurable from **every 15 minutes to every 120 minutes**. This is the mechanism behind "it noticed before you did", and the reason an agent's standing permissions matter far more than a chat assistant's.

Automations

Scheduled or condition-triggered tasks that execute independently of any conversation. A badly scoped automation is not a bad answer you can ignore; it is an action that already happened. Review these the way you review a scheduled job, not the way you review a prompt.

**Check the shipped defaults before you pilot.** Microsoft documents Scout's out-of-box state as **Work IQ connectivity ON**, **shell access ON**, and **auto-approve OFF**. Shell access being on by default surprises people: Microsoft says actions still follow the permission system and may require approval, but the capability is present on day one rather than something an admin deliberately turned on. Decide whether you want that in a pilot before the pilot, not after.

The governance model

Why Scout is managed like infrastructure, not a feature

## How Microsoft governs an autonomous agent

- 01

  **Each Autopilot has its own Microsoft Entra Agent ID and a named manager.** This is the single most important design choice for IT, though Microsoft Learn says some operations use that identity and others act on a user's behalf. For the Scout desktop app, Learn says it uses your Microsoft 365 credentials.
- 02

  **Credentials are scoped to the task at hand and redacted from logs or diagnostics.** Microsoft's launch post says this of the credentials behind each agent's own Entra identity; Microsoft Learn says the Scout desktop app operates with the same permissions and access controls that apply to your account.
- 03

  **Microsoft's pages differ on Purview.** The launch post says sensitivity labels and data loss prevention are enforced *before* anything is sent or written. Microsoft Learn says label enforcement does not apply to processing through GitHub Copilot.
- 04

  **Sensitive actions can require human sign-off.** Microsoft's launch post says this; for the Scout desktop app, Microsoft Learn says you approve sensitive actions before they execute (sending email, running commands, writing files). In this guide's terms: AI prepares, the human decides.
- 05

  **Microsoft says it is contributing policy conformance upstream to OpenClaw.** Microsoft's launch post says organizations running OpenClaw will be able to check their setup against their security and compliance requirements. No Microsoft page read on 17 November 2026 describes such a check inside Scout or Autopilot (see risks).
- 06

  **Memory lives in your tenant.** Session data and what Scout remembers are stored in OneDrive inside the M365 tenant, under your OneDrive controls; users can view and delete it.

## Local actions run on a tiered permission system

Read / observe

Reading files, searching M365, gathering context, drafting: low consequence, minimal friction.

Act in-boundary

Creating events, posting, writing files: subject to your designated approvals, and to Purview where it applies (rule 03).

Act on the machine

Running shell commands, builds, tests, browser automation: the highest tier; gate these tightly.

Those three tiers are a way to think about consequence. The controls you will actually configure are different, and worth knowing by name:

Three permission levels: **Auto-approve** (runs if explicitly allowed), **Prompt** (Scout pauses and shows you the action), **Deny** (blocked; dangerous commands sit here by default)

Capability groups: enable or disable file system, shell, browser and Microsoft 365 as whole categories

Shell allow-lists: define which commands auto-approve and which always ask

Sensitive directories: mark folders that always require explicit approval

Workspace directory: where Scout reads and writes; users can grant other folders unless Intune restricts it

"Always allow": the one-click escalation from Prompt to Auto-approve, sitting on every approval dialog

**The quiet risk is drift, not configuration.** With auto-approve off, Microsoft's get-started page says every action requires confirmation; its FAQ lists read-only shell commands that run without prompting. But every approval prompt offers *Always allow*, and a user clicking through a busy week will grant standing permission one dialog at a time. Nothing in the documented model requires that choice to be reviewed afterwards, though the Intune policy Force human approval for all non-read actions (ForcePrompt) overrides it. If you pilot Scout, make a periodic read of what users have auto-approved part of the pilot, or you will not find out until something runs that nobody remembers permitting.

**On the model picker:** Scout reaches its models through GitHub Copilot, so conversations can run on third-party models including Anthropic's. Model choice appears as a **Default model** setting in the app, and release notes report Claude Sonnet 5 and Claude Opus 4.8 in the picker. Note what the documentation gives you: your GitHub Copilot admin determines which models are available, and Intune can block named models and providers (the DisabledModels and DisabledProviders policies). If data residency is a hard requirement for you, Microsoft Learn says Microsoft 365 data residency commitments do not apply to processing through GitHub Copilot.

## Deployment: the path for IT

1

Enroll in Frontier

Scout is gated to **Microsoft Frontier program** customers. Confirm your tenant is enrolled before anything else: without it, Scout is not available.

2

Configure Intune policy

Download the `microsoft-scout.admx` / `.adml` templates and the macOS `.mobileconfig` from Microsoft's [autopilot-resources](https://github.com/microsoft/autopilot-resources/tree/main/admins) repo (renamed from scout-resources), import the ADMX into Intune, and enable **Allow Microsoft Scout Frontier access** (the `AllowScoutFrontierAccess` capability). Not configured means users hit a waitlist screen. Note the pre-release templates still show the internal name **Clawpilot** in places.

3

Complete the opt-in attestation

An **opt-in attestation** is required: Microsoft's stated reason is that Scout can route data outside Microsoft 365 to third-party inference paths such as GitHub. The app installs without it; sign-in is where access is enforced.

4

Provision both licenses & install

Users need an **M365 Copilot license and a GitHub Copilot Business or Enterprise license**, plus **local admin rights** to install and, on Windows, the current Visual C++ redistributable. The installer is at [aka.ms/msscout](https://aka.ms/msscout). Budget support time: when an admin gate is missing, sign-in fails with no clear in-product indication of the cause.

**Reality check on effort:** this is heavier than assigning a license in the M365 admin center. It requires coordinated admin-center *and* Intune device work, plus an attestation. Treat Scout as an infrastructure rollout, not a self-service toggle.

EU AI Act: why autonomous agents change your obligations

An always-on agent that takes actions on its own changes what your governance review has to cover. Under the EU AI Act, high-risk status turns on an AI system's **intended purpose**, not on the sector deploying it. The critical-infrastructure entry (**Annex III point 2**) covers AI systems intended to be used as **safety components in the management and operation** of critical digital infrastructure, road traffic, or in the supply of water, gas, heating or electricity. An agent within Annex III faces conformity obligations under Chapter III, subject to the narrow Article 6(3) derogation, plus Article 50 transparency duties when it interacts with people. For energy and EPC teams, the question is what the agent is used for, not the industry label.

The **Digital Omnibus on AI** (Regulation (EU) 2026/1744 of 8 July 2026; OJ 24 July 2026, in force 27 July 2026) amends Article 113 of the AI Act to set the application date for Annex III high-risk systems at **2 December 2027**, with Annex I high-risk systems following on 2 August 2028. Microsoft's description of Autopilot includes **per-agent identity**, **activity logs**, **human oversight**, and **blocking by IT**; Microsoft Learn adds that when a user is blocked, the block can take about an hour to reach Autopilot. Read that as a product description, not a compliance mapping. What the Act mandates for high-risk systems is its own list, record-keeping (Article 12) and human oversight (Article 14) among them, and the two lists do not map onto each other item for item: Autopilot's human oversight feature and Article 14's human oversight requirement are different things. Your governance review, not this guide, decides whether any product's controls meet it. Expect the first question after an incident to be who defined the agent's role and authority boundaries, so document both from day one rather than reconstructing them later.

Penalties reach up to €35M or 7% of global turnover (prohibited practices) and €15M or 3% (high-risk violations). NIST opened a parallel agent-standards effort, the AI Agent Standards Initiative, in February 2026; its stated research scope is agent security and identity, including agent authentication and identity infrastructure.

## Enterprise risks to weigh before enabling

**Agent identity sprawl.** Autopilot's per-agent Entra identities are a governance win, until you have hundreds of them. Without lifecycle discipline (provisioning, ownership, deprovisioning, periodic access review), an autonomous-agent fleet becomes the next shadow-IT problem. Decide ownership and a revocation runbook *before* scaling.

**The OpenClaw foundation carries history.** OpenClaw, which Microsoft's launch post says powers Scout, is an open-source project. Its GitHub repository was created in November 2025 and lists more than 700 published security advisories (read 18 November 2026). Microsoft says it is contributing policy conformance upstream.

**Local + autonomous is a bigger blast radius than chat.** An agent that can run shell commands and drive a browser on a managed device is categorically different from a cloud chat assistant. Start with the lowest action tiers enabled, pilot on a bounded workflow, and expand only as your monitoring matures.

**Model routing leaves the obvious boundary.** Scout's conversations reach models through GitHub Copilot and may run on third-party models including Anthropic's. That is a second vendor relationship inside what looks like one Microsoft product. Microsoft Learn lists Intune policies that block models by ID and providers by name, but says Microsoft 365 data residency commitments do not apply to processing through GitHub Copilot. If that is a hard constraint for you, get the answer in writing from your account team before the pilot, not from a settings page.

**Custom skills are an unmanaged extension point.** Alongside Scout's bundled Word, Excel, PowerPoint, Loop and Web Artifacts skills, any user can add their own by dropping a `SKILL.md` file into the skills directory, and skills installed through Agency appear automatically. That is a supply chain: instructions authored outside your review, executing under an identity you granted. Decide who may add skills and how they are reviewed before you widen the pilot, because retrofitting that policy is much harder than setting it.

**You can only estimate the cost.** Beyond the 100-credit monthly charge, Microsoft's Credits Guide (November 2026) gives planning estimates only, in credits per Autopilot per month: 5,000 to 10,000 (light), 15,000 to 25,000 (medium), over 40,000 (heavy). Microsoft says final pricing will be shared before general availability. A business case for Autopilot today rests on those estimates. Say so out loud in the paper rather than presenting a number that looks firmer than it is.

**The product moves faster than its documentation.** Most of Microsoft Learn's Scout articles were last updated on 21 August 2026, while the download page, published 19 October 2026, offers builds up to 0.23.788. The June contradiction over the GitHub Copilot license has since resolved (get-started now states Business or Enterprise plainly), but the pattern holds: validate any setting you intend to write into policy against the live product, and expect it to move again before general availability.

A note on sourcing

This briefing is built only on Microsoft's primary announcements and documents (its blogs, Microsoft Learn, the Copilot Credits Guide) cross-referenced with established trade press. Vendor performance claims are attributed to Microsoft and not independently verified. Circulating claims that lacked a primary source, including a reported "default-model swap" timeline, were deliberately excluded. Autopilot and the Scout desktop app are previews; specifics may change.

Prepared by **Mathieu Kessler** · [kesslernity.com](https://kesslernity.com)  
Sources: [Microsoft Copilot Blog (Introducing Microsoft Scout)](https://www.microsoft.com/en-us/copilot/blog/2026/06/02/introducing-microsoft-scout-your-always-on-personal-agent/) ·
[Official Microsoft Blog (Introducing the new Copilot with Home, Code and Autopilot)](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/) ·
[Microsoft Copilot Blog (Copilot at Microsoft Ignite)](https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/) ·
[Microsoft (Autopilot)](https://www.microsoft.com/en-us/copilot/features/autopilot) ·
[Microsoft Copilot Credits Guide, November 2026 (PDF)](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf) ·
[Learn (Configure Autopilot (Frontier))](https://learn.microsoft.com/en-us/copilot/autopilot/admin-configure) ·
[Microsoft Learn (Scout overview)](https://learn.microsoft.com/en-us/microsoft-scout/overview) ·
[Learn (Get started (prerequisites, defaults, permissions))](https://learn.microsoft.com/en-us/microsoft-scout/get-started) ·
[Learn (Admin access overview)](https://learn.microsoft.com/en-us/microsoft-scout/admin-access-overview) ·
[Learn (Set up Scout with Intune)](https://learn.microsoft.com/en-us/microsoft-scout/admin-intune-setup) ·
[Learn (Admin controls in Intune)](https://learn.microsoft.com/en-us/microsoft-scout/manage-group-policy) ·
[Learn (Scout common questions)](https://learn.microsoft.com/en-us/microsoft-scout/faq) ·
[Learn (Responsible AI FAQ)](https://learn.microsoft.com/en-us/microsoft-scout/microsoft-scout-responsible-ai-faq) ·
[Microsoft Download Center (Microsoft Scout (Frontier))](https://www.microsoft.com/en-us/download/details.aspx?id=108685) ·
[Microsoft Copilot Blog (Work IQ APIs)](https://www.microsoft.com/en-us/copilot/blog/2026/06/02/announcing-the-new-work-iq-apis/) ·
[Computerworld](https://www.computerworld.com/article/4180103/microsoft-unveils-scout-an-autonomous-ai-agent-built-on-openclaw.html) ·
[European Commission (AI Act)](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)

