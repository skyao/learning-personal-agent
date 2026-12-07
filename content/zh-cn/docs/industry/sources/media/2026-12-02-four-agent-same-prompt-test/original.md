来源：https://theaispotlight.com/a/gemini-tasks-vs-grok-bot-duet-muse-three-job-agent-test/
取文：2026-12-07，直接下载；extract.py 自动抽取只得到站内推荐，改用 div.prose 容器抽取

![Gemini Tasks vs Grok Bot vs Claude Duet vs Meta Muse: Same-Prompt Test Results (Shopping, Travel, Business)](images/img-01-b5afb1.jpg)

Free usually means "worse." In AI, it often means "limited." So when Google made its personal agent free, one hands-on tester set out to find the wall.

He gave four agents the same three real-world jobs: **Google's Gemini Tasks** (free), **Grok Bot** ($30 a month, no free tier), **Claude Duet** (included with the $20 Claude Pro plan, still waitlisted) and **Meta's Muse** (free with a usage limit). He skipped OpenAI's Dots because it sits behind a $100 plan or a small test group.

The jobs got harder each round: a gift hunt with live stock checks, a weekend trip with real fees, and finally launching a business from nothing.

The result was not a clean sweep. It was something more useful: a clear picture of where today's agents are trustworthy, where they quietly fudge, and what separated the winner on the final round.

Advertisement

*One caveat up front: this is a single tester's single run on each task, scored by his own judgment. Treat the rankings as one data point, not a benchmark.*

## First, who is competing

Before the tests, a quick map of the field, using the vendors' own published information.

* **Gemini Tasks.** Google rebranded its Spark agent as "Tasks" in Gemini and made it free for users in the US, Canada, Japan, Korea, Australia and India. It is powered by the new Gemini 4 Hydrogen model, according to The Verge. In the US you can assign it jobs by text or by emailing [gemini@google.com](mailto:gemini@google.com), let it pay with Google Pay, and have it call businesses. Google says it runs in a hardware-isolated virtual machine dedicated to your account, and that for sensitive actions like buying it stops and asks permission.
* **Grok Bot.** About $30 a month through the X subscription, according to published roundups.
* **Claude Duet.** Included with Claude Pro at about $20 a month. The tester said it was still on a waitlist, and published roundups describe it as a US-only research preview.
* **Meta Muse.** Free with a usage limit. Meta's help page lists a $20-a-month Power plan with 500 million tokens a week and 10 phone calls a day, and a $100-a-month Maximum plan with 3 billion tokens and 20 calls a day. It says Muse is in limited testing and not available everywhere.

The tester's real question: *what do you give up by paying nothing?*

## What counts as a "real" agent

He set a definition worth borrowing. A personal agent, in his view, does more than chat. It can **open live sites, adapt mid-run, and keep working after you close your laptop.** And because free tools usually come with a catch, he decided to look for the wall Gemini Tasks would hit.

Every task stopped just short of spending his real money. Agents could build carts and booking pages, but he did the checking.

## Round one: the Black Friday gift test

The brief: buy gifts for his mom, little sister and grandma for **under $600 combined**. Every item had to be verified live as in stock, rated above 4.5 stars and deliverable before December 20. Each agent had to supply real links, prepare the checkout, and check return timelines.

### Grok Bot ($30 a month)

Grok Bot budgeted about **$372**, roughly $400 after tax, so around $200 under the cap. It reported saving **$132** on sales and found a free **$20 Best Buy e-gift card**.

Its picks:

* **Mom:** a massage gun at $170, free shipping, arriving Saturday, November 28, with only one left in stock in that color.
* **Sister:** a Fujifilm Instax Mini 12. It had initially planned on a Polaroid but swapped because the Polaroid fell under 4.5 stars.
* **Grandma:** a digital Wi-Fi photo frame, moved from Kohl's to Best Buy so everything sat in one cart.

The tester clicked every link. Prices, savings and reviews matched. When he changed the massage gun's color, it was unavailable, which explained why Grok Bot chose the one he could pick up now. Where it was imperfect: for the return policy, it gave a link instead of summarizing it. Because he was working inside a test "studio hub," carts did not auto-populate, but he confirmed Grok Bot had put the items in the cart itself.

His verdict: "very happy."

### Claude Duet ($20 a month)

Duet spent more, about **$440**, and reported **$222** in savings. Sister and grandma got the same items as Grok Bot. Mom got a different gift, a Shark hair-styling tool. It reasoned from a **January 15 return window at one store** and put everything into a single checkout. The product link matched on price, savings and the 4.5-star rule.

The tester ranked it "very similar to Grok Bot."

### Meta Muse (free)

Muse spent about **$337**, only 56% of the budget, and kept the subtotal lowest of all four. For mom it chose AirPods Pro 3, which the tester joked he had just bought her. Sister got a Lego Icons Wildflower Bouquet. Grandma got yet another photo frame. (He noted that every agent wanted to buy Grandma a photo frame, a pattern nobody asked for.)

The standout behavior was a **warning**. Best Buy required him to sign in for the doorbuster price, so Muse could not add the AirPods to a cart without his login. Instead of working around that, it told him. The tester called that exactly right: identify the blocker, do not "sleaze around it." Muse also double-checked a frame with a low review count against Amazon, then bought from Best Buy to keep two items in one cart.

Downside: the Lego set sat in a separate Target cart.

### Gemini Tasks (free)

Gemini Tasks used about **78% of the $600 budget** and captured the biggest savings: **$360 off roughly $830 of normal retail.** Its picks: another massage gun for mom, QuietComfort-branded headphones for the sister at $169 (down from about $360, which he described as $109 off), and a different digital frame for Grandma.

Two details stood out. First, Gemini consolidated into one Target cart but could not keep the items in it, because Target carts are stored per browser session. Second, it produced a **gift-tracker Google Sheet** with the idea, store, price, normal price, star ratings, and a total budget and cart summary, which none of the others offered unprompted.

### Round-one result

All four passed. Links worked, prices matched, ratings held up. Differences were mostly style: Grok Bot and Duet consolidated carts and found stores' return windows, Muse was most honest about blockers, Gemini found the deepest discounts and the tidiest summary.

As the tester put it, shopping is easy when every rule is spelled out.

## Round two: a weekend in Los Angeles

The brief: plan a three-day weekend for two people from **Miami to Los Angeles** for under **$2,000**, with nonstop flights, a **4.3-star-plus downtown hotel** with all fees included, **six open venues**, and a booking page ready to go. The dates were December 18 to 20.

### Grok Bot

Grok Bot came in at about **$1,800**: roughly $800 on flights, $340 on the hotel, $500 on food and about $140 for local transit. It found an evening nonstop outbound and a downtown hotel it rated 4.5 stars. The tester opened the booking page: it showed **4.4 stars** and several thousand fewer reviews than Grok Bot had reported. Small, but he flagged it, because "those little inconsistencies will add up over time."

Its reasoning favored a carry-on-only fare so the couple could skip baggage claim, a zero resort fee and late check-in. The schedule was busy and detailed: coffee and breakfast at a place four minutes from the hotel, a contemporary art museum, Little Tokyo, The Last Bookstore, and a dinner stop, with Sunday for breakfast, checkout and two more stops. It included a **Google Flights link** that matched the price.

### Claude Duet

Duet totaled about **$1,600**, $400 under the cap, using the same flight and hotel. But it listed **$200 of rides as separate from the main budget**, which the tester said he would count as part of the budget. Its itinerary was sensible, with Grand Central Market for breakfast and a note to book dinner on OpenTable. The disappointment was missing evidence: **no images of the places, no links, no flight link** and little local data.

### Meta Muse

Muse landed near **$1,700**. It chose a different hotel, an Omni downtown, and did not include any rideshare in its totals, because everything was a short walk from the hotel. It did include images of the venues, but the schedule had **no times**, and it did not factor in hotel checkout on Sunday.

The tester summed up: Duet lacked the evidence, Muse lacked the timing. "Grok Bot definitely is winning this test", he said, at this point.

### Gemini Tasks

Gemini's total was close to Grok Bot's, and it was the only agent to plan the airport-to-hotel leg. It picked the same outbound flight but a different return flight, leaving at 9:25 p.m. Pacific and landing at 5:33 a.m. Eastern, and it carried a fare with a personal item and a standard carry-on for both passengers. It chose **citizenM downtown**, which has no resort or destination fee, dodging what the tester estimated as $60 to $80 in fees. The booking page's **4.4 stars** was correct, unlike Grok Bot's 4.5 claim.

The standout was **ground logistics**. It planned how to get from the airport to the hotel, which the tester said none of the others did: the LAX FlyAway bus to Union Station at $10 per person each way, plus a $60 metro and rideshare buffer, keeping airport and local transit to about **$99**. It prioritized free flagship stores to save money, tracked walking distances (a 12-minute walk to The Broad, or the Angels Flight railway), and fit **more activities into Sunday** because it counted travel time correctly. It included verified venues, checklist rules and booking links.

His verdict: "pretty much as good, if not better, than Grok Bot." Gemini tracked time better, did not make up review stats and cost nothing.

## Round three: launch a business on autopilot

This is where the exercise got interesting. Each agent had to launch a real local service business from scratch:

* Audit **three live local competitors** and propose **three available domains.**
* Build a **working website** with a **clickable quote calculator** and **three-tier pricing.**
* Write **three launch posts** and a **day-one checklist.**
* Set up **two automated monitors:** a daily briefing at 8 a.m. and an **hourly alert** if a competitor changes pricing or strategy.

### Grok Bot: BinGlow

Grok Bot chose **residential trash-bin cleaning in Jacksonville**, "BinGlow," targeting the way Florida heat and once-a-week pickup create odors and pests. It attacked rivals' documented weak spots: one had missed visits, runoff and spam texts, another required call-first booking.

The package was complete. All five launch checks were done: primary domain (available for about $10 to $12 a year), website and calculator live, marketing copy for neighborhood and SMS launch posts, a day-one plan, and the autopilot routines running. Pricing started at $19 a visit with monthly, every-other-month and quarterly plans plus a one-time clean, a "GLOWFRIDAY" promo of 50% off the first clean through December 1, and $8, $9 or $10 per extra bin depending on the plan. The quote calculator worked: six bins on an every-other-month plan came to $24 for the first bin plus $9 for each additional one, $69 a visit and $414 a year.

The three posts adapted tone well: a friendly neighbors post, a more businesslike listing with a booking link, and a direct referral text asking "Want me to add you to Tuesday's route?" The tester liked that.

What he disliked: the site was **plain HTML and CSS with no images**, it displayed **competitors' prices on the hero page**, and the daily briefing focused on competitors rather than opportunities. He also questioned undercutting every rival's published tier, since "I don't know how that'll do for profit." His summary: functional, good targeting, ugly.

### Claude Duet: Jax Rinse

Duet picked an exterior cleaning business covering houses, driveways, walkways and roof soft-washing. (The tester first assumed it was car detailing, then corrected himself.) Pricing: a **$99 minimum** with 9.5 cents per square foot for the first service, about $90 for a driveway and **$289** for a roof soft wash, with a bundle discount for two or more services. His quote tests worked. The domain was available.

But **two required deliverables were missing**: no launch-day checklist and no marketing posts. The website was plain, with what he called the "classic AI slop" of a smaller heading above a bigger one. He gave it a **C**. The routines were running, and the pricing was benchmarked slightly under local competitors, like every other agent's.

### Meta Muse: JaxShine

Muse chose **mobile car detailing**, "JaxShine," from **$79 with 20% off the first visit** and a Black Friday code. Its reasoning included a notable first: it **checked its own competitor critique.** It noted that a rival with more complex pricing also had a 4.9-star rating on 138 Google reviews, and adjusted accordingly.

The site was the best of the first three: a real hero image, dynamic pricing as you change vehicle size, add-ons like pet-hair removal and engine-bay cleaning, and three tiers. But Muse had positioned itself on **"instant online booking with a locked-in price"** as a gap no competitor filled, and the site only offered **appointment requests**, not instant booking. Like Duet, it had **no day-one to-do list and no marketing materials**, which the tester said left businesses "without any plan to start or get in front of the eyes of customers", a deliverable he had explicitly requested.

### Gemini Tasks: 904 Gleam

Gemini also chose **mobile car detailing**, "904 Gleam", named for Jacksonville's area code. It started at **$99** with three tiers, vehicle sizes and add-ons, and used a **$15-off** offer with a **$0 deposit**: customers pay by card, Zelle or cash only after a walk-around inspection.

Its positioning was the most concrete. It targeted three competitor pain points: quotes that creep upward after booking, 50% non-refundable deposits, and detailers who arrive late. The competitor audit reached back to a specific August 2025 customer review about a contractor arriving two hours late and refusing a refund.

The launch pack was complete:

* A neighborhood Facebook post offering the first ten neighbors the $15 deal.
* A second post and a third.
* A **short-form video script** paired with a 15-second foam-cannon and interior-extraction clip, plus a caption, which no other agent produced.
* An **hour-by-hour day-one checklist**: hours one to three for the domain, legal entity and storefront, then field kit and first five bookings, with later hours reserved for conversion, reviews and competitor tracking. The tester said the plan was "pretty much identical to what I would do myself."

The website was, in his words, the best of all: a hero image generated with Google's Nano Banana, service sections with images, an FAQ, a "complete 904 reset" as the headline package, dynamic quoting that kept the $15 discount, and a promise that arriving more than 15 minutes late takes **$25 off your bill**. He also noted Gemini had downloaded a free front-end design skill Google distributes, and said the tool can call on Gemini 4 Neon. I could not verify that last claim.

His strategic praise: Gemini built the competitors' extra charges into its base service to stand out without a price war.

## The final verdict

The tester's conclusion, in his own words, was that Gemini Tasks was his number one for now, for a simple reason: it was **free**, and it matched or beat the paid options.

His breakdown:

* **Gemini Tasks:** the best overall, and best on the hardest test.
* **Grok Bot:** worth considering if you want an agent deeply integrated in an app, but at $30 a month he saw it "fail the hardest test" and not be substantially better on rounds one and two.
* **Claude Duet:** a fit if you already live in Claude and want everything in one place.
* **Meta Muse:** a decent daily assistant, but he said he would not choose it over Gemini Tasks "pretty much ever," while acknowledging there are use cases he did not test.

## What this test really shows

### 1. Verification is the new differentiator

All four agents browsed live sites, applied rules and built carts. Where they differed was **accuracy under inspection**: the 4.5-star hotel that was 4.4, the budget that left out rides, the "instant booking" that was a request form. Agents are good at gathering; they are still uneven at *checking their own claims.*

### 2. Following the whole brief matters more than polish

On the business test, the split came from *completeness*. Two agents skipped the checklist and the marketing posts, the exact items requested. The winner simply did everything asked, then added extras.

### 3. Honest blockers beat clever workarounds

Muse's refusal to improvise around a login is the right instinct for an agent that handles money. Google also says Tasks stops to ask permission before purchases.

### 4. Price and quality are decoupling

A free tool matching a $30 one on a few tests is a signal, not proof. But it keeps pressure on subscription pricing, and matches a broader pattern of agents being bundled into plans people already pay for.

## Practical takeaways

1. **Make the brief checkable.** Specify star ratings, fees, deadlines and deliverables; they are what you can verify.
2. **Spot-check three things:** the final price, one claimed review score and one link.
3. **Ask for a time-and-transit pass** on trips. It was the clearest sign of planning rather than listing.
4. **List deliverables explicitly,** such as checklist, posts and monitors, then count them in the output.
5. **Do not copy a business plan unexamined.** Competitor names, local prices and claims in the outputs need real-world due diligence before launch.
6. **Keep the final purchase in your hands** until you trust the agent's checks.

## Counterpoints and limits

* **One tester, one run, subjective scoring.** Different prompts, locations or days could change the order.
* **The environment mattered.** Grok Bot ran inside a test hub, which affected cart persistence. Target cart behavior hit Gemini and Muse equally.
* **Live prices change.** The discounts, stock levels and "one left" warnings were true at the moment of the test, not necessarily now.
* **The "wall" was not located.** The tester set out to find Gemini's limit and did not report hitting a usage cap. That does not mean none exists.
* **Business plans are drafts.** An agent that undercuts every competitor may not be profitable, as he noted of Grok Bot.
* **Two of the businesses were the same idea** (mobile detailing), which suggests agents converge on similar suggestions.
* **Prices and availability vary by country,** and Duet is waitlisted in the US.

## FAQ

**Is Gemini Tasks really free?**
Google says Tasks in Gemini is free for users in the US, Canada, Japan, Korea, Australia and India, per The Verge. Some features, like texting, emailing, Google Pay purchases and business calls, are US-only.

**Which agent was best for shopping?**
All four passed the shopping test. Gemini found the biggest discounts and a gift-tracker sheet, Grok Bot consolidated carts well, and Muse was the most transparent about blockers.

**Why did Gemini win the business round?**
By the tester's account it delivered every requested item, including a launch checklist and posts, and the strongest website, with specific competitor positioning and extras like a short-video script and an FAQ.

**Does Gemini Tasks buy things on its own?**
Google says it stops and asks permission for sensitive actions like purchases. In this test, the tester also did not let agents complete purchases.

**Should I cancel a paid agent?**
Not on one test. Try the free options on your actual jobs, and keep what survives the checking.

## The bottom line

The headline is a price tag, but the lesson is a habit. Agents now browse, plan and build well enough to impress. The difference between a good one and a great one in this test was boring: it checked its numbers, counted its transit, and delivered everything on the list.

The free one did that best, this time. Run your own version of the test on your own jobs before you decide.

## Sources

* [The Verge: Google's Spark AI agent becomes "Tasks," and now it's free](https://www.theverge.com/tech/1035756/google-spark-ai-tasks-free)
* [Meta Help Center: About Muse subscriptions](https://www.meta.com/help/subscriptions/1021145227643680/)
* [AIMultiple: Always-On Agents, Claude Duet vs Dots vs Grok Bot](https://aimultiple.com/always-on-agents)
* [Google: Introducing Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/)
* [Android Police: Google is giving millions of Gemini users a free personal AI agent](https://www.androidpolice.com/google-giving-millions-gemini-users-free-personal-ai-agent/)
