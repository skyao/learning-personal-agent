来源：https://aihomebuilding.com/stories/muse-grocery-run-three-connectors-2026.html
取文：2026-12-06，直接下载

It was 11 PM on a Tuesday when the coffee ran out. Not the beans in the pantry, the actual coffee, the thing that decides whether Wednesday morning works. One message to Muse, "we are out of coffee and oat milk," and fifteen minutes later a bag was at the door.

That is the demo Gopuff and Meta sold on November 24, two days before Thanksgiving, when they announced a direct integration that plugs Gopuff's catalog into Muse with delivery in as fast as 15 minutes. Same day, Walmart opened its Black Friday deals to Muse through a new Agent Gateway. Instacart had connected two months earlier, on September 22. Loblaw became the first Canadian retail partner on November 18, and Sainsbury's joined at the UK launch on November 24.

Five announcements in nine weeks, one interface. And four different deals underneath it.

Groceries are the highest-frequency real-money job most households will ever hand an agent. Meta said on its third-quarter earnings call, October 21, that shopping is already the most common use of Muse, with more than 10 million people in the United States and Canada setting up the agent within about six weeks of launch. A weekly shop is a recurring transaction, fifty-two times a year, and the differences between these paths compound at exactly that frequency. Pick the wrong one and you pay for it every single week, in money you never see leave, because it leaves as a discount you never got.

## Four paths, one chat box

Every path starts the same way. You type a sentence. Muse builds a cart. You approve it. What happens between those three steps is where the paths split, and the split matters more than the similarity.

| Path | Who picks the products | Where you pay | How fast | What it drops |
| --- | --- | --- | --- | --- |
| Instacart (US, Sep 22) | Muse, from a real supermarket's shelves | In the Instacart app, after a handoff | Scheduled delivery windows | Loyalty and promo pricing, coupons, pickup, replacement preferences |
| Gopuff (US, Nov 24) | Muse, from Gopuff's own small warehouses | In the chat, after you approve | As fast as 15 minutes | About 85 percent of a supermarket's assortment |
| Walmart (US, Nov 24) | Walmart, from the list Muse passes over | In the chat, with a card saved in your Walmart account | Scheduled delivery windows | Your say over which exact product gets picked |
| Loblaw / Sainsbury's (Canada / UK, Nov 18 and 24) | Muse, browsing the store's site as a customer would | In the chat (Loblaw) or the store's own checkout (Sainsbury's) | Scheduled delivery windows | Varies by country; Sainsbury's keeps Nectar Prices and Aldi Price Match |

Read the table twice. Nobody has published it before, and it is the whole article in miniature. Everything below is the evidence for each row, plus the math on what each row costs.

## Gopuff: the 15-minute run, and the 15 percent store

Gopuff is the fastest path and the narrowest one. Its announcement is specific about the numbers: more than 5,000 products, from fresh groceries to household essentials, delivery in as fast as 15 minutes, 24/7 service, and a claimed 99.5 percent order accuracy rate. New Muse users get free delivery on their first three orders. Connect it in Settings, then Connectors, or type "Connect to Gopuff" in any chat. Muse shows what is in stock at the nearest Gopuff and when it will arrive, then asks for approval. You can ask for an order status update in the chat.

Five thousand products sounds like a lot until you put it next to the store it replaces. FMI, the Food Industry Association, reports that the average American supermarket carries 33,248 items. Divide one by the other and Gopuff stocks about 15 percent of a full supermarket's assortment. That is our calculation, from Gopuff's own catalog number and FMI's 2025 figure, and it is the number that decides what Gopuff is for.

A household on the USDA's Moderate-Cost food plan spends $321.40 a week feeding a family of four, and that basket assumes a full supermarket: produce, meat, dairy, pantry, frozen, household. It does not fit in a 5,000-item store. Gopuff is the top-up run, the midnight ice cream, the forgotten ingredient, the coffee at 11 PM. It is not the weekly shop, and anyone who tries to make it the weekly shop will discover the missing 85 percent one empty shelf at a time.

Gopuff says its model has "no middlemen, no markups and no substitutions," because it owns its micro-fulfillment centers, its assortment, and its delivery network. That claim is about the structure of the deal, not about shelf prices. Gopuff's own statement says nothing about whether a carton of oat milk costs the same at Gopuff as it does at a supermarket, and we did not verify price parity. Take the accuracy claim the same way: 99.5 percent is Gopuff's number, not an independent audit.

## Instacart: the full store, minus the discounts

Instacart is the opposite trade. You get a real supermarket, with a real store's full shelves behind it, and Muse connects automatically the moment you ask for groceries, no need to name the store. First time, you approve the connection, sign in, enter a delivery address, and pick a store. Muse builds the cart, items appear in your Instacart app cart in real time, and when you select Checkout you are sent to the Instacart app to confirm delivery details and pay. Delivery only, United States only.

Then read the list Instacart's own help page publishes, because it is the most honest paragraph in this whole story. Features not available for Muse orders: embedded checkout, loyalty and promo pricing, coupons, Instacart ads, pickup, replacement preferences, and browsing by aisle. Seven items, and the first three are the ones that cost money.

Price the loss. FMI puts average weekly household grocery spending in the United States at $169, as of August 2026. If your coupons and loyalty pricing are worth 5 percent of what you spend, the Muse-Instacart path costs an extra $8.45 a week, or about $440 a year, versus building the same cart in the Instacart app where the discounts apply. At 3 percent it is $5.07 a week, about $264 a year. Those percentages are our assumptions, stated plainly, and your household's real yield will differ by store and by habit. But the structure of the loss does not depend on the percentage. Whatever your loyalty yield is, the Muse path forfeits it, and the forfeit repeats fifty-two times a year.

Replacement preferences are the sharper problem, and they cost nothing on paper. Instacart's help page says Muse orders do not support them. If the store is out of your brand of oat milk, nobody has told the shopper what to do instead. For a household with a food allergy, that is not an inconvenience. It is the difference between a safe delivery and a dangerous one, and it is the single most important limitation in this article. Until replacement preferences work through Muse, the allergy household should not let the agent finish the order unsupervised.

One more comparison, because the other agents show what is possible. ChatGPT pays inside the chat through Instant Checkout, while Muse, Claude, and Gemini all hand off to the Instacart app for payment. A reported native Instacart cart widget for Muse, described by Marketplace Pulse founder Juozas Kaziukenas on November 3, has no confirmed launch date. Do not plan around it.

## Walmart: the retailer does the shopping

Walmart's Agent Gateway is the third model, and it inverts the question. With Instacart and Gopuff, Muse picks the products. With Walmart, Muse passes your list to Walmart, and Walmart does the shopping, finding products that match your request. You approve and pay in the chat, with a card saved in your Walmart account, under an Agent Profile spending limit, and Muse gets no access to your Walmart shopping history.

That is a real convenience and a real surrender, both at once. Handing product selection to the retailer is fast, and it is exactly what a tired person wants at 9 PM on a Sunday. It also means the brand, the size, and the substitution are the retailer's call, not yours, and the mechanism by which Walmart matches a vague request to a specific product is not documented in the announcement. Black Friday deals were the launch use case, which tells you something about the intended customer: someone buying a known item at a known price, not someone assembling a week's meals from a recipe.

There is a use for this path, and it is narrower than the announcement suggests. A list of specific products with specific brands, where any correct match is fine, is a Walmart job. A recipe where the ingredients matter is not. One early user put it better than any press release: "Muse getting the groceries for a paella right is a high bar. Ingredients matter."

## The rule for which path to use

After twenty years of watching automation promises, the rule is usually boring, and this one is no exception. Match the path to the job, not the job to the path.

1. Gopuff when something is missing and the clock matters. The forgotten ingredient, the midnight run, the restock of two or three staples. Fifteen minutes is real, and for a small order it is the best deal in this article. Do not make it the weekly shop.
2. Instacart when you want the full supermarket and you are willing to pay the loyalty gap, or when you use Muse for the list and finish in the Instacart app, where coupons and replacement preferences work. Building the list in Muse and paying in the app is the hybrid that keeps the convenience and recovers the discounts.
3. Walmart when the list is specific, the brands are flexible, and you want the retailer to choose. A known item at a known price, not a recipe.
4. Whichever path you pick, open the cart in the retailer's app and read the total before you pay. That is where substitutions, fees, and the final price live. Muse builds the cart. The retailer prices it.

Two more rules, because they are the ones that prevent the expensive mistakes. Set a spending limit in the Agent Profile before the first order, not after the first surprise, and keep approval on for every payment. Meta's own rule is that nothing is sent or spent without your approval, and the approval step is the only moment in the whole flow where you are in charge. Do not waive it to save a tap.

## Strongest objection, stated fairly

All of this may be a temporary problem, and the strongest case against this article is that the gaps it documents are already closing. Instacart's connector is two months old. Gopuff's is eleven days old. The native cart widget report suggests Meta intends to draw the cart itself, which would put loyalty pricing and coupons back in reach, and every retailer that connects next will bring its own checkout with it. Judging a two-month-old integration by its first missing features is like judging a new store by its opening-week shelves.

Fair enough, and it changes nothing about what a reader should do today. A missing feature that costs $440 a year is a real cost while it is missing, and "coming soon" has no price. The article's claims are dated December 5, 2026 for exactly that reason. Check the help page before your first order, because the page will change faster than this article will, and if the loyalty gap closes, the Instacart path becomes the best weekly shop in the comparison by a wide margin. Until then, the hybrid is the answer: Muse writes the list, the app takes the money.

## What this article did not prove

No hands-on test was performed for this article. No grocery order was placed through Muse on any path, so delivery times, substitution behavior, and the actual checkout flow are the vendors' descriptions, not measured results. Gopuff's 99.5 percent order accuracy rate is Gopuff's claim, and its "no markups" framing is Gopuff's characterization of its own model; shelf-price parity against a supermarket was not verified. The loyalty-gap math assumes a coupon and loyalty yield of 3 to 5 percent, which is an assumption, not a measured average, and the $169 weekly spending base is FMI's national average, not any particular household's bill. The USDA food plan figures price food prepared at home only and are national averages, not store prices. The Sainsbury's and Loblaw details come from trade-press summaries of the announcements, not from the retailers' own connector documentation, which was not published in the same detail as Instacart's help page. Whether Muse's remembered brand preferences survive across the Instacart handoff, and whether the native cart widget ships at all, are both unknown. Until someone places the orders and reads the receipts, treat every path here as a vendor description with a price tag attached, and verify the total in the retailer's app before you pay.

*Sources: [Business Wire, "Now Muse Can Do the Grocery Run, With Gopuff Delivering in Minutes" (November 24, 2026)](https://www.businesswire.com/news/home/20261124395632/en/Now-Muse-Can-Do-the-Grocery-Run-With-Gopuff-Delivering-in-Minutes); [Instacart Help Center, "Shop with third-party AI apps"](https://c.inst.cr/help/section/2893565984/349218736); [The Shelby Report, "Gopuff Joins Walmart In Letting Meta's Muse AI Agent Shop For Customers" (November 24, 2026)](https://theshelbyreport.com/2026/11/24/gopuff-joins-walmart-in-letting-metas-muse-ai-agent-shop-for-customers/); [Progressive Grocer, "Instacart Adds Meta's Muse as Latest AI Grocery Connector" (September 22, 2026)](https://progressivegrocer.com/instacart-adds-metas-muse-latest-ai-grocery-connector); [FMI, "Food Industry Facts" (2025)](https://www.fmi.org/our-research/food-industry-facts); [Mintquiet, "How Much Should Groceries Cost? USDA Food Plans, September 2026"](https://mintquiet.com/guides/grocery-budget-usda-food-plans); [Picked by Robots, "Muse at Walmart, Gopuff and Sainsbury's: what it reads" (November 2026)](https://pickedbyrobots.com/blog/muse-walmart-gopuff-sainsburys-connectors-catalog-guide-cpg/); [All Things Muse, "Muse Can Now Order Groceries Through Gopuff" (November 2026)](https://www.allthingsmuse.com/articles/muse-gopuff-grocery-delivery/).*
