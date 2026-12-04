来源：https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/CopilotCreditsGuide.pdf
取文：2026-12-04，PDF 直接下载（pdftotext 抽取；用量估算图等图表为 PDF 内嵌图片，已本地化，置于所在页文字末尾，位置为近似放置）

Copilot Credits Licensing Guidance

## Table of Contents

Copilot Credits .................................................................................................................. 3
      Overview.......................................................................................................................................................................................... 3
      Copilot Credit Purchase Options............................................................................................................................................... 3
      Managing Usage and Spend ...................................................................................................................................................... 5
Usage Based Billing Across Workloads................................................................................ 5
      Copilot Cowork .............................................................................................................................................................................. 5
      Copilot Code .................................................................................................................................................................................. 9
      Autopilot ........................................................................................................................................................................................ 11
      Copilot Chat.................................................................................................................................................................................. 13
      Video creation in Microsoft Copilot ....................................................................................................................................... 14
      Copilot in SharePoint and OneDrive ...................................................................................................................................... 16
      Teams Phone Agent ................................................................................................................................................................... 18
      Intelligent Call Delegation ........................................................................................................................................................ 20
      Consecutive Interpretation in Interpreter Agent ................................................................................................................ 21
      Sales Development Agent ........................................................................................................................................................ 22
      Service Agent ............................................................................................................................................................................... 25
      Work IQ APIs ................................................................................................................................................................................ 27
      Microsoft Copilot Studio ...........................................................................................................................................................29
      Microsoft Copilot Managed Runtime .................................................................................................................................... 33
      Microsoft Contact Center Intelligence (CCI) ........................................................................................................................ 35
      Business Applications................................................................................................................................................................. 38
Our commitment to the Microsoft Copilot subscription license ...........................................40
How to Buy Copilot Credits ...............................................................................................40
Appendix A: Offers available in the Microsoft Frontier and Public Preview programs .............42
Appendix B: Change Log ...................................................................................................43

## Using This Guide
Copilot Credits power AI experiences across the Microsoft ecosystem. This guide provides an
overview of how Copilot Credits are consumed and managed. It outlines where credits are
required, how usage is measured, and key considerations that help organizations plan and govern
AI workloads effectively.
For help determining the right technology solution for an organization, including the license
requirements for a specific product or scenario, consult a Microsoft account team or a Microsoft
Certified Partner.
All pricing is in USD and subject to change.

## Additional Information
This guide does not supersede or replace any of the Microsoft Product Terms legal documentation
covering use rights.
Microsoft reserves the right to review or update this document at any time without notice.

## Copilot Credits
Overview
As AI workloads become more advanced, particularly with multi-step, agent-driven scenarios, the
amount of work required to complete a task can vary significantly. This variability is best served by
a usage-based model that aligns cost to the work performed, complementing subscription-based
services with flexible consumption. Copilot Credits serve as the common currency in this usage-
based model, powering AI capabilities across Microsoft offerings. These capabilities span
Microsoft Copilot experiences such as Copilot Cowork, agents and apps built with Microsoft
Copilot Studio, AI-powered capabilities in Dynamics 365 and Power Platform, and Work IQ APIs for
agents and AI solutions.

The number of Copilot Credits consumed for each response, action, or operation depends on the
complexity of the task performed. Copilot Credits are pooled at the tenant level. An organization’s
total cost is based on the sum of Copilot Credits consumed across all supported experiences. This
shared model enables organizations to centrally manage consumption and allocate usage across
scenarios. Copilot Credits are offered through the AI Flex Plan, Microsoft Copilot Studio pay-as-
you-go Copilot Credit meter and the Copilot Credit Pre-Purchase Plan.

## Copilot Credit Purchase Options
    1. AI Flex Plan

         The AI Flex Plan gives customers a flexible way to purchase Copilot Credits and fund other
         eligible consumption through a single monetary commitment. Available with a one-year or
         three-year term, the plan can be applied toward Copilot Credit usage and usage of
         Microsoft Foundry, GitHub AI, and Security Copilot. Customers can pay up front or
         monthly. The AI Flex Plan is available through the Microsoft Customer Agreement for
         Enterprise (MCA).

    2. Microsoft Copilot Studio Pay-As-You-Go Copilot Credit
         The Microsoft Copilot Studio pay-as-you-go Copilot Credit meter enables organizations to
         post-pay based on the actual number of Copilot Credits consumed by agents in a billing
         month. No up-front commitment is required, allowing organizations to scale usage and
         ensure business continuity for critical business processes with flexibility, scalability,
         seasonality, and no interruptions due to overages.
              •   Pricing: $0.01/Copilot Credit
              •   Meter Definition: The Microsoft Copilot Studio pay-as-you-go Copilot Credit meter
                  counts the total number of Copilot Credits consumed by agents. This usage is billed
                  in arrears at the end of the billing month.

         Microsoft Copilot Studio Pay-As-You-Go Copilot Credit Offer Summary

    SKU Description                  Microsoft Copilot Studio Pay-As-You-Go Copilot Credit
    Billing Configuration            Manage spend policy and billing plan (Learn more about billing)
    Meter name                       Microsoft Copilot Studio – Pay As You Go Copilot Credit

     The Microsoft Copilot Studio pay-as-you-go Copilot Credit meter can be provisioned in the
                               Power Platform admin center (PPAC).

    3. Copilot Credit Pre-Purchase Plan (P3)
         Copilot Credit P3 is a one-year pay-upfront purchase option for Copilot Credits. Customers
         purchase a pool of Copilot Credits, which are automatically deducted from the Copilot
         Credit P3 balance. If usage exceeds the available number of credits, customers can
         purchase additional Copilot Credits or be billed on a pay-as-you-go basis. Unused credits
         expire at the end of the annual term.

                             Copilot Credit Pre-Purchase Plan (P3) Pricing Tiers

    Tier                          Copilot Credits                            Discount*
    1                                 300,000                                    5%
    2                                1,500,000                                   6%
    3                                3,000,000                                   7%
    4                                15,000,000                                  8%
    5                                30,000,000                                 10%
    6                                75,000,000                                 12%
    7                               150,000,000                                 14%
    8                               225,000,000                                 17%
    9                               300,000,000                                 20%
   *Effective January 1, 2027, the tiered discounts shown above will no longer apply.

                              Copilot Credit Pre-Purchase Plan Offer Summary

    SKU Description             Microsoft Copilot Studio
                                Manage billing configuration and billing plans (Learn more about
    Billing Configuration
                                billing.)
    SKU name                    Copilot Credit Pre-Purchase Plan (P3)

        The Copilot Credit Pre-Purchase Plan (P3) can be provisioned in the Azure admin portal.

Both the Microsoft Copilot Studio pay-as-you-go and the Pre-Purchase Plan (P3) purchasing
constructs will decrement the Microsoft Azure Consumption Commitment (MACC).
Please refer to the Microsoft Copilot Studio Licensing Guide for more information on other
purchasing constructs (e.g., Microsoft Agent Pre-Purchase Plan (P3), Microsoft Copilot Studio
License (Copilot Credit Pack).

## Managing Usage and Spend
Copilot Credit usage is centrally managed through the Microsoft 365 admin center (MAC), giving
administrators the capabilities to govern AI consumption across workloads, services, and agents.
Administrators can monitor spend and usage, configure spend policies, define usage thresholds,
and manage Copilot Credits allocation across the organization. MAC provides the FinOps controls
to help organizations scale AI adoption while maintaining visibility into consumption and cost
management. Learn more about managing usage-based billing in MAC.

Microsoft provides Copilot Credit estimators to help organizations model potential consumption
and spending. Select the estimator that supports the workload or agent type being evaluated.

  Estimator                                       Use for

                                                  Copilot Cowork and Microsoft Copilot harness in
  Copilot Credit Estimator
## Microsoft Copilot Studio

                                                  Copilot Studio agents, Dynamics 365 agents, Microsoft
  Copilot Credit Estimator for agents
                                                  365 agents, and other supported agent experiences

These estimators provide informational estimates and do not guarantee final costs. Additional
workloads may be added as estimator support expands.

Usage Based Billing Across
Workloads
The sections below detail usage-based billing through Copilot Credits across Copilot Cowork,
Copilot Code, Autopilot, Copilot Chat, Video Creation in Microsoft Copilot, Copilot in SharePoint
and OneDrive, Teams Phone Agent, Intelligent Call Delegation, Consecutive Interpretation in
Interpreter Agent, Sales Development Agent, Service Agent, Work IQ APIs, Microsoft Copilot Studio,
Microsoft Copilot Managed Runtime, Microsoft Contact Center Intelligence, and Business
Applications.

## Copilot Cowork
Copilot Cowork is an agentic system that plans, executes, and delivers real work. Describe the
outcome, and Cowork does the work, building apps, sending emails, scheduling meetings, creating
documents, posting in Teams, and managing files, while maintaining user oversight. Grounded in
Work IQ and operating within Microsoft 365's security and governance boundaries, Cowork runs
multi-step work autonomously at enterprise scale.

How Copilot Cowork uses Copilot Credits
Users rely on Cowork for complex, multi-step work across apps that runs autonomously. Credit
usage scales with task complexity, driven by intermittent steps and capabilities involved.
Copilot Credit usage for a given task varies based on the mix of four cost buckets:
   • Models—AI models chosen for each task, which can vary depending on the level of quality,
       speed, and cost that the task demands
   • Context—Understanding of the people, roles, and collaboration patterns behind the work,
       drawn from emails, files, meetings, and past interactions
   • Runtime—A managed cloud orchestration that runs agents and keeps them working across
       tasks, including long-running work
   • Tools—Actions the system takes to get work done, including sending emails, scheduling
       meetings, updating documents, and more

                      Here is an illustrative view of how Cowork uses Copilot Credits.

Copilot Cowork tasks and task types
Copilot Credit consumption varies based on the type and complexity of the task being performed.
This section provides estimated consumption for representative task types.

![图（PDF 第 7 页）](images/fig-p07.jpg)

These figures are rough planning estimates. Actual credit consumption will vary based on workflows and usage patterns.

Microsoft Copilot Studio agents and workflows in Cowork
(Public Preview)
Users can create Microsoft Copilot Studio agents and workflows using natural language in Copilot
Cowork. Authoring activities are considered Copilot Cowork usage and follow its usage-based
billing model. When these agents or workflows are executed, the resulting consumption is
considered Microsoft Copilot Studio usage.

Apps in Copilot Cowork
    a. Build apps
         With Cowork, users can leverage a secure, governed way to build apps using natural
         language. Users describe the app they want to create, and Cowork generates the data
         schema and user interface required for the app.
         Apps built in Copilot Cowork are billed through Copilot Credits usage-based billing. Copilot
         Credit consumption varies based on the large language model (LLM) used, the complexity
         of the app, and the amount of generation and iteration involved during creation.

         Apps in Copilot Cowork scenarios and estimated costs

![图（PDF 第 8 页）](images/fig-p08-1.jpg)

![图（PDF 第 8 页）](images/fig-p08-2.jpg)

1. Actual credit usage for building an app varies based on the LLM model used, complexity of the app, and the amount of generation and
iteration involved during authoring.
                                           These figures are rough planning estimates.

     b. Host, run and manage apps
          Apps built in Copilot Cowork are deployed to the Copilot Managed Runtime host. See
          Microsoft Copilot Managed Runtime for licensing, scenarios, and estimated costs.

Learn more about building apps in Cowork.

Managing Copilot Cowork usage and spend
To help organizations translate this model into practical planning, the simplest way to estimate
Cowork usage is by first sizing the number of users, then modeling usage intensity across light,
medium, and heavy profiles, and finally applying estimated consumption per prompt. This
approach provides a way to forecast usage based on expected behavior.

Estimating Copilot Credits for Cowork:
    1. Determine number of Cowork users (grouped by persona)
    2. Estimate number of prompts per persona (across light, medium, and heavy prompts)
    3. Apply an average price per prompt (across light, medium, and heavy prompts)

Result: Estimated monthly Copilot Credit spend for Cowork

Organizations can use this same methodology to build their own estimates, adjusting user counts,
intensity assumptions, and cost inputs to reflect their environment, using this simple,
transparent model.

Copilot Cowork prerequisites
     •    Microsoft Copilot USL
     •    Cowork enabled in the Microsoft Copilot environment
     •    Copilot Credits usage-based billing enabled
     •    Anthropic enabled in the tenant

Learn more about Copilot Cowork.

![图（PDF 第 9 页）](images/fig-p09.jpg)


## Copilot Code
(Frontier program)
Copilot Code makes the power of coding accessible to knowledge workers. It helps people turn
ideas into dashboards, trackers, and apps grounded in the context of their work. An optional Azure
DevOps or GitHub connection adds versioning across teams, collaboration through pull requests,
and automations. Learn more about Copilot Code.

How Copilot Code uses Copilot Credits
Copilot Credits are consumed as users create, refine, and publish solutions with Copilot Code.
Credit usage scales with scenario complexity, driven by intermittent steps and capabilities
involved.
Copilot Credit usage for a given scenario varies based on the mix of four cost buckets:
    • Models—AI models chosen for each task, which can vary depending on the level of quality,
        speed, and cost that the task demands
    • Context—Understanding of the people, roles, and collaboration patterns behind the work,
        drawn from emails, files, meetings, and past interactions
    • Runtime—A managed cloud orchestration that runs agents and keeps them working across
        tasks, including long-running work
    • Tools—Actions the system takes to get work done including sending emails, scheduling
        meetings, updating documents, and more

                  Here is an illustrative view of how Copilot Code uses Copilot Credits.

Microsoft Copilot Studio agents and workflows in Code (Public Preview)
Users can create Microsoft Copilot Studio agents and workflows using natural language in Copilot
Code. Authoring activities are considered Copilot Code usage and follow its usage-based billing

![图（PDF 第 10 页）](images/fig-p10.jpg)

model. When these agents or workflows are executed, the resulting consumption is considered
Microsoft Copilot Studio usage.

Copilot Code tasks and task types
Copilot Credit consumption varies with the type and complexity of the task being performed. This
section provides estimated consumption for representative tasks for information workers. Actual
Copilot Credit consumption may vary.

These figures are rough planning estimates. Actual credit consumption will vary based on workflows and usage patterns.

Host, run and manage apps in Copilot Code
Cloud-hosted apps built in Copilot Code are deployed to the Copilot Managed Runtime host. See
Microsoft Copilot Managed Runtime for licensing, scenarios, and estimated costs.

Managing Copilot Code usage and spend
To help organizations translate this model into practical planning, the simplest way to estimate
Code usage is by first sizing the number of users, then modeling usage intensity across light,
medium, heavy profiles and finally applying an estimated Copilot Credit consumption per prompt.
This approach provides a way to forecast usage based on expected behavior.

Estimating Copilot Credits for Code:
    1. Determine number of Code users (grouped by personas like corporate knowledge workers,
       management and senior leaders, customer-facing knowledge workers, and technical
       workers)
    2. Estimate number of prompts per persona (across light, medium, and heavy prompts)
    3. Apply an average price per prompt (across light, medium, and heavy prompts)
Result: Estimated monthly Copilot Credit spend for Code

![图（PDF 第 11 页）](images/fig-p11.jpg)

Copilot Code prerequisites
    •    Microsoft Copilot USL
    •    Copilot Credits usage-based billing enabled

Learn more about Copilot Code here.

## Autopilot (Frontier program)
Autopilot is a personal, proactive, persistent agent that takes work off your plate. Instead of waiting
for a prompt, it stays connected to your priorities, monitors what matters, and helps keep work
moving. It can do things like set up and manage a full supplier review process: building the
schedule and workback plan, then handling prep, meetings and follow-ups on its own, right down
to reaching out to stakeholders for updates. Organizations can control what Autopilot can access,
protect the data it uses and respond to threats. IT can also see how Autopilot is used, manage its
tools and measure its business value in one place through Agent 365.

How Autopilot uses Copilot Credits
Users rely on Autopilot for long-running, multi-step work across apps that runs autonomously.
Copilot Credit usage depends on the following drivers:
   1. How complex the work is: Multi-step goals that require more planning, reasoning, and
       coordination across apps use more credits than simple, single-step tasks.
   2. How often it runs: Recurring or continuous work, such as ongoing inbox management or
       regular commitment tracking, uses Copilot Credits each time Autopilot checks in or acts.
   3. How much information it accesses: The more emails, files, meetings, and chats Autopilot
       draws on to understand the work, the more Copilot Credits it uses.
   4. Which actions it takes: Each action Autopilot completes, such as sending an email,
       scheduling a meeting, or updating a document, adds to Copilot Credit usage.

Copilot Credit usage includes:

    •    The agent account, email address, and persistent access to Microsoft 365 resources (e.g.,
         Exchange and OneDrive workspaces) have a recurring charge of 100 Copilot Credits per
         agent per month
    •    All agent activity is billed consumptively. This includes:
              o Use of the agent’s standalone Microsoft 365 resources, such as sending/receiving
                 emails and storing work deliverables over time
              o Applicable protections for the agent’s ongoing use of its Exchange and OneDrive
                 workspaces
              o Any model, context, runtime, or tools usage
                     ▪ Models—AI models chosen for each task, which can vary depending on the
                          level of quality, speed, and cost that the task demands
                     ▪ Context—Understanding of the people, roles, and collaboration patterns
                          behind the work, drawn from emails, files, meetings, and past interactions

                       ▪    Runtime—A managed cloud orchestration that runs agents and keeps them
                            working across tasks, including long-running work
                       ▪    Tools—Actions the system takes to get work done including updating
                            documents, accessing websites and more

Autopilot Usage
Monthly planning estimates are based on early recurring uses cases (credits per Autopilot per
month, based on 20 working days). These estimations have been calculated using early use cases,
which include continuous inbox management, regular commitment tracking across Outlook and
Teams, and Teams-assigned work. We will continue to update Copilot Credit ranges as new
capabilities are made available.
Autopilot usage profiles
The Copilot Credits an Autopilot uses depend on how it is used, not on who uses it. Four things
shape usage: how many scenarios it handles, how often it runs, how complex each run is, and how
much information it draws on.

  Estimated Copilot Credits per Autopilot per month, based on 20 working days. Scenarios include inbox management,
           commitment tracking and work assigned in Teams. Planning estimates only; actual usage varies.

Managing Autopilot usage and spend
To help organizations translate this model into practical planning, we recommend: sizing the
Autopilot user base, estimating the mix of usage profiles, using these variables to calculate
monthly credit usage, and using the applicable credit pricing to estimate spend.

Autopilot prerequisites
    •    Microsoft Frontier program enrollment
    •    Microsoft Copilot USL
    •    Copilot Credits usage-based billing enabled
    •    Admins must enable Autopilots in Microsoft 365 Admin Center and activate Autopilot
    •    Admins must have the following controls:
            • Identity platform: Microsoft Entra Agent ID (provisioned automatically)

![图（PDF 第 13 页）](images/fig-p13.jpg)

              •   Isolated runtime environment: Microsoft Execution Containers (MXC)
              •   Immutable audit logs and cost management: Microsoft 365 audit logs and Agent
                  365 cost management

In addition to the required controls listed above, the following controls are highly recommended:
    •   Access and authorization governance: Microsoft Entra ID Governance (least-privileged
        access), Microsoft Entra Global Secure Access (tool, MCP, and data inspection), and
        Microsoft Entra Conditional Access.
    •   Data security and insider risk: Microsoft Purview Data Loss Prevention and Microsoft
        Purview Insider Risk Management.
    •   Threat protection: Microsoft Defender XDR and Dynamic Agent Risk.

For the most secure configuration, the following controls are also recommended:
    •   Agentic security: Microsoft Perception (limited preview), Microsoft Entra Conditional
        Access dynamic controls (limited preview), Microsoft Entra ID Governance dynamic
        permissions (limited preview)

Licensing for Microsoft Security capabilities
    •  Required Microsoft Security capabilities: Intune P1/ME3, any Microsoft 365 commercial
       license
    •  Highly recommended Microsoft Security capabilities: Entra Suite, Purview Suite/ME5,
       Defender Suite/ME5, Agent 365 paid license

## Copilot Chat
(Frontier program)

Copilot Chat provides a secure AI chat for work, enabling users to ask questions, explore ideas,
take action, and create and refine content. Chat provides access to multiple models from leading
AI providers. Users can pick the model or select Auto to let Copilot choose the right one for each
request. Each model is evaluated, validated, and deployed with enterprise-grade protections.

How Copilot Chat usage-based billing models consume Copilot Credits
Everyday AI, including Auto and model selection, is included with the user subscription license
(USL), subject to applicable limits. Advanced AI, such as specific frontier models or continued use
of a model after hitting a limit, requires usage-based billing and consumes Copilot Credits. Copilot
Credit usage for a given chat varies based on the mix of four cost buckets:
    •    Models—AI models chosen for each task, which can vary depending on the level of quality,
         speed, and cost that the task demands
    •    Context—Understanding of the people, roles, and collaboration patterns behind the work,
         drawn from emails, files, meetings, and past interactions
    •    Runtime—A managed cloud orchestration that runs agents and keeps them working across
         tasks, including long-running work
    •    Tools—Actions the system takes to get work done such as sending emails, scheduling
         meetings, and updating documents

Copilot Chat usage-based billing models scenarios
Using usage-based billing models in Chat consumes Copilot Credits in two scenarios:

    1.  Continuing to use a model after hitting a limit: Some models in Chat are provided with
       limits as part of the user subscription license (USL). If a user hits a limit, they have the
       option to continue using that model through usage-based billing which consumes Copilot
       Credits.
    2. Using frontier models: Some frontier models like GPT Astra and Claude Fable require
       usage-based billing. Copilot Credits are consumed for any usage.

Managing Copilot Chat usage and spend
Model use in Copilot Chat uses the centralized Copilot Credits cost-management experience.
Administrators can monitor credit usage and runway, view reporting and spend trends, set
spending limits and policies, receive alerts as thresholds are approached, and manage purchasing
and allocation through the Microsoft 365 admin center. End users can see how many credits were
used for a chat by prompting “/cost” and can check how many credits remain until their monthly
limit resets.

Copilot Chat usage-based billing prerequisites
    •    Microsoft 365 Copilot user subscription license (USL)
    •    Copilot Credits usage-based billing enabled
    •    “Models with usage-based billing in Chat and Office” service enabled in spending policy
Learn more about Copilot Chat usage-based billing.

## Video creation in Microsoft Copilot
(Frontier program)

Video creation in Copilot turns ideas, documents, and work content into narrated videos people
can see and hear, not just read, created and refined through conversation. Start with a prompt, a
Word, PowerPoint, or PDF file from OneDrive, or relevant context from your work, then describe
who the video is for and what they should take away. Copilot creates a complete video with a
script, visuals, natural voice-over, and music that you can preview and shape through
conversation, from the story and visuals to the voice-over, pacing, and language.

It’s designed for information workers who need to turn existing work content into video but don’t
have the time, tools, or specialized video production expertise. Example scenarios include team
leads explaining a new process, HR teams welcoming new hires, or sales enablement leads
preparing sellers for customer meetings. Videos are created in Clipchamp Video Hub on the web
and export as MP4 files.

How video creation in Microsoft Copilot uses Copilot Credits
Copilot Credits are consumed as users create and refine videos with video creation in Microsoft
Copilot. Each video generated consumes Copilot Credits, and each refinement turn, such as

changing the story, visuals, voice-over, pacing, or language, consumes additional credits. Copilot
Credit usage for a given video varies based on:
    •    Video length: Longer videos need more script, narration, and visuals than a short clip.
    •    Sources and work context: Videos that draw on meetings, files, email, and other work
         content require more retrieval and reasoning than a video created from a simple prompt.
    •    Complexity: Deep reasoning across many sources and generated images increase
         consumption compared with straightforward narration and basic edits.
    •    Refinements: Each refinement turn after the first draft consumes additional credits, so the
         number of revisions affects the total for a video.

Copilot Video creation tasks
Copilot Credit consumption varies with the type and complexity of the video being created. The
tiers below are rough planning estimates per video generated for representative tasks. Each
refinement turn consumes additional credits, and actual consumption will vary based on video
length, sources, refinements, and usage patterns.
                                 Video creation: estimated credits per video
        Planning tiers per video generated: each refinement turn consumes additional credits.

          Actual credit consumption will vary based on video length, sources, refinements and usage patterns.

Managing Video creation usage and spend
To estimate Copilot Credit needs for video creation in Microsoft Copilot:

    1. Determine how many users will create videos, grouped by persona (for example, team
       leads, enablement and HR teams, and sellers).
    2. Estimate how many light, medium, and heavy videos each persona will create per month.
    3. Apply the estimated credits per video from the planning tiers above, and add a buffer for
       refinements, since each refinement turn consumes additional credits.

![图（PDF 第 16 页）](images/fig-p16.jpg)

Video creation in Microsoft Copilot is managed through usage-based billing in the Microsoft 365
admin center under Copilot > Cost management. There, admins control who can create videos,
how many Copilot Credits they can use, notifications for monthly limits, and consumption by
spending policy, user, group, and service.

Video creation in Copilot prerequisites
    •    A Microsoft Copilot license for each user who creates videos.
    •    Access to the Frontier program, where video creation in Copilot is available in preview.
    •    Copilot Credits usage-based billing enabled, with video creation in Copilot enabled in a
         spending policy that includes the user.

## Copilot in SharePoint and OneDrive
Copilot in SharePoint and OneDrive brings agentic capabilities to teams enabling them to ask
questions and run workflows. For SharePoint and OneDrive, teams can create and manage Office
files, rules and skills using natural language. SharePoint users can also create and edit site pages,
interactive reports, and libraries at scale.

How Copilot in SharePoint and OneDrive use Copilot Credits
Everyday individual productivity experiences are included with the Microsoft Copilot USL.
Advanced capabilities and tasks that require greater scale, automation, or real-time processing
use usage-based billing and consume Copilot Credits.

Copilot Credit consumption varies based on the type and complexity of the task being performed.
Here are examples of representative task types that are included with a Microsoft Copilot license or
available through usage-based billing with Copilot Credits.

Everyday productivity is included with a Microsoft Copilot license:
    •    Ask questions, find content, and catch up
    •    Create HTML, Word, Excel, or PowerPoint files
    •    Create simple rules, approvals, and deterministic workflows
    •    Rename and share individual files
    •    Create and manage skills
    •    Use Autofill metadata processing
    •    Create and edit pages, libraries, or lists (SharePoint only)

Advanced capabilities and scale operations are available through usage-based billing with
Copilot Credits:
    •    Work across large or unbounded content sets, including large-scale synthesis and
         document review
    •    Create and edit files
    •    Build multi-step, complex AI workflows, such as involving skills in scheduled AI
         automations

    •    Use real-time Advanced Autofill (processing in near real time) and other continuous AI-
         driven metadata processing
    •    Generate new images directly into document libraries and pages and edit existing pages
    •    Get analytics on site and content performance across sites, pages, news and documents
         (SharePoint only)
    •    Create entire sites and solutions (SharePoint only)
    •    Create and edit pages, libraries, and lists at scale (SharePoint only)

Copilot in SharePoint tasks
Copilot Credit consumption varies based on the type and complexities of the Copilot in SharePoint
task being performed. This provides representative examples of light, medium and heavy tasks.

*Available through the Microsoft Copilot license
** Available through the Microsoft Copilot license and requires Copilot Credits

Managing Copilot in SharePoint and OneDrive usage and spend
Copilot in SharePoint uses the centralized Copilot Credits cost-management experience.
Administrators can monitor credit usage and runway, view reporting and spend trends, set
spending limits and policies, receive alerts as thresholds are approached, and manage purchasing
and allocation through the Microsoft 365 admin center. End users can see how many credits were
used for a tasks by prompt /cost and can check how many credits remain until their monthly limit
resets.

Copilot in SharePoint and OneDrive prerequisites
    •    Microsoft Copilot USL
    •    A Microsoft 365 subscription that includes SharePoint or OneDrive
    •    Copilot Credits usage-based billing enabled
    •    In the Microsoft 365 admin center, admins must create a spending policy and configure
         access for the applicable users by enabling the Advanced work for SharePoint or the
         Advanced work for OneDrive in Microsoft Copilot.

![图（PDF 第 18 页）](images/fig-p18.jpg)

    •    For site-wide real-time Advanced Autofill, usage-based billing must also be enabled for the
         SharePoint site. Autofill in which metadate fills in over time, remains included for Microsoft
         Copilot licensed users.

Learn more about Copilot in SharePoint.

## Teams Phone Agent
The Teams Phone Agent is an AI-powered receptionist that adds conversational intelligence to
phone communications to help organizations enhance customer service. The Teams Phone Agent
greets callers, answers common questions, schedules appointments, and routes calls to the right
person or department with context. Through an integration with Copilot Studio, businesses can
embed custom conversational voice agents into the Teams Phone Agent to handle specialized
workflows like billing, order status, inventory management, customer support, and more.

How Teams Phone Agent uses Copilot Credits
Credit usage scales with model usage, call duration, and the complexity of the tasks that the
Teams Phone Agent performs during the call.
Copilot Credit usage for a given call varies based on the mix of three factors:
   • Models—AI models handle real-time, low-latency conversational interactions that listen
        (receive audio), reason, and speak (deliver audio) to an end user, including real-time
        translation and transcription for supported voices and languages. AI models chosen for
        each task vary depending on the level of quality, speed, and cost that the task demands.
   • Runtime—Copilot Credit usage scales with the length of time the agent is engaged on each
        call. Longer calls incur more Copilot Credit consumption.
   • Tools—The agent consumes Copilot Credits as it reasons and acts to satisfy user intents,
        including answering questions, looking up user/extension contacts, scheduling
        appointments, and transferring calls.

Teams Phone Agent tasks
This section provides illustrative consumption calculations for representative call types. Actual
Copilot Credit consumption may vary.

![图（PDF 第 19 页）](images/fig-p19.jpg)


                Please note that these examples are illustrative only, not necessarily typical or expected.

Light calls category
A hotel group uses the Teams Phone Agent to answer common traveler questions, such as stay
policies, parking, and amenities, before callers reach a front desk employee. A guest calls the front
desk to ask about the hotel’s checkout policy. The Teams Phone Agent answers the call, listens to
the question, and explains that the standard checkout time is 10 AM. The guest then ends the call.
This call could cost the hotel between 5 and 15 Copilot Credits because:
    • Number and complexity of tasks: The Teams Phone Agent provided one answer to one
        simple caller question.
    • Call length: The interaction was relatively short, lasting less than one minute.

Medium calls category
An automotive service center uses the Teams Phone Agent to answer customer questions and
book maintenance appointments. A new customer calls the center’s service line to ask whether it
offers oil changes. The Teams Phone Agent confirms that it does, then provides the center’s
location and hours when the customer asks. The customer next asks a specialized question about
a vehicle issue that may require more involved service. The Teams Phone Agent gathers the
relevant context, transfers the call to a service technician, and provides AI-generated notes
summarizing the conversation. This gives the employee context about the reason for the call and
reduces the need for the customer to repeat information.
This call could cost the automotive service center between 15 and 40 Copilot Credits because:

    •    Number and complexity of tasks: Teams Phone Agent performed three moderately complex
         tasks: two question-and-answer tasks and one intelligent transfer with context notes.
    •    Call length: The interaction was moderate in length, lasting between one and two minutes.

Complex calls category
A municipality’s waste management division uses the Teams Phone Agent to help callers with
questions and service requests. A new resident calls in the evening to set up waste collection
service and first asks about the weekly pickup schedule. The Teams Phone Agent asks which
service area the resident lives in and confirms that waste is collected on Wednesdays in that area.
The resident then asks about available waste collection options and rates. The Teams Phone Agent
explains the available trash bin sizes and corresponding monthly fees. Next, the resident asks
whether the municipality has landfill locations where residents can drop off their own waste. The
Teams Phone Agent confirms that two locations are available and provides their addresses and
hours. Finally, the resident asks to set up a new account and provide billing information. Because
the account department is closed in the evening and no employees are available, the Teams Phone
Agent helps the resident schedule an appointment with an accounting specialist for an available
time the next day, giving the resident a predictable time to receive assistance.

This call could cost the municipality more than 40 Copilot Credits because:
    • Number and complexity of tasks: The Teams Phone Agent performed approximately six or
        more tasks, including multiple rounds of questions and answers, followed by a more
        complex task involving booking an appointment.
    • Call length: The conversation was extended in duration, lasting more than two minutes.

Copilot Studio custom voice agents with Teams Phone Agent (Extensibility for Copilot Studio)
(Frontier program)
When the Teams Phone Agent transfers a caller to a Copilot Studio custom voice agent, Teams
Phone Agent billing stops, and separate billing begins for the interaction with the custom voice
agent. When the Copilot Studio custom voice agent transfers the caller back to the Teams Phone
Agent, billing for the custom voice agent stops and Teams Phone Agent billing resumes. Usage of
Copilot Studio custom voice agents is billed separately under the applicable Copilot Studio
consumption model. Charges depend on the capabilities and orchestration selected when the
custom agent was built. Learn more about Copilot Studio billing rates.

## Managing Usage and Spend
To help organizations translate this model into practical planning, the recommended approach is
to categorize incoming calls into light, medium, complex; determine call volume per category; and
then multiply by estimated rates. This approach provides a way to forecast costs based on
expected behavior.

Teams Phone Agent prerequisites
    •    Microsoft Teams Phone
    •    Teams Phone Resource Account license
    •    Teams Phone Agent configuration in Teams admin center
    •    Copilot Credits Usage-Based Billing enabled

Learn more about the Teams Phone Agent.

## Intelligent Call Delegation
(Public Preview)

Intelligent call delegation answers incoming calls on a user’s behalf so they can stay focused
without missing important calls. Once enabled in Teams call settings, it screens for spam and asks
callers why they are reaching out.

If a call is time-sensitive, it attempts a live transfer. Otherwise, it offers the caller a choice to leave
a voicemail or schedule a follow-up through Microsoft Bookings. After each screened call, Copilot
provides a summary of the key topics, caller context, and suggested next steps so the user can
respond without reading the full transcript.

How Intelligent call delegation uses Copilot Credits
Customers can use Intelligent call delegation to screen and handle incoming calls on behalf of an
individual user. Credit usage scales with model usage, call duration, and the complexity of the
tasks performed during the call.

Copilot Credit usage for a given call varies based on the mix of three factors:
   • Models—AI models that handle real-time, low-latency conversation: listening (receiving
       audio), reasoning, and speaking (delivering audio) to the caller, including real-time

         translation and transcription for supported voices and languages. Usage varies with the
         quality, speed, and cost the task demands.
    •    Runtime—Usage scales with the length of time the AI is engaged on each call. Longer calls
         consume more Copilot Credits.
    •    Tools—Usage scales with the reasoning and actions the AI performs to meet the caller’s
         intent including answering questions, user/extension contacts lookup, scheduling
         appointments, and transferring calls.

Intelligent call delegation tasks

These figures are rough planning estimates. Actual credit consumption will vary based on workflows and usage patterns.

Managing Intelligent call delegation usage and spend

To help organizations translate this model into practical planning, the recommended approach is
to categorize incoming calls into light, medium, complex; determine call volume per category; and
then multiply by estimated rates. This approach provides a way to forecast costs based on
expected behavior.

Learn more about Intelligent call delegation.

## Consecutive Interpretation in Interpreter Agent
Consecutive interpretation in the Teams Interpreter agent makes conversations across languages
feel more natural by translating each speaker’s words aloud for everyone in the meeting after they
finish speaking. The turn-by-turn experience uses the context of each completed statement to
support clearer, more interactive discussions. This experience supports bilingual conversations
across 10 languages: English, French, German, Italian, Japanese, Korean, Portuguese, Spanish,
Simplified Chinese, and Traditional Chinese.
Note that Consecutive interpretation is distinct from simultaneous interpretation in Interpreter
agent. Simultaneous is a mode in Interpreter that does speech-to-speech translation over a
speaker’s words in real-time. Simultaneous interpretation is ideal for presentations and other
primarily one-way listening meeting experiences.

![图（PDF 第 22 页）](images/fig-p22.jpg)

How Consecutive Interpretation uses Copilot Credits
Copilot Credits are consumed while consecutive interpretation is active, primarily based on the
duration of the interpreted meeting. Consumption can vary with the length and flow of the
conversation, including pauses and speaker turns. Credits are billed through the organizer’s
applicable billing policy; attendees are not billed for use of the feature.

Consecutive Interpretation tasks

    These figures are rough planning estimates. Actual Credits may vary with meeting duration and conversation flow.

Managing Consecutive Interpretation usage and spend
To estimate needs, select the meeting length in the table closest to you typical interpreted meeting
(Standard Meeting, Longer Conversations, or Extended Discussion), then multiply its estimated
Copilot Credits by the number of interpreted meetings you expect in a given period.

Admins can then use spending policies in the Microsoft 365 admin center to control which users
and groups can access eligible services, choose which services each policy covers, and set
spending limits. Learn more about usage-based billing and cost management for Copilot Credits.

Consecutive Interpretation prerequisites:
Please note, Consecutive interpretation in Interpreter agent is only supported within Teams
Meetings. Only the organizer or co-organizers of a meeting are able to activate Consecutive
Interpretation. The activator in the meeting must have the following:

    •    Microsoft Teams
    •    Microsoft Copilot USL
    •    Copilot Credits Usage-Based Billing enabled

## Sales Development Agent
(Frontier program)

The Sales Development Agent is an autonomous AI teammate that expands a sales team’s selling
capacity by researching prospects, delivering personalized outreach, managing follow-ups, and
qualifying leads around the clock. It works with customer relationship management (CRM) systems
including Dynamics 365 Sales and Salesforce, helping sellers focus on building relationships and
closing deals.

![图（PDF 第 23 页）](images/fig-p23.jpg)

How the Sales Development Agent Uses Copilot Credits
The Sales Development Agent performs autonomous, multi-step sales development work. Copilot
Credit consumption varies based on the work performed by the agent, including the breadth of
prospect research, the amount of business context retrieved, the number and complexity of
outreach actions, and the length of the prospect-engagement workflow.

All charges are billed consumptively via Copilot Credits:
     • The agent account, email address, and persistent access to Microsoft 365 resources (e.g.,
        Exchange and OneDrive workspaces) have a recurring charge of 100 Copilot Credits per
        agent per month
     • All agent activity is billed consumptively. This includes:
             Use of the agent’s standalone Microsoft 365 resources, such as sending/receiving
                emails and storing work deliverables over time
             Applicable protections for the agent’s ongoing use of its Exchange and OneDrive
                workspaces
             Any model, context, runtime usage or tools
                     ▪ Models — AI models chosen for each task which can vary depending on the
                        level of quality, speed, and cost that the task demands
                     ▪ Context — Understanding of the people, roles, and collaboration patterns
                        behind the work, drawn from emails, files, meetings, and past interactions
                     ▪ Runtime — A managed cloud orchestration that runs agents and keeps
                        them working across tasks, including long-running work
                     ▪ Tools — Actions the system takes to get work done including sending
                        emails, scheduling meetings, updating documents, and more

Sales Development Agent tasks
                                  Sales Development Agent tasks scenarios

 Illustrative estimates for 100 prospects/month per scenario. These figures are rough planning estimates. Actual pricing
                                     will vary based on workflows and usage patterns.

![图（PDF 第 24 页）](images/fig-p24.jpg)


Managing Sales Development Agent Usage and Spend
To help organizations translate this model into practical planning, the simplest way to estimate
Sales Development Agent usage is by first sizing the number of agent instances, then modeling the
expected prospect engagement volume, and finally applying estimated Copilot Credit
consumption per interaction.

Estimating Copilot Credits for the Sales Development Agent
    1. Determine the number of Sales Development Agent instances.
    2. Estimate prospect engagement volume per agent (light, medium, and heavy usage
       scenarios).
    3. Estimate average Copilot Credit consumption per interaction and activity.
    4. Apply expected usage patterns to forecast monthly Copilot Credit consumption.
    5. Use the Copilot Credit Estimator for agents to estimate potential Copilot Credit
       consumption and spending for an implementation based on expected usage patterns and
       feature utilization. (The estimator provides a monthly informational estimate and does not
       guarantee actual costs.)
Result: Estimated monthly Copilot Credit spend for the Sales Development Agent
Organizations can use this same methodology to build their own estimates, adjusting agent
counts, interaction volumes, and consumption assumptions to reflect their sales processes and
prospect engagement strategies.

Sales Development Agent prerequisites:
    •    Public Preview requires enrollment in the Frontier program, which requires the tenant has
         at least one Microsoft 365 Copilot or E7 license.
    •    The person responsible for the Autopilot (i.e., the accountable user to whom the agent is
         assigned) is required to have consumption billing enabled.
    •    In addition, the following controls are required:
               Identity platform: Microsoft Entra Agent ID. Provisioned automatically
               Isolated runtime environment: Microsoft Execution Containers (MXC)
               Immutable audit logs and cost management: Microsoft 365 audit logs and Agent
                  365 cost management
    •    The following controls are highly recommended:
               Access and authorization governance: Microsoft Entra ID Governance (least-
                  privileged access), Microsoft Entra Global Secure Access (tool, MCP, and data
                  inspection), and Microsoft Entra Conditional Access
               Data security and insider risk: Microsoft Purview Data Loss Prevention and
                  Microsoft Purview Insider Risk Management
               Threat protection: Microsoft Defender XDR and Dynamic Agent Risk
    •    For the most secure configuration, the following controls are also recommended:
               Agentic security: Microsoft Perception (limited preview), Microsoft Entra
                  Conditional Access dynamic controls (limited preview), Microsoft Entra ID
                  Governance dynamic permissions (limited preview)
    •    This licensing guidance applies to Public Preview. Additional requirements and security
         recommendations may apply at general availability.

Learn more about the Sales Development Agent.

## Service Agent
(Frontier program)

Service Agent brings customer service capabilities into the flow of work across Microsoft 365.
Employees can manage, coordinate, and complete service tasks in Teams, Outlook, Word, Excel,
and connected business applications.

By combining autonomous task execution, Microsoft 365 integration, and enterprise-grade
governance, Service Agent helps organizations extend customer service beyond dedicated service
teams and empower employees to deliver better customer outcomes.

How the Service Agent Uses Copilot Credits
Service Agent uses AI to retrieve, synthesize, and reason over customer service data and assist
with service-related actions. Copilot Credit consumption is expected to vary with the amount and
complexity of work performed.

All charges are billed consumptively via Copilot Credits:
     • The agent account, email address, and persistent access to Microsoft 365 resources (e.g.,
        Exchange and OneDrive workspaces) have a recurring charge of 100 Copilot Credits per
        agent per month
     • All agent activity is billed consumptively. This includes:
             Use of the agent’s standalone Microsoft 365 resources, such as sending/receiving
                emails and storing work deliverables over time
             Applicable protections for the agent’s ongoing use of its Exchange and OneDrive
                workspaces
             Any model, context, tools, or runtime usage
                     ▪ Models — The AI models selected for each task, based on the quality,
                        speed, and cost the task requires.
                     ▪ Context — Information about people, roles, and collaboration patterns
                        drawn from emails, files, meetings, and past interactions.
                     ▪ Runtime — Managed cloud orchestration that runs agents across tasks,
                        including long-running work.
                     ▪ Tools — Actions taken to complete work, such as sending emails,
                        scheduling meetings, and updating documents.

Service Agent tasks

Illustrative estimates for 100 prospects/month per scenario. These figures are rough planning estimates. Actual pricing
will vary based on workflows and usage patterns.

Managing Service Agent Usage and Spend
To estimate Service Agent usage and spend, start with the number of agent instances, model the
expected customer service volume, and apply estimated Copilot Credit consumption per
interaction.

Estimating Copilot Credits for the Service Agent

    1. Determine the number of Service Agent instances.
    2. Estimate customer interaction volume per agent using light, medium, and heavy usage
        scenarios.
    3. Estimate average Copilot Credit consumption for customer interactions and automated
        resolution activities.
    4. Apply these usage assumptions to forecast monthly Copilot Credit consumption.
    5. Use the Copilot Credit Estimator to model potential monthly consumption and spend
        based on expected usage patterns and feature utilization. The estimate is informational and
        does not guarantee actual costs.
Result: An estimate of monthly Copilot Credit spend for Service Agent. Adjust agent counts,
interaction volumes, and consumption assumptions to reflect your organization’s support
operations and expected service demand.

Service Agent prerequisites:
    •    Public Preview requires enrollment in the Frontier program, which requires the tenant has
         at least one Microsoft 365 Copilot or E7 license.

![图（PDF 第 27 页）](images/fig-p27.jpg)

    •    The person responsible for the Autopilot (i.e., the accountable user to whom the agent is
         assigned) is required to have consumption billing enabled.
    •    In addition, the following controls are required:
              Identity platform: Microsoft Entra Agent ID. Provisioned automatically
              Isolated runtime environment: Microsoft Execution Containers (MXC)
              Immutable audit logs and cost management: Microsoft 365 audit logs and Agent
                 365 cost management
    •    The following controls are highly recommended:
              Access and authorization governance: Microsoft Entra ID Governance (least-
                 privileged access), Microsoft Entra Global Secure Access (tool, MCP, and data
                 inspection), and Microsoft Entra Conditional Access
              Data security and insider risk: Microsoft Purview Data Loss Prevention and
                 Microsoft Purview Insider Risk Management
              Threat protection: Microsoft Defender XDR and Dynamic Agent Risk
    •    For the most secure configuration, the following controls are also recommended:
              Agentic security: Microsoft Perception (limited preview), Microsoft Entra
                 Conditional Access dynamic controls (limited preview), Microsoft Entra ID
                 Governance dynamic permissions (limited preview)

This licensing guidance applies to Public Preview. Additional requirements and security
recommendations may apply at general availability.

Learn more about the Service Agent.

## Work IQ APIs
Microsoft Work IQ APIs enable developers to build agentic and AI-powered applications that
securely reason over Microsoft 365 data. Work IQ APIs are available through A2A, MCXP and REST
protocols and support permission-aware access to organizational data and actions. Work IQ APIs
are the access mechanisms that expose the Work IQ intelligence layer to developers allowing apps
and agents to reason over Microsoft 365 data while preserving permissions, compliance and
governance controls.

Work IQ is a workplace intelligence layer that delivers semantic understanding of business data,
content and interactions across the organization. Built on four core components: chat, context,
tools, and workspaces, it continuously transforms signals from Microsoft 365 and business
systems into agent-ready intelligence for grounding, reasoning, and permission awareness. The
result is a platform, built for agentic intelligence, speed, and efficiency at enterprise scale enabling
higher utilization, with security and governance by design now accessible via APIs. By shifting more
AI processing into the Work IQ runtime, tokens needed for context retrieval and tool use are
reduced by up to 80%, thereby reducing Copilot Credit consumption in agentic solutions.

Note: Work IQ APIs integrate with Business Application tools across Dynamics 365, Power
Platform, and Dataverse to provide Copilot and agents with shared context for understanding
business data, relationships between records, and the business rules that guide next steps. This
shared context enables Copilot and agents to efficiently execute business workflows.

See Business Applications Tools, including Model Context Protocol (MCP) for scenarios and to
learn more.

How Work IQ APIs use Copilot Credits
Usage is billed in two parts: a variable charge for query-style consumption (grounding, retrieval,
and reasoning) and a static component for actions and tools.

 Query Type                             Scope            Copilot Credits Consumption

                                                         Query-style consumption: grounding, retrieval,
 Work IQ Chat or Context API            Variable         and reasoning. Driven by models, runtime,
                                                         context, and tools.

                                                         0.1 Copilot Credits per API call for actions and
 Work IQ Tools API                      Static
                                                         tools.

Work IQ API Experiences
Given cost scales with usage and intensity, Copilot Credit consumption is easiest to reason
through representative scenarios. The ranges below are illustrative and will vary with the
complexity of the query:

                                                                                      Estimated Copilot
Scenario       Work IQ API examples
                                                                                           Credits
               “Identify tasks or action items assigned to me from my
Light                                                                               15–30 credits/task
               manager and compile them into a checklist.”
               “Review the latest customer interview emails to identify top
               themes and roadmap impact and recommend three
Medium                                                                              30–60 credits/task
               prioritized product actions with alignment, tradeoffs, and
               objections.”
               “You are a business partner and PR-sensitive editor. Your job
               is to produce Level 1 and Level 2 summaries from our most
Heavy                                                                               60–100 credits/task
               recent roadmap executive review and use the latest
               meetings, documents, and what’s top of mind for our CMO.”

Managing Work IQ API usage and spend
Work IQ APIs can be invoked in agents and AI solutions on behalf of any Microsoft 365 user. These
agents can be built on a variety of agent building platforms such as Microsoft Copilot Studio, Azure
Foundry etc. Use of Work IQ APIs in these agents and AI solution scenarios is billed using Copilot
Credits. Work IQ APIs are not included as entitlements in the Microsoft Copilot license.

Microsoft Copilot is natively built on Work IQ and does not need to leverage Work IQ APIs. There are
no incremental charges for Work IQ accessed in Microsoft Copilot experiences such as chats, AI
experiences in apps such as Word, Excel, PowerPoint, or agents natively included in Microsoft

Copilot such as Researcher, Facilitator and Analyst. The usage charges described above only apply
to access to Work IQ using the Work IQ APIs.

Note: There are no changes to the licensing for older APIs such as Retrieval API and Chat API. Users
licensed with Microsoft Copilot were not charged for use of these APIs. This licensing model will
continue for now.

Work IQ API prerequisites
    •    Enable Work IQ for the tenant
    •    Copilot Credits usage-based billing enabled

Learn more about Work IQ APIs.

## Microsoft Copilot Studio
Microsoft Copilot Studio is a comprehensive conversational AI platform that empowers users to
create, customize and deploy agents, apps, workflows and agent flows using natural language or a
graphical interface. With Copilot Studio, users can easily design, test and publish agents tailored to
specific needs for internal or external scenarios across industries, departments, or roles. For
licensing details, see the Microsoft Copilot Studio Licensing Guide.

How Copilot Studio uses Copilot Credits
Copilot Studio uses Copilot Credits across different creation and runtime experiences, depending
on what makers build and where those solutions run.

A key concept is the harness. A harness is the software scaffolding that enables an agent to plan,
reason, maintain context, and interact with tools, systems, or other agents to complete tasks.
Harnesses are optimized for different scenarios, and in some cases the selected harness can
affect how Copilot Credits are consumed during authoring and runtime execution.

Copilot Studio uses three primary harnesses:

 Harness                                          Description
                                                  Agents and workflows: Build agents that automate
 Microsoft Copilot harness
                                                  end-to-end business processes
                                                  Customer-facing agents: Build agents that can answer
 Customer conversation harness                    questions, complete tasks, and provide support across
                                                  voice and chat
                                                  Agents and agent flows: Build rule based
 Standard harness
                                                  conversational agents with predefined topics and flows

Beyond agents, workflows, and agent flows, Copilot Studio enables makers to build apps and
publish them into the Copilot Managed Runtime host. Separately, Copilot Chat agents can
extend Microsoft Copilot with organizational knowledge.

Copilot Studio authoring experience and runtime usage of agents and
workflows

Microsoft Copilot harness
Microsoft Copilot harness authoring:

Building agents and workflows with the Microsoft Copilot harness consumes Copilot Credits during
LLM-power creation experiences, including natural language authoring, evaluation, and preview.
Manual, non-LLM configuration does not require Copilot Credits. For information about usage-
based billing and how Copilot Credits are measured, see Overview of usage-based billing.

                    Natural language creation using the Microsoft Copilot harness

These figures are rough planning estimates. Actual credit consumption will vary based on workflows and usage patterns.

For Copilot Studio licensing details when using the Microsoft Copilot harness, please see the
Microsoft Copilot Studio Licensing Guide.

Microsoft Copilot harness runtime:

Agents and workflows built with the Microsoft Copilot harness can perform complex, multi-step
tasks autonomously. Copilot Credit usage increases with the complexity of the work being
performed.
Runtime costs are driven by four factors:
    • Models—AI models chosen for each task, which can vary depending on the level of quality,
       speed, and cost that the task demands
    • Context—Understanding of the people, roles, and collaboration patterns behind the work,
       drawn from emails, files, meetings, and past interactions
    • Runtime—A managed cloud orchestration that runs agents and keeps them working across
       tasks, including long-running work
    • Tools—Actions the system takes to get work done including sending emails, scheduling
       meetings, updating documents, and more

![图（PDF 第 31 页）](images/fig-p31.jpg)

Because usage depends on these factors, the most effective way to estimate cost is through
representative scenarios. The examples below are illustrative and actual credit usage will vary
based on task complexity.

                                Microsoft Copilot harness runtime scenarios

These figures are rough planning estimates. Actual credit consumption will vary based on workflows and usage patterns.

Customer conversation harness
Customer conversation harness runtime:

Build agents that help customers get answers and complete tasks through natural voice and chat.
The customer conversation harness uses Copilot Credits through usage-based billing.
Consumption depends on text versus voice, duration, model selection, conversation volume, and
the work the agent performs.

                            Customer conversation harness runtime scenarios

These figures are rough planning estimates. Actual credit consumption will vary based on workflows and usage patterns.

Learn more about the Customer conversation harness here.

![图（PDF 第 32 页）](images/fig-p32-1.jpg)

![图（PDF 第 32 页）](images/fig-p32-2.jpg)

Standard harness
Authoring and runtime execution in Microsoft channels for agents and agent flows built using the
Standard harness are included with the Microsoft Copilot USL (fair usage limits apply), including
Copilot Chat agents. Otherwise, Copilot Credits are required. See Copilot Studio Billing Rates and
Management for Copilot Credit rates.

Apps in Microsoft Copilot Studio
    a. Build apps:
         Makers can build apps in Copilot Studio and publish them into the Copilot Managed
         Runtime host. Apps built in Copilot Studio are billed through Copilot Credits usage-based
         billing. Copilot Credit consumption varies based on the large language model (LLM) used,
         the complexity of the app, and the amount of generation and iteration involved during
         authoring.

                Apps in Microsoft Copilot Studio scenarios and estimated costs

                                  These figures are rough planning estimates.

    b. Host, run and manage apps:
         Apps built in Microsoft Copilot Studio are deployed to the Copilot Managed Runtime host.
         See Microsoft Copilot Managed Runtime for licensing, scenarios, and estimated costs.

Learn more about building apps in Microsoft Copilot Studio.

Managing Copilot Studio usage and spend
Organizations can estimate Copilot Studio consumption by evaluating the types of agents, apps
and workflows they plan to deploy, the expected number of users, anticipated traffic levels and
features used within each solution. Copilot Credit consumption varies based on design,
orchestration, knowledge sources, tools, workflows and user interaction patterns. Forecasting
expected usage helps organizations plan budgets, and align spend with anticipated outcomes.

Estimating Copilot Credits for Microsoft Copilot harness
    1. Identify the agents, apps and workflows expected to be deployed.
    2. Estimate user volume and interaction frequency.

![图（PDF 第 33 页）](images/fig-p33.jpg)

    3. Evaluate solution complexity, including orchestration, knowledge sources, actions,
       workflows, and AI tools.
    4. Use the Microsoft Copilot Credit Estimator to model potential Copilot Credit consumption
       and spending based on traffic, orchestration, knowledge, and tool usage. (This estimator
       provides a monthly Copilot Credit informational estimate for a single agent and makes no
       guarantees of final costs.)

Copilot Studio prerequisites
    •     Access to Microsoft Copilot Studio (Turn on the new experience toggle on the home page to
          see the App Preview tile.)
    •     Copilot Credits usage-based billing enabled

Learn more about Microsoft Copilot Studio.

## Microsoft Copilot Managed Runtime
Copilot Managed Runtime enables organizations to deploy, host, run, and manage apps in a
Microsoft-managed environment with enterprise governance, security, monitoring, and
administrative controls. Apps can be built in Copilot Cowork, Microsoft Copilot Studio, Copilot
Code, or third-party development tools and deployed to the Copilot Managed Runtime host.
Hosting, runtime, and management consume Copilot Credits.

Apps built using the following solutions can be hosted, run, and managed with Copilot Managed
Runtime.
   • Copilot Cowork
   • Copilot Studio
   • Copilot Code
   • Third-party development tools

How Copilot Managed Runtime uses Copilot Credits
Hosting, runtime, and management of apps deployed to the Copilot Managed Runtime host are
billed through Copilot Credits. Usage is measured through API calls and billed at a rate of 0.1
Copilot Credits per API call. Additional AI-powered usage through agents and Work IQ APIs
consumes Copilot Credits through separate usage-based billing.

                         Copilot Managed Runtime usage measurement and rate

        Usage measurement                         Copilot Credits consumption rate
        API calls                                 0.1 Copilot Credits per API call

For users with Power Apps Premium USLs, running apps built in Cowork in the Copilot Managed
Runtime host is included, subject to existing Power Apps Premium request limits. Usage exceeding
these request limits is billed through Copilot Credits at the above rate. Refer to Requests limits and
allocations and the Microsoft Copilot Studio Licensing Guide for additional information.

                              Copilot Managed Runtime scenarios and estimated costs

1. Actual credit usage for building an app varies based on the LLM model used, complexity of the app, and the amount of generation and iteration involved during authoring.
2. Estimates are illustrative examples based on API call volume at a rate of 0.1 Copilot Credits per API call and do not reflect request limits included in Power Apps Premium USLs.
   Actual consumption varies based on application usage. Agents and Work IQ APIs consume Copilot Credits separately.
Use the Copilot Credit Estimator to estimate managed runtime usage across an organization's app estate.

                                                          These figures are rough planning estimates.

Microsoft Copilot Managed Runtime prerequisites:
       •      Copilot Credits usage-based billing enabled
       •      A spending policy in the Microsoft 365 admin center that allocates Copilot Credits to
              Copilot Managed Runtime
              Note: These prerequisites do not apply to Power Apps Premium customers whose Copilot
              Managed Runtime usage for apps built in Copilot Cowork, Copilot Studio and Copilot Code
              within the license’s included Power Platform request limits. AI-powered runtime usage
              consumes Copilot Credits.

Learn more about Copilot Managed Runtime.

Copilot Managed Runtime with Microsoft Fabric integration
(Public Preview)

Apps built with Copilot Cowork or compatible third-party development tools and hosted on Copilot
Managed Runtime can use Microsoft Fabric as the data backend for SQL database, data APIs
(GraphQL) and storage. Fabric provides the database backend, while Copilot Managed Runtime
provides app hosting, security, and enterprise management. Fabric usage through this integration
is billed through Copilot Credits usage-based billing.

As an example, a maker asks Copilot Cowork to build a team expense-tracking app and chooses
Fabric as the data backend. Expense records are kept in Fabric storage. When a team member
submits or views an expense, the app sends a request through the data API, and the SQL database
saves or retrieves the record, consuming Copilot Credits based on the compute used.

 How Microsoft Fabric integration uses Copilot Credits
Fabric usage through the integration is billed through Copilot Credits, based on the Fabric compute
consumed by the app's SQL database and data APIs (GraphQL).

![图（PDF 第 35 页）](images/fig-p35.jpg)

                             Fabric integration usage measurement and base rate

       Usage measurement                                 Copilot Credits consumption base rate
       Fabric compute                                    0.005 Copilot Credits per second

Final Copilot Credit consumption is based on the Fabric compute base rate, adjusted for regional
pricing, the on-demand multiplier, and the applicable Fabric workload consumption rate. No
Fabric capacity purchase is required.

                         Fabric integration scenarios and estimated base cost

                                       Light                          Medium                          Heavy
                                       Small personal or                                              Enterprise or
                                                                      Departmental apps
                                       team apps used by                                              business-unit-wide
                                                                      with multiple
                                       a handful of people                                            apps with many
 App usage level                                                      connectors and
                                       for simple tasks like                                          users and heavy
                                                                      moderate daily usage
                                       forms, with light                                              middle-tier and
                                                                      across a department
                                       connector use                                                  connector traffic
 Estimated database
                                       ~0.5–1 hour/app                ~3–4 hours/app                  ~8–10 hours/app
 daily active hours
 Estimated base Copilot
                                       ~250–550/month                 ~1,650–2,150/month              ~4,700–5,600/month
 Credits

These are rough planning estimates based on the Fabric compute base rate and the usage levels shown above do not represent final
Copilot Credit consumption. Actual consumption varies based on the applicable Fabric workload consumption rate, regional pricing, the
on-demand multiplier, the number of vCores, and database size.

Copilot Managed Runtime with Fabric integration prerequisites:
To allow Fabric workspace and backend resources to be created for the app the following are
required:
    • One of these Fabric licenses:
           o Power BI Premium Per-User (PPU)
           o Power BI Pro
           o Fabric Free
    • Copilot Credits usage-based billing enabled

Learn more about Copilot Managed Runtime with Fabric integration.

## Microsoft Contact Center Intelligence (CCI)
Microsoft Contact Center Intelligence (CCI) is a contact center solution that enables organizations
to transform existing contact centers with intelligent customer service experiences without
requiring a full replacement of their current contact center platform. CCI supports both Microsoft
and third-party contact center systems and provides capabilities for self-service, agent assistance,
quality management, and contact center operations.

How Contact Center Intelligence uses Copilot Credits
CCI is designed to support voice, chat, web, Teams Phone, and contact center scenarios and
includes capabilities for building customer-facing conversational agents, human agent assistance,
quality evaluation, analytics, and operational automation.

Examples of billable CCI workloads include Contact Center agents (Customer Assist Agent, Quality
Assurance Agent, and Service Operations Agent), contact center workflows and orchestration,
real-time coaching and evaluation, and customer conversation and voice experiences.

This section provides estimated Copilot Credit usage for representative task types across
supported Contact Center Intelligence agents.

Customer Assist Agent (Voice and digital interactions)
The Customer Assist Agent supports customer interactions by combining autonomous self-service
with real-time assistance to service representatives. This agent understands customer needs and
resolves issues, assists representatives during live interactions, and proactively contacts
customers.

These figures are rough planning estimates. Actual credit consumption will vary based on workflows and usage patterns.

Learn more about the Customer Assist Agent.

Quality Assurance Agent
The Quality Assurance Agent assesses conversations, providing quality scores and detailed
evaluation insights to help supervisors take informed actions that enhance quality.

![图（PDF 第 37 页）](images/fig-p37.jpg)

These figures are rough planning estimates. Actual credit consumption will vary based on workflows and usage patterns.

Learn more about the Quality Assurance Agent.

Service Operations Agent
The Service Operations Agent is a self-service agent that supports configuration, governance, and
optimization of the contact center environment while maintaining full operational control. This
agent provisions Contact Center components, configures settings using natural language, and
orchestrates conversations in real time.

These figures are rough planning estimates. Actual credit consumption will vary based on workflows and usage patterns.

Learn more about the Service Operations Agent.

Managing Contact Center Intelligence usage and spend
To help organizations translate this model into practical planning, the simplest way to estimate
Contact Center Intelligence usage is by first sizing the number of users, then modeling usage
intensity across light, medium, and heavy scenarios, and finally applying estimated credit

![图（PDF 第 38 页）](images/fig-p38-1.jpg)

![图（PDF 第 38 页）](images/fig-p38-2.jpg)

consumption per prompt. This approach helps forecast Copilot Credit consumption based on
expected usage.

Estimating Contact Center Intelligence usage and spend
    1. Identify the Contact Center agents the organization plans to use.
    2. Estimate expected usage for each agent based on anticipated usage patterns and workload
       needs.
    3. Model Copilot Credit consumption using the Microsoft Copilot Credit Estimator to estimate
       expected usage across the selected agents. (The estimator provides an informational
       estimate of monthly Copilot Credit usage and does not guarantee final costs.)
    4. Review the estimated Copilot Credit requirements across Contact Center agents to plan
       the appropriate Copilot Credit capacity.
    5. Monitor actual Copilot Credit consumption and adjust capacity or usage as needed.
       Note: Microsoft Copilot Studio management capabilities allow administrators to view billed
       credits and configure monthly consumption limits for individual agents.

Contact Center Intelligence prerequisites
    •    Configure and connect the desired contact center environment and customer engagement
         channels.
    •    Copilot Credits usage-based billing enabled

## Business Applications
Across Business Applications, Copilot Credits power AI and agentic capabilities in Dynamics 365
and Power Platform, with credit consumption varying based on the capabilities already included in
each license.

Business Application tools, including Model Context Protocol (MCP)
Business Application tools across Dynamics 365, Power Platform, and Dataverse provide Microsoft
Copilot and agents with shared context for understanding business data, relationships between
records, and the business rules that guide next steps. This shared context enables Copilot and
agents to efficiently execute business workflows. These tools may be exposed through Work IQ
APIs, MCP servers, or other supported integration surfaces.
The same pattern applies across business functions. Business Application tools provide the
context needed to take action across sales, service, finance, operations, and supply chain. For
example:
   • Reassign ownership: “Create a follow-up task for the account owner and assign the
        equipment issue to the regional service manager.”
   • Escalate the service issue: “Escalate the unresolved equipment case, set its priority to
        Critical, and link it to the renewing contract and affected equipment.”
   • Update the contract record: “Record resolution of the equipment issue as a renewal
        condition and add the agreed service commitments to the contract.”

How Business Application Tools, including Model Context Protocol (MCP) use Copilot Credits

Business Application tools consume Copilot Credits through usage-based billing. Consumption
follows Work IQ APIs and varies based on the type of interaction, as shown below.

 Query Type           Copilot Credits Consumption   Example scenarios with Business Application
                                                    tools
 Work IQ Chat Variable: Consumption varies          • Ground responses in business context from
 or Context API based on the models, runtime,         Dataverse
                 context, and tools used for        • Use Dynamics 365 Sales or Customer Service
                 grounding, retrieval and             MCP tools for non-deterministic, LLM based
                 reasoning.
                                                      interactions via tools like Review opportunity
                                                      risks and recommend actions
 Work IQ Tools Static: 0.1 Copilot Credits per      • Use deterministic APIs to update a record in a
 API             API call for deterministic actions   Dataverse table
                 and tools.                         • User Dynamics 365 Sales tools for
                                                      deterministic business actions like List cases
                                                    • User Power Apps tools to create a new record
Appropriate Dynamics 365 or Power Platform licenses are required for use rights to the underlying
business data and services.

Business Application tools follow the above usage-based billing in all integration surfaces whether
through Work IQ APIs, MCP servers, or other supported integration surfaces.

Learn more about Business Application tools.

Dynamics 365 Agents
Copilot Credits are consumed in both prebuilt and custom Dynamics 365 agents. These credits
pool at the tenant level, so they should be allocated to environments to manage usage across
workloads. For pricing and licensing details, see the Dynamics 365 Licensing Guide.

Power Apps
Power Apps Premium
The following Power Apps Premium scenarios may consume Copilot Credits.

Copilot Managed Runtime
Access to Copilot Managed Runtime is included with Power Apps Premium User Subscription
Licenses (USLs), subject to existing Power Apps Premium request limits. Runtime usage exceeding
these request limits is billed through Copilot Credit usage-based billing. Hosting and management
in the Copilot Managed Runtime host and AI-powered runtime, such as agents and Work IQ APIs,
consume Copilot Credits. Refer to Request Limits and Allocations and the Microsoft Copilot Studio
Licensing Guide for details.

AI in apps with Microsoft Copilot
For Power Platform workloads, Power Apps and Power Automate, Copilot Credits apply only when
AI or agentic functionality is invoked, such as:
    • Interacting with Copilot Studio agents embedded in apps or workflows.
    • Using AI tools, prompts, or generative AI capabilities (summarization, data exploration, or
        document processing).
    • Running AI Tools or Copilot-assisted features when usage exceeds included entitlements
        or is backed by Copilot Credits.

For pricing and licensing details, see the Power Platform Licensing Guide.

Our commitment to the Microsoft
Copilot subscription license
The Microsoft Copilot subscription continues to provide a comprehensive, enterprise-ready
experience designed to support everyday productivity and broad organizational adoption.

The per-user subscription currently includes capabilities such as:
   • Copilot Chat in Microsoft 365, the primary interface to ask, create, analyze and complete
       tasks through natural language.
   • Copilot experiences across Microsoft 365 applications including Word, Excel, PowerPoint,
       OneNote, Outlook, and Teams.
   • Microsoft built agents and experiences such as Researcher, Analyst, and Facilitator.
   • Work IQ grounding across emails, calendar, files, people, and organizational context.
   • Access to multiple models that power Copilot experiences, applied to match each task.

Microsoft remains committed to continued innovation across the Microsoft Copilot experience,
with ongoing investments in the per user offering.

## How to Buy Copilot Credits
Microsoft provides multiple purchasing channels for Copilot Credits to accommodate different
business requirements. Customers can engage a Microsoft partner for end-to-end solutions or
work with Microsoft Sales for pricing guidance.

    1. Microsoft Partners
       Customers can purchase Copilot Credits from Partners via the Microsoft Cloud Solution
       Provider (CSP) program in which partners manage provisioning, billing, and provide direct
       support to customers to manage the full lifecycle of Microsoft cloud services.
       Connect with a partner.

    2. Microsoft Sales Online
       For customers who want to learn more about Copilot Credits, explore use cases, or receive
       pricing guidance, Microsoft Sales Online can provide direct assistance.
       Contact Microsoft Sales Online.

    3. Microsoft Online
       Customers can purchase Copilot Credits directly through Microsoft Online by selecting
       from the following licensing options.

         •    AI Flex Plan
         •    Pay-as-you-go meter
         •    Copilot Credit Pre-Purchase Plan

Learn more about How to buy from Microsoft.

Appendix A: Offers available in the Microsoft Frontier and Public Preview
programs

The Microsoft Frontier program

Frontier gives organizations early access to emerging Microsoft 365 capabilities before general
availability (GA). Learn more about the Microsoft Frontier program.

Microsoft reserves the right to change the pricing, business models, or services (including but not
limited to branding, features, functionality, and availability) at any time in its discretion prior to GA
without prior notice.

Microsoft Public Preview program

Public Preview allows eligible customers to evaluate, and use select pre-release Microsoft features
and services before General Availability (GA). Offers in Public Preview are subject to the terms
applicable to Previews as detailed in the relevant sections of the Microsoft Product Terms, the
Supplemental Terms of Use for Microsoft Power Platform and Dynamics 365 Preview for Online
Services, and the Microsoft Products and Services Data Protection Addendum.

Microsoft reserves the right to change the pricing, business models, or services (including but not
limited to branding, features, functionality, and availability) at any time in its discretion prior to GA
without prior notice.

## Appendix B: Change Log

Page       Topic                        Change    Action                                                                 Date
22         Microsoft 365                New       Sales Development Agent                                                December 2026

25         Microsoft 365                New       Service Agent                                                          December 2026

3          Purchase Options             New       AI Flex Plan                                                           November 2026

7          Copilot Cowork               Update    App building in Copilot Cowork generally available (GA)                November 2026

10         Copilot Code                 New       Build Copilot Studio agents and workflows                              November 2026

12         Microsoft Copilot            New       Autopilot                                                              November 2026

14         Microsoft Copilot            New       Copilot Chat usage-based billing for models                            November 2026

15         Microsoft Copilot            New       Video Creation in Microsoft Copilot                                    November 2026

17         Microsoft Copilot            Update    Copilot in SharePoint and OneDrive                                     November 2026

21         Teams Phone Agent            New       Intelligent Call Delegation                                            November 2026

23         Interpreter Agent            New       Consecutive Interpretation in Interpreter Agent                        November 2026

26         Microsoft Copilot Studio     Update    GitHub Copilot harness rebranded as Microsoft Copilot harness          November 2026

29         Microsoft Copilot Studio     Update    App building in Copilot Studio generally available (GA)                November 2026

34         Copilot Managed Runtime      New       Copilot Managed Runtime and Microsoft Fabric Integration               November 2026

30         Microsoft Copilot            Update    Microsoft Copilot Managed Runtime generally available (GA)             November 2026

35         Business Application Tools   Update    Business Application Tools, Including MCP (GA)                         November 2026

32         Microsoft Copilot Studio     New       Microsoft Contact Center Intelligence (CCI) generally available (GA)   November 2026

15         Microsoft Copilot Studio     New       Customer conversation harness                                          October 2026

25         Business Applications        New       Business Application tools, including Model Context Protocol (MCP)     October 2026

9          Microsoft Copilot            New       Copilot in SharePoint                                                  October 2026

10         Microsoft Copilot            New       Copilot Code                                                           October 2026

17         Microsoft Copilot Studio     New       Teams Phone Agent                                                      October 2026
                                                  Copilot Managed Runtime: Apps built in Copilot Studio and Copilot Cowork
8,         Copilot Managed Runtime      New                                                                                September 2026
                                                  and hosted, managed and deployed in the Copilot Managed Runtime host
8          Apps                         New       Build apps in Copilot Cowork and Microsoft Copilot Studio              September 2026

Various    Microsoft 365 Copilot        Update    Microsoft 365 Copilot rebranded as Microsoft Copilot                   August 2026

10         Microsoft Copilot Studio     New       Copilot Studio harnesses: Copilot Chat, Standard, GitHub Copilot       August 2026

© 2025 Microsoft Corporation. All rights reserved.

This document is for informational purposes only. MICROSOFT MAKES NO WARRANTIES, EXPRESS OR IMPLIED, IN THIS
DOCUMENT. This information is provided to help guide your authorized use of products you license; it is not your
agreement. Your use of products licensed under your license agreement is governed by the terms and conditions of that
agreement. In the case of any conflict between this information and your agreement, the terms and conditions of your
agreement control. Prices for licenses acquired through Microsoft resellers are determined by the reseller.
