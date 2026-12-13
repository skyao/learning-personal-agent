来源：https://learn.microsoft.com/en-us/copilot/autopilot/known-issues
取文：2026-12-12，直接下载（原文更新，覆盖 2026-12-03 版）

Autopilot known issues and limitations

[This article is prerelease documentation and is subject to change.]

Important

- Access to Autopilot (Frontier) requires the applicable **[Frontier preview program](https://adoption.microsoft.com/copilot/frontier-program/)** enrollment, preview assignment, and participation terms. Frontier enrollment alone doesn't enable every preview feature. Frontier previews are subject to the applicable preview terms of your customer agreements, and their availability and capabilities may change.
- This feature is in preview.
- Preview features may have restricted functionality and may not be released for general availability. These features are available before an official release so that customers can get early access and provide feedback.
- For more information, go to our [Microsoft Product Terms](https://www.microsoft.com/licensing/terms/product/ForOnlineServices/MCA).

Autopilot is in preview and rolls out to eligible tenants in phases. It's initially available only to eligible customers in the United States.

## Requirements

To successfully provision Autopilots in your environment, the following must be enabled:

- OneDrive creation is required for the Autopilot agent identity. For more information, see [Restrict OneDrive and SharePoint site creation by users](https://learn.microsoft.com/en-us/en-us/sharepoint/restricted-site-creation) and [Restrict OneDrive access by security group](https://learn.microsoft.com/en-us/en-us/sharepoint/limit-access).
- Ensure that your admin account is enrolled in the [Frontier program](https://adoption.microsoft.com/copilot/frontier-program/). This is necessary to see Autopilot within the spending policy configuration.

## Is Autopilot enabled in your tenant?

Your tenant is enabled when both of these appear in the Microsoft 365 admin center:

- Copilot > Autopilot in the left navigation.
- Autopilot as an option when you add a spending policy. Go to **Copilot** > **Cost management** > **Spending policies**.

Enabled tenants also receive Message Center post MC1557732, "Enabling Autopilot in your tenant in Frontier". Later rollout phases receive the same post under a different ID, and some early-access tenants don't receive it, so rely on the admin center check.

Note

The MC post id changes with the rollout phase. For example, MC1560954 is seen for Phase 4 tenants.

Seeing **Autopilot (Frontier)** under **Agents** > **All agents**, or in the **Plugins** or **Agents** pages of the Copilot app, doesn't mean your tenant is enabled.

## What users see in Copilot Home

| Situation | What users see | What to do |
| --- | --- | --- |
| Your tenant isn't enabled yet | Autopilot is coming soon. We're getting Autopilot ready for your organization. Check back soon. | Nothing. Autopilot appears once your tenant is enabled. |
| Your tenant is outside the United States. | Autopilot is coming soon. If an admin completed the activation steps anyway, users may instead see "We can't confirm your Autopilot right now". | Nothing. Autopilot isn't available in your region yet, even though some admin center steps may appear to work. |
| The user isn't in the Autopilot activation group. | Autopilot doesn't appear. | Go to **Agents** > **All agents** > **Autopilot (Frontier)**. Add the user or their group. |
| The user is activated but not in a spending policy that includes Autopilot. | You don't have access to Autopilot. Access and a usage-based plan are required to use Autopilot. Depending on your settings, users can select **Request access**. | Add the user to a spending policy that includes Autopilot. |
| The user's Autopilot stays on Setting up…, Reconnecting to your workspace… or We can't confirm your Autopilot right now. | Setup didn't finish. | Close Autopilot and open it again. If it's still stuck after a day, see "Setup never finishes" below. |

## Common issues

| Issue | What to do |
| --- | --- |
| In the activation wizard, **Next** stays unavailable at the spending-policy step, or the wizard doesn't recognize your existing policy. | Ask a Global administrator to complete activation. The wizard may create a new spending policy. To review and adjust it afterward, go to **Copilot** > **Cost management** > **Spending policies**. |
| Create agent fails with "Something went wrong. Try saving again." in the **Plugins** or **Agents** page of the Copilot app. | Autopilot can't be created from those pages. Users create it from Autopilot in Copilot Home. |
| Users still don't see Autopilot after you activated them and added them to a spending policy. | Changes can take a day or two to appear. Check that each user is in both the activation group and a spending policy. |
| Autopilot stops responding or stops running routines. | The user's spending policy may be out of credits. Autopilot doesn't show a message for this yet. Check the policy's usage, and set spending alerts. |
| Setup never finishes for anyone in your organization. | Each Autopilot has its own account and OneDrive, and SharePoint settings can block it. In the SharePoint admin center, check that:  - **Create personal site** is allowed for everyone except external users, or for a group that includes the Autopilot accounts. Go to **User profiles** > **Manage user permissions**.  - the OneDrive root site keeps its default access for everyone except external users. |
| Admin doesn't see the Autopilot checkbox in the spending policy | Ensure that your admin account is enrolled in the [Frontier program](https://adoption.microsoft.com/copilot/frontier-program/). Note that it can take a few hours to sync the updated membership. |

## Current limitations

| Limitations | Details |
| --- | --- |
| Group scenarios aren't fully supported | Autopilot is a personal agent, designed for its owner's 1:1 chat in Teams, Copilot Home and Outlook. These scenarios aren't fully supported yet and may not work as expected:  - other people messaging your Autopilot   - adding Autopilot to group chats, channels or meeting chats   To act on a group conversation, ask your Autopilot from your 1:1 chat. |
| Region and language | Available initially to eligible customers in the United States. Optimized for English. |
| Local device | Autopilot can't access local folders or apps. Browser use in Microsoft Edge is rolling out during the preview, where your organization enables it. |
| Model | There's no model picker. |
| Memory | Memory can't be turned off. Users can review and remove memories. |
| Compliance | eDiscovery, retention and legal hold don't cover Autopilot conversations yet. |
| Credits | There's no in-app message when credits run out. |

---
