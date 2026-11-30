来源：https://blog.ciaops.com/2026/11/24/how-to-enable-copilot-autopilot-in-your-tenant-step-by-step/
取文：2026-11-30，直接下载

How to Enable Copilot Autopilot in Your Tenant, Step by Step

![Tilt-shift miniature view of a coastal harbour town at golden hour with a ferry crossing calm water](images/img-01-d33c77.png)

In [Scout, Now Autopilot: How Microsoft’s Always-On Agent Really Works](https://blog.ciaops.com/2026/10/27/scout-now-autopilot-how-microsofts-always-on-agent-really-works/) I explained what Autopilot is and why MSPs should understand it before someone goes looking for a download link. This is the hands-on companion: the steps an admin follows to enable it in a tenant, in the order I would do them.

I checked every step below against Microsoft Learn on 24 November 2026. Three things up front. Autopilot is a preview feature in the Frontier program. Microsoft says availability is initially limited to eligible customers in the United States, optimised for English, with new Frontier tenants rolling out over time. And the documentation has moved on since my October post. Microsoft now describes Autopilot as a cloud agent that runs inside Microsoft Copilot, and its requirements page says not to treat instructions for the earlier desktop preview as setup requirements for the cloud experience. The desktop Scout app has its own prerelease admin pages (Frontier, an Intune policy, an attestation and a GitHub Copilot licence). I am not covering that path here.

Where Microsoft has not published a step, I say so rather than fill the gap. Menu names are the ones in the Learn articles. Menus change often in preview, so treat them as a guide.

## Step 1. Check you are eligible, and what it costs to run

Microsoft’s requirements for the person who owns the Autopilot, called the accountable user, are:

- A Microsoft 365 work or school account. Personal Microsoft accounts are not supported.
- A Microsoft 365 Copilot licence assigned to that user.
- Frontier enrolment, and Autopilot (Frontier) activated for them or a group they are in. Autopilot is off by default.
- Usage-based billing turned on, with the user covered by a spending policy that includes Autopilot. Microsoft says a Copilot licence does not include Autopilot usage.

Each enabled user can create one Autopilot. Billing is in Copilot Credits. I have not quoted a price, because I did not find a published per-credit figure in these articles.

### Required and recommended security capabilities

Microsoft also lists security capabilities your organisation must have in place before users work with Autopilot, and others it highly recommends. This guidance applies to the Frontier public preview and may change at general availability.

| Capability | Microsoft solution | Licensing (per Microsoft) |
| --- | --- | --- |
| Required: identity | Microsoft Entra Agent ID | Provisioned automatically |
| Required: isolated execution | Microsoft local (MXC) | Microsoft Intune Plan 1 or Microsoft 365 E3 |
| Required: audit and cost management | Microsoft 365 audit logs | Any Microsoft 365 commercial licence |
| Highly recommended: access governance | Entra ID Governance, Global Secure Access, Conditional Access | Microsoft Entra Suite |
| Highly recommended: data security | Purview Data Loss Prevention and Insider Risk Management | Microsoft Purview Suite or Microsoft 365 E5 |
| Highly recommended: threat protection | Microsoft Defender XDR | Microsoft Defender Suite or Microsoft 365 E5 |

For a small business on Business Premium, that table is worth a conversation before you start. I would not guess which of those licences your customer already holds. Check their actual subscriptions.

## Step 2. Line up the admin roles

Microsoft’s Autopilot admin article says to use an organisational account with the appropriate administrator role for the setting you change. The roles I can confirm from Learn are:

- Frontier enrolment: AI Administrator, Security Administrator or Office Apps Administrator.
- Creating spending policies and choosing a billing method: Global Administrator or Billing Administrator. AI Administrator and License Administrator can edit policies, limits and alerts but cannot create them.
- Read-only review of consumption: AI Reader, Global Reader, License Administrator and other reader roles.

The Autopilot article does not name the exact role for the Activate step in the Agent Registry. Microsoft’s agent governance article says activation requires AI administrator approval and that AI Administrators cannot configure Conditional Access policies. I would use AI Administrator and confirm it works in your tenant. Microsoft also says to use the roles with the fewest permissions and to limit Global Administrator to emergencies.

## Step 3. Fix oversharing before you switch anything on

Autopilot works with the access the user already has, so every oversharing problem you have becomes visible faster. Microsoft is blunt about this. Its own compliance table says labelled email and files are not excluded from what Autopilot can read, and recommends that permissions and encryption are the controls that reliably keep content away from it.

The preparation Microsoft documents for Copilot and agents is in its SharePoint Advanced Management guide:

1. In the SharePoint admin center, go to Policies, then Sharing, and review the sharing settings. Microsoft notes SharePoint’s default is the most permissive.
2. Go to Reports, then Data access governance, and start with the site permissions baseline report. The Everyone except external users report and the sharing links reports show where content is broadly shared.
3. For high-risk sites, use Restricted Content Discovery (Sites, Active sites, the site’s Settings tab) to stop content surfacing in Copilot and agents, or Restricted Access Control (Policies, Access control) to limit access to a group.
4. Archive or delete content you do not need, using site lifecycle management and Purview data lifecycle management.

Microsoft says SharePoint Advanced Management is included with a Microsoft Copilot licence. Some reports, such as sensitivity labels, need E5 or G5.

## Step 4. Enrol the pilot group in Frontier

Frontier is managed at the tenant level, and Microsoft says production tenants can enrol users. The admin article gives these steps in the Microsoft 365 admin center:

1. Go to Copilot, then Settings, then View all.
2. In Search all Copilot settings, type Frontier and select Copilot Frontier.
3. Turn on Frontier, then choose All users or Specific users and groups, and save.

Microsoft’s Frontier article also describes a unified Release preferences experience (Settings, Org settings, Organization profile, Release preferences, Turn on Frontier) that it says is rolling out gradually from mid-November 2026, so you may not see it yet. Frontier changes can take time. Microsoft says it can take up to three hours for Frontier features and agents to be available.

Pick Specific users and groups, and use a Microsoft Entra security group. Microsoft recommends that approach for validating with a small group before broad rollout. Two more settings must permit the experience. In the admin center, under Agent, then Settings, then Agent and plugin access, Allow agents and plugins built by Microsoft must be checked. And Frontier never turns on an AI provider for you, so review Copilot, Settings, AI providers operating as Microsoft subprocessors (see Step 8).

## Step 5. Set up the spending policy

Every user who creates an Autopilot must be covered by a spending policy that includes Autopilot. Without one, or when it runs out, Autopilot stops running and, as Microsoft puts it, does not show the user an explanation. I would set this up before activation.

1. In the Microsoft 365 admin center, go to Copilot, then Cost management, then Configuration, then Spending policies, and select Add spending policy.
2. Name it, choose Identity, and select the pilot group.
3. Under Microsoft Copilot, make sure Autopilot is selected.
4. Set a monthly limit, a per-user limit, or both, and add alerts.
5. Choose the billing method, such as an Azure subscription for pay-as-you-go or prepaid Copilot Credits, then review and save.

If this is your first time using usage-based billing, Microsoft’s billing setup article starts with Cost management and Get Started, and says Global Administrator or Billing Administrator does it. It recommends setting a per-user limit so one person cannot spend all available credits. If a user is in more than one policy, the one with the highest spending limit applies.

## Step 6. Activate Autopilot (Frontier)

1. In the Microsoft 365 admin center, go to Agents, then All agents.
2. Search for Autopilot, select Autopilot (Frontier), and select Activate.
3. Work through the activation wizard: Select users (choose the same pilot group as the spending policy), Spending policy, Security policy, Accept permissions, Memory and personalization, then Review and activate.

Read the Security policy step. It lists default Microsoft Entra, Purview and Defender protections for the agent, and Microsoft warns they are managed in each product and might not be turned on, so check their status there. The Accept permissions step includes a notice that Autopilot can act without per-step confirmation. Take that seriously. Microsoft says you do not need to assign a licence on this page.

## Step 7. What the pilot users do

1. Sign in at copilot.cloud.microsoft, or open the Microsoft Copilot desktop app, with the work account.
2. Select Home, then Autopilot in the left navigation.
3. Select Create your Autopilot, choose a name and appearance, and accept or reject the suggested starter routines.
4. Wait. Provisioning takes 10 to 30 minutes, and the user gets an email and a Teams notification when it is ready.
5. Review the profile Autopilot builds from recent work, then select Looks good or fix what is wrong.

Microsoft’s advice for the first task is to start with a bounded request that does not send messages or change shared information. Something like summarising this week’s discussion and drafting an agenda, with an explicit instruction not to send or change anything. Autopilot also works through a private one-on-one chat in Teams for updates and approvals, and through the Microsoft 365 Copilot, Teams and Outlook mobile apps. Working in a browser needs Microsoft Edge connected to Autopilot, where enabled.

## Step 8. Governance settings to review

These are the points from Microsoft’s admin article that I would walk a customer through before the pilot starts.

### Identity and approvals

Autopilot has its own Microsoft Entra identity. Some operations use it, others use authorised access on the user’s behalf, and it does not expand a user’s access to Microsoft 365 data. Actions are checked by a second AI model. Reading, searching and drafting run without interruption. Sending, sharing, deleting or changing content is decided by the review system, and payments and sensitive browser steps always need the user’s approval. Only the owner’s own messages count as requests, so instructions inside an email or a web page do not authorise anything. Microsoft says there are no admin or user settings for this review system in this release, and that approval cards offer Allow or Deny with no always-allow option.

### Model and data processing

Microsoft says Autopilot runs on GPT-6.1 Sol from OpenAI operating as a Microsoft subprocessor, and falls back to GPT-5.6 Sol hosted in Azure OpenAI if you turn OpenAI off. You can review this in Copilot, then Settings, then AI providers operating as Microsoft subprocessors. Check data residency and EU Data Boundary requirements before broad rollout.

### Compliance coverage is partial

| Capability | Status per Microsoft (preview) |
| --- | --- |
| Audit | Recorded in the unified audit log. Actions with its own identity appear under the Autopilot. File and mail reads on the owner’s behalf appear under the owner. |
| DLP for prompts | Being tested in some tenants. Users see a generic error instead of the policy notice. |
| Sensitivity labels | Labelled content is not excluded. Autopilot can read it. |
| eDiscovery, retention and legal hold | Not available for Autopilot conversations. |
| DSPM for AI and Activity explorer | Autopilot does not appear. |
| Entra and Defender | Conditional Access, ID Protection and access reviews apply to the agent identity. Policies that target All users do not include agent users. |

Two consequences. First, if you rely on a Conditional Access policy, make sure it explicitly covers agent identities. Second, Microsoft suggests considering not enabling Autopilot for users on legal hold or under strict retention requirements. There is also no on/off switch for Autopilot memory in this release. Users review it under Review what [name] knows in the Autopilot panel.

## Step 9. Verify it works

Have a pilot user sign in and check that Autopilot appears under Home. Microsoft says it appears only for users who are activated and covered by a spending policy that includes Autopilot. If it is missing or stops responding, Microsoft’s checklist is: the user’s Frontier assignment, their Copilot licence, the activation scope, spending policy coverage and remaining credits, and the permitted agent and AI provider settings. Allow time for changes, and do not have the user repeatedly create an agent to troubleshoot.

## Step 10. Monitor usage and activity

- Instances: in Agents, All agents, select Autopilot (Frontier), then Instances, to see the Autopilots users have created.
- Credits: Copilot, then Cost management, to track Copilot Credit use. Add alerts to the spending policy.
- Audit: the unified audit log, with the caveats in Step 8.
- Users see a Credits in use indicator, but Microsoft says Autopilot does not show them a count of credits used or remaining. They have to ask you.

Microsoft’s rollout advice is to start with bounded workflows and a limited audience, then check automation outcomes, approvals, failed or uncertain actions and the final files or messages before expanding.

## Step 11. Turning it off

Microsoft is careful here, and so should you be. Removing a user from the activation scope does not remove an Autopilot they already have. To stop an existing one, also remove the user from the spending policy, then block or delete the instance. Blocking a user can take about an hour to reach Autopilot, and work on the owner’s behalf can continue longer, so Microsoft says not to rely on it as an immediate stop.

Microsoft’s agent governance article describes Block and Delete as agent actions in the Agent Registry. Blocking applies across the organisation, and deleted agents are soft-deleted with a 30-day recovery window. I have not confirmed how those general actions behave for an individual Autopilot instance beyond what the Autopilot article says, so test it on a pilot account.

Data is separate. Users manage their own memory and conversations. Administrators cannot delete a user’s Autopilot data. For an approved privacy or compliance request an admin can export it using Microsoft’s export script, which needs temporary access to the user’s OneDrive. Bulk or departing-user deletion goes through Microsoft support.

## Tips for SMBs and MSPs

- Start with three to five people and an Entra security group. Use the same group for Frontier, activation and the spending policy.
- Set a per-user spending limit and alerts on day one.
- Do the oversharing work first. It is the cheapest risk reduction in this whole guide.
- Keep users on legal hold or strict retention out of the pilot.
- Tell users what Autopilot can do without asking, and to review recipients and destinations, because it can act without per-step confirmation.
- Check eligibility first. If your customer is outside the United States, Microsoft says availability is initially limited, so confirm in their tenant before promising anything.
- Do not enable it for a customer tenant on the basis of this article alone. It is preview, and Microsoft says the docs are subject to change.

## What I could not verify

- The exact admin role for the Activate step, as noted in Step 2.
- A general availability date, or pricing for Copilot Credits. Microsoft does not state them in the pages I read.
- Message Center and Tech Community posts. I checked Microsoft Learn, not those sources.
- How Block and Delete behave for individual Autopilot instances beyond the Autopilot article.
- Whether the unified Release preferences page is live in your tenant yet.

### Sources (Microsoft Learn, checked 24 November 2026)

- [Configure Autopilot (Frontier) for your organization](https://learn.microsoft.com/copilot/autopilot/admin-configure)
- [Autopilot (Frontier) requirements](https://learn.microsoft.com/copilot/autopilot/requirements)
- [Get started with Autopilot (Frontier)](https://learn.microsoft.com/copilot/autopilot/get-started)
- [Use Autopilot (Frontier)](https://learn.microsoft.com/copilot/autopilot/using)
- [How Autopilot reviews actions](https://learn.microsoft.com/copilot/autopilot/approval)
- [Autopilot (Frontier) FAQ](https://learn.microsoft.com/copilot/autopilot/faq)
- [Get started with the Microsoft Frontier Program](https://learn.microsoft.com/microsoft-365/admin/manage/get-started-frontier)
- [Governance and lifecycle actions for agents](https://learn.microsoft.com/microsoft-365/admin/manage/agent-actions)
- [Set up usage-based billing for Copilot Credits](https://learn.microsoft.com/copilot/implement/usage-based-billing-copilot-credits-setup)
- [Get ready for Microsoft 365 Copilot and agents with SharePoint Advanced Management](https://learn.microsoft.com/microsoft-365/copilot/get-ready-copilot-sharepoint-advanced-management)
- [Copilot controls security and governance](https://learn.microsoft.com/copilot/implement/copilot-controls-security-governance)
