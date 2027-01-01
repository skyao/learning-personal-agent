来源：https://asiatechtimes.com/story/alipay-personal-ai-shows-why-slow-is-fast
取文：2026-12-31，直接下载

## Alipay's personal AI shows why slow is fast

Alipay's personal AI assistant signed up dozens of outside services in six weeks, WeChat among them. Not long ago, 155 apps refused ByteDance's screen-tapping phone agent. The difference is how the agent asks.

![Illustration: Lingguang's app icon at the centre of a ring of 10 connected services, each link marked with a green check](images/img-01-1f7e2c.jpg)

*Every line is a signature: Lingguang's 79 connectors were negotiated service by service, each with the user's authorisation. (December 31, 2026)*

On 29 December Ant Group [reported](https://www.businesswire.com/news/home/20261229134301/en/Ant-Groups-Personal-AI-Assistant-Lingguang-Surpasses-10-Million-Delegated-Tasks-in-60-Days) that Lingguang, Alipay's personal AI assistant, had carried 10 million delegated tasks in the 60 days since version 2.0 went out. The release spent most of its length on what people hand to an assistant. It also carried a smaller figure that is easy to pass over: 79. That is how many outside services Lingguang is connected to, up from a handful when 2.0 launched on 27 October.

For a personal agent, that list is the product. A model can draft a trip; it takes a calendar invitation, a flight booking and a merchant's till to carry one out. This year every assistant has arrived at the same question, and it is not about models. It is how many companies will let the agent in.

![Three-column comparison with the Lingguang, Muse and Doubao app icons: negotiated connectors versus an open platform versus screen tapping](images/img-02-b6dbd1.png)

Figure 1. Three ways to reach another company's app. Lingguang's connectors are negotiated service by service and run under Ant's APASS infrastructure; Muse's connector platform is open to developers, with custom connectors through MCP and the agent in an isolated VM; Doubao's phone agent read the screen and tapped through apps and was discontinued on 14 December 2026. Icons: official app icons, Apple App Store. Sources: Ant Group release (29 December 2026); Meta and Amazon statements; Asia Tech Times, 16 December 2026.

China has already answered the question the hard way. On 14 December ByteDance's Doubao phone team said the system-level agent on its phones, which read the screen and tapped through apps the way a person does, would go offline that night. The second-generation handset had been on sale for 89 days. On the way down it carried a list: 155 apps that had refused to let the agent operate them, WeChat, Taobao, Alipay, Meituan and Xiaohongshu among them. We covered [that story](https://asiatechtimes.com/story/bytedances-89-day-phone-is-its-third-quick-exit) on 16 December.

Ant's assistant went at the same market from the other side. It does not read screens. It arrives through connections that each service signed off on, carrying an authorisation the user granted, with the credentials kept out of the model's reach.

## The list

Lingguang started in November 2025 as a do-things answer machine: ask for a chart, a 3D model or a small working app, and get one. Version 2.0, released on 27 October, moved the point of the product. The tab that runs the show is called [Help Me Manage](https://asiatechtimes.com/story/ant-group-releases-lingguang-2-0-china-s-answer-to-meta-s-muse). An errand handed over in a sentence becomes a job on a cloud host: it keeps running after the app closes, checks back on a schedule, and reports when the user has to decide.

The connector list is the other half of that promise, and Ant has built it in public steps ever since.

![Step chart: Lingguang's connectors rise 40, 47, 54, 63, 79 between 4 November and 8 December; a timeline of Meta's announced Muse milestones below](images/img-03-5c1886.png)

Figure 2. The connector sprint. Top: external services connected to Lingguang, on Ant's published counts, 40 (4 November), 47 (12 November), 54 (20 November), 63 (3 December) and 79 (8 December), with Alipay AI Pay following on 9 December. Bottom: the connector news Meta has announced for Muse, from its 8 September launch to the seven business connectors announced on 10 December. Meta does not publish a count of in-app connectors; independent trackers put the list anywhere from about 80 to 300+ in December, varying by account. Source: Ant Group announcements via Chinese tech press (November-December 2026); Meta announcements; tracker counts, December 2026.

November's additions were the errands of a commute. Mid-month came the channel the industry had watched for: WeChat, through its [ClawBot](http://www.geekpark.net/news/373856), and QQ, through bots. They were the first places outside Lingguang's own app where a user could send a task. December spread the list across the rest of the day, and then to the till: Alipay's in-conversation checkout, which Ant calls [AI Pay](https://m.techweb.com.cn/article/2026-12-09/2981209.shtml), closed the loop from the errand to the order, and to the payment.

In the same weeks, [Chinese tech press reported](https://technode.com/2026/12/09/ant-merges-lingguang-and-abao-development-teams-to-focus-on-personal-ai-agents/) that Ant had merged Lingguang's team with the team behind Abao, the previous AI assistant inside Alipay. On 29 December came the first visible result: Abao began to be [upgraded into Lingguang](https://36kr.com/newsflashes/4133100510242562). In time the assistant will be a left swipe away on the home screen of the country's popular payments app.

## How the permission is written

What sits behind the list is the argument for why the services agreed. Every connector is an authorisation granted per service, scoped to a purpose, and revocable at any moment. The keys that execute a task are held in escrow by [APASS](https://aipay.alipay.com/act/apass/infra), the trusted-agent infrastructure Ant built for the 2.0 generation. Lingguang can act on an authorisation without ever holding the password. Payments go further: even inside an authorised errand, each payment is confirmed by the user in person, by fingerprint or payment password, and it runs through the risk controls that stand behind Alipay, the anti-fraud system of a payments network.

For a merchant, or for a messaging platform, the difference is between an agent that replaces the front door and a customer who arrives with the owner's consent. "Surpassing 10 million Delegated Tasks is an important milestone, but it is just the beginning," Cai Wei, Head of Lingguang, said in the release. "The true value of a personal AI agent lies in its ability to reliably take on continuous, real-world responsibilities." He said the company would keep expanding its connectors "while maintaining our strict baseline of secure authorization".

## The counterpart

[Meta's Muse](https://techcrunch.com/2026/10/07/metas-muse-launches-on-ipad-just-a-month-after-its-mobile-debut/), launched on 8 September, plays the same game from the other side of the Pacific, and the contrast is plain. Within a week of its iPhone debut it was the top free app on Apple's US store, and by its October earnings call Meta put sign-ups past ten million, with shopping being the favourite use. Muse reaches other companies' software the open web's way. Meta opened a connector platform where developers submit their apps; a user can also wire a custom connector through MCP; the agent runs inside an isolated secure VM. The catalogue is broad and its edges are fuzzy: Meta does not publish a count, and the trackers who keep one disagree by hundreds.

The permission Muse needs is the kind nobody signs. It lasts until the agent meets an owner willing to say no. Amazon said no on 20 September, twelve days after launch, cutting the assistant off from its store on the ground that it had neither identified itself nor been authorised. The two sides are still talking; Amazon's chief executive has spoken of a "fair exchange of value", and [Meta's own default](https://www.geekwire.com/2026/DO-NOT-SEARCH-AMAZON-METAS-MUSE-NOW-SHOPS-ELSEWHERE-BY-DEFAULT/) now steers Muse away from Amazon product pages. A [Reuters](https://www.reuters.com/technology/can-an-ai-shopping-assistant-make-santas-job-easier-2026-11-30/) shopping test in November met login walls and bot-blockers at several of the largest American retailers. The open web has doormen too.

## What the catalogue says

![Two columns of connector categories: Lingguang's consumer services and Muse's workplace applications, with examples](images/img-04-21fbab.png)

Figure 3. Two catalogues. Examples from Lingguang's company-published 79 connectors and from Muse's announced and tracker-observed connectors; Meta publishes no full list. Source: Ant Group announcements via Chinese tech press (November-December 2026); Meta announcements; independent trackers, December 2026.

Read side by side, the two catalogues describe two lives. Lingguang's connections gather around the wallet and the day: payments and merchants, travel, food and coffee, the chat apps where a task starts, the notes and markets where it is researched. Muse's announced list gathers around the desk: mail and documents, engineering and code, the accounting and support software of a small business, and Meta's own apps. One assistant sells errands, the other a workplace.

## The walls remember

The Doubao refusals were not random.

![Bar chart of the 155 apps that refused Doubao's phone agent by owner, beside the list of connectors from the same owners that signed with Lingguang](images/img-05-5977d1.png)

Figure 4. The wall and the door. Left: the 155 apps that refused the Doubao AI phone's screen-tapping agent, by owner (Tencent 66, independent 34, Alibaba 23, Kuaishou 14, Meituan 11, Ezviz 7), on ByteDance's list of 14 October 2026. Right: connectors later announced by Lingguang from the same ecosystems. Source: ByteDance list via Caixin and 36Kr; Asia Tech Times, 16 December 2026; Ant Group connector announcements.

Tencent's apps made up the largest block of the 155, and the biggest chunks after that belonged to Alibaba, Kuaishou and Meituan. Within two days of the first Doubao phone going on sale in December 2025, users reported being logged out of WeChat for an "abnormal environment". Pony Ma, Tencent's chief, later called screen-reading agents a "black-market plug-in" method, "extremely unsafe and irresponsible". ByteDance wrote a protocol under which apps could declare what an agent may touch; the refusals came anyway. [StepX](https://asiatechtimes.com/story/bytedances-89-day-phone-is-its-third-quick-exit), a rival AI phone launched in October, took the opposite route, connecting through app-supplied APIs over MCP and A2A, and announced close to a hundred partners.

The economics explain which door opens. An agent that taps through an app skips its home page, its feed and the advertising slot that pays for both. An agent that arrives through an API, with the user's escrowed credential and a transaction path to the merchant, is another sales channel. WeChat refused the tapping agent in December 2025 and opened its ClawBot channel to Lingguang the following November. The same market answered the same question twice, and changed its answer with the method.

## What ten million tasks show

![Line chart of delegated tasks hosted by Lingguang: 1.16m at week 1, 3m+ at week 2 and 10m at day 60](images/img-06-b1f8cd.png)

Figure 5. Ten million errands in sixty days. Delegated tasks hosted by Lingguang, cumulative and company-reported: 1.16m at week 1 (IT Home, 8 November), 3m+ at week 2 (Chinese tech press, 8 December) and 10m at day 60 (Ant release, 29 December); 2.8 errands running at once for the heaviest users; weekly active users per QuestMobile.

The usage numbers in the 29 December release reduce to one sentence: people are handing over errands faster than they did in the app's first year. Two categories lead, personal finance and consumption, then work and study; the busiest users keep nearly three errands running at once. [QuestMobile](https://www.questmobile.com.cn/research/report/2132734897881710593)'s weekly figures put Lingguang among the ten most used AI-native apps by the second week of 2.0.

## Slow in the short run, faster in the long run

Negotiation is slower than the alternatives: six weeks of announcements produced 79 connections, where an open web presents millions of pages to whoever walks in. Muse reached its ten million on breadth that needed no signatures. Lingguang's depth sits where its owner already holds the wallet.

The bet is that permission compounds. A connector a service signed is a connector a service will defend; a blocked agent has to negotiate its way back in, as Meta is doing now. For anyone building out an ecosystem of partners, slower in the short run can be faster in the long run. At the end of this year the scoreboard reads 79, with WeChat among the signatures.
