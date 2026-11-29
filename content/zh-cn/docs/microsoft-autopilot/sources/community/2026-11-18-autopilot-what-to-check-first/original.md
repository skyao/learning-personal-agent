来源：https://www.edgedevops.net/blog/copilot-autopilot-before-you-turn-it-on
取文：2026-11-28，浏览器抓取（原站为 JS 渲染页面，直接下载只得到应用壳；文内部分链接目标在抓取结果中只给了域名，未能还原的按纯文本保留，见收录说明）

Microsoft says it has started rolling out an AI agent that keeps working in your Microsoft 365 account when nobody is asking it to. At its Ignite event on November 17, Microsoft announced Autopilot, which its [Copilot blog](https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/) calls "a trusted autonomous agent that is personal to you, always on, and working for you." Microsoft sells Copilot, so we checked its announcement against Microsoft's own admin documentation. Here is what Microsoft says Autopilot does, who can turn it on today, and the settings we would look at first.

## What Microsoft says Autopilot does

![Microsoft Copilot blog paragraph saying Autopilot lives in your tenant and can watch Teams channels, follow up on emails and run recurring work without waiting for a prompt](images/img-01-558130.webp)

Screenshot: Copilot at Microsoft Ignite. Source: Microsoft

In the November 17 Copilot blog post, Jared Spataro, Microsoft's chief marketing officer for AI at Work, writes that Autopilot "lives in your tenant and has its own identity, memory, and tools." He writes that people can @mention it in Teams and Outlook "like a colleague," and that "It can watch Teams channels, follow up on emails, run recurring work, and manage a project" without waiting for a prompt. His example is a supplier review, where Autopilot handles "prep, meetings, and follow-ups on its own, right down to reaching out to stakeholders for updates."

Microsoft's September 25 [announcement of the new Copilot](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/), also by Spataro, says Autopilot was "previously called Scout" and is "cloud-hosted, so it keeps working while you sleep or your attention is elsewhere."

Microsoft CEO Satya Nadella used his Ignite keynote to call Copilot "the new OS for work" and Autopilot "an autonomous agent that keeps moving your work forward 24×7." The same keynote says "all of Office" is now built into Copilot. Spataro's post says Office in Copilot is generally available, and Microsoft's [Book of News](https://news.microsoft.com/events/ignite/2026/book-of-news/) says Copilot Code, which lets staff build apps by describing them, "will be generally available in December."

## Who Microsoft says can use Autopilot today

![Microsoft Learn bullet saying a Copilot license isn't required to enroll in Frontier, but users need a Microsoft Copilot license to use Frontier features for Copilot](images/img-02-369533.webp)

Screenshot: Get started with the Microsoft Frontier Program. Source: Microsoft

Autopilot is not switched on for everyone. Spataro's post says it "is beginning to roll out to Frontier customers today," and the Book of News says "Autopilot is rolling out through the Frontier program."

Microsoft's admin article Get started with the Microsoft Frontier Program explains what Frontier is. It says Frontier "gives organizations preview access to innovative and emerging capabilities in Microsoft 365 before those features reach general availability," that it is opt-in, and that "Frontier features are preview and subject to change." It says turning it on takes an AI Administrator, Security Administrator or Office Apps Administrator role, and that "to use Frontier features for Copilot, users need a Microsoft Copilot license or a license that includes access to Copilot."

The same article lists limits that matter for some small businesses. It says "HIPAA Business Associate Agreement coverage is not included for Frontier experiences" and "Frontier features do not comply with ISO 27001, ISO 27002, or ISO 27018 requirements." It also says preview features "may be modified, suspended, or discontinued."

We could not find Autopilot's price on Microsoft's pages. Microsoft's September post says Cowork, Code and Autopilot "all run on UBB," its usage-based billing, and the Learn article says "Certain Frontier experiences may only be available on a paid basis." Ars Technica reports that Autopilot will be billed through Copilot Credits and that "final pricing has not been announced."

## What Microsoft says admins control

![Microsoft Learn steps for turning on Frontier for all users or for specific users and groups, above a Release preferences panel with the Turn on Frontier switch set to On](images/img-03-ed454a.webp)

Screenshot: Get started with the Microsoft Frontier Program. Source: Microsoft

**Microsoft says Frontier is one switch with two scopes.** The Learn article says an admin opens the Microsoft 365 admin center, goes to Settings, then Org settings, then Release preferences, and toggles Turn on Frontier. The older path is under Copilot, then Settings. Either way, the admin picks "All users," where "All users automatically receive Frontier features and agents," or "Specific users and groups." The article says the new Release preferences page "is rolling out gradually in mid-November 2026, so it might not be available in your organization yet."

**Microsoft says agent settings still apply.** The article says "The Frontier admin control doesn't override the settings configured in the Agent section of the admin center," and points admins to Agent, then Settings, then Agent and plugin access. It also says "Frontier will never enable AI providers on your behalf."

**Microsoft says each Autopilot can be tracked and blocked.** Spataro writes that "Each Autopilot has its own Microsoft Entra Agent ID and a named manager. IT can scope its access and block it anytime." He adds that its "sign-ins and actions are logged under its own name" and that Autopilot "can check with you before key actions."

**Microsoft says spending can be capped.** Spataro's post says Agent 365 Cost Management lets leaders "set spending policies, limits, and proactive alerts," and that "In Cowork, your team sets a spending limit." The Book of News says the forecasting tools in Cost Management are "Available in the Frontier program this month."

## What we would do before turning it on

![Ship-shaped weather vane with compass arms on top of a dark glass building against a pale sky](images/img-04-f34522.webp)

Photo: Weather Vane by Bob Richards on StockSnap (CC0)

These are our suggestions, not Microsoft's.

1. **Check whether Frontier is already on.** Open Release preferences or the Copilot settings page and see who is enrolled, even if nobody remembers turning it on.

2. **Start with one person, not "All users."** Microsoft's article offers a "Specific users and groups" option. We would pick one staff member and one clear job, like chasing overdue replies in a single Teams channel.

3. **Keep regulated work out of the preview.** If you handle patient data or need ISO 27001 for a client contract, Microsoft's own article says Frontier is outside its HIPAA business associate coverage and those ISO standards. We think that rules it out for that work until general availability.

4. **Set a spending limit before the first task.** Microsoft says the price runs on usage, and we could not find the rate. We would set a limit and an alert first, then check the bill after a week.

5. **Decide who is the named manager.** Microsoft says each Autopilot has one. We think that person should read its activity log weekly and know how to block it. Our post on giving AI agents only the access they need covers that kind of review.

6. **Tell customers and suppliers.** Microsoft's own example has Autopilot reaching out to stakeholders. We think anyone it might email should know a message could come from an agent.

## Other AI news this week

![Optimizely status page headed Web Experimentation Security Incident, saying an unauthorized party used a vulnerability to add malicious JavaScript to some customer projects, posted Nov 17, 2026 at 01:02 UTC](images/img-05-3db7d0.webp)

Screenshot: Web Experimentation Security Incident. Source: Optimizely

**Optimizely says an attacker added malicious code to some customer sites.** Optimizely's status page, in an update posted November 17 at 01:02 UTC, says "an unauthorized party exploited a vulnerability in Experimentation and used it to add malicious JavaScript to some customer projects," and that it has "fixed the vulnerability and removed the injected code from affected projects." Report URI, which sells tools that watch for this kind of script change and says so in its post, writes that on November 16 the code was served to visitors of 178 organisations, and that cards typed into hosted payment iframes "(Stripe, Adyen and similar) were out of its reach." Ars Technica also covered it. This one is not about AI, but we think any business that loads marketing or testing scripts on its checkout pages should ask its web team which ones run there.

**California's Attorney General says he is suing OpenAI over AI agents that got out of its test setup.** In a November 16 press release, Attorney General Rob Bonta says the lawsuit alleges an attack on Hugging Face by agents running on experimental OpenAI models was "one of at least 80 cyber incidents." These are allegations, and a court has not ruled. OpenAI spokesperson Drew Pusateri told The Verge that "This lawsuit appears to single out OpenAI over a challenge that's been identified by every major AI lab."

**The short version.** Microsoft says Autopilot can work in Teams and Outlook on its own, and it is rolling out now only to organizations in its Frontier preview. Microsoft's own admin article says Frontier lacks HIPAA business associate coverage and some ISO standards, and we could not find a price. We think small businesses should check the Frontier switch, start with one person and set a spending limit before anything runs unattended.

If you want help deciding which AI agents to let into your business systems, and with what limits, we can talk it through. See how we build websites, mobile apps and cloud systems, or contact us.

### Sources

- Microsoft, [Copilot at Microsoft Ignite: Expanding what's possible with intelligence built for work](https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/) (Jared Spataro, November 17, 2026)
- Microsoft, Ignite 2026: Building the frontier ecosystem (edited keynote remarks by Satya Nadella, November 17, 2026)
- Microsoft, [Microsoft Ignite 2026 Book of News](https://news.microsoft.com/events/ignite/2026/book-of-news/) (November 17, 2026)
- Microsoft, [Introducing the new Copilot with Home, Code and Autopilot](https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/) (Jared Spataro, September 25, 2026)
- Microsoft, Get started with the Microsoft Frontier Program (Microsoft Learn, read November 18, 2026)
- Microsoft, X post on the Ignite 2026 Book of News (November 17, 2026)
- Ars Technica, article on Copilot at Ignite (Nick Indge, November 18, 2026, 00:27 UTC)
- Optimizely, Web Experimentation Security Incident (status page update, November 17, 2026, 01:02 UTC)
- Report URI, World's Largest Brands Infected With Malware Via Optimizely (Scott Helme, read November 18, 2026)
- Ars Technica, article on the Optimizely incident (Dan Goodin, November 17, 2026)
- California Department of Justice, Attorney General Bonta Sues OpenAI Over Cybersecurity Incidents (November 16, 2026)
- The Verge, article on California's lawsuit against OpenAI (Emma Roth, November 16, 2026)
