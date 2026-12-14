来源：https://nile.app/blog/meta-muse-instinct-dots-shopping-agents/
取文：2026-12-13，直接下载

How to Get Your Products Bought by Meta Muse, Instinct and ChatGPT Dots

Muse hit 10 million US downloads in 40 days, and shopping is what people use it for most. Here's how Muse, Instinct and ChatGPT dots find and buy products, and five checks for all three.

By [Zhao Hanbo](https://nile.app/blog/authors/zhao-hanbo/)First published December 8, 2026Updated December 8, 2026

![Three personal shopping agents, Muse, Instinct and ChatGPT dots, each read one store's products from different sources. Muse reads Shopify and Meta catalogs, Instinct reads Shopify Catalog and review sites, and dots reads the store's product pages and product feed.](images/img-01-5ce30e.png)

## Key takeaways

- Each agent reads your products from different sources: Muse from Shopify and Meta catalogs, Instinct from Shopify Catalog and review sites, and dots from your product pages and product feed.
- The same shopping request often gets different brands from different agents. In our test, Muse, Instinct and dots agreed on the top pick for one of five requests.
- Most products that get skipped are not blocked. They are missing the attributes a shopping request asks about.
- Muse orders show up in your Shopify admin, but not in GA4.

Meta's Muse passed 10 million US downloads in its first 40 days. According to Sensor Tower, only 11 other apps have ever grown that fast, and most of them were mobile games. ChatGPT got 3.7 million in its own first 40 days.

What people do with Muse matters more to you than how many have it. On its October earnings call, Meta said shopping is the most common thing people use Muse for. More than a quarter of users shop with it, and the average purchase is over $200.

Muse isn't the only one. Instinct, an independent agent people message on WhatsApp, and ChatGPT dots, OpenAI's agent inside ChatGPT, do the same job. All three are personal shopping agents: they work for one shopper, remember what that person likes, and can complete the purchase. Our read is that more and more online shopping will start, and often finish, inside agents like these.

They buy from stores they can read and check out from. If you sell on Shopify, Muse can already see your catalog and check out by default. Instinct pays through Shop Pay, and dots sends shoppers to your own product pages. So most brands don't need to apply for anything. You need to do three things: don't block these agents, make your products answer specific requests, and make sure checkout finishes.

*Last verified: December 8, 2026. This space changes every month, and we update this page in the first week of each month.*

## How do Muse, Instinct and ChatGPT dots find and buy products?

All three can buy for a shopper. Where they differ is where they get product data and how they pay. Muse leans on Shopify Catalog plus its own browsing. Instinct works with Shopify and pays with Shop Pay. Dots reads the open web and pays with a ChatGPT wallet.

**Meta Muse** has been live in the US since September 8, 2026, and has since reached Canada, Singapore, Australia, the UK and the EU. When a shopper asks for something, Muse searches Shopify Catalog and also browses store websites on its own. When Profound tested it in early October, both paths fed the final shortlist. For Shopify stores, Muse can finish checkout without ever sending the shopper to your site.

**Instinct** comes from an independent startup. It teamed up with Shopify in late September, and since Shopify's Fall '26 Edition it can check out with Shop Pay. It doesn't lean on Shopify alone, though. In our test it also pulled from brand sites, big retailers and review sites. On a September podcast, its founder said merchants pay Instinct a cut of each sale. The rate isn't public.

**ChatGPT dots** is OpenAI's personal agent inside ChatGPT. Since November 13 it can pay with ChatGPT Wallet, a stored card the shopper approves for each purchase. For now, Wallet only works for US users on the Pro plan. OpenAI's advice to merchants is short: submit a product feed, and let its signed agent requests through your bot protection. In our test, dots sent shoppers straight to product pages on the store.

If you want the bigger picture, our [guide to AI shopping agents](https://nile.app/blog/ai-shopping-agents/) walks through the three routes an agent can take into a store. Here's how the three compare today.

|  | Meta Muse | Instinct | ChatGPT dots |
| --- | --- | --- | --- |
| Where product data comes from | Shopify Catalog, Meta catalog, and its own browsing of store sites | Shopify partnership, plus web pages, retailers and review sites | Web pages, plus product feeds submitted to OpenAI |
| How the purchase happens | Checkout inside Muse for Shopify stores, on by default | Shop Pay, through the Shopify partnership | ChatGPT Wallet, approved by the shopper per purchase, or a link to your store |
| Where it works | US and Canada first, then Singapore, Australia, the UK and the EU between October and December 2026 | Not published | Wallet: US only, Pro plan |
| What the merchant pays | No agent fee today. Meta plans to charge businesses a fee on the transactions Muse helps with | A cut of each sale, rate not public | No merchant fee stated |
| How orders appear in Shopify | Channel "Meta AI and Muse" | Not documented | As normal orders on your store |
| Can you switch it off | Yes, in Shopify's Agentic settings. Turning off catalog access does not stop Muse from browsing your site | Not documented | Through your bot protection rules |

Shopify's Fall '26 Edition also lists Claude Duet and Grok Bot as taking Shop Pay. We haven't tested either yet.

## Five checks that decide whether these agents can buy from you

These five checks work for all three agents. Each one tells you where to look and what to change. Where one agent needs something different, we've marked it.

![Five checks before an AI agent can buy from you: don't block them, get into the data they read, answer specific requests, let checkout finish, and measure what they send. Each check is tagged with the agents it matters for: Muse, Instinct, ChatGPT dots, or all three.](images/img-02-005b85.png)

### 1. Make sure you're not blocking them

If an agent can't load your pages, it can't recommend them. Start with three places.

- **Bot protection.** In Cloudflare or a similar firewall, see whether verified AI agents get challenged or blocked. For dots, OpenAI asks merchants to allow requests signed with Web Bot Auth, a standard way for an agent to prove who it is. A CAPTCHA wall ends the visit.
- **robots.txt.** Look for rules that block whole AI user agents. Blocking AI training crawlers is one decision. Blocking agents that shop for a real person is another, and most stores want to treat them differently.
- **Fraud tools.** Agent orders can look odd: a new device, a stored card, a very fast checkout. Check whether your fraud app declines or holds them. A false decline costs you the sale, and probably the agent's next recommendation too.

According to Profound, Muse and Instinct don't identify themselves when they browse. So for those two, the real risk is a fraud or bot rule that treats fast, unfamiliar traffic as hostile. Our [checklist for preparing your store](https://nile.app/blog/prepare-for-ai-shopping-agents/) goes deeper on which bots to let in.

### 2. Get into the product data they read

Every agent has a data source it trusts more than a page it scrapes.

- **Shopify Catalog (Muse, Instinct).** In your Shopify admin, open **Sales channels > Agentic**. Shopify's help page describes a "Meta AI and Muse" channel with separate switches for catalog access and agentic checkout. On the two stores we checked on December 7 and 8, we found a single "Manage for me" setting instead: Shopify Catalog and agentic checkout on for every supported channel, with new channels added automatically. If yours looks the same, there's nothing to turn on.

  The same page shows sales and sessions by channel (ChatGPT, Meta AI and Muse, Microsoft Copilot, Shop), a knowledge base for the facts an agent uses to answer questions about your store, and the searches where your products recently showed up. Look at those searches first. They tell you which requests already reach you.

  ![Shopify admin, Agentic page, December 8, 2026. Left: the Manage for me setting, switched on, which enables Shopify Catalog and agentic checkout on supported channels. Right: recent searches where a store's products appeared, with other brands' search terms blurred.](images/img-03-5f4e01.png)
- **Meta catalog (Muse).** Plenty of brands set up a Meta catalog years ago for ads and haven't touched it since. If its prices, stock or product names don't match your store, Muse sees two versions of the same product. Sync it from Shopify and remove anything you no longer sell.
- **OpenAI product feed (dots).** OpenAI tells merchants to submit a product feed. Treat it like any shopping feed: one row per variant, with price, stock and shipping kept current.
- **Google Merchant Center (Google's own agents, not these three).** Gemini, AI Mode in Google Search and Google's agentic checkout read your Merchant Center feed. None of Muse, Instinct or dots has said it reads Merchant Center. Keep the feed current for Google, and don't count on it to reach these three.

### 3. Make your products answer specific requests

Nobody asks an agent for "running shoes". They ask for "waterproof trail running shoes for wide feet, under $150, that ship to the US". The agent then checks every candidate against each condition in that sentence: waterproof, wide fit, price, shipping. A product page that says "built for any trail" and never lists the width options fails the check, even if the shoe comes in wide.

![A shopper asks an agent for waterproof trail running shoes for wide feet, under $150, that ship to the US. Product page A states all four conditions and is recommended. Product page B states only the price and is skipped. Illustration with generic products.](images/img-04-4c254f.png)

That's exactly what all three agents did in our test. Instinct even named the products it dropped and why: a trail shoe that wasn't waterproof, and a backpack whose laptop sleeve was too small for the request. The full results are further down.

This gap is common. In the catalogs we've processed at Nile, display data like name, price and images is almost always complete. The attributes a specific shopping request would check are there for fewer than half the products.

What to fix, starting with your best sellers:

- Write fit, size range, material, care and use case as plain facts, on the page and in your catalog, not buried in marketing copy.
- Add the numbers shoppers filter on: dimensions, weight, capacity, ingredients, age or size suitability.
- Say what the product isn't. "Not waterproof" helps an agent, because it stops a wrong recommendation that would end in a return.
- Keep shipping regions and delivery times on the product page. Two of the five requests in our test came down to whether a store ships to the US.

### 4. Make sure checkout can finish

An agent that can't finish checkout will usually pick a store that can.

- **Muse checkout limits.** According to Shopify's help page, checkout inside Muse doesn't support subscriptions, bundles, local pickup, or stores that make customers log in. If your best sellers are bundles or subscribe-only, give them a one-time purchase option so Muse can complete the order.
- **Shop Pay (Instinct, Muse).** Instinct pays through Shop Pay, so make sure Shop Pay is on and working for your top products.
- **Shipping and returns.** Put shipping costs, delivery times and your returns window in plain text on your policy pages. Agents read these to confirm the total price and to answer the shopper's follow-up questions.
- **Stock.** An agent that recommends something out of stock loses trust in your store. Keep inventory in sync across Shopify, your Meta catalog and any feed you submit.

Shopify doesn't charge extra for agentic checkout. You pay your normal payment processing, and you stay the merchant of record, so the customer, the order and the data stay yours. If you opt into Shopify Catalog's promoted placements, the agent developer gets 0.3% of those orders, and you can offer a higher commission.

### 5. Measure what these agents send you

Each agent shows up in a different place, so you need three ways to look.

- **Muse.** In Shopify, filter orders by the sales channel "Meta AI and Muse". Don't expect to see these orders in GA4. Shopify's help page says Google Analytics and custom pixels don't fire for Muse checkouts, because the order is created server to server.
- **Instinct.** Shop Pay orders from Instinct complete on your store, but Shopify doesn't document a separate channel label for them. Check the order source and referrer fields on recent Shop Pay orders, and ask Instinct's merchant team how they mark their orders.
- **dots.** Shoppers land on your product pages as normal visits, so dots traffic hides inside your existing reports. Look in your CDN or firewall logs for signed OpenAI agent requests, and match them against orders placed soon after.

Whatever number you get, treat it as a floor. Plenty of agent-influenced purchases end with a visit that looks direct, so last-click reports undercount these channels.

## Do Muse, Instinct and ChatGPT dots recommend the same products?

Rarely. We sent the same five shopping requests to dots and Instinct on December 7, 2026, and to Muse on December 8. All three picked the same top product for just one of the five, a Merrell trail shoe. Each checked the request's conditions and explained its picks, but each shopped in its own way.

Dots was slow and gave one or two carefully checked options. Instinct was fast, gave four to six, and told us what it hadn't verified. Muse answered in about 10 seconds with a first guess, then spent two to eight minutes browsing stores in a cloud browser before settling on three or four product cards. Its final picks often weren't the ones in its first answer. It was also the only agent to ask a question before searching: men's or women's, and what size.

**How we tested.** Five requests, each with specific conditions, sent word for word to all three agents: waterproof trail running shoes for wide feet under $150, a fragrance-free moisturizer for sensitive skin under $30, a queen cooling mattress topper under $200, a glucosamine joint chew for a senior dog under $40, and a laptop backpack made from recycled materials under $120. Every request said the item had to ship to the US. We asked each agent to recommend and explain how to buy, and not to start checkout.

![The trail shoe request in three agents, December 8, 2026. ChatGPT dots recommends the Merrell Nova 4 and Antora 4 Waterproof Wide from Merrell's site with sizes and shipping checked. Instinct, on WhatsApp, leads with EMS Excursion Waterproof Wide Fit, lists Merrell second, excludes a shoe that is not waterproof, and says what it did not verify. Muse shows four product cards led by the Merrell Nova 4 Waterproof Wide.](images/img-05-daffb5.png)

![Top picks from ChatGPT dots, Instinct and Meta Muse for five identical shopping requests in Nile's December 2026 test. All three chose the same Merrell trail shoe. Two of three agreed on a Vanicream moisturizer and on a Cosequin dog joint chew. For the mattress topper and the laptop backpack, each agent chose a different brand.](images/img-06-a6fa4a.png)

|  | ChatGPT dots | Instinct | Meta Muse |
| --- | --- | --- | --- |
| Products per request | 1 to 2 | 4 to 6 | 3 to 4 |
| Time to answer | 60 seconds to 2 minutes | 10 to 15 seconds | About 10 seconds for a first answer, 2 to 8 minutes for the final one |
| How much it checked | Stock, sizes, and the total including shipping | Prices, and a list of what it had not checked | Opened store pages in its own browser, checked stock and US shipping |
| Top pick from a brand's own site | 3 of 5 | 3 of 5 | 1 of 5 |
| Top pick from a retailer | 2 of 5 | 2 of 5 | 3 of 5, one store not shown |
| Checked out inside the agent | No, we asked it not to | No, we asked it not to | No, we asked it not to |

What this means for you:

1. **Doing well in one agent doesn't carry over to the next.** All three agreed on a Merrell trail shoe. For the mattress topper they picked three different brands: Sleep On Latex, Bedlore and Boyd Sleep.
2. **Conditions decide who gets in.** All three checked waterproofing, fit, size and price against the request, and Instinct named the products it ruled out. That's step 3 above, playing out live.
3. **Brand sites can win, but Muse leaned on retailers.** Dots and Instinct each took three of five top picks from the brand's own site. Muse did that once and went to Target, Petco and Lenovo for three others. A direct brand with clear product data can still be the first recommendation, with no retailer in between.
4. **Bot checks get in Muse's way.** Muse's browser hit a Google "unusual traffic" check and a "press and hold" check on Target, and moved on to other sources. Our read: if your store challenges unfamiliar traffic, Muse may skip your page and recommend someone else's. That's step 1 above.
5. **Instinct couldn't get Amazon prices.** For three Amazon products, Instinct said it couldn't see the price. It found prices on every other site. Amazon has blocked Muse since late September, and this fits with Amazon limiting agents more broadly, but five requests can't prove it.

**Limits of this test.** We asked each request once, and answers can change on a second try. When we re-ran the trail shoe request on December 8, dots picked the same Merrell shoe, while Instinct moved a different brand to the top and listed Merrell second. We tested Muse a day after the other two, on a phone with an EU account. Dots and Instinct ran in one long-running account with personal memory. All three accounts are based outside the US, which is why every request named US shipping. Asking the agents not to buy may have changed what they offered, and it means we didn't test checkout inside any of them.

## Where Nile fits

Each agent reads product information from a different place, and the attributes it checks are the ones most catalogs leave out. Nile is the product context layer for online brands. It turns your existing catalog into product context that answers specific shopping requests, publishes it to the AI shopping surfaces where shoppers ask, and tracks each click through to the order. Your store, checkout and customers stay yours, and Nile is paid only on sales it brings in.

[See how your catalog reads to AI agents](https://nile.app)

## Frequently asked questions

Where is Meta Muse available?

Muse launched in the US on September 8, 2026, and Meta reported setups in the US and Canada on its Q3 earnings call. Meta has since launched Muse in Singapore, Australia, the UK and the EU. Shopify lets sellers that ship to Australia, Canada, Japan, Mexico, Singapore, the UK and the US appear in Muse.

Do brands need to sign up with Meta, Instinct or OpenAI?

For Shopify stores, mostly no. Muse reads Shopify Catalog, and the Agentic settings in your Shopify admin control access. Instinct reads Shopify Catalog and checks out with Shop Pay. For ChatGPT dots, OpenAI asks merchants to submit a product feed and to let its signed agent requests through bot protection.

Can I let Muse browse my products but not buy them?

Shopify's help page describes separate controls for catalog access and agentic checkout on the "Meta AI and Muse" channel. Some stores now show a single "Manage for me" setting instead. Turning off catalog access does not stop Muse from browsing your public site.

Do Muse, Instinct and dots charge merchants?

Muse has no agent fee today, though Meta plans to charge businesses a fee on the transactions it helps with. Shopify adds no fee for agentic checkout beyond normal payment processing. Instinct takes a cut of each sale at an unpublished rate. OpenAI has not stated a merchant fee for purchases through ChatGPT Wallet.

How do I know which orders came from Muse?

In Shopify, filter orders by the sales channel "Meta AI and Muse". These orders will not appear in GA4, because Google Analytics and custom pixels do not fire for Muse checkouts.

What is the difference between Muse and Instinct?

Muse is Meta's personal agent and searches Shopify Catalog alongside its own browsing. Instinct is an independent personal agent that checks out through Shop Pay under a Shopify partnership. In our test, Instinct returned four to six options per request in about 15 seconds and listed what it had not verified. Muse gave a quick first answer, then spent two to eight minutes browsing stores before showing three or four product cards.

Can brands that are not on Shopify be bought by these agents?

Yes, through browsing. All three agents can read public product pages, and dots links shoppers to your store. According to Shopify's Fall '26 Edition, Instinct, Claude Duet and Grok Bot can also use Shop Pay at brands that are not on Shopify. In-agent checkout for Muse currently runs through Shopify.

## Sources

1. [Meta AI and Muse agentic storefront](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/meta) — Shopify Help Center (accessed 2026-12-07)
2. [Meta's Muse hits 10M US downloads in 40 days, a milestone reached by only 11 other apps](https://techcrunch.com/2026/10/20/metas-muse-hits-10m-u-s-downloads-in-40-days-a-milestone-reached-by-only-11-other-apps/) — TechCrunch (accessed 2026-12-08)
3. [META Q3 2026 Earnings Call Transcript](https://s21.q4cdn.com/399680738/files/content_files/META-Q3-2026-Earnings-Call-Transcript.pdf) — Meta Investor Relations (accessed 2026-12-08)
4. [The era of personal agents: Muse and Instinct](https://www.tryprofound.com/blog/the-era-of-personal-agents-muse-and-instinct) — Profound
5. [Shopify opens checkout to browser-based AI agents](https://techcrunch.com/2026/09/28/shopify-opens-checkout-to-browser-based-ai-agents/) — TechCrunch (accessed 2026-12-08)
6. [Noah Shinn - Building Instinct: The Personal Agent (Invest Like the Best, EP.493)](https://podcasts.apple.com/us/podcast/noah-shinn-building-instinct-the-personal-agent/id1154105909?i=1000792019848) — Invest Like the Best (accessed 2026-12-08)
7. [Introducing ChatGPT Wallet](https://openai.com/index/introducing-chatgpt-wallet/) — OpenAI
8. [Catalog promoted placement](https://shopify.dev/docs/agents/catalog/promoted-placement) — Shopify developer docs (accessed 2026-12-07)
9. [Exponential: Shopify's Fall '26 Edition](https://www.shopify.com/news/fall-26-edition-merchant) — Shopify (accessed 2026-12-08)
10. [Amazon blocks Meta's Muse AI assistant in new standoff over agentic shopping](https://www.geekwire.com/2026/amazon-blocks-metas-muse-ai-assistant-in-new-standoff-over-agentic-shopping/) — GeekWire (accessed 2026-12-08)
11. [Muse Is Now Available in Singapore](https://about.fb.com/news/2026/10/muse-is-now-available-in-singapore-the-worlds-first-personal-ai-agent-built-for-everyone/) — Meta Newsroom (accessed 2026-12-08)
12. [Muse Is Now Available in Australia](https://about.fb.com/news/2026/11/muse-is-now-available-in-australia/) — Meta Newsroom (accessed 2026-12-08)
13. [Introducing Muse in the UK: A Personal AI Agent You Control](https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/) — Meta Newsroom (accessed 2026-12-08)
14. [Meet Muse: Your Personal AI Agent, Now in the EU](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/) — Meta Newsroom (accessed 2026-12-08)
15. [Agentic commerce: AI tools and protocol for retailers and platforms](https://business.google.com/us/think/ai-excellence/agentic-commerce-ai-tools-protocol-retailers-platforms/) — Google (accessed 2026-12-08)
16. [Google expands AI shopping with conversational search, agentic checkout and an AI that calls stores for you](https://techcrunch.com/2025/11/13/google-expands-ai-shopping-with-conversational-search-agentic-checkout-and-an-ai-that-calls-stores-for-you) — TechCrunch
