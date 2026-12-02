来源：https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents
取文：2026-12-01，直接下载（extract.py main，从「# 标题」起到「## Feedback」前止；原文 2026-12-01 更新，见 index.md 收录说明）

Microsoft 365 Resources for Agents equips supported agents with their own identity (agent account), email address, and secured Microsoft 365 resources to work across supported Microsoft 365 experiences.

- Supported agents are equipped with persistent access to their own mailbox, calendar, and OneDrive workspace for file storage.
- Built-in protections via Microsoft Defender for Office 365 and Defender for Cloud Apps secure the agent's persistent access and ongoing use of Exchange and OneDrive workspaces.
- Supported agents can use Work IQ to access Microsoft 365 experiences like Word, Excel, and PowerPoint independently.

## Available plans

Microsoft 365 Resources for Agents is a resource enablement method for supported agents, not a user license1. Resources are provisioned automatically for each supported agent user instance, and charges are billed consumptively via Copilot Credits. The hiring manager responsible for the agent must meet the requirements in Licensing terms.

## Feature availability

| Feature | Autopilot | Sales Development Agent and Service Agent | Copilot Studio |
| --- | --- | --- | --- |
| Own account for the agent | Yes | Yes | Yes |
| Mailbox and calendar | Yes | Yes | Yes |
| OneDrive workspace for file storage | Yes | Yes | Yes |
| Built-in protections for Microsoft 365 resources via Defender for Office 365 and Defender for Cloud Apps2 | Yes | Yes | Yes |
| Work IQ access to supported Microsoft 365 experiences (for example, Word, Excel, PowerPoint, and Teams) | Yes | Yes | Yes |
| Public Preview availability3 | November 30, 2026 | December 3, 2026 | December 3, 2026 |

1 Microsoft 365 Resources for Agents is visible in PowerShell. Microsoft 365 Resources for Agents provisions resources to agents and enables consumption; this resource enablement method is not a manageable license.

2 Protections apply to the agent's ongoing use of its Exchange and OneDrive workspaces.

3 Availability is for Frontier customers only. Consumption billing begins when each product becomes available.

## Billing information

All charges are billed consumptively via Copilot Credits:

- The agent account, email address, and persistent access to Microsoft 365 resources (for example, Exchange and OneDrive workspaces) have a recurring charge of 100 Copilot Credits per agent per month.
- All agent activity is billed consumptively. This includes:
  - Use of the agent's standalone Microsoft 365 resources, such as sending/receiving emails and storing work deliverables over time.
  - Applicable protections for the agent's ongoing use of its Exchange and OneDrive workspaces.
  - Any model, context, tools, or runtime usage.

## Licensing terms

**All licensing terms apply to Public Preview. Additional requirements and Security guidance may apply for Global Availability.**

Public Preview customers must be enrolled in the Frontier program, which requires the tenant has at least one Microsoft 365 Copilot or E7 license.

### Product-specific requirements for Public Preview

- **Autopilot**: The person responsible for the Autopilot (that is, the accountable user to whom the agent is assigned) is required to have a Microsoft 365 Copilot license and consumption billing enabled. Availability is initially limited to eligible US customers.
- **Sales Development Agent and Service Agent**: The person responsible for the agent (that is, the accountable user to whom the agent is assigned) is required to have consumption billing enabled.
- **Copilot Studio**: The maker building the agent (that is, the accountable user to whom the agent is assigned) is required to have consumption billing enabled.

In addition, the following controls are **required for all products above**:

- **Identity platform**: Microsoft Entra Agent ID (provisioned automatically).
- **Isolated runtime environment**: Microsoft Execution Containers (MXC).
- **Immutable audit logs and cost management**: Microsoft 365 audit logs and Agent 365 cost management.

The following controls are **highly recommended**:

- **Access and authorization governance**: Microsoft Entra ID Governance (least-privileged access), Microsoft Entra Global Secure Access (tool, MCP, and data inspection), and Microsoft Entra Conditional Access.
- **Data security and insider risk**: Microsoft Purview Data Loss Prevention and Microsoft Purview Insider Risk Management.
- **Threat protection**: Microsoft Defender XDR and Dynamic Agent Risk.

For the most secure configuration, the following controls **are also recommended**:

- **Agentic security**: Microsoft Perception (limited preview), Microsoft Entra Conditional Access dynamic controls (limited preview), Microsoft Entra ID Governance dynamic permissions (limited preview).
