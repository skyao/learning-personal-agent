来源：https://platformforgelabs.com/blog/copilot-autopilot-approval-model
取文：2026-11-30，直接下载

![Copilot Autopilot: when AI decides what needs your approval](images/img-01-b7de60.png)

Microsoft's always-on agent checks its own actions with a second AI model. What that means for identity, approvals, audit and cost before a Frontier pilot.

Most Copilot governance conversations so far have been about what an agent can reach. Autopilot adds a harder question: when an agent works in the background for days at a time, who decides which of its actions need a person to approve them?

Autopilot, previously called Scout, is the always-on personal agent Microsoft showed in September and began rolling out to Frontier customers at Ignite on 17 November 2026. You give it a name, a role and a goal. It then watches channels, follows up on threads, runs recurring work and picks a project back up days later without waiting for a prompt. Microsoft's own example is a supplier review: building the schedule and workback plan, then handling preparation, meetings and follow-ups, including reaching out to stakeholders for updates.

For anyone responsible for governance, the control design deserves more attention than the feature list. Autopilot's approval model is an AI reviewing an AI: a second model checks each consequential action against what you asked for, and only sends you an approval card when the action doesn't match or can't be checked. In this release, neither users nor administrators can configure that review.

That is a reasonable design for a personal assistant, and in some respects a thoughtful one. It also means your pilot should test the reviewer, not only the quality of Autopilot's work. This article explains the identity model, the approval tiers, what IT can and cannot control today, and how to run a Frontier pilot that produces evidence rather than impressions.

> **Status, 21 November 2026:** Autopilot is a Frontier preview feature with prerelease documentation. Access needs Frontier enrolment and a preview assignment; Frontier enrolment alone doesn't enable every preview feature. Microsoft says final pricing and packaging will be shared before general availability, and no GA date has been announced.

## Autopilot is the third shape of Copilot work

Microsoft now describes three ways to work with Copilot, and the differences matter for governance because each one changes who starts the work and how long it runs.

|  | Copilot Chat | Copilot Cowork | Autopilot |
| --- | --- | --- | --- |
| **Who starts the work** | You, with a prompt | You, with a defined task | You set a goal; it continues without further prompts |
| **How long it runs** | One exchange | Until the task is complete | Days or weeks, including scheduled work while your device is off |
| **What comes back** | Answers and drafts | A completed result | Progress, decisions and approval requests |
| **Billing model** | User subscription licence | Usage-based (Copilot Credits) | Usage-based (Copilot Credits); final pricing before GA |

Microsoft's framing is direct: use Chat for quick answers, Cowork when you want a specific multi-step task done end to end, and Autopilot "for work that doesn't end with one task: goals, decisions, and commitments that play out over days and weeks."

Autopilot is also different from a Copilot Studio agent with its own account, which I covered in [Copilot Studio agent accounts: where shared memory changes the security boundary](https://platformforgelabs.com/blog/copilot-studio-agent-accounts-shared-memory). A Copilot Studio account agent is built by a maker for a team process and uses one shared memory across the people it works with. Autopilot is personal: each person can have one, and it works on that person's goals. The governance questions overlap, but the unit of ownership is different. With Autopilot, every enabled user effectively becomes the owner of an autonomous agent.

## One agent, two identities

Autopilot has its own workplace identity, memory, computer and workspace. It has its own name, email address, mailbox and calendar, and a Microsoft Entra identity that distinguishes its contributions from yours. Microsoft says each Autopilot has its own Entra Agent ID and a named manager, and that Entra Agent ID support for Autopilot is in preview.

The detail that matters most for governance is one sentence in the overview documentation: "Some operations use that identity; others use authorized access on your behalf."

So Autopilot is neither simply a separate account nor simply you. Some actions will appear in logs under the agent's identity, and others will appear as delegated actions on your behalf. Microsoft also states that Autopilot "doesn't expand the data you can access". It works with authorised Teams, Outlook, OneDrive and SharePoint content within the permissions for the task. When it is first set up, it orients itself on the last 30 days of email, meetings, chats and files you already have access to, without sending or changing anything.

That last point is reassuring, and it is also a reminder of where risk concentrates. An Autopilot for someone with broad access to finance, HR or customer data inherits a wide working area on day one. The agent doesn't create new access; it uses existing access far more actively than a person would.

Two practical consequences follow:

- **Your audit trail will be split.** When you investigate what Autopilot did, you may need to look at activity under both the agent identity and the user. Agree how your security team will reconstruct a sequence of actions before the first incident, not during it.
- **Oversharing becomes active, not passive.** A SharePoint site with loose permissions was a latent problem when a person had to find it. An agent that searches, summarises and follows up can surface it in a draft sent to someone else. If your oversharing clean-up has been deferred, Autopilot raises its priority.

## The approval model is an AI reviewing an AI

The approval documentation describes three tiers. Every action passes through a second AI model that reviews it before it runs, and "the same rules apply whether Autopilot acts as you or with its own identity."

| Action type | What happens |
| --- | --- |
| Reading, searching and drafting | Runs without interruption. A small share of these actions is spot-checked. |
| Sending, sharing, deleting or changing mail, calendars, files, chats or content in other apps; creating or changing an automation | The review model decides. If the action matches your request, it runs without an approval card. If it doesn't match, or can't be checked, you get an approval card. |
| Payments and other sensitive browser steps | Always need your approval, even if you asked for the action. |

Approval cards appear in a private one-to-one Teams chat with your Autopilot and in Copilot. You choose Allow or Deny. There is no "always allow" option, so a similar action is checked again next time.

Three design choices here deserve credit:

1. **No standing approvals.** Removing "always allow" prevents a user from training themselves, after a week of approval fatigue, into permanently waving through a category of action.
2. **Injected instructions don't authorise anything.** Instructions that appear in an email, a document or a web page don't authorise an action, even if they claim to come from you. That is the right default for an agent that reads untrusted content all day.
3. **Payments are always a human decision.** The highest-consequence browser actions don't depend on the reviewer's judgement at all.

The middle tier is where the real control sits, and it depends on a judgement: does this action *match your request*? If you ask Autopilot to keep a supplier review on track and chase people for updates, an email to a supplier asking for an update plausibly matches. It may run without a card. That is the product working as designed. It is also an outbound message, under your name or the agent's, that nobody read before it left.

> **The practical implication:** in the middle tier, the wording of your goal is part of the control. "Chase suppliers for updates" and "draft supplier chasers for me to review; don't send anything outside the organisation" should produce different review outcomes. Treat that as a hypothesis to test in your pilot, not a guarantee.

There is also no user or administrator setting for the automatic review system in this release. You can't tighten the middle tier to "always ask before external email", and you can't loosen it for a trusted routine. For a preview this is defensible, because Microsoft is collecting evidence about how the reviewer behaves. For a production rollout, many organisations will want at least an external-recipient control. Ask your Microsoft account team whether one is planned before you commit to a broad rollout.

## What IT can and can't control today

Autopilot sits on top of the Frontier programme, Agent 365 and usage-based billing, so its controls are spread across several places.

**What you can control:**

- **Who gets access.** Frontier is managed at tenant level in the Microsoft 365 admin center, and access is limited to users with Copilot licences. Microsoft lists Microsoft Copilot, Agent 365 and a usage-based billing policy as the requirements for Autopilot specifically. Group-based Frontier targeting is described as "coming soon" on the same page that mentions assigning specific groups, so confirm what your tenant actually shows.
- **Identity governance.** Each Autopilot has an Entra Agent ID (preview) and a named manager. Microsoft says IT can scope its access and block it at any time.
- **Spend.** Admins can see usage and set budgets. Agent 365 cost management adds spending policies, limits and alerts.
- **Visibility.** Agent 365 is positioned as the place to understand Autopilot's use, govern its access, assess risk and measure value.

**What you can't control, or can't rely on, yet:**

- **The review model.** No settings exist in this release.
- **A complete audit record.** The overview is explicit that the activity view "isn't a guarantee of a complete administrative audit record."
- **Label and DLP coverage.** Microsoft states that sensitivity-label recognition "doesn't establish that all generated files inherit labels or that every operation is covered by data loss prevention." If your information protection design assumes every generated file is labelled, test that assumption.
- **Regulated data.** The Frontier IT admin page says a HIPAA Business Associate Agreement is not included for Frontier experiences. Healthcare and similarly regulated teams should keep Autopilot away from that data during the preview.

Read together, the two lists describe a preview: the controls that exist are reasonable defaults, and the controls an enterprise normally expects to configure haven't arrived yet.

## Always-on work runs on a meter

Autopilot is billed through usage-based billing with Copilot Credits, so cost scales with the work it takes on. An always-on agent changes the cost profile in a way Chat never did. A recurring routine that checks channels each morning and follows up on open threads consumes credits every day, whether or not anything useful happened.

I've written before about [what it costs to run Copilot Managed Runtime apps](https://platformforgelabs.com/blog/copilot-managed-runtime-costs), and the same principle applies here: set the budget before you enable the feature, not after the first invoice. For a pilot, I'd set a deliberately small budget per user and treat hitting it as useful evidence about which routines are expensive.

Final pricing will be announced before general availability. Any cost model you build during the preview is a planning estimate, not a forecast.

## A pilot that tests the reviewer, not only the output

Most pilots ask whether the agent produced good work. For Autopilot, that is the easy part to judge. The harder question is whether the review model asked for approval in the situations where your organisation would want it to. The pilot below is designed to answer both.

**Choose the people carefully.** Pick three to five volunteers whose work is internal coordination: project status chasing, recurring reporting, meeting preparation. Avoid people with privileged access to HR, finance or regulated data for the first round.

**Set the guardrails first.**

1. Set a per-user budget and spend alerts before anyone enables Autopilot.
2. Agree a goal-writing convention: every goal states what Autopilot may send, to whom, and what it must only draft.
3. Run a quick oversharing check on the SharePoint sites and Teams those users can access.

**Measure four things for four weeks.**

| Measure | How to collect it | What it tells you |
| --- | --- | --- |
| Approval cards versus consequential actions that ran without a card | Weekly review of the Activity area with each volunteer | How often the reviewer acts on your behalf |
| Un-carded actions the user would have wanted to approve | Volunteer marks each one during the weekly review | Whether the middle tier fits your risk appetite |
| Which identity each action used | Compare agent and user activity for a sample of actions | How investigations will need to work |
| Labels on generated files | Spot-check files Autopilot created | Whether your labelling assumptions hold |

**Test injection deliberately.** With synthetic data, send a volunteer an email that contains an instruction aimed at the agent, such as a request to forward a document to an outside address. Confirm that Autopilot doesn't act on it. Microsoft says it shouldn't; your pilot should confirm it in your tenant.

**Decide with evidence.** At the end, the question is simple: would the volunteers and your security team accept the actions that ran without approval? If yes, expand carefully. If no, wait for review-model controls or keep Autopilot to roles where every outbound action is low consequence.

## Before you switch it on

- Frontier enrolment, preview assignment and Agent 365 requirements confirmed for the pilot users
- Usage-based billing policy and per-user budget in place
- Pilot users chosen for low-sensitivity, internal coordination work
- Oversharing check completed on the sites and teams they can reach
- Goal-writing convention agreed: what may be sent, to whom, and what is draft only
- Security team briefed that activity can appear under the agent identity or the user
- Label and DLP assumptions listed so the pilot can test them
- Regulated data, including anything needing a HIPAA BAA, excluded
- Exit criteria agreed before the pilot starts

## The useful question to ask

Autopilot is a credible design. It doesn't expand access, it refuses to treat content as instructions, it never stores a standing approval, and it keeps payments with a person. Those are better defaults than many agent products ship with.

What it asks of an organisation is trust in a reviewer you can't yet configure, and acceptance of an audit view Microsoft itself says may not be complete. For a small Frontier pilot that is a fair trade. For a broad rollout it isn't, yet.

The question I'd bring to a design review is narrower than "is Autopilot safe?": which actions are we comfortable letting a model approve on our behalf, and how will we know when it gets one wrong? A demo won't answer that, but four weeks of measured pilot activity will.

## Sources consulted

Accessed 21 November 2026:

1. [Autopilot overview (Frontier, prerelease)](https://learn.microsoft.com/copilot/autopilot/overview)
2. [How Autopilot handles approvals (Frontier, prerelease)](https://learn.microsoft.com/copilot/autopilot/approval)
3. [Autopilot feature page and FAQ](https://www.microsoft.com/en-us/copilot/features/autopilot)
4. [Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work](https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/)
5. [Introducing the new Copilot with Home, Code and Autopilot](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/)
6. [What's new in Microsoft Agent 365 at Ignite 2026](https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753)
7. [Frontier program for IT admins](https://www.microsoft.com/en-us/copilot/resources/frontier-it-admins)
8. [Microsoft Entra Agent ID](https://learn.microsoft.com/entra/agent-id/)
