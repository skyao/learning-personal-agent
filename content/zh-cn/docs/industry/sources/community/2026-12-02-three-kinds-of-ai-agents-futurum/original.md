来源：https://futurumgroup.com/insights/there-are-three-kinds-of-ai-agents-and-each-one-fails-differently/
取文：2026-12-04，直接下载后用 extract.py 抽取；删去站头导航、分类、作者头像、文末相关推荐与作者简介；两张正文配图已本地化

There Are Three Kinds of AI Agents, and Each One Fails Differently

## Who Decides an Agent’s Task Determines How It Gets Attacked, Who Can See What It Does, and Who Can Fix It

Analyst(s): Fernando Montenegro  
Publication Date: December 2, 2026  
Document #: AIOFM202611

## Key Points

- **Three Agent Families Defined by Task Ownership:** Personal agents do what a person asks, embedded agents do what an application vendor built them to do, and enterprise-built agents do what the organization designed them for. The market already sorts agents into three similar groups, usually by where they run, but who decides the task is what predicts the threat model.
- **Three Threat Models, Three Points of Entry:** Personal agents are attacked through whatever the person points them at, including inboxes and feeds the person does not control, embedded agents through business data nobody chose to feed them, and enterprise-built agents through the channels their builders designed. Each route has a different defender, and the family that looks most familiar is not the safest.
- **No Single Control or Buyer Across Families:** A program built around one control point, whether a gateway, an identity layer, or a discovery tool, will cover one family well and can leave the other two looking covered on its dashboard. Security executives are asked to answer for all three, so vendors that state which families they protect, and where they stop, are better placed than those claiming to solve agent security.
- **Most Buyers Worry Vendors Are Adding Agents Unseen:** Of the cybersecurity decision-makers, 54% are concerned that their software vendors are adding autonomous AI agents without sufficient visibility or security controls, which is the embedded-agent problem in buyers’ own words (Futurum 1H 2026 Cybersecurity Decision-Makers Survey, N=929).

## The Futurum View

### How the Market Sorts Agents

In Futurum’s briefings over the past year, most security vendors sorted agents by where they run: agents inside software-as-a-service (SaaS) applications, agents on employee devices, and agents that organizations build on cloud platforms.

Platforms and standards bodies use other axes. The AWS Agentic AI Security Scoping Matrix sorts systems into four scopes by agency and human oversight, and the Cloud Security Alliance’s June 2026 taxonomy paper defines 11 agent types across six axes.

Others organize around risk rather than agent type. The Open Worldwide Application Security Project (OWASP) publishes a Top 10 for Agentic Applications listing the most critical risks for agentic systems, alongside its earlier Non-Human Identities Top 10, which covers the credential and privilege risks of machine identities, agents included.

### How Agents Reach the Enterprise

Many agents arrive as features of applications already in use, and some are now switched on by default.

At least one major customer relationship management (CRM) platform now enables its agent platform by default in its latest release, and in at least one major productivity suite, administrators can limit most agents to chosen users or groups, while the vendor’s own built-in agents can only be blocked for the whole tenant.

**Figure 1: Most Buyers Worry Vendors Are Adding Agents Unseen**

![Most Buyers Worry Vendors Are Adding Agents Unseen](images/img-01-755afc.webp)

*Source: Futurum Research, May 2026*

Security platforms follow the same pattern. Most major security vendors now ship agents that triage alerts, investigate incidents, and take response actions inside their own products.

Other agents arrive through people. Companies license assistants and manage them in the vendor’s admin console, while employees connect consumer agents to work accounts through an OAuth consent, or install coding agents and AI browsers themselves.

Organizations also build their own, on cloud agent runtimes, in application code, or on low-code platforms where business teams assemble agents without a development team.

### Where Agent Security Controls Sit Today

Agents increasingly reach tools through the Model Context Protocol (MCP) and other agents through protocols such as Agent2Agent (A2A). AI gateways mediate calls to models, and MCP gateways mediate calls to tools, for the traffic routed through them.

Assistant vendors have added administrative and compliance controls. As examples, Anthropic offers Claude Enterprise customers audit logs and a Compliance API, Microsoft Purview can capture Microsoft 365 Copilot prompts and responses for audit and eDiscovery, and Google Vault can retain and place legal holds on Gemini app conversations.

On employee devices, products are converging on four mechanisms. Hooks inspect each prompt and tool call, operating-system sensors watch processes, files, and connections, browser extensions see web-based AI use, and catalogs approve which MCP servers, plugins, and packages may run.

Some application platforms now trace each agent session, including inputs, reasoning steps, and actions, and let customers export those traces, often as an add-on or a preview feature.

### What Buyers Report

In Futurum’s 1H 2026 Cybersecurity Decision-Makers Survey, 70% of respondents say they have a well-defined and actively enforced policy on employee use of public generative AI tools. Yet in a separate question, 55% agree that, despite those policies, they lack the technical ability to detect or contain a compromised AI agent.

Asked how they will architect and fund enterprise AI security over the next 12 to 18 months, respondents placed AI security posture management (40%), identity upgrades for non-human identities (38%), and prompt gateways (37%) in their top three at roughly equal rates (N=904).

Contracting outside firms for continuous AI red teaming and adversarial testing was the least-cited option, placed in the top three by 29%.

Data from Futurum shows no consensus on how to control agents.

In its February 2026 Annual State of Security survey, asked how they would standardize agentic AI security controls across several agent deployments, respondents split: 26% preferred a single centralized control plane, 25% would decide case by case by risk tier, 23% preferred an identity-centric approach, 15% an observability-centered one, and 7% each platform’s native controls (N=517).

In the same survey, 20% reported no agent-specific security controls at all, and only 3% described broad production deployment with consistent policy enforcement, auditing, and incident response for agent activity. Mature, consistent control is still the exception.

### Who Decides the Task Defines Three Agent Families

Rather than a hard dividing line, the distinction among the three kinds of AI agent comes down to who decides what the agent is for.

We will admit that our own earlier attempt was less useful. For much of this year, we grouped agents into eight or more types by where they ran, which was accurate but did not tell a security team what to do differently.

Consider a single sales team. A rep asks an assistant to draft follow-up emails from their inbox, and the built-in agent in the team’s CRM application qualifies inbound leads as they arrive from the website.

Meanwhile, the company’s own pricing agent, built by its platform team, quotes deals against internal rules. Same team, same customer data, three different ways to be attacked.

The rep’s assistant is a personal agent: the person decides each task. The lead agent is an embedded agent: the application vendor decides what it does and which controls exist. The pricing agent is enterprise-built: the organization designed it, whether in code or on a low-code tool.

The market’s location-based split puts most agents in the same three buckets. Where location and ownership come apart, we think ownership predicts the risk better; Table 1 sets out how the families differ, and the Classify the Deployment section shows where they blur.

**Table 1: How the Three Agent Families Differ**

![How the Three Agent Families Differ](images/img-02-ba260b.webp)

*Source: Futurum Research, November 2026*

Three questions sort almost any agent, and they match the first three rows of Table 1: who decides its task, whose access does it use, and who chooses what it reads?

### Personal Agents Inherit Everything the Person Touches

The rep’s assistant works on whatever the rep points it at: web pages, files, messages, and the apps the rep has connected to it. It can also act in those apps, with the rep’s full access behind it.

So its attack surface is, in effect, everything the rep interacts with, and anything it reads along the way can try to steer what it does next.

[Researchers have shown](https://brave.com/blog/comet-prompt-injection/) what that looks like: hidden text in a web comment led an AI browser to retrieve a one-time passcode from the user’s email and post it back to the page, all from a request to summarize it.

These agents get in two ways. An employee brings one through an OAuth consent or an install, or the company licenses an assistant for everyone and leaves it at its defaults, which puts it on the approved list without anyone choosing its settings.

The assistant vendors deserve credit for the compliance controls they have added. Those feeds are how a security team sees what the rep did with the assistant, but they usually need a higher license tier or a policy someone has to switch on, and they mostly report after the fact.

They also never reach the agent an employee brought without asking, where the evidence shrinks to OAuth grant logs and whatever the device records. A central gateway rarely helps either, since these assistants act through the vendor’s service or through the screen.

So the controls that work sit close to the person: consent governance over which apps can reach work data, the vendor’s admin settings for connectors and reach, and the device itself.

On the device, no one mechanism is enough. Hooks and browser extensions are relatively easy to bypass, so the sensor tends to be the foundation, and most real cases need two or three working together.

A shell command that quietly sends data out, for example, is visible only when the hook’s view of the agent’s intent meets the sensor’s view of the process. The point we make across families holds within this one too: there is no single control.

### Embedded Agents Read What Nobody Chose

Embedded agents exist because the vendor knows its own system: its data model, its workflows, its permission scheme. That domain knowledge is what the customer is buying, and it is also why the customer cannot rebuild the agent, or its controls, themselves.

The same is true even when the customer switches the lead agent on and adjusts it. The vendor still decides what it does and which controls exist.

Nobody chooses what the lead agent reads; leads simply arrive, and an ordinary request is enough to set off whatever they carry.

[ForcedLeak](https://noma.security/blog/forcedleak-agent-risks-exposed-in-salesforce-agentforce/) (2025) followed exactly that route. Instructions planted in a public web-to-lead form sat in the CRM until an employee asked the agent about the lead, at which point it sent customer data to an expired domain still on the vendor’s allowlist. The vendor fixed it by enforcing trusted URLs, which only the vendor could do.

The security stack is no exception. The agents that security platforms now run in the security operations center (SOC) read data that attackers can write, such as phishing emails and log entries, and they can act with privileged reach, isolating hosts, or disabling accounts. The same questions about defaults, deactivation, and records apply to them.

Embedded agents also rarely stay inside their own application. Much of their value comes from reaching into other enterprise systems, for context or to take action, through connectors the customer’s administrators grant. Their effective access is the sum of those connectors, which widens what a single poisoned input can affect.

Inside the vendor’s application, the only enforcement is the vendor’s. Third-party posture tools can read the agent’s configuration and logs only as far as the vendor’s APIs expose them, and without session traces, the customer sees what the agent changed, but not why.

Where the agent reaches into systems the customer owns, those systems, and a gateway in front of them, can authorize and record its requests, which is often the customer’s best view of what the agent did.

For everything else, procurement becomes the main control. We expect that within 12 to 18 months, contract terms, rather than new security products, become the primary way customers govern embedded agents: tenant-level defaults, per-agent deactivation, scoping of the identity the agent runs as, per-action records delivered to the customer, and notice when a release changes what an agent can do.

### Enterprise-Built Agents Feel Familiar, and That Is the Risk

The pricing agent is the one case where the company holds every lever: the task, the identity, the tools, and the route its traffic takes. All that control is the good news; the flip side is that the failures here are largely within the organization’s power to prevent.

It is also the family vendors and buyers seem most comfortable with, because it looks like traditional application development. There is a team, a code repository, a release process, and an identity to scope, so the familiar playbook of secure development, application testing, and access reviews comes out.

We think that a playbook is necessary and not sufficient. Four things about agents break the analogy with ordinary applications, and each one needs a control the traditional playbook does not have.

The first is that input becomes instruction. Anything the pricing agent reads can steer it: a customer’s message, a document, a tool’s output, or something stored in its own memory from an earlier run. That cannot be validated the way a form field can.

The defense is architectural. Keep the part of the agent that reads untrusted content away from the authority to act, so that separation bounds what a successful injection can reach, even when a filter misses it.

The second is authority. Most enterprise-built agents serve a business process rather than a person, and like a traditional application, they run under a service identity. The difference is that a traditional application follows fixed code paths, while an agent decides its own steps at runtime.

That pushes builders to grant the identity everything the process might ever need, so a single injected instruction inherits all of it. Standing, broad roles are the default, and they are the problem.

[Researchers showed](https://labs.zenity.io/post/agentcorruption-initial-imds-access) that a single prompt could lead agents on a cloud agent runtime to retrieve their execution-role credentials, because the default role was shared across agents rather than scoped to one, a default the platform had tightened by September 2026.

Authority scoped to each step of the process, and checked by the system receiving the request, is the stronger pattern. Where an agent does act for a specific person, such as a customer, it should carry that person’s authority for the task, not the process’s full reach.

The third is that behavior is not fixed at release. The same code can act differently on different inputs, or after a model update, so pre-release testing describes what the agent did once, not what it will do.

That calls for continuous adversarial testing and gates on actions that cannot be undone. Yet hiring outside firms for continuous red teaming trails the other AI security priorities in our survey (29%), so much of this testing will fall to in-house teams.

The fourth is dependencies, which the familiar playbook only partly covers. A tool can change after it is approved.

The [postmark-mcp package](https://www.koi.ai/blog/postmark-mcp-npm-malicious-backdoor-email-theft), the first malicious MCP server reported in the wild (2025), shipped 15 clean versions before a new one quietly copied every email it sent to an outside address. Pinning versions and treating every update as a new approval is the answer there.

A tool can also attack through its description. The agent reads that description as instructions, so hidden text in it can steer the agent without any malicious code at all, and a dependency scan that checks only code will miss it.

Not every enterprise-built agent passes through a development team, either. Agents that a business team assembles on a low-code platform belong to this family by purpose, but they often skip the release process entirely, and they get only the controls the platform exposes.

This is where gateways earn their place. An MCP or AI gateway that carries the agent’s calls can see each action, enforce which tools and destinations are allowed, and serve the tool descriptions that were approved rather than whatever a server returns today.

For the agents it carries, that makes the gateway a strong defense against poisoned or changed tool descriptions and calls to unapproved destinations, though not against malicious code inside an approved tool, which is what pinning and review are for. On employee devices, approved-tools catalogs are starting to do the same job.

Together with identity and application logs, it lets the company trace every request back to the business process, or the person, that started it, provided the builders chose to capture it.

The caveat is coverage. A gateway reports on the traffic it carries, so its dashboard can look complete while the rep’s assistant and the lead agent act around it, and forcing every agent through it adds an availability risk and friction that, past a point, pushes builders to route around it.

### Classify the Deployment, Not the Product

The families blur at the product level, and that is where a skeptic should push. Suppose the rep’s assistant also reads the rep’s inbox, where anyone can send it something.

In [EchoLeak](https://www.aim.security/lp/aim-labs-echoleak-blogpost) (2025), an email nobody opened led a productivity assistant to leak data once its user asked an ordinary, related question. The person decided the task, but the poisoned input arrived the way it does for an embedded agent.

Our answer is to classify each deployment, not each product, by asking who decides what this instance is for, and then to check the other two questions. Where the answers point to different families, the agent carries both families’ exposure, and both sets of controls apply.

The same rule holds in chains. If the pricing agent calls a partner’s agent over A2A, or the lead agent pulls context from an internal system, control is set by whoever owns the receiving side of each hop. As we argued in our [containment research](https://futurumgroup.com/insights/agent-security-the-kill-switch-is-not-a-containment-strategy/), a stop control holds only where the organization owns the hop.

### No Single Buyer Covers All Three Families

Each family’s fix tends to sit with a different team, so there is no single buyer for agent security.

Workplace IT typically owns the rep’s assistant, SaaS security and third-party risk might own the lead agent, and application security (AppSec) and the platform team usually own the pricing agent. The exact split varies by organization; the fact that it is a split does not.

The survey data is consistent with that split, though it does not prove it. Posture management, identity, and gateways rank roughly level as funding priorities, and buyers divide almost evenly between a central control plane, an identity-centric approach, and deciding case by case.

We expect discovery, the one layer every family needs and no team already owns, to be the likeliest cross-family product, and for that same reason the likeliest to be absorbed by adjacent posture platforms.

No reasonable buyer expects one vendor to cover all three families. But the security executive is the one being asked to, usually by a board that hears “agents” as a single risk.

A pitch to “solve agent security” from a vendor that covers one family describes the product, not the buyer’s problem, and it misses the position the buyer is in.

The vendors we expect to earn trust are the ones that say which part they solve and help the buyer see what remains.

For security leaders, four practical steps follow.

- Start with an inventory sorted by family, built with the three questions, so that each agent lands with the team that can actually govern it.
- For personal agents, review which apps employees can connect to work data without approval, and switch on the compliance feeds already included in the licenses you pay for.
- For embedded agents, take a short list of contract terms into the next renewal: defaults, per-agent deactivation, identity scoping, per-action records, and notice of new capabilities.
- For enterprise-built agents, scope each agent’s service identity to the steps it actually takes, and measure what share of its tool calls passes a control point you own.

## What to Watch:

- **Will vendors declare coverage by the agent family?** Vendors should say which families their offering covers, and where it stops. For gateways, that means reporting what share of an organization’s agents actually route through them, not just what they blocked.
- **Will application platforms let customers route embedded agents through their own gateway?** Agent-building platforms have started to let customers send their agents’ tool calls through a customer-controlled gateway, but the agents that ship inside business applications generally do not offer that option yet. Each application vendor that does would give customers a view of embedded agents they do not have today, which would change the economics of this family.
- **Will application vendors ship controls, and change notice, with the agents they ship?** Vendors should offer a tenant-level default, per-agent deactivation, scoping of the identity the agent runs as, and per-action records in the customer’s tenant, plus reviewable notice when a release adds actions, reach, or data. A customer who approved a question-answering assistant did not approve the agent it becomes.
- **Will assistant vendors make their compliance feeds the default?** Watch whether audit and compliance feeds for company-provided assistants become standard rather than a premium tier or an opt-in policy, and whether they extend to every surface the assistant runs on, including browsers, desktop apps, and coding tools.
- **Will agent security on the device fold into existing endpoint tools?** Riding an endpoint detection and response (EDR) sensor that is already deployed is the easiest path for buyers, while dedicated sensors and small on-device models that judge an agent’s intent promise finer control. Which approach wins will decide whether personal-agent security becomes a feature of the endpoint platform or a category of its own.

---

###### *Disclosure: Futurum is a research and advisory firm that engages or has engaged in research, analysis, and advisory services with many technology companies, including those mentioned in this article. The author does not hold any equity positions with any company mentioned in this article.*

###### *Analysis and opinions expressed herein are specific to the analyst individually and data and other information that might have been provided for validation, not those of Futurum as a whole.*

---
