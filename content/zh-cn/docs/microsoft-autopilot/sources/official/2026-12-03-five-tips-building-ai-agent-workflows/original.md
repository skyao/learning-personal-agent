来源：https://www.microsoft.com/insidetrack/blog/5-tips-for-building-ai-agent-workflows-guidance-from-an-it-pro-at-microsoft/
取文：2026-12-03，直接下载（extract.py auto；页首导航、日期与作者行、文末标签与相关文章已删）

![](images/img-01-hero.jpg)

Microsoft Senior Field IT Manager Desmond Lam uses AI agents to automate routine tasks across offices he supports in Southeast Asia, while still keeping a human in charge of key decisions.

5 tips for building AI agent workflows: Guidance from an IT pro at Microsoft

For Desmond Lam, there’s rarely a quiet day at the office—and in his case, there’s never just one office. Lam, a Microsoft senior field IT manager, oversees operations for multiple sites across our offices in Southeast Asia, often on a fully remote basis.

Between a constant flow of support requests from the employees he serves and his regularly scheduled meetings, Lam previously had little time to focus on higher-value, strategic work. So, he started integrating AI into his workflows.

“Aging support cases, vendor commitments, meeting follow-ups, service-health signals, stakeholder correspondence, recurring reporting—none of this work is unimportant, but much of it is repeatable,” Lam says. “Every hour spent manually assembling information is an hour I can’t spend on the work that most needs human judgment: escalations, persistent problems, strategy, and supporting people.”

Rather than trying to automate everything at once, Lam began by separating the repeatable preparation surrounding his work from the decisions that require his experience and judgment. His agents can gather information, organize it, and prepare drafts, but Lam reviews the evidence and determines what happens next.

![A photo of Lam.](images/img-02-desmond-lam.png)
> “The AI is not the boss. I am,” Lam says. “My responsibility is to decide what can be delegated, define the boundaries, review the evidence, and remain accountable for what happens next.”
>
> Desmond Lam, senior field IT manager, Microsoft Digital

That division of labor helps him move faster without giving up control. It also shapes how he thinks about his emerging role as an “agent boss,” a term from the [Microsoft 2025 Work Trend Index](https://news.microsoft.com/annual-work-trend-index-2025/) that refers to people who build and direct AI agents to get work done.

“The AI is not the boss. I am,” Lam says. “My responsibility is to decide what can be delegated, define the boundaries, review the evidence, and remain accountable for what happens next.”

## Automating tasks for greater efficiency

Consider a common request: An employee can’t sign in to a conference room’s meeting system. Previously, Lam had to search the team’s portal by keyword to find the affected room, diagnose the problem manually, and then contact the on-site technician to fix it.

With an agent, the process takes fewer human touchpoints. The agent identifies the affected room and drafts a notification for the on-site tech team that lists likely causes, based on the data it has gathered. Lam reviews the draft, adjusts it if needed, and sends it.

“The agent reviews defined, permission-controlled sources, maintains a small set of working artifacts, and prepares drafts for my review,” Lam says. “It’s configured so that every outbound message waits for my approval before it sends.”

Lam didn’t stop at ticket support. He also uses agents to draft a monthly IT tips newsletter for the employees he serves and to keep his manager up to date on the work he has completed.

“It scans defined inputs for low-effort, high-impact opportunities, reminds me to share the work, and keeps my manager current with a source-linked record of completed outcomes,” he says. “This means the record is there when my review time comes, instead of having to be reconstructed from memory.”

Here are some of Lam’s most valuable insights for building and managing agents that can save you time in your day-to-day work:

## 1. Define your goal, then pick your platform

Lam explored several Microsoft tools for automation, including Microsoft Copilot Studio and Copilot Cowork, before moving his workflows to Autopilot (formerly Microsoft Scout), a persistent personal agent.

“As I needed my agents to reach deeper into my day-to-day tools, I moved to a platform better suited to the workflow’s scale, while preserving the same human controls,” he says. “I picked the tool that fit the stage I was at.”

## 2. Iterate to improve reliability

As Lam refined his workflow, it became clear that without intervention the same mistakes would keep recurring. So, he began promoting each validated correction into a standing operating rule.

“A workflow that produces an impressive answer once is interesting,” he says. “A workflow that behaves predictably, exposes uncertainty, and stops safely when something is wrong is useful.”

To maintain good governance, he made sure that all data access remained permission-bound and that any externally shared examples excluded sensitive customer, employee, partner, and supplier content.

## 3. Consider output quality as well as time savings

To Lam, the time-saving benefits of AI are obvious. An agent can write an email far faster than he can, for example.

But just as important is whether agents improve the quality of his work. If an agent’s output doesn’t meet his standards, he knows its rules and prompts need more adjusting.

When his agent drafts an email about a specific IT issue, it pulls from many different sources and telemetry signals. Because it can review more information than Lam could gather by hand in the same amount of time, its analysis is often more detailed, which helps him give the employees he serves a better answer.

“The workflow has already helped me surface issues earlier than I might have through manual review alone,” he says. “In one case, it highlighted an unresolved inconsistency in post-incident documentation, allowing me to request clarification promptly rather than letting it pass unchallenged. The value is in catching small things early, at a scale of review that would be impractical to sustain manually.”

Lam is just as careful about how he describes those gains. He separates measured results from his own estimates, and he doesn’t let an agent quietly turn an estimate into a metric. By his own rough estimate, for example, the IT tips newsletter that used to take him about four days to pull together now takes approximately half a day.

“I don’t yet have an instrumented before-and-after study, so I’m not going to put a headline number on this improvement,” he says. “Eventually, I’d like measurement to replace recollection. Until then, an estimate should remain an estimate.”

Delegating simpler tasks also frees up Lam’s time to focus on engaging with the people he supports—the part of his job where human involvement is both valuable and irreplaceable.

## 4. Make tracking cost a priority

Two months into his work with agents, Lam realized he was using more tokens to run routine tasks than he had expected. To cut costs and reserve expensive reasoning capacity for more advanced requests, he set up an agent he calls the Cost Sentinel. It monitors his AI spend, flags rising costs, and proposes capability-safe fixes, such as using a less expensive model or running a task less frequently.

“It was my own oversight, not a platform surprise, and entirely fixable,” he says of the token-spend issue. “The cost agent proposes changes but doesn’t apply anything without my sign-off.”

## 5. Focus on the journey, not the destination

Lam doesn’t see agent creation as a one-and-done project. To get the most out of his workflows, he remains open to change, reminding himself that the agent is never fully complete. He sets aside time each week to continue learning and upskilling.

He’s also candid about the effort it took. At one point, Lam was spending two to three hours a day beyond his regular job learning the tools and refining his agents.

“When I started, I thought it was so simple: I just put something into the tool and then, boom, I have a fleet of agents that talk to one another,” he says. “The reality is, it’s not that simple.”

The key is that he’s continuously improving, making the system more relevant to his job.

“It’s a journey, not an end point,” Lam says. “And as the agent fleet becomes more mature, I gain confidence in what it can and can’t do, and can start to let it become more automated.”

That shift will be gradual. Lam plans to hand off simple, low-risk processes first and keep his own approval in place for riskier steps—such as messages that go to his manager or to employees outside IT—until he has the evidence and guardrails to trust an agent with more.

“Consequential actions stay under my control,” he says. “Autonomy has to be earned gradually, with evidence.”

*Desmond Lam is a senior field IT manager for the ASEAN (Southeast Asia) region in Microsoft Digital. This story reflects his individual experience in a specific work context; capabilities and organizational requirements vary. “Cost Sentinel” is his own name for an agent he built, not a Microsoft product name.*

### Key takeaways

Here are a few things to keep in mind as you consider ways to automate your own workflows with AI agents:

- **Start with the workflow, then choose the right tool.** Define what you want to accomplish first, then select a platform that fits the complexity, scale, and integration needs of the work.
- **Turn recurring mistakes into reusable rules.** When an agent gets something wrong, use validated corrections to improve its operating rules so it becomes more predictable and reliable over time.
- **Measure quality, not just time saved.** The best agent workflows don’t simply work faster; they can help surface issues earlier, draw from more sources, and produce more informed results.
- **Keep people accountable for the outcome.** Agents can gather information, prepare drafts, and recommend actions, but important decisions and outbound communications should retain appropriate human oversight.
- **Track costs from the beginning.** Monitor token usage and other costs as workflows grow, and look for opportunities to use less expensive models or adjust how frequently routine tasks run.
- **Treat your agents as works in progress.** Continue refining rules, prompts, and automation as your needs change and you gain more confidence in what your agents can reliably handle.
