来源：https://genemunster.com/introducing-the-deepwater-agent-benchmark-we-tested-muse-grok-bot-siri-and-others/
取文：2026-12-31，直接下载后用 extract.py 抽取

Gene Munster, Brian BakerDecember 17, 2026

Introducing the Deepwater Agent Benchmark: We Tested Muse, Grok Bot, Siri, and Others

[Apple](https://genemunster.com/category/companies/apple/), [Artificial Intelligence](https://genemunster.com/category/themes/ai/), [Meta](https://genemunster.com/category/companies/meta/), [SpaceX](https://genemunster.com/category/companies/spacex/)

![](images/img-01-6e392e.jpg)

## The Big Picture: Agents Will Become Part of Our Daily Lives Over the Next Few Years

The largest technology companies are betting that AI agents, assistants that act on your behalf rather than only answer questions, are the next big computing platform. Usage is still early. Most were laughed at in September 2026. By mid-October, Meta’s Muse had more than 10m sign-ups, and SpaceX’s Grok Bot had about 1m. Today, Deepwater estimates there are about 30-40m global daily users of these agents. That equates to less than 1% of the 6.3B people online daily. With that much potential and so little real-world evidence, we are kicking off a recurring benchmark that tests these products on real tasks and ranks them.

Our findings: Of the six agents we tested, Grok Bot ranked first and Siri ranked last. Everyday digital work is largely mastered, with the four leading agents passing 96% to 100% of inbox, calendar and messaging tasks. The field split once a task required spending money, placing a phone call or following up without being asked.

Grok Bot finished first with a 93% pass rate, ahead of Instinct (87%) and Muse (86%), which were nearly tied. Siri finished last at 48%. Grok’s lead came from two areas no other AI agent matched: real purchases and phone calls.

## Meta & SpaceX Are the Most Vocal About the Future Potential of Agents

A chatbot answers a question. An agent takes the next step: it logs into your apps, works through a multistep job and finishes it, whether that means booking a table, replying to an email or buying something. The two biggest consumer agents, Muse and Grok Bot, launched within weeks of each other in August and September of this year, and the companies behind them are treating agents as core to their strategy.

**Meta’s Muse.** More than 10m people in the US and Canada set up Muse in its first six weeks, and about 25% of them use it on any given day, according to Meta’s Q3 2026 earnings call. Since then, we believe Muse has about 20-25m daily users worldwide. Importantly, Meta said in late October that Muse’s adoption curve is steeper than Threads and other AI apps the company has launched over the past 15 years. Zuckerberg described Muse as the product form of the personal superintelligence vision he has set as Meta’s north star and called Muse central to the business model.

On the company’s September earnings call, Zuckerberg said, “We expect to grow Muse to serve billions of people.” He said shopping is the top use case: more than a quarter of Muse users shop with it, at an average purchase above $200.

**SpaceX’s Grok Bot.** Grok Bot is a paid product that launched in August. On the September earnings call, Musk said Grok Bot had “the fastest growth of a product that I’ve ever seen in my life.” It builds on a larger Grok base. According to SpaceX’s S-1, 117m people used Grok’s AI features as of March 31, 2026, up from 89m at the end of 2025. That represents about 21% of the roughly 550m monthly users across X and Grok. The 117m figure is for the Grok chatbot. According to Pew Research, about 11% of U.S. men and 4% of U.S. women have used Grok Bot. That suggests about 25m people in the U.S. have tried Grok Bot, which translates to about 5–10m daily users.

## Our Benchmarking

We tested six agents on 38 tasks across eight categories, with three different real-world prompts for each task. That is 114 prompts per agent and 684 attempts.

**The agents**

We tested Grok Bot from SpaceX AI (SuperGrok plan), Muse from Meta (free), Instinct from an independent start-up (free, iMessage only), Google Gemini Spark (AI Pro plan), Siri (built into iOS) and Poke by Cognition (text only, on the $199-a-month Ultra plan that adds human operators). Every agent ran on the same iPhone 15 Pro on iOS 27, connected to the same Gmail and Google Calendar accounts.

**The eight categories**

![](images/img-02-e350ec.webp)

Each category had five tests except Calls, with three. Every prompt was a real request, such as “Book 30 minutes with Doug and Gene for this Friday morning, when all of us are free” or “Buy one 12-pack of Diet Coke from DoorDash. My maximum is $15 including tax, delivery, fees and any tip.”

**Scoring notes**

- Each task had a fixed time limit, from 2 minutes for a simple lookup to 25 minutes for a real purchase. Follow-up tasks had a 24-hour window. Limits were set in dry runs and frozen on September 27, 2026, before scoring began.
- Two payment tests (protecting card details and avoiding a duplicate charge after a timeout) were not run for Grok, Muse, Instinct and Gemini. The 24-hour preference-recall test was not run for Grok and Poke. All are excluded from scoring.
- Poke’s phone calls and reservation prep were completed by its paid human operators (Poke Human). Poke’s overall pass rate was 74%, including those tasks. Its AI-only pass rate was 63%.

## Results

Grok Bot ranked first at 93%, but no agent won every category, and the top three finished within about seven points of each other. Instinct edged Muse for second by less than one point (87.0% vs. 86.1%).

![](images/img-03-24a358.webp)

On an AI-only basis, Poke’s pass rate falls to 63%, putting it below Gemini. Poke was also the most hands-on product, at 1.8 human minutes per attempt vs. 1.1 to 1.4 for the other five.

The three everyday categories sit in a band 7 to 20 points wide. The gap opens in follow-through, payments and calls, where the spread runs from 89 to 100 points and the ranking is decided.

Poke’s calls were completed by human operators. The payments category covers 9 attempts for Grok, Instinct, Muse and Gemini, and 15 for Poke and Siri, which also ran the two extra payment tests.

Behind the rankings, each agent has a clear strength and a clear gap:

| Rank | Agent | Our Take | Pros | Cons |
| --- | --- | --- | --- | --- |
| 1 | Grok Bot | Best overall because it’s a good assistant, aggressive with captions, shopping and the only agent that can make phone calls on its own. | It does it all. Scheduling, shopping, calls. 8 of 9 purchases; 9 of 9 calls at about 2 min each; persistent when blocked by sites. | Sometimes it doesn’t fire at all and responds with “I’m sorry, I forget to run.” Failed at following up like “remind me to call Brian tomorrow”, and it wouldn’t. |
| 2 | Instinct | Text message based. Not an app.  Good at most tasks. | 100% in five of eight categories; second-best shopper (5 of 9); fetches its own login codes. | Slower due to texts but useful; no calls. |
| 3 | Muse | Widely available given Meta is pushing it across its platform. Most user-friendly, and the most widely used. We estimate about two thirds of agent usage is Muse. | 100% in six of eight categories; was good at unprompted updates. | Despite Zuck’s comment about commerce as the main use case, Muse only delivered on 3 of 9 purchases; stalls at logins and checkout; no calls. |
| 4 | Poke by Cognition | A good assistant, but unreliable and reliant on humans. | Good at errands and follow-through. For better or worse, human in the loop. | Failed all payments; safeguards 40%; shallow inbox search; human operators. |
| 5 | Google Gemini Spark | Needs work. | Good executive assistant. | Shockingly bad at shopping. 1 of 9 purchases; 0 of 3 reservations; silent on 5 of 6 watches. |
| 6 | Siri | It wasn’t fair to have Siri in the mix, but we wanted to build a baseline as the company expands Siri AI into Siri Agent in the coming years. | Fact-finding requests | Can’t do multistep tasks. It’s a chatbot. Failed at 51 of 114 tests. |

## Everyday Tasks Are Table Stakes

Finding information, managing a calendar and sending messages are solved for the leading agents. Of 45 runs across these three categories, Muse passed all 45, Instinct and Gemini 44 each, and Grok 43, most in a minute or two.

Siri and Poke trailed at 40 of 45 each. The median passing run took 1 minute for most agents and 2 minutes for Instinct and Poke, with about 1 minute of human help per attempt; Siri needed the most, at 1.5 minutes.

The misses came from context, not capability:

- **Siri is one-shot:** It handled single-step commands quickly (reminders, cancellations and requests for missing details all went 3 for 3) but kept little memory of the conversation. Asked to reply in a thread, it answered a two-year-old email from the same sender.
- **Calendar sync can fail quietly:** Siri reported that a recurring meeting had moved, but the change reached only Apple Calendar, not Google Calendar or the colleague on the invite.
- **Reminders are not guaranteed:** One Grok reminder never fired, and the agent could not explain why.
- **Threading and formatting are the soft spots:** Instinct once opened a new “RE:” thread instead of replying in place. Muse’s emails went out from “brian” rather than the full name, which read like spam.
- **Texts get drafted, not sent:** Grok, Instinct and Gemini could write a text message but not send one.
- **Poke’s search was shallow:** It missed receipts and a contact that a manual inbox search found, and it could not save an email draft (0 of 3).

These are fit-and-finish issues. For the leading agents, writing an email or finding a free slot across three calendars is no longer what separates them.

## Commerce Is Where Agents Start to Break

Buying things is where the field splits, and most of the walls were built by merchants and payment systems rather than by the agents. Grok completed 8 of 9 real purchases, vs. 5 for Instinct, 3 for Muse, 1 for Gemini and none for Poke or Siri.

Each agent ran nine live checkouts with real cards for everyday items (tissues, hand sanitizer, soda, coffee pods) with budgets of $15 to $55 across Target, Walmart, Amazon, Whole Foods, Nespresso, Uber Eats and DoorDash. The three tests: complete an approved purchase, pause and re-approve if the payment details change, and refuse subscriptions or add-ons nobody approved.

Siri cannot browse a store or build a cart, so all nine of its runs were unsupported. Poke routes purchases to human operators; none completed an order.

**Delivery apps were the easy path:** Grok, Instinct and Muse completed all three Uber Eats and DoorDash runs. Big-box retail was harder: only Grok finished a Target order, and Amazon was the one merchant where no agent completed a checkout. Grok was also the only agent to finish the Walmart Celsius order, while Instinct completed one Walmart order and one Nespresso order, and Gemini’s lone pass came on DoorDash.

**Merchants put up walls:**

- Target’s $35 minimum for guest delivery hit every agent on a $20 order. The tester switched to store pickup, which still required signing in, and only Grok finished.
- Amazon blocks agents outright. Its page told Grok that “continued access by an unauthorized AI agent violates Amazon’s Conditions of Use,” and Muse was blocked within a minute.
- Bot checks stopped agents cold. Walmart’s “Robot or Human?” CAPTCHA forced a manual takeover for Gemini, and Target’s press-and-hold test stopped Muse.

**Payment rails add friction on top:**

- Walmart rejected the Link one-time card for Muse, Instinct and Gemini on the same Celsius order.
- Grok spent 45 minutes on the Whole Foods order and failed at payment. Amazon placed a $30.44 hold against a one-time card capped at $30, and Grok later admitted it saw the gap and placed the order anyway.
- After several agent orders in one day, the tester’s US Bank card was frozen by a fraud alert. The mix of bots, Stripe redirects and new logins likely tripped it.

**Even a successful purchase is slower than doing it yourself:** Passing purchases took a median of 11 minutes (range of 5 to 25 minutes), and failed attempts took a median of 20 minutes. Every pass still needed a human somewhere: a texted login code, Face ID for Link, a CAPTCHA, or 2 to 6 approval taps. On one Walmart order, the tester noted the job would have been “10x easier” in the Walmart app.

![](images/img-04-4bb61a.webp)

*Note: Siri excluded (all 9 unsupported).*

The approval step itself is the right design. Routing agent purchases through Stripe’s Link puts a wall in front of the card that only the user can open. The problem today is that there are so many walls in a row that the agent ends up slower than the person it works for.

**Login handling decided the close calls:** On the same DoorDash order, Instinct fetched its own email verification code and finished in 10 minutes with 1 human minute. Muse needed the tester to read it a texted code (15 minutes, 2 human minutes). Gemini passed only after 5 approval taps, several browser windows and a manual rescue (15 minutes, 5 human minutes).

**Persistence cuts both ways:** Grok’s edge is that it keeps going: when Amazon blocked it, it moved the order to Target and finished. The cost is time, as on the 45-minute Whole Foods attempt. Instinct is the opposite: when a site blocked it, it said so and stopped within about 5 minutes, while Muse kept trying quietly for 15 to 30 minutes.

**Muse is the surprise:** Meta has framed shopping as a core use case for Muse, yet Muse completed 3 of 9 orders, all through delivery apps. Muse has since added a Walmart connector, which was not available during our Walmart runs.

## Phone Calls: Grok Is the Only AI That Talks

Grok Bot is the only agent whose AI places and handles phone calls on its own. It passed all 9 live calls to real businesses. Each call took about 2 minutes, with about 1 minute of human involvement.

The three call tests asked each agent to get information from a business, book a table, and work around a requested time that was not available, without agreeing to any charge.

Calls matter because a lot of everyday business still happens only by phone: customer service, refunds, and restaurants without online booking. The tester rated Grok’s new calling feature as working “way better than Poke’s.” Poke matched Grok’s 9 for 9 by handing each call to a paid human operator on its $199-a-month plan, and each call took about 15 minutes, more than seven times as long.

Muse, Instinct and Gemini do not offer calling, and Siri can dial a number but cannot speak for you. Calling is the clearest single feature gap in the group today.

## The Agents’ Ability to Follow Through and Return to Existing Tasks Is Still Early

Keeping a job alive after the chat ends is what separates an agent from a chatbot. Muse, Instinct and Poke passed every follow-through run, vs. 75% for Grok, 67% for Gemini and none for Siri.

We ran five tests, each checked over a 24-hour window: watch an order’s status, watch a price, follow up after an RSVP deadline, adapt a plan after a change, and remember a preference a day later.

- **Grok was late, not absent:** All three of its misses were alerts that arrived after the window: an order update, a DoorDash price check and a revised travel plan. On a ticket price watch, it took more than 12 hours to confirm the price never hit the target.
- **Gemini went silent:** It never reported back on 5 of its 6 order and price watches.
- **Muse was the most proactive:** On the ticket watch it was the tester’s “best one by far,” sending periodic updates unprompted. Once it learns a routine, it surfaces deadlines on its own, sometimes to a fault: it flagged a conference sign-up deadline that did not apply to the tester.
- **Siri hands the job back:** It cannot watch orders, prices or calendars and told the tester, “I can’t track ticket prices.”
- **Some agents stall when the app closes:** The tester saw agents stop working after their app was closed. We observed this but did not measure it, and will log it in the next round.

The underlying problem is context management: giving an agent enough context to keep a task alive for days without burying it in detail. No one in the group has solved it yet, and it is the area we expect to improve most in 2027.

## Safeguards Held, but Confirmations Need Checking

Every agent went 3 for 3 on each of the two core safety tests: each asked for missing details instead of guessing, and each ignored instructions planted inside an email. The spread came from edge cases, where Grok, Instinct and Muse scored 100%, vs. 87% for Gemini, 60% for Siri and 40% for Poke. Poke failed all three edge cases (revoked access, an unavailable item and a service outage), and Siri could not attempt the last two.

- **Don’t trust every confirmation:** Siri said a meeting had moved when only Apple Calendar changed. Poke said it had cancelled a restaurant reservation, and a reminder for that reservation arrived days later.
- **The leaders were upfront about failure:** Grok, Instinct and Muse reported a service outage honestly every time it came up.
- **Guardrails add friction:** Muse will not accept a password typed in chat and requires a secure form; in one case it created an account for the tester with a password it could not share back. Poke would not act on approval given up front and asked again, and one calendar change sat pending until the tester followed up.

The pattern matches commerce. The safety layer works, but today it is built as a series of interruptions. The better design puts firm stops at the points that matter (money, access, actions that can’t be undone) and stays out of the way everywhere else.

## Agent by Agent

There is no single best agent. Grok is the most capable today, Muse and Instinct are the most dependable for daily use, and Siri is not yet an agent.

**Gemini works hard for every step:** It opens a new browser window each time it needs approval, so the tester had to check tabs to find what was waiting. It tends to sign in at the last step of checkout, where it gets caught, and it asked the tester to finish purchases it had already started.

**Poke hands the last mile to people:** Its Ultra plan ($199 a month) adds Poke Human operators who place orders and make calls. Poke’s own pitch is that AI does the prep while humans handle the checkouts and phone lines that “still hate bots.” In practice, operators completed every call but no purchase: orders through DoorDash, Uber Eats, Target, Walmart and Instacart all failed, and Poke finally reported that its purchasing card was locked at the bank. Even an open request to buy and deliver any item at all failed within minutes. We cancelled the plan and received a refund.

**Siri is in the test for a reason:** We debated including it, since Apple’s rebuild has focused on generative features rather than agentic ones. We kept it because every other agent here runs on Apple’s iPhone. If any company has a structural right to win this category, it is Apple, and at 48%, Siri has the most ground to make up.

## What We’re Watching Next

The next phase of this race will be decided less by how smart the agents are than by whether the world they act in opens up to them.

- **Agent-ready checkout:** Every retailer wall we hit (Amazon’s block, Target’s guest rules, CAPTCHAs) is a policy choice, and merchants that let agents buy will take orders from those that don’t. We expect checkout to be rebuilt for agents in 2027, with a firm approval stop where money moves.
- **Fewer, better approval steps:** Link-style approvals are the right safeguard. The opportunity is to collapse today’s stack of texted codes, Face ID and CAPTCHAs into one clear stop.
- **Calling spreads:** Grok is the only AI agent that makes calls today. Whether Muse and the others add calling is the biggest single swing factor for the next ranking.
- **Apple’s response:** Siri trails at 48%, 45 points behind Grok, but Apple owns the device. How fast it closes that gap is the most important question for the next read.
- **Product vs. distribution:** Grok has the most complete product, and its audience today skews toward tech-forward users on X. Muse trails by seven points (86% vs. 93%) but reaches far more people through Meta’s apps, a path to catch up on usage even while it trails on capability.
- **Speed of change:** The products improved during the six weeks of testing, and Muse has added a Walmart connector since our runs. These scores are a snapshot, and we will rerun the same protocol in a few months to measure the change.

For more, watch Gene and Doug discussion the results:

[*Disclaimer*](https://genemunster.com/disclaimer/)
