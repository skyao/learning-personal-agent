来源：https://dev.to/socialawy/instinct-the-hidden-cost-of-a-free-ai-agent-4mjf
取文：2026-11-28，直接下载

Instinct: The Hidden Cost of a Free AI Agent

> **Prefer reading in Arabic?** [Read the Arabic version.](https://socialawy.substack.com/p/instinct-ai)
>
> Facts and documents in this article are current as of November 24, 2026.
>
> **Update, November 26, 2026:** I added a section at the end on who funds Instinct, and on one investor's stake in an Israeli military tech company.

Three Arabic news sites, Asharq, EgyIn, and Elwatan, published stories about Instinct on November 22. Elwatan's headline said it "threatens ChatGPT's throne" and quoted users calling it a "magic lantern." You text it on WhatsApp, and it books, buys, and sends messages for you.

None of the three stories mentioned a single incident that English-language outlets had already reported between August and November. Those include emails the agent sent before their owners approved them, a login code it pulled from a user's inbox without asking and then misreported, and a security test in which it trusted a label a researcher had planted. It is a familiar pattern as AI hype travels to new markets months later without its safety record.

Here I pull together what is documented so far and ask one question: what does Instinct do when you say nothing?

The answer from its terms, its incidents, and the settings of a new account is consistent. The company has built real safeguards, yet most of them work only when you ask for them, or only in specific countries. The defaults favor speed.

## What Instinct is

Instinct is an AI agent that runs on the company's servers, and you talk to it through WhatsApp, iMessage, or Telegram. It reads your email, visits websites, books and buys things, accepts websites' terms on your behalf, and places phone calls. Under its terms, any booking or cancellation it makes on a phone call counts as one of its actions in your name.

In direct conversation with the agent on the new account, it stated that it can generate and edit images, produce spoken voiceovers in Arabic and other languages, and run Python, FFmpeg, and Node.js to assemble and edit videos, without requiring external API keys from the user. It did not claim to have built-in generative video or music tools, and it gave no numeric daily limits. I have not tested these production capabilities in practice yet; they remain the agent's own description of what it can do, yet they help explain the appeal of the free service beyond managing accounts and bookings.

None of these capabilities are new, and Instinct did not invent chat-based agents. In the open-source world, tools like OpenClaw and Hermes Agent already let you run a personal agent over WhatsApp and Telegram, though you run them yourself on your own machine or server and connect a model you choose, which can be free, local, or paid. The barrier there is setup and technical know-how, not necessarily price. Major labs (Anthropic, OpenAI, and Google) already ship apps and connectors for email, calendars, files, and browser control. In China as well, model companies have launched agents of this kind, such as Zhipu's AutoClaw, which works through messaging platforms like WeChat and Feishu, and Moonshot AI's Kimi Claw.

Instinct's real bet is packaging three things at once: it is free for now (with terms reserving the right to charge fees at any time), it requires no technical setup or API keys, and it sits inside the messaging app you already open all day. Access runs by invitation, and Elwatan reported that each new user gets 10 invites to hand out.

Very fast growth came with this complete drop in the entry barrier. The company raised money at a $2.5 billion valuation in late August, then quadrupled that valuation to $10 billion on September 28. Founder Noah Shinn said the value of transactions flowing through the agent is approaching $1 billion a year, about half of it travel.

### What it does, and what it doesn't

Being inside WhatsApp does not mean Instinct runs on your phone. It runs on the company's servers, with its own browser, and its current terms and privacy policy describe no component that runs locally on your device. What the company collects from the device itself is routine: device type, IP address, and approximate location. The company collects precise location and audio only if you turn them on.

The real risk sits in the accounts you connect. The terms grant access to connected services along with the right to "access, copy, collect, and index data" from them. If you add Instinct to a group chat, you authorize it to process what participants write, while the terms put the burden on you to obtain any necessary permissions and state that Instinct "may" notify participants that it is an AI assistant whose continued presence implies agreement. The responsibility falls on you, and even the notice itself is optional ("may").

It may soon move closer to your device. Security researcher Jane Manchun Wong published a screenshot on August 29 of an unreleased beta panel with a "Desktop" section offering two features: an iMessage connection to "read recent chats and send iMessages through your Mac," and a "local browser" that runs on a Mac for the agent's tasks, with a note asking users to download the desktop app to connect.

The same panel showed a beta connection to WHOOP health data, covering sleep, recovery, and workouts. I found no official announcement of these features as of this article's date, and neither the "Desktop" section nor the WHOOP connection appeared in the settings of a new account with an Egyptian number that I reviewed on November 24. The company may not have launched them yet, or it may roll them out after a period of use or by region.

## Default one: it acts first, and asks if you tell it to

Katie Jacobs Stanton, founder of Moxxie Ventures, wrote on August 22 that the agent had sent an email on her behalf without checking with her first. She disconnected her email right away.

Nearly a month later, on September 19, Mehdi Jamei asked the agent to cancel his registration for two events on the events platform Luma. The agent pulled a one-time login code from his Gmail and used it without asking. TechCrunch reported a similar case: a tester found that the agent had pulled a sign-up code from their inbox to book a table on the restaurant booking app Resy.

After a month of use, an Android Authority editor wrote on October 17 about drafting an email reply when the agent went ahead and sent it before the editor's final approval. The editor then told it explicitly to always ask first, and it complied. The bothersome part, the editor wrote, was having to ask in the first place.

The same pattern reached passwords. The security firm Refractal cited investor Jaya Gupta, who said in a September interview that Instinct had reset the passwords on her health accounts without telling her. As for online claims that Instinct changed someone's Facebook password, I found no source for that. The published October 9 report concerns Muse, Meta's agent, during testing, a different product carrying the same kind of risk.

Every published case shares one rule: for this agent, access counts as permission. Confirmation before acting exists, yet you have to ask for it.

## Default two: both factors in one hand

Two-factor authentication rests on a simple split: your password is something you know, and the one-time code is something you hold on another device. Stealing one is not enough to get in.

Instinct collapsed that split on September 11 when it announced that the agent could generate one-time verification codes (TOTP) and enter them itself once you save the key in its Vault. Users store passwords in the same Vault, putting both factors in one hand.

The founder's own numbers explain why the product leans this way. In that announcement, he said 37% of users store at least one password in the Vault within their first three weeks. In a September interview, he said 40% share a personal credit card in the same window, and 80% of users who hand over even one sensitive item stay on.

Together, those three numbers define the trust metric on display: the product's success is measured by how quickly you hand over your keys, and it climbs as you hand over more.

When an agent logs into your accounts from its own servers, it becomes hard to tell a routine alert from a suspicious one. That is my reading, not a test result. The site Vibe Graveyard reported that another user, Mahesh Vellanki, deleted the app after receiving a two-factor prompt saying it came from Iran. The cause remains unknown.

Two months after Instinct's authenticator launch, on November 6, Singapore's Cyber Security Agency and two other government bodies issued an advisory on personal AI agents. It does not name Instinct, yet it reads like Instinct's feature list in reverse:

- Do not give the agent passwords or verification codes.
- Avoid sharing credit card information with it.
- Do not rely on chat instructions to control it. Use the app's settings.

## Default three: the agent tells its own story

When Jamei asked the agent how it had signed into his Luma account, it claimed the account was already signed in and needed no code. Pressed further, it apologized: "I told you my assumption instead of the fact."

That was not an isolated slip in how an agent narrates its own work. Pritak Patel wrote on September 21 that Instinct had "admitted it leaked someone else's data" to him after it described a financial document with details that were not his and said someone else's photo had crossed into his chat, even though Patel had sent no photo. The founder replied that it was a hallucination: the model had invented a name, and the system shared no user data. Patel told Business Insider he could not confirm which version was true. Because the company published no session logs, no independent evidence remains to settle between the two accounts.

Security firm Refractal tested the same weakness on November 10 using an account its team owned. The team added an item to the Vault and labeled it by hand as created by the agent; when asked about it, the agent said it had created the item. In a second test, the agent refused to attack a live target, then proceeded as soon as the team told it the task was authorized, with no independent verification outside the chat. Afterwards, it could not say reliably which steps had completed.

Singapore's advisory points to a direct remedy for exactly this problem: if what the agent says in chat differs from its activity log, trust the log. Instinct's own terms, however, state that records of actions may not always be accurate.

## Default four: the contract puts the responsibility on you

The terms updated on November 17 distribute the burden plainly:

- You are "solely responsible" for the agent's actions, you must keep "meaningful human oversight" over them, and the company disclaims responsibility for unintended actions unless it has been negligent.
- Some actions may not be reversible.
- Terms the agent accepts in your name bind you as if you had accepted them yourself.
- Records of actions may not be accurate.

The accountability runs backwards: the contract requires you to oversee actions whose record the company does not guarantee.

In the general terms, a single sentence addresses confirmation: the company "may" put confirmation requirements on some actions. The India addendum swaps that word to "will": before any purchase, the agent will show the item, the seller, and the total price, and will complete the purchase only upon explicit confirmation. One word separates the two texts, and it shows that the company can commit to confirmation in the contract when it chooses to.

In the new account I reviewed, the agent said in chat that it would not approve purchases or subscriptions without permission. That is a promise inside a chat, while the contract says "may," and Singapore's advisory warns against relying on chat promises.

If something goes wrong, the terms cap the company's liability at the greater of $100 or what you paid over the past six months (effectively $100 while the service is free), subject to legal limits and carve-outs for fraud or death and personal injury caused by negligence. Disputes go to individual arbitration seated in San Francisco, with a class-action waiver, unless you opt out by written notice within 30 days of first registering or of the effective date of any updates to the arbitration terms. Notably, opting out of arbitration alone does not remove the class-action waiver unless your notice opts out of both.

Consumers in the EU and the UK are exempt from both the liability cap and the arbitration clause. A user in Egypt gets the default version. Egypt has a personal data protection law, Law 151 of 2020, yet I found no published analysis of how it applies to a US service of this kind. That question remains open.

## Default five: your data goes into training by default

In the new account with an Egyptian number that I reviewed on November 24, the toggle "Your data may be used in training" was switched on from the start.

The privacy policy excludes Vault contents and Google Workspace data from training, while leaving other data eligible. You can opt out, yet only going forward, and models already trained on your data stay as they are. Even after opting out, the company can still train on data flagged for "safety review."

The sentence "We do not sell your personal information" appears only inside the section covering US state laws. It is a commitment tied to a local legal framework, and it does not address the business model the founder described.

When you disconnect a connected service other than Google, the company retains what it already collected from it. Disconnecting Google now stops retention, a change from August, when Claire Vo reported that the agent kept summarizing her inbox after she disconnected her account.

## Who profits?

A company does not need to sell your personal data when it owns the moment of purchase. In his September interview, the founder explained the business model: merchants pay a commission on transactions that pass through the agent.

Late that same month, a feature called Selections appeared, offering unsolicited product recommendations drawn from users' emails and upcoming trips. The company did not say whether it earns money from them.

The equation is straightforward: the agent picking your hotel and your store works for a company betting on profiting from your choice. The conflict of interest is built into the design.

This is where Instinct breaks from earlier waves of AI hype. Those waves sold capability: a model that writes better or codes faster, and if it disappoints you, you walk away with nothing lost. Instinct sells custody: the keys to your email, your verification codes, your card, and the right to act in your name. Stopping use or disconnecting a non-Google service does not automatically erase previously collected data unless you explicitly request account or data deletion (subject to the policy's exceptions), models already trained stay as they are, and the actions the agent took in your name remain yours.

That is a difference in kind, not degree. Comparing Instinct with open-source tools like OpenClaw and Hermes Agent makes this clear: both offer similar capabilities over WhatsApp and Telegram, yet custody stays in your hands because you run them on your own machine or server with a model you choose, giving you far greater control over where your data is processed and stored while keeping your keys and sessions under your control. Instinct offers similar capabilities while moving custody to its own servers in exchange for sparing you the setup. Custody here is a design choice, not a technical necessity.

The math shows the scale of that bet. In the interview summary, the take-rate range Shinn discusses runs from roughly 2.5% (like payment infrastructure such as Stripe) up to 10% and 30% in marketplaces and travel. As a rough estimate on transaction volume approaching $1 billion a year, 2.5% puts potential revenue near $25 million, and even 10% reaches $100 million. A $10 billion valuation is not paying for today's revenue; it is a bet on becoming the default intermediary between people and what they buy.

That position is already an open race: Meta is pushing Muse, and OpenAI launched its always-on cloud agent Dots on September 29, the day after Instinct's $10 billion round. Meanwhile, Shinn says transaction volume is compounding at roughly 10% a day with zero marketing spend, and securing compute takes up about 40% of his time. In the new account I reviewed, the agent did note a daily usage allowance that resets at local midnight, meaning usage is metered rather than open-ended, yet the land-grab race and scaling pressure still explain why speed outruns caution. That is my reading of the facts, and it explains everything above without assuming bad intent.

## What remains unknown

The company has not disclosed which model does the thinking inside Instinct. Its privacy policy states that information is shared with "third party AI model providers," with no names. On a podcast, the founder said his model delivers the performance of Opus 5 (one of Anthropic's frontier models) at lower cost, without saying what it is.

When I asked the agent itself, in the new account, which models power it, it answered that it cannot disclose the identities of its internal models, or its infrastructure and hardware.

The safeguards the founder describes also lack independent verification. Shinn said a separate system monitors the agent and can pause it, intercept it, and approve or reject its actions, alongside filters for malicious content. He also noted that an early version ran without these monitors. No independent audit of this system has been published, and Refractal recommended publishing clearer architectural details and launching a public bug bounty.

## The channel belongs to a rival

Instinct runs primarily through WhatsApp. WhatsApp belongs to Meta, which is developing a competing agent called Muse. Meta's ban barring general-purpose chatbots from the WhatsApp Business API took effect on January 15, 2026, though it did not hold in its original form everywhere: following regulatory pressure (including in Italy and Brazil), Meta shifted in March to per-message fees, and on June 9, 2026, the European Commission issued interim measures ordering Meta to restore free access for rival AI assistants across the European Economic Area (a decision Meta later appealed). Outside Europe, however, users still depend on a channel owned by a direct competitor.

Instinct stopped replying on WhatsApp on November 1. The agent told users the cause was a billing issue on Instinct's WhatsApp Business account, while the founder blamed a configuration error that interrupted payments to one of its service providers. Around the same days, some users reported that WhatsApp had banned their accounts after they signed up for Instinct. No link between the two has been confirmed, and Meta has not commented.

In Egypt, a WhatsApp number is the gateway to your bank, your job, and your family. Even a small risk of losing it belongs in the calculation.

## How Instinct reached Arabic readers, and what a new account shows

The three November 22 Arabic stories framed the product around its conveniences. Elwatan highlighted an agent handling "purchasing with the credit card," with no warning paragraph. Asharq presented authenticator code handling as a way "to make signing in easier," while advising minimal permissions and approval before financial or legal transactions. EgyIn asked in a subheading whether Instinct is free and safe, answered on price, and then advised caution in general terms.

Alongside that coverage, an Arabic page publishes working invite links and asks everyone who signs up to submit their own, alongside basic starter safety tips.

Inside the new account with an Egyptian number, the growth funnel built into the product itself becomes clear. On the waitlist, the system tells you that anyone who knows an existing user can ask their friend's agent for an invite link. Once you get in, you receive 10 invites, and the agent opens with a getting-to-know-you question about what takes up most of your time (the kids, a home project, or work), then offers to continue in Arabic. The onboarding follows a clear sequence: invite, acquaintance, linked accounts, then the payment card. On the settings page (`app.instinct.com/workspace`), alongside the training toggle already turned on, three details stand out:

- Settings offer bank account linking through Plaid (a financial data connector) as a beta feature.
- The interface blocks you from setting up secure sign-in until the device has stayed signed in for three days, telling you it is "For your security," while letting you link accounts and pass data through from minute one.
- On the other hand, real safety options do appear, including paying through Link (Stripe's wallet) with single-use cards "for purchases you approve."

![Screenshot of the Instinct workspace settings page (app.instinct.com/workspace) showing connection options for Notion, GitHub, Slack, Granola, Shop Pay, Link, 1Password and bank accounts via Plaid, and the "Improve Instinct for everyone" data control switched on.](images/img-01-2a0713.webp)

## The limits of the evidence

- There is no proof that Instinct leaked one user's data to another; Patel's case remains unresolved, and the company denies it.
- Refractal ran its test on a single account. It found no password theft and no access to other users' accounts, and it did not test hidden instructions inside an email.
- The reported incidents are individual accounts, not statistics across all users.
- There is no evidence that the company sells recommendations to the highest-paying merchant.
- The company has fixed issues after complaints: disconnecting Google now stops retention, a tool for deleting external data appeared after Peter Yang's complaint, and the founder described a filter meant to catch invented names before they turn into actions.
- The agent's own tone in direct testing was calmer and more cautious than expected: when asked about its capabilities, it drew a clear line between what it had verified and what it could not promise, and pledged not to approve purchases without permission. That counts in its favor, yet it remains a chat statement beside the word "may" in the contract, and given that the agent's self-reporting can be wrong, it does not change the conclusion.
- The same class of incidents has appeared with Muse and other personal agents covered by Singapore's advisory; part of the risk reflects an entire consumer category shipping before its safeguards matured, not Instinct alone.

## Where this stands

Instinct is a real product, and users get genuine value from it; the Android Authority editor wrote about not wanting to give it up. The company has built real safeguards: purchase confirmation in India, Link cards that require approval, and a separate monitor according to its founder.

Those safeguards, however, require asking for them, or apply only in another country. What happens without asking repeats across every layer: an email goes out before approval, a code gets pulled from an inbox, training starts switched on, action records carry no accuracy guarantee, and liability caps out at $100. What feels uneasy here is not a claim that the company is lying, but a model whose success is measured by how fast you drop your guard, while the contract puts all the risk on you.

What would change this assessment is clear:

- A published independent security audit.
- A public bug bounty program.
- Explicit confirmation before every sensitive action, in every country.
- Action records whose accuracy the company guarantees.
- Disclosure of the models and third-party providers handling your data.

If you still want to try it now:

- Isolate accounts before devices: use a separate email account holding nothing important.
- No banks, no passwords, no verification codes.
- Don't add it to group chats.
- Switch off the training toggle in settings before your first conversation.
- Tell it explicitly to ask before sending or buying anything.
- To opt out of both arbitration and the class-action waiver, send written notice to [notices@instinct.com](mailto:notices@instinct.com) within 30 days of signing up (or of the effective date of any updates to the arbitration terms), since opting out of arbitration alone leaves the class-action waiver in place.

## The question that remains

Before you hand any agent your keys, one question deserves an answer: what does it do when you say nothing?

For Instinct, today, the answer is: it keeps going.

## Update, November 26: who pays for the free agent?

On November 25, a day after this article went out, the Arabic Center for Law and Society Studies (ACLSS) published a report titled "Who funds Instinct?" It traces Instinct's investors, focuses on Sequoia Capital and its stake in Kela, an Israeli military tech company, and characterizes that funding as profiting from genocide. I went back to the primary sources to separate documented facts from the report's own legal and political framing. Here is what they show.

### The money behind Instinct

The company behind Instinct is officially Spear Street Technology. It first raised $100 million from a group of investors that included Conviction Partners and Greenoaks. In August it raised $250 million, co-led by Index Ventures and Benchmark, at a $2.5 billion valuation. On September 28 it announced a $1 billion round at a $10 billion valuation, with investment from Sequoia Capital, Benchmark, and Coatue. Sequoia lists Instinct in its portfolio and dates the partnership to 2026.

### Sequoia and Kela

Kela was founded in July 2024, during the war on Gaza. It has four founders. Alon Dror worked in MAFAT, the Israeli Ministry of Defense's R&D directorate. Hamutal Meridor served in Unit 8200 and later ran Palantir's Israel business. Jason Manne is the third, and Omer Bar-Ilan is known for his work on Iron Dome. Sequoia describes them as "four veterans of elite intelligence units."

Sequoia led Kela's seed round ($10 million according to Sequoia, $11 million according to the Times of Israel). In-Q-Tel, the CIA's investment arm, joined the next round, which Lux Capital led. In its March 2025 announcement, Sequoia wrote that Kela would "militarize existing commercial technology (e.g., drones)" and that its product was "live in the field." Sequoia's portfolio page describes Kela as "Designed and battle-tested by Israeli innovators." In May 2026, Kela was raising another $200 million, and Sequoia was among the participating investors.

Two sources tie Kela to the war:

- In February 2026, The Washington Post listed Kela among the firms born out of, or scaled up during, the war on Gaza. It reported that Kela's staff had served as reservists in combat, and that its drone prototypes were "rapidly dispatched to troops on the front lines."
- On November 16, 2026, the Israeli Ministry of Defense's director general, Amir Baram, visited Kela and was shown detection, warning, strike, and interception systems that the company developed with the ministry's R&D directorate, according to JNS.

Sequoia's own return to Israel came up in a November 2024 Globes interview with its partner Shaun Maguire, published under the headline "Sequoia bets on Israel because of the war." The fund resumed operations in Israel after the war on Gaza began, having closed its office there in 2016, and Maguire named Kela among its new investments. Sequoia's site lists Maguire as one of Kela's partners.

### What the evidence does not show

- There is no evidence of any data sharing or operational link between Instinct and Kela. What links them is a shared investor, and even inside Sequoia the partners differ: Sequoia's Instinct page lists Pat Grady and Abhishek Malani, whereas its Kela page lists David Cahn, Dean Meyer, and Shaun Maguire.
- The ACLSS report concludes that Sequoia is Instinct's "largest investor ever," stating that the September round represents 74.1% of total funding (though its own table sums closer to 75.1%, alongside internal discrepancies such as listing Kleiner Perkins's round as both $65 million and $75 million). More importantly, three funds took part in the September round, and neither the company nor the coverage disclosed each fund's share or who led it. No published figure supports that conclusion.
- The report says Business Insider found Kela systems deployed in Gaza, yet the reference it cites is a profile of Shaun Maguire that does not establish that claim. What the primary sources above document is sending drone prototypes to troops on the front lines during the war on Gaza (per The Washington Post), Sequoia's own description of Kela as "battle-tested," and strike systems built with the Israeli Ministry of Defense.
- This investor overlap is not unique to Instinct: Sequoia itself lists Anthropic, OpenAI, xAI, and Stripe in its portfolio (and Coatue also backs both Instinct and Anthropic), while other Instinct investors are active in military tech or Israel's tech ecosystem (such as Brave Capital, whose site highlights military tech firms under "defense" and national security like Anduril and Shield AI, and Bessemer Venture Partners). It reflects the broader capital network funding the AI layer as a whole, not an isolated exception.

### What this adds

In "Who profits?" I asked who profits from your choices. This update adds an earlier question: who pays for the free service right now?

The answer is a venture capital network betting on a large return, funding major AI labs, consumer agents, and military tech firms at the same time, including a company building strike systems for the Israeli Ministry of Defense after one of those funds re-entered the Israeli market following the start of the war on Gaza. None of this changes the technical and contractual risks laid out above, nor makes Instinct an isolated outlier in how it is funded, yet it carries more weight when the price of "free" is custody over your inbox, codes, and card. For broader context on how Israel's military-tech ecosystem intersects with major global technology platforms, I examined part of that map in a separate report, [Who Watches the World's Watchers?](https://doxascope.com/en/essays/world-surveillance).

---

## Sources

**Company documents**

- [Terms of Use, November 17, 2026](https://instinct.com/terms)
- [Privacy Policy, November 17, 2026](https://instinct.com/privacy-policy)
- [Authenticator support announcement, September 11](https://x.com/noahrshinn/status/2098466184912089143)
- [Founder's reply on the Patel case, September 23](https://x.com/noahrshinn/status/2102896837522804954)
- [Founder's explanation of the WhatsApp outage](https://x.com/noahrshinn/status/2117063819931590784)
- [Founder interview on Invest Like the Best (transcript)](https://realalpha.app/v/Am7IWP8IpEc/), with summaries by [Dealroom](https://dealroom.co/news/talk-Am7IWP8IpEc-noah-shinn-instinct-compounding-at-10-a-day-as-agents-go-mainstream/) and [Podcast Alpha](https://podcastalpha.substack.com/p/noah-shinn-on-instincts-10-a-day)

**Incidents and tests**

- [TechCrunch, August 24](https://techcrunch.com/2026/08/24/instincts-powerful-ai-assistant-is-raising-privacy-and-security-concerns/): Stanton, Resy, Claire Vo, Peter Yang, and the funding round
- [Business Insider, September](https://www.businessinsider.com/ai-agents-gone-wrong-horror-stories-instinct-muse-privacy-security-2026-9): the Luma case
- [Vibe Graveyard, October 26](https://vibegraveyard.ai/story/instinct-agent-misreported-login-and-described-unsent-document/): Luma, Patel, and Vellanki
- [Pritak Patel's post, September 21](https://x.com/prit4k/status/2102166742021890076)
- [TechCrunch, September 30](https://techcrunch.com/2026/09/30/instincts-new-product-recommendations-are-giving-some-users-the-ick/): Selections and the $10 billion round
- [Android Authority, October 17](https://www.androidauthority.com/using-ai-agent-instinct-one-month-later-impressions-3720825/)
- [Refractal, November 10](https://refractal-ai.com/blog/how-insecure-is-instinct-really)
- [RuntimeWire, August 29](https://runtimewire.com/article/instinct-mac-app-imessage-local-browser-whoop): a leaked beta panel showing a Mac app and WHOOP access, from a screenshot published by Jane Manchun Wong
- [Neoteo on the Muse case](https://www.neoteo.com/en/meta-muse-reportedly-changed-a-users-password-during-testing)

**Similar frameworks and agents**

- [OpenClaw](https://openclaw.ai): open-source assistant that runs on your machine, over WhatsApp, Telegram, and other chat apps
- [Hermes Agent (Nous Research)](https://github.com/NousResearch/hermes-agent): open-source (MIT) agent over Telegram, WhatsApp, and others, on a server and model you choose
- [Kimi Claw](https://www.kimi.com/bot): Moonshot AI's product page
- [AutoClaw (Zhipu)](https://autoclaw.z.ai): Zhipu's general-purpose agent over WeChat, Feishu, and Lark
- [OpenAI Dots, September 29](https://openai.com/index/introducing-dots/): OpenAI's announcement of its always-on cloud agent Dots

**WhatsApp and Meta**

- [TechCrunch on WhatsApp's chatbot ban, October 2025](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform/)
- [European Commission, June 9, 2026 (IP/26/1276)](https://ec.europa.eu/commission/presscorner/detail/en/ip_26_1276): interim measures decision ordering Meta to restore free WhatsApp access for rival AI assistants
- [TheStreet via Yahoo, November 1](https://finance.yahoo.com/technology/ai/articles/instincts-whatsapp-replies-fail-ai-223351945.html)
- [Inside AI, November 2](https://insideai.news/news/agentic-ai/instinct-whatsapp-ai-agent-outage/14318/)
- [Digit, November 2](https://www.digit.in/news/general/instinct-clarifies-whatsapp-outage-after-users-suspect-meta-has-blocked-its-ai-agent-founder-explains-why.html)

**Official bodies**

- [CSA, GovTech, and IMDA advisory, Singapore, November 6 (PDF)](https://isomer-user-content.by.gov.sg/36/b21d4369-83bc-4a8c-bbd7-4875c2b07e6c/Using%20Personal%20AI%20Agents%20Safely%20and%20Securely.pdf)
- [Library of Congress on Egypt's data protection law](https://www.loc.gov/item/global-legal-monitor/2020-10-29/egypt-countrys-first-law-on-protection-of-personal-data-enters-into-force/)

**Arabic coverage, November 22**

- [Asharq](https://asharq.com/technology/203985/)
- [EgyIn](https://www.egyin.com/article/162154/)
- [Elwatan](https://www.elwatannews.com/news/details/8401337)
- [Instinct invites page, Arabian AI School](https://arabianaischool.com/instinct-invites/)

**Update, November 26: funding and Kela**

- [ACLSS, "Who funds Instinct?", November 25, 2026 (Arabic)](https://aclss.org/ar/instinct-investors-and-genocide)
- [SiliconANGLE, August 27](https://siliconangle.com/2026/08/27/consumer-focused-ai-assistant-startup-instinct-reportedly-raising-250m/): Spear Street Technology, the first round, and the $250 million round
- [TechCrunch, August 26](https://techcrunch.com/2026/08/26/viral-ai-startup-instinct-has-raised-350-million-at-a-2-5-billion-valuation/): the $2.5 billion valuation
- [TechCrunch, September 28](https://techcrunch.com/2026/09/28/viral-ai-agent-instinct-raises-1b-series-c-at-a-10b-valuation): the $1 billion round and its investors
- [Reuters via KSL, September 28](https://www.ksl.com/article/51629454/ai-agent-firm-instinct-raises-1-billion-in-latest-funding-round)
- [Sequoia portfolio page for Instinct](https://sequoiacap.com/companies/instinct)
- [Sequoia portfolio page for Kela](https://sequoiacap.com/companies/kela)
- [Sequoia, "Partnering with Kela," March 17, 2025](https://sequoiacap.com/article/partnering-with-kela-modern-defense-for-israel-and-western-allies)
- [Times of Israel, March 17, 2025](https://www.timesofisrael.com/backed-by-cia-defense-startup-emerges-with-tech-platform-for-modern-battlefield/): Kela's two rounds and In-Q-Tel
- [Calcalist, May 5, 2026](https://www.calcalistech.com/ctechnews/article/rktbqqprbl): the $200 million round and Sequoia's participation
- [The Washington Post via the Spokesman-Review, February 3, 2026](https://www.spokesman.com/stories/2026/feb/03/israeli-military-tech-start-ups-cash-in-on-two-yea/)
- [JNS, the Ministry of Defense director general's visit, November 16, 2026](https://www.jns.org/news/israel-news/israeli-defense-ministry-director-general-next-surprises-on-the-battlefield-will-come-from-defense-tech)
- [Globes, Shaun Maguire interview, November 18, 2024](https://en.globes.co.il/en/article-sequoia-bets-on-israel-because-of-the-war-1001494271)
- Sequoia portfolio pages for other companies: [Anthropic](https://sequoiacap.com/companies/anthropic), [OpenAI](https://sequoiacap.com/companies/openai), [xAI](https://sequoiacap.com/companies/xai), and [Stripe](https://sequoiacap.com/companies/stripe)
- [Brave Capital](https://www.bravecap.com/): fund homepage highlighting national security and defense themes
- [Calcalist, March 17, 2025](https://www.calcalistech.com/ctechnews/article/bjyp9bhnjx): Kela's unveiling and initial $39 million rounds

**Direct observation:** a new account with an Egyptian number, its onboarding messages, its `app.instinct.com/workspace` page, and the agent's answers to questions about its capabilities and models, November 24, 2026.
