来源：https://aiklaar.be/en/blog/chatgpt-dots-europe
取文：2026-12-31，直接下载

## ChatGPT dots in Europe: 14 January billing, admin blind spots and EU residency limits

On 14 December 2026, OpenAI completed the global rollout of ChatGPT dots across Plus, Pro, Business Standard, Business Premium and eligible Enterprise, Edu and Healthcare workspaces, including the European Economic Area (EEA), the UK and Switzerland. Unlike standard chats, a dot runs continuously on its own cloud computer with a browser, connects to shared ChatGPT plugins and works asynchronously between prompts.

For European IT leads and workspace owners, the immediate operational trigger is 14 January 2027. Dots are turned on by default in ChatGPT Enterprise workspaces, free through 13 January 2027, and billed starting 14 January 2027 for every enabled dot. Reading OpenAI's four updated help pages from 31 December 2026 side by side reveals several admin blind spots, residency caveats and unpublished details that every European team should resolve before that switch flips.

![European workspace admin map for ChatGPT dots: 14 January 2027 billing switch, permission controls, residency caveats and offboarding blind spots](images/img-01-832e48.webp)

European workspace admin map for ChatGPT dots: 14 January 2027 billing switch, permission controls, residency caveats and offboarding blind spots

## The 14 January 2027 deadline and what is actually live across the EEA, UK and Switzerland

ChatGPT dots launched in September 2026 on GPT-6 Astra, added GPT-6.1 Terra on 3 November 2026, and expanded to Plus and European regions in December. Each eligible member can create one personal dot via chatgpt.com/dots on desktop web, the ChatGPT desktop app (including Windows), or the latest iOS and Android apps. Mobile web browsers are not supported. If you are comparing OpenAI's agent rollout against competing European launches, see our technical reviews of [Meta Muse in Europe](https://aiklaar.be/en/blog/meta-muse) and [OpenAI Skydive in Europe](https://aiklaar.be/en/blog/openai-skydive-europe), or our primer on [what AI agents are](https://aiklaar.be/en/blog/what-are-ai-agents).

| Plan tier (EEA, UK & Switzerland) | Live status (31 Dec 2026) | Billing & usage rules in OpenAI docs | Unpublished gaps as of 31 Dec 2026 |
| --- | --- | --- | --- |
| Plus & Pro (18+) | Live (Plus rollout may still vary by account) | Included; Plus daily dot work limit is temporarily raised and may drop later; Work & Codex delegations count toward those limits | No published daily task or token cap for Plus or Pro |
| Business Standard & Premium | Live subject to workspace eligibility | One personal dot per seat within workspace usage limits | No published per-seat daily quota; no Enterprise residency controls |
| Enterprise, Edu & Healthcare | Enabled by default in eligible workspaces (excluded for UAE residency) | Free through 13 Jan 2027; starting 14 Jan 2027, flat-rate billing begins for all enabled dots; Work & Codex billed separately | No public Enterprise flat-rate price card (OpenAI directs buyers to account reps) |
| Phone texting (iMessage / RCS) | Not available in Europe | Pro beta in US, Canada and Mexico via Linq (not end-to-end encrypted); unavailable on Plus, Business or Enterprise | No European release date announced |

Two operational details on email and channels also split across tiers. On Plus (rolling out), Pro and Business, a dot with its own email address can start new threads and read external customer replies directly. On Enterprise, only the dot owner's own emails reach the dot, meaning external replies must be forwarded manually.

## Admin blind spots: permissions, proactive research and offboarding traps

OpenAI's workspace management guide (20001554) gives Enterprise, Edu and Healthcare admins granular toggles under Workspace settings, Permissions & roles and Workspace capabilities, plus four separate cloud computer switches (Cloud browser use, Cloud network access, Cloud computer use and Use password manager). Dots also require compatible Agent Security settings under Admin Console, Agent Security, Global and Requirements, where Allowed approval policies must include on-request and Allowed approval reviewers must include auto-review.

Even with those toggles configured, six documented admin blind spots catch European governance teams off guard:

- No admin off-switch for proactive research. OpenAI confirms there is no separate workspace control to disable proactive background research. While research tools are read-only and cannot send messages or change plugin content directly, an active dot still scans permitted apps and keeps private notes.
- Enterprise model controls do not apply to dots. Workspace default model settings and model restrictions do not govern which frontier models a dot uses.
- Local computer access and custom rules are off by default on Enterprise, and disabling custom rules does not force every action to request approval; OpenAI's default action rules still run.
- Admin pause stops billing, but not delegated jobs. Pausing a personal dot prevents the user from resuming it and halts Enterprise dot billing, yet separately launched ChatGPT Work, Codex or independently scheduled tasks can keep running.
- Deprovisioning an employee does not delete their dot. Removing a member revokes access, but their dot remains until a workspace owner deletes it (or contacts Support if deletion is blocked).
- Admins cannot inspect personal Activity or Scheduled tabs. When an employee leaves or goes on leave, OpenAI explicitly notes that admins do not gain access to those personal views and Support cannot operate workspace dots or independently confirm that all delegated tasks have stopped.

## European data residency, memory lock-in and the 1Password Business quirk

Three technical rules from OpenAI's residency guide (9903489), privacy FAQ (20001529) and getting-started guide (20001530) deserve direct review by DPOs and security architects.

First, European residency has explicit boundaries. New personal dots in eligible Enterprise workspaces support data residency for long-term data across all data residency regions, and inference residency in Europe (EEA and Switzerland) and the United States. However, OpenAI states plainly that storage and inference residency do not require all cloud-computer activity, external integrations or other processing to stay in-region. Pre-GA dots in data-residency workspaces migrate within 30 days of general availability rather than overnight, and Enterprise Key Management (EKM) applies to long-term data in new dots.

Second, dot memory creates a GDPR deletion quirk. Plugin permissions are shared across ChatGPT, ChatGPT Work, Codex and dots, and dots build persistent context from connected apps. OpenAI confirms that users currently cannot view, edit or delete individual dot memories. Disconnecting a plugin stops future reads without erasing prior context, and even deleting the entire dot leaves separately stored files, Codex threads, Work chats and shared ChatGPT Memories intact. On the positive side, Business, Enterprise and Edu workspaces are excluded from model training by default, and on personal plans in the EEA and UK, OpenAI states it does not currently train models on content a dot retrieves from connected apps (though limited human safety review still applies). When a dot handles third-party personal data in the EEA or UK, OpenAI points directly to its Controller Policy (20001728).

Third, 1Password integration has an unexpected constraint for European companies. OpenAI's setup guide specifies that even inside a ChatGPT Business workspace, signing in with 1Password requires an individual or family account hosted on 1password.com with credentials saved in a Personal or Private vault. European organizations standardized on 1password.eu or managed Business vaults cannot rely on that built-in flow.

## Audit of six English guides: which operational rules get skipped

On 31 December 2026, we reviewed a manual sample of six independent English guides on ChatGPT dots in full: usecarly.com, hellogrowth.ai, toolcolumn.com, aiholics.com, dots101.com and i10x.ai. Because this is a manual sample of active English coverage rather than an exhaustive web crawl, the counts reflect these six publications specifically.

![Coverage matrix across 6 English ChatGPT dots guides on 31 December 2026 showing gaps on 14 January billing, uneditable memories, proactive research controls and EU residency caveats](images/img-02-e7d2a0.webp)

Coverage matrix across 6 English ChatGPT dots guides on 31 December 2026 showing gaps on 14 January billing, uneditable memories, proactive research controls and EU residency caveats

The coverage gap concentrates on workspace governance rather than consumer setup:

- 6 of 6 guides (100 percent) confirm the EEA, UK and Switzerland rollout.
- 4 of 6 (67 percent) note that iMessage/RCS texting is restricted to North America and that mobile web is unsupported.
- Only 2 of 6 (33 percent) highlight the 14 January 2027 Enterprise billing deadline.
- Only 1 of 6 (17 percent) notes that individual dot memories cannot be viewed or deleted, and only 1 of 6 (17 percent) notes that admins cannot switch off proactive research separately.
- 0 of 6 (0 percent) mention OpenAI's explicit caveat that EU storage and inference residency do not keep all cloud-computer activity or external integrations inside Europe.

## Rollout decision framework: four actions before 14 January 2027

Rather than leaving default-on Enterprise dots running unmonitored or blocking every team blindly, European IT and operations leads can close the main risks in four steps.

![Four-step European IT and workspace admin playbook before 14 January 2027 ChatGPT dots billing begins](images/img-03-16c4d8.webp)

Four-step European IT and workspace admin playbook before 14 January 2027 ChatGPT dots billing begins

1. Audit active Enterprise dots and confirm flat-rate pricing before 13 January 2027: check Workspace analytics for enabled-dot counts (not just daily active users, since background work does not register as DAU) and pause or revoke unused grants across all roles so unexpected billing does not trigger on 14 January.
2. Restrict capabilities to a pilot role first: keep Allow local computer access and Use custom rules disabled initially, review Agent Security requirements, and verify which shared ChatGPT plugins pilot users already connected.
3. Draw a clear residency and GDPR boundary: prohibit connecting regulated client databases, HR records or sensitive financial systems to a personal dot until your DPO accepts both the cloud-computer residency caveat and the inability to delete individual dot memories.
4. Add dots to your offboarding runbook: require managers to review Slack bot identities, app tokens, local desktop links and delegated Work or Codex schedules whenever a dot owner leaves.

Skip ChatGPT dots entirely for deterministic daily workflows, shared team queues or regulated client processing that require centralized auditability and per-record deletion. Those jobs belong in dedicated API workflows rather than a single-owner personal agent.

## Frequently asked questions

### 1How do Enterprise admins stop ChatGPT dots from billing on 14 January 2027?

OpenAI enables dots by default in eligible ChatGPT Enterprise workspaces, free through 13 January 2027, with billing starting on 14 January 2027 for all enabled, unpaused dots. Workspace owners and admins can either apply an admin pause to individual dots or remove every Use dots permission grant across workspace defaults and custom roles; both actions stop billing until access or the dot is reactivated.

### 2Can a workspace admin disable proactive background research for dots?

No. OpenAI's workspace management guide (20001554) explicitly states that there is no separate admin setting to turn off proactive research. If a member's dot is enabled, it can read permitted connected sources and store private research notes on its own, though research tools cannot directly send messages, modify plugin content or control a browser.

### 3Does EU data and inference residency keep all dot activity inside Europe?

No. Eligible Enterprise workspaces support data residency for long-term dot data and inference residency in Europe (EEA and Switzerland). However, OpenAI's residency documentation (9903489) explicitly warns that these controls do not require all cloud-computer activity, external integrations or other processing to remain in-region, and pre-GA dots migrate within 30 days rather than instantaneously.

### 4What happens to an employee's dot when they leave the company?

Deprovisioning or removing a member revokes their access, but OpenAI warns that it does not automatically delete their dot or confirm that separately delegated ChatGPT Work, Codex or scheduled tasks have stopped. Because admins cannot view a member's personal Activity or Scheduled tabs, offboarding requires a manual check of app connections, Slack identities, local computers and separate tasks.

### 5Do Enterprise model restrictions or 1Password Business vaults work with dots?

Neither works as expected. OpenAI states that Enterprise model controls and default model settings do not apply to dots (which draw on GPT-6 Astra and GPT-6.1 Terra). For 1Password sign-in on Plus, Pro and Business, OpenAI's help article specifies an individual or family account hosted on 1password.com with logins in a Personal or Private vault, not a Business vault or 1password.eu.

### 6What pricing and feature details has OpenAI left unpublished for Europe?

As of 31 December 2026, OpenAI has not published public flat-rate prices for Enterprise dots (directing customers to account representatives), exact daily work quotas on ChatGPT Plus or Business, or a European launch timeline for iMessage and RCS texting (currently a limited US, Canada and Mexico Pro beta).

### 7Can European employees text their ChatGPT dot via iMessage or RCS?

No. According to OpenAI's Getting started with your dot Help Center page, texting via iMessage or RCS is a limited beta for Pro users in the United States, Canada and Mexico only. It is not available on Plus, Business or Enterprise workspaces, and OpenAI has not published a European rollout date.

### 8Does OpenAI train models on data a dot retrieves from connected apps in Europe?

For ChatGPT Business, Enterprise and Edu workspaces, OpenAI excludes workspace data from model training by default. On personal Plus and Pro plans in the EEA and UK, OpenAI's Dots privacy FAQ states that it does not currently use content a dot retrieves from connected apps to train models, though conversations still follow the Improve the model for everyone setting.

If your team needs a European governance review of ChatGPT workspaces before 14 January 2027 or wants to move repeatable tasks into controlled automations, explore how to [hire an AI consultant](https://aiklaar.be/en/services/hire-ai-consultant) at AiKlaar or [contact us directly](https://aiklaar.be/en/contact).

Primary OpenAI sources verified live on 31 December 2026:

- OpenAI (29 September 2026, updated 3 November & 14 December 2026): [Introducing dots](https://openai.com/index/introducing-dots/)
- OpenAI (2 December 2026): [Bringing dots to more people in ChatGPT](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)
- OpenAI Help Center (updated 31 December 2026): [Getting started with your dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
- OpenAI Help Center (updated 31 December 2026): [Managing dots in ChatGPT workspaces](https://help.openai.com/en/articles/20001554-managing-dots-in-chatgpt-workspaces)
- OpenAI Help Center (updated 31 December 2026): [Dots privacy, security, and safety FAQs](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)
- OpenAI Help Center (updated 31 December 2026): [Data residency and inference residency for ChatGPT](https://help.openai.com/en/articles/9903489-data-residency-and-inference-residency-for-chatgpt)
- OpenAI Help Center: [Controller Policy](https://help.openai.com/en/articles/20001728-controller-policy)

Written by

Taki is een digitale strateeg met meer dan vijftien jaar ervaring in customer experience technologie en AI-toepassingen voor internationale organisaties. Hij bouwde meerdere digitale platformen op en leidt vandaag innovatieprojecten op het snijvlak van AI en klantbeleving.

[More about Taki](https://aiklaar.be/wie-zijn-we#taki-tsaklanos)[LinkedIn](https://www.linkedin.com/in/takitsaklanos/)

Further reading
