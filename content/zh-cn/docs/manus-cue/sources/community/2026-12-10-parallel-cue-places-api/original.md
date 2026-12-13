来源：https://parallel.ai/blog/personal-agents
取文：2026-12-13，直接下载；只节选导语、性能说法、Cue 客户案例一节与四类结构化结果清单，Tomo 案例、Monitor 与代码示例未收

[视频：Parallel for Personal Agents 演示](https://parallel.ai/blog/personal-agents)

Adoption of personal agents is growing fast. People ask them to plan trips, compare products, find a place to eat, and watch for the right moment to buy. These tasks need information that is current to the minute: live fares, product stock, opening hours.

General web search doesn't carry that data reliably. So agents today spin up browsers in the cloud and go to the source: the booking portal, the store page, the map listing. It's functional, but it's slow. Consumers, and thereby their agents, expect rapid and reliable responses. Moreover, once these applications grow to a meaningful customer base, the cost for each click, scroll, and page render in tokens becomes unreasonable. Agents need specialized tools that supply both the freshness and reliability consumers demand, and help personal agent providers maximize their token-efficiency.

Today we're releasing the next evolution of **Parallel Search**, built for these tasks. Our web index now covers products, flights, hotels, and places with live, structured data. An agent gets the answer in one call. No rendering, no clicking, no parsing.

**Parallel** gives agents the answer directly. In side-by-side tests on the same research tasks, **Parallel** was **14x faster and 4x cheaper** per correct answer compared to computer use, with accuracy that matched or exceeded it.

## Manus researches locations 300x faster with Parallel

![Cue by Manus Trip Planner on mobile showing Itinerary Assistant, Packing Assistant, and Booking Assistant collaborating on a 3-day Kyoto trip with temples, shopping, and local food.](images/img-01-7d09b0.webp)

> “Finding local information is one of the most common things our users ask Cue, our personal agent to do, and it used to mean minutes of map browsing and page-by-page research done by an agent using a browser. With Parallel’s Places API, Cue cuts through that process to quickly surface useful local options, with structured results it can use right away—making it easier for users to find the right places.”
>
> Tao Zhang, Co-Founder and Chief Product Officer, Manus

**Cue by Manus** uses **Parallel’s Places API** to pull structured local options into its Trip Planner in about 2 seconds.

**Parallel for Personal Agents** returns structured, live results across the categories people ask about most:

- **Shopping:** product listings with prices, availability, and images, with links to the store's product page
- **Places:** restaurants and businesses with opening hours, contact details, and locations
- **Flights:** live fares and schedules, with links straight to where you can book
- **Hotels:** availability, nightly and total prices, and photos, with direct booking links

Every result is built for machines. Agents get clean, structured data in a single call, with no page rendering, clicking, or parsing.
