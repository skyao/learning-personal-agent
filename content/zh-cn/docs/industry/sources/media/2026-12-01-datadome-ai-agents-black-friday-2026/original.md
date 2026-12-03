来源：https://datadome.co/threat-research/ai-agents-outpaced-humans-during-black-friday-2026/
取文：2026-12-03，页面文本抓取（原站直接下载返回 403，Wayback 无快照）；图表据图转录附于图下

AI Agents Outpaced Humans During Black Friday 2026

AI agents showed up in force on Black Friday, growing nearly twice as fast as human traffic.

Agents also went deeper into the journey. AI agent requests on checkout pages rose 77%, with Meta’s Muse behind about half of agent cart and checkout activity and Anthropic’s Claude holding a share far larger than its overall footprint. On the referral side, AI-referred shopping sessions rose 44% compared with the days before Black Friday, almost entirely through ChatGPT.

For retailers, the question is no longer whether agents show up at peak, but which ones to trust, and where on the site.

This report draws on DataDome’s network data for retail sites from November 22-30, 2026.

## Key findings

- **AI agent traffic grew nearly twice as fast as human traffic on Black Friday.** Other bot traffic stayed close to baseline.
- AI agent requests on **checkout pages rose 77%.**
- **Meta’s Muse generated nearly 53% of AI agent traffic** on retail sites and 49% of agent cart and checkout requests.
- **Claude over-indexed at checkout.** Anthropic (Claude) made up 27% of agent cart and checkout requests, more than double its share of overall agent traffic.
- **AI-referred shopping sessions rose 44%** compared with the days before Black Friday, with ChatGPT driving 95.3% of all sessions.

## AI agent traffic grew nearly twice as fast as human traffic

AI agent traffic grew nearly twice as fast as human traffic on Black Friday (47% vs. 28%), measured against the pre-sale baseline. Other bot traffic stayed close to baseline on Black Friday, so the surge was specific to agents, not a general rise in automation.

![Daily volume vs. baseline](images/daily-volume-vs-baseline.png)

(Chart data read from the image: daily change vs. baseline, Nov 22–29, 2026. Black Friday, Nov 27: AI agents about +47%, Humans about +28%, Bots (excl. AI) about +7%. Nov 28: AI agents about +25%, Humans about +17%. Nov 29: AI agents about +14%, Humans about +17%.)

The mix of AI agent traffic shifted inside that window, too. Muse’s share of agent cart and checkout requests climbed from 49% on Friday to 58% over the weekend while total agent volume fell. In other words, the agents at your checkout on Sunday were not the same ones as on Black Friday.

For retailers, that leaves a short window with little room to tune. Agent policy needs to be set before the event and checked against a changing mix, not a Friday snapshot.

## Agents followed shoppers to the checkout

Agent growth skewed toward the point of purchase. AI-agent requests on checkout pages rose 77% on Black Friday, 1.6x the pace of agent traffic overall (+47%).

The vendor mix also changes at checkout. OpenAI accounts for about a fifth of agent requests overall but under a tenth at checkout, while Anthropic’s share more than doubles. Request volume is a poor guide to who is transacting.

That exposes a gap in most agent policies. Controls built for content access, such as robots.txt and crawler allow lists, govern whether an agent can read a page, not whether it can submit a cart. At checkout, the decision that matters is whether to trust the agent’s identity and the intent behind its session.

## Meta’s Muse leads cart & checkout requests

Meta’s Muse was the most active agent on retail sites, generating nearly 53% of AI agent traffic on Black Friday, ahead of ChatGPT, Claude, and newcomer Instinct.

![Share of all agent requests](images/share-all-agent-requests.png)

(Chart data read from the image: Meta (Muse) 52.9%, OpenAI (ChatGPT) 19.4%, Anthropic (Claude) 12.7%, Instinct 10.4%, Other agents 4.6%.)

At cart and checkout, Muse made up almost 49% of agent requests on Black Friday, ahead of Anthropic (27%) and Instinct (13%).

![Share of AI agents at cart and checkout](images/share-cart-checkout.png)

(Chart data read from the image: Meta (Muse) 48.7%, Anthropic (Claude) 27.2%, Instinct 13.4%, OpenAI (ChatGPT) 7.2%, Other agents 3.4%.)

OpenAI’s ChatGPT is the second-largest agent overall but has a small share of checkout activity. Anthropic’s Claude is the reverse, with a share that more than doubles at checkout. Instinct, a newcomer, holds about a tenth of both.

A single allow or block rule per vendor misses this. It treats an agent that mostly reads and one that mostly transacts the same way, so the policy that suits product pages is the wrong one for checkout.

## AI assistants are a fast-growing source of shoppers

AI-referred shopping sessions – those that begin in an assistant such as ChatGPT, Gemini, or Perplexity – rose 44% compared with the days before Black Friday. ChatGPT drove 95.3% of all AI-referred sessions, followed by Gemini (3.8%), Perplexity (0.7%), and Claude, Copilot, and others combined (0.1%).

![Where AI-referred shoppers came from](images/ai-referred-shoppers.png)

(Chart data read from the image, Black Friday Nov 27: ChatGPT 95.3%, Gemini 3.8%, Perplexity 0.7%, Claude, Copilot & others 0.1%.)

While Gemini’s share of referrals is small, it was the fastest-growing source. Its referrals grew 6.5x from the first week of November to Black Friday. They climbed gradually through the first three weeks of the month, then climbed sharply from Nov. 25 and peaked on Black Friday.

Notably, referral value and agent activity point in different directions. Anthropic made up about a quarter of agent cart and checkout requests, yet Claude and other smaller assistants sent just 0.1% of referred sessions.

## Cyber Monday: Same pattern, lower peak

Cyber Monday (November 30) repeated the Black Friday pattern, but at a lower peak. AI agents again grew faster than human shoppers and kept moving toward checkout, but each AI-agent growth figure came in below Black Friday’s.

- **Agents still outpaced humans, by a smaller margin.** AI agent traffic rose 27% against the November 22-25 average, compared with 24% for human traffic. On Black Friday the gap was 47% vs. 28%. Other bot traffic, close to baseline on Black Friday, rose 11%.
- **Checkout remained the fastest-growing area for agents.** Agent requests on checkout and payment pages increased 52%. That is below Black Friday’s 77%, but **checkout grew 1.9x faster than agent traffic overall**, compared with 1.6x on Black Friday.
- **Muse kept the lead, and Anthropic gained at checkout.** Muse generated 54% of AI agent traffic on Cyber Monday and 50% of agent cart and checkout requests. Anthropic (Claude) rose to 30% of cart and checkout requests, up from 27% on Black Friday and twice its 15% share of overall agent traffic. Instinct fell to 9% from 13%, and OpenAI made up 7.5% at cart and checkout despite representing 18% of overall agent traffic.
- **The weekend shift reversed.** Muse’s share of agent cart and checkout requests, which climbed to 58% over the weekend, fell back to 50% on Cyber Monday.
- **AI referrals cooled.** AI-referred sessions were up 17% on Cyber Monday compared with the 24–25 Nov average, versus 44% on Black Friday. ChatGPT still drove most referrals, and Gemini stayed below its Black Friday peak but well above early-November levels.

The Black Friday takeaways hold. The agent mix at checkout moved again within three days, which supports setting policy by behavior and reviewing it after each sales event, rather than relying on fixed rules per vendor.

## Implications and risks

- **Agents act, not just read.** AI-agent checkout requests grew faster than overall agent traffic, so policy has to cover transactional flows.
- **Volume is not intent.** ChatGPT is the second-largest agent by requests but has a small share at checkout, while Claude does the opposite. Vendor-level rules miss this.
- **The mix shifts fast.** Muse’s share of agent cart and checkout requests moved from 49% to 58% within one weekend.

## Recommendations

### For retailers:

- **Set agent policy for cart and checkout**, not only for content. Define what agents can and cannot do on those pages.
- **Plan peak capacity for agents separately.** Agent spikes are sharper and fade faster than human traffic.
- **Judge agents by behavior, not request volume.** Look at where they go and what they do, and review the mix after every major sales event.
- **Validate identity beyond the user-agent string.** Verify agents against published IP ranges and standards such as Web Bot Auth.
- **Measure value by outcome.** Compare agent activity with referrals and conversions before deciding who to allow.

### For shoppers:

- **Limit what you delegate**. Use spending limits and tokenized or virtual payment methods rather than sharing card details with an agent.
- **Check where an assistant sends you**. AI-referred shopping is growing fast, so confirm the retailer’s domain before entering account or payment details.
- **Compare the confirmation with your request**. Peak-day deals move quickly, so check that the order matches what you asked the agent to buy.

## Conclusion

Black Friday 2026 showed AI agents growing nearly twice as fast as human shoppers and reaching deeper into the customer journey, with AI-agent checkout requests up 77%. Meta’s Muse led on volume, Anthropic’s Claude over-indexed at checkout, and ChatGPT and Gemini shaped how shoppers arrived.

Our advice for the next peak: set rules for transactional flows, plan agent capacity separately, and judge agents by what they do. The mix will keep shifting, so static rules won’t hold.

## Additional details

Description: AI agents grew nearly 2x faster than humans on Black Friday 2026, with checkout requests up 77%. See which agents shopped and how retailers should respond.
