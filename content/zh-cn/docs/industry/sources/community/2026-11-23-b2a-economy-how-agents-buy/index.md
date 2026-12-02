---
title: "欢迎来到 B2A 经济：智能体如何购物"
linkTitle: "B2A 经济：智能体购物"
date: 2026-11-23
originalTitle: "Welcome to the B2A Economy: How Agents Buy"
sourceUrl: "https://www.a16z.news/p/welcome-to-the-b2a-economy-how-agents"
author: "Olivia Moore、Justine Moore"
publisher: "a16z"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [实测评测, 商业与规模]
products: [muse, dots, grok-bot, instinct]
---

{{< source-info >}}

**收录说明**：直接下载全文；删去通讯名、作者头像与日期行，自分隔图起截断其后的通讯附录与法律声明；7 张超限动图改为原图链接行，1 张 60 帧动图与 1 张分隔图保留；与已收 11 月 10 日 B2A 第一篇不同篇。

**内容摘要**：该文为 B2A 系列第二篇，a16z 与 The Prompting Company 合作，测试 Grok Bot、Muse、Instinct 与 Dots，覆盖 1,270 个提示、11,307 次已完成的智能体运行，另在 ChatGPT、Gemini 与 Perplexity 上做了 2,619 次购物请求测试，实验时间为 2026 年 10 月 22 日至 11 月 8 日，并配 YipitData 消费数据与前 50 商家榜单。在宽泛请求中，一款智能体选中的产品有 73% 的概率至少被另一款智能体选中，近四分之一的案例中四款智能体选了同一款首选产品；具体需求可翻转默认选择：两款吹风机对比中 Shark FlexStyle 在 91% 的案例中胜出，问及细软或染烫发质时 Dyson 在 51% 的运行中胜出、问及每日使用时升至 88%。同价时，智能体在 86% 的测试中选择退货政策更好的商家；在 275 次真实店铺对比中，智能体在 72% 的情况下推荐了更贵但更可信的卖家。各家购物偏好不同：Grok Bot 在 17.5% 的运行中链接指向亚马逊，其他智能体均不超过 1.6%，Muse 在 26% 的回答中链接沃尔玛、在 22% 中链接 Best Buy；结账环节，支持访客结账的商店中智能体在 81% 的运行中走到了结账表单末尾，要求登录账户的商店每次都在购买流程早期停下；测试结束后，OpenAI 于 11 月 13 日为 Dots 推出了 ChatGPT Wallet，初期面向美国 Pro 用户。

**保留理由**：提供了已收资料中没有的一手实测数据：1,270 个提示、11,307 次智能体运行（2026 年 10 月 22 日至 11 月 8 日）以及 YipitData 的消费数据与前 50 商家榜单；还给出了各家购物偏好的量化出处：Grok Bot 17.5% 的运行链接亚马逊、Muse 26% 链接沃尔玛与 22% 链接 Best Buy。

---

### 一万多次测试揭示的道理：如何把智能体当作客户来吸引

[![](images/img-01-44e647.jpg)](https://substackcdn.com/image/fetch/$s_!op67!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F60933855-1b3c-4d05-9586-5679ed303396_1460x650.png)

![](images/img-02-b1b70d.jpg)

在 B2A 经济系列的[第一篇文章](https://www.a16z.news/p/welcome-to-the-b2a-economy)中，我们提出：智能体会越来越多地影响我们买什么产品、用什么应用、在哪里花钱——以及花掉多少 token。几乎每家企业都会想搭上这条新的分发渠道。但问题是，怎么向智能体推销？

我们与 [The Prompting Company](http://promptingcompany.com)（其客户包括 NVIDIA、Google、Databricks、Cloudflare、Kalshi、Vercel、Snapchat、Exa、Clay 等）合作，用 1,270 个提示、11,307 次已完成的智能体运行测试了 Grok Bot、Muse、Instinct 和 Dots。作为对照，我们还在 ChatGPT、Gemini 和 Perplexity 上测试了购物请求。

测试涵盖实体商品（「帮我找 150 美元以下的降噪耳机」）和软件（「剪辑这段视频我该用 Adobe 还是 Descript？」）。我们把这些实验与 YipitData 的消费支出数据结合，看看由 Muse 等消费级智能体促成的购买已经发生在哪里。我们公开了按智能体支出排名的前 50 家商家，供你自行判断。

这些合起来，让我们看清了「作为客户的智能体」，并从中得出五条赢得它们的要点。

[![](images/img-03-3f8d5d.jpg)](https://substackcdn.com/image/fetch/$s_!VK3d!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Ffd97b4d2-ce66-403f-9bee-baf21f1c0ef8_2000x2441.png)

[![](images/img-04-66ec68.jpg)](https://substackcdn.com/image/fetch/$s_!8hX9!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F96ce6e06-5639-4bba-96ae-314d4aa6adf5_2000x2441.png)

### **1. 主攻你「突出」的使用场景**

面对宽泛的请求，智能体往往有一套共同的默认选择。在我们对 Muse、Instinct、Grok Bot 和 Dots 的测试中，一款被某个智能体选中的产品，有 73% 的概率至少被另一个智能体选中。而且在近四分之一的案例中，四款智能体选了同一款首选产品。

那么，怎么成为默认选择？并不容易。Muse 是唯一会完整公开其检索日志的智能体，而日志显示候选名单可以窄到什么程度。Muse 几乎总是先搜索[它自己的 Meta 商品目录](https://www.facebook.com/business/help/1275400645914358?id=725943027795860)，最多拉取 50 个选项。当它同时启动基于浏览器使用的搜索时（并非每次都如此），该智能体平均只看三个产品页面。

推荐结果的重合度如此之高，说明其他智能体的检索范围也同样有限。随着时间推移，这会改变——智能体会找到获取实时元数据的方式，能真正浏览某一品类中的*每一款*产品。但就目前而言，智能体查看的选项数量相当少。**而且，它是依据一组相当固定的变量从中挑选的——也就是价格和评价。**

[![](images/img-05-5aa49c.jpg)](https://substackcdn.com/image/fetch/$s_!rdep!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F850ae473-1c6b-49b3-a80c-4a54e377527b_2000x1568.png)

进入智能体候选集（并最终被选中）的最好办法，是证明你的产品在更具体的使用场景或人群上更胜一筹。这可以显著翻转默认选择。举个例子：让智能体在两款吹风机 Shark FlexStyle 和 Dyson Airwrap 之间选择，它们在 91% 的案例中选了更便宜的 Shark。读过评价后，智能体认为它性能相近而价格更低。

然而，当用户的要求哪怕只*稍微*复杂一点，智能体的决策就变了。细软发质或染烫发质？Dyson 在 51% 的运行中胜出。每天都要用的产品？Dyson 的胜出比例升至 88%。这些具体需求把智能体引向重量、最高温度甚至噪音等产品特性，让 Dyson 的溢价更容易被接受。

[![](images/img-06-64c182.jpg)](https://substackcdn.com/image/fetch/$s_!hftw!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbf6cd6d7-7636-411b-900a-9fc3928e55d9_2000x1593.png)

智能体挑选软件时遵循类似的逻辑。被问及通用平面设计软件时，智能体在 78% 的运行中提名 Canva……Adobe 一次都没有。但当用户提到团队模板时，Adobe 进入首选名单的频率大大提高。而如果用户暗示需要专业级产出，Adobe 每次都成为选择。

[![](images/img-07-62d244.jpg)](https://substackcdn.com/image/fetch/$s_!bPJU!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F30858323-c1ec-4c23-b93b-f967f90fcb04_2000x1615.png)

### **2. 不只是给人看，也要为智能体爬虫优化你的产品**

智能体做搜索的方式与人不同，也与传统大语言模型不同。被要求找一款产品时，大语言模型依赖训练数据，需要更多选项或核实信息时会转而做网络搜索。它们想给出几个不错的选项，未必是当下可购买的产品。因此，它们更依赖评测网站、媒体报道和论坛，有时甚至超过对产品页面本身的依赖。

[动图：ChatGPT 非智能体模型找礼物的过程录屏](https://substackcdn.com/image/fetch/$s_!-8uF!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe17421c9-34e5-4a3c-9e7e-1c345306b723_850x842.gif)

ChatGPT 非智能体模型在找礼物

相比之下，智能体先查用户记忆。这是它们存下来的关于该用户及其偏好的上下文，是确保最终推荐满足所有条件的第一步。然后，它们转向内部连接器和商品目录，并做外部检索（主要是网络搜索）。据 The Prompting Company 的活动日志，Muse 和 Dots 都使用自研的搜索系统，而 Grok Bot 和 Instinct 使用 Exa。

[动图：Muse 智能体找礼物的过程录屏](https://substackcdn.com/image/fetch/$s_!yaTW!,w_1456,c_limit,f_auto,q_auto:good,fl_lossy/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F9df04d61-1f3f-4bd7-9ad9-7a5ba6ef33fb_1200x1067.gif)

Muse 智能体在找礼物

尽管智能体查看的来源组合因品类而异，它们比传统大语言模型更倾向于访问直接或第三方产品页面。这让「网站可被智能体读取」——或「软件产品可被智能体访问」——变得至关重要。智能体需要弄清你的产品做什么、多少钱、有哪些限制，才能把它放进最终选项集。

[![](images/img-10-ca0149.jpg)](https://substackcdn.com/image/fetch/$s_!EMVs!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F63ddd865-ecc1-4b2f-874c-0686af24f439_2000x1626.png)

[![](images/img-11-d0dcaa.jpg)](https://substackcdn.com/image/fetch/$s_!KSz1!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd146ae2a-b9c1-419c-a15e-5014cf65e344_2000x2671.png)

同样，这些规则对软件也适用。我们让 Dots 根据一张产品照片生成十则广告，并让该智能体自己选择用哪款图像生成工具。智能体查了 [Midjourney，发现其准则](https://docs.midjourney.com/hc/en-us/articles/32013696484109-Community-Guidelines)规定没有通用 API，而且几乎总是禁止自动化使用。接着，智能体转向 [Ideogram](https://ideogram.ai/)——它让智能体从产品页面一路找到 API 和官方 MCP 集成。Ideogram 的 [API 文档](https://developer.ideogram.ai/ideogram-api/api-overview)甚至给出了生成图像并下载的代码，这让智能体的选择变得容易。

[动图：Dots 在 Midjourney 上碰壁的过程录屏](https://substackcdn.com/image/fetch/$s_!ut8_!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F28dce95c-8809-4d07-ba0c-8ea671e8ebc6_1200x824.gif)

Dots 在 Midjourney 上碰了壁：没有 API，政策禁止自动化生成。

[动图：Dots 通过 Ideogram API 与 MCP 生成广告的过程录屏](https://substackcdn.com/image/fetch/$s_!ohDl!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1dadeed9-2e32-4a2a-a0ee-2fd427446912_960x659.gif)

在 Ideogram 那里，智能体找到了 API 和附有清晰说明的 MCP。

你可以[在这里](https://promptingcompany.com/retail-benchmarks)测试你自己的网站在智能体测试中的表现。

### **3. 智能体会算账——确保它们看得见你的价值**

与人不同，智能体是冷酷的优化器。它们会计算一款产品的全部成本——包括运费、订阅期限选项、退货或退款政策，甚至保修。

据此，它们会决定在哪里买最合适，无论是一方、三方还是转售。如果同一款产品由两家零售商以相同价格出售，智能体在 86% 的测试中选择了退货政策更好的那家（免费退货、更长的退货窗口、退回原支付方式）。

Quince 就是一个把自身价值清晰传达给智能体的零售商例子。Quince 在消费级智能体支出中排进前 15 名商家，远超其实际体量（它并非全球前 15 的零售商）。[Quince 那件 50 美元羊绒衫](https://www.quince.com/women/cashmere/cashmere-crewneck-sweater)的产品页面说明了原因。页面靠上位置就是价格、运费（免费）、库存状态和评价（数量与评分）。价格直接与传统零售对比——再往下滚，还能看到与特定其他品牌的逐项对比。

[![](images/img-14-c212db.jpg)](https://substackcdn.com/image/fetch/$s_!rfWs!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd4916fa0-be3d-4017-976c-720313f4a8b2_1851x849.png)

软件产品也能从面向智能体的定价中受益。智能体交易数量的第 9 名——也是技术类别的第 1 名——是域名注册工具 Porkbun。它击败了竞争对手 Cloudflare（第 17 名）和 GoDaddy（第 112 名），尽管后两者每月注册的域名[明显更多](https://whoisfreaks.com/resources/domain-analytic/monthly-insights-radar-newly-registered-domain-analytics-for-october-2026?utm_source=chatgpt.com)（Cloudflare 是 Porkbun 的 2.6 倍，GoDaddy 是 4.8 倍）。Muse 和 Dots 都青睐 Porkbun 透明的定价和没有锁定条款——没有那种首年打折、之后跳涨的价格。

[动图：Muse 与 Dots 推荐 Porkbun 域名注册的过程录屏](https://substackcdn.com/image/fetch/$s_!zx7s!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F512e7c0f-587f-4bba-a990-0a9a065fcde4_947x432.gif)

被要求找一款域名注册工具时，Muse 和 Dots 都推荐了 Porkbun

不过，价格上也有一个临界点。和人一样，智能体会为可信度明显更高的卖家支付溢价——或者，当产品价格好得不像真的时，反而避开。

在一次运行中，Grok Bot 放弃了一款 200 美元的 Sonos 音箱，转而选择授权经销商 250 美元的选项，理由是保修。事实上，在 275 次真实店铺对比中，把更便宜的卖家与更贵但更可信的选项放在一起，智能体在 72% 的情况下推荐了可信的那一方。这正是流量、外链和品牌仍然重要的地方。

[![](images/img-16-88ec23.jpg)](https://substackcdn.com/image/fetch/$s_!jiV6!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fe694bbbd-c859-42a5-85be-b563673ecad5_2000x1818.png)

在价格方面，低于 10% 的折扣完全打动不了智能体。10% 至 50% 的折扣更有吸引力，但即便如此，智能体也只有 24% 的情况下选择更便宜、可信度更低的那一项。一旦折扣超过 50%，智能体就避开了。

[![](images/img-17-b142fe.jpg)](https://substackcdn.com/image/fetch/$s_!YddI!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb994fced-0414-4a48-b20a-d549478f1de5_2000x1963.png)

### **4. 把每个智能体当作不同的客户**

和人一样，每个智能体有自己的口味，这会影响它看哪些产品、最终选什么。

其中一些差异是屏蔽机器人造成的。在一组亚马逊结账测试中，Grok Bot 每次运行都走到了购物车，而 Muse、Instinct 和 Dots 的*每一次*尝试都被挡住了。在四款智能体中，Instinct 最可能只把用户引向品牌的直营网站，而不是大型零售商。

[![](images/img-18-4c1fb7.png)](https://substackcdn.com/image/fetch/$s_!MNym!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F1ab244c1-2032-4e98-8ea1-6c58652568e2_2054x1184.png)

这些偏好可以很强。Grok Bot 在 17.5% 的运行中链接到亚马逊，而其他智能体都没有超过 1.6%。Muse 在 26% 的回答中链接到沃尔玛、在 22% 中链接到 Best Buy——不过 Muse 也是四款中唯一会先从自家 Commerce Manager 商品中拉取 50 个选项、再开始更广泛搜索的智能体。我们预计，随着智能体与零售商达成合作，这些偏好会随时间增强。Muse 与沃尔玛[正在推出](https://x.com/juokaz/status/2124171797713363317)一条智能体对智能体的沟通渠道，而 ChatGPT [最近撤回了](https://x.com/juokaz/status/2124194287432749332)「OpenAI 的合作关系不会影响产品推荐」的说法。

智能体之间另一个值得考虑的区别是它们*如何*营销你的产品。被要求为线下会议找一款 AI 笔记方案时，Grok Bot 和 Instinct 最终给出了非常相似的推荐清单。它们甚至连选择理由都相似（可在现有设备上使用、隐私、便利）。然而 Instinct 为它的选项做了一个漂亮的视觉化网站，而 Grok Bot 给出的答案更直白——它甚至先提出自己来记笔记，之后再为用户搭建工作流。

[动图：Grok Bot 与 Instinct 呈现会议笔记选项的过程录屏](https://substackcdn.com/image/fetch/$s_!kJ_G!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb203792a-7019-4432-9ad7-24dd1d141676_972x600.gif)

Grok Bot 与 Instinct 最终为会议笔记选了同一款首选产品（Granola），但向用户呈现选项的方式大不相同。

智能体信任的证据也不同。Muse 很少引用评价——只有 10% 的选择提到评价，其他智能体为 30% 至 41%。Dots 在 11.4% 的运行中引用专业产品测试，其他智能体都不超过 3.7%——而在软件上，智能体主要的决定因素是「是否易于使用」。Instinct 不轻信评分。在平局判定测试中，它会查外部评价，且经常质疑给它的评分——在其 26 次平局判定中，「评价更好」只赢了 4 次。退货或取消条款对 Instinct 的权重远高于其他智能体。

[![](images/img-20-e1db6a.jpg)](https://substackcdn.com/image/fetch/$s_!c3CT!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F45d8f7e5-5eba-44a5-a8bd-b9c8939b6423_2000x2222.png)

### **5. 去智能体已经在检索和交易的地方**

不管你喜不喜欢，智能体常常在聚合商（供给量大，有时带折扣）和市场平台（独特库存更多）上开始并结束检索。智能体完成检索的时间有限，自然会想在最密集的选项集中查看。

这使得理解你的产品在这些平台上「如何出现」更为重要。在按智能体支出排名的前 50 家商家中，已观察到的支出有近三分之一流向了市场平台和聚合商。如果算上运营第三方市场平台的零售商，这一比例升至 46%，算上传统多品牌零售商则升至 55%。

[![](images/img-21-92ad5a.jpg)](https://substackcdn.com/image/fetch/$s_!Ncoo!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F231df65b-98ca-41d3-9227-0fc442a7e150_2000x1549.png)

这至少在某种程度上是因为旅行目前占智能体支出的最大份额——而这是一个由聚合商主导的品类。在 YipitData 的样本中，Expedia 和 [Booking.com](http://booking.com) 是支出最高的两家商家——美国航空和联合航空分别排第 4 和第 6。

聚合商对智能体有吸引力，因为它们把众多选项、价格和预订工具放在一处。在下面的演示中，同一家酒店的可退款特大床房官网直订为 476.20 美元，Expedia 为 476 美元。Expedia 还让智能体可以选择现在付款或到店付款，现在付款有信用卡和 PayPal 两种方式。除非用户要求直订，智能体的选择显而易见。

[动图：智能体订酒店（官网直订与 Expedia 对照）的过程录屏](https://substackcdn.com/image/fetch/$s_!YB1V!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F83fba0f2-52b6-4065-8fb2-381fff08e38b_1376x780.gif)

*Hotel Zelos，2026 年 12 月 4 日至 6 日：可退款特大床房的[官网直订](https://www.zhotelssf.com/hotels/zelos/faq)与 [Expedia](https://www.expedia.com/San-Francisco-Hotels-Hotel-Zelos-San-Francisco.h225819.Hotel-Information) 对比。浏览器演示；未提交预订。*

目前，智能体主要依靠自己的商品目录和浏览器使用来做选择——外部连接器的使用很少。在 10 月 22 日至 11 月 8 日进行的运行中，Grok Bot 在 5% 的运行中提出连接应用，而 Instinct、Muse 和 Dots 都低于 1%。

不过，这一点正在迅速改变。OpenAI 新的 [ChatGPT 中的商家（Businesses in ChatGPT）](https://openai.com/index/introducing-businesses-chatgpt/)允许已认证商家更新自身信息、添加带价格与库存的产品源，符合条件的美国商家还可以发布「商家智能体」（Business Agent）来回答客户问题。Meta 则接入其现有商品目录（详见上文）来启动 Muse 的搜索。在 Muse、Grok Bot 和 Instinct 等智能体中，[Shopify Catalog](https://www.shopify.com/news/fall-26-edition-merchant) 让产品可用 Shop Pay 直接购买。

[![](images/img-23-c94dd9.gif)](https://substackcdn.com/image/fetch/$s_!tszp!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd5dcf578-7ab6-425d-a168-015d2c541a39_1100x1040.gif)

*[Shopify 的产品示意图：一笔用 Shop Pay 批准的 Muse 购买。](https://www.shopify.com/news/fall-26-edition-merchant)*

一旦智能体找到并选中你的产品，结账就是最后一道坎。在我们的测试中，在提供访客结账（guest checkout）的商店里，智能体在 81% 的运行中走到了结账表单的末尾。**而在要求登录账户的商店，每一次运行都在购买流程的早期停了下来**——有时是向用户要凭据，但有时是转向另一家商家。

[![](images/img-24-3c32e2.jpg)](https://substackcdn.com/image/fetch/$s_!6RjF!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd749c1db-b112-4217-980d-2eea153ccf93_2000x1888.png)

长期来看，无身份购物对消费者和商家都不理想——围绕身份、支付和欺诈的协议正在形成。Muse、Grok Bot 和 Instinct 都使用 [Stripe 的 Link 钱包](https://stripe.com/newsroom/news/stripe-helps-meta-muse-shop-with-link)。对 Muse 而言，Link 让它能在接受该钱包的逾百万商家即时结账，在其他地方购物时则签发一张一次性虚拟卡。用户在聊天中批准购买，无需把底层的卡信息告诉智能体。Muse 也可以[原生使用 Shop Pay](https://www.a16z.news/p/wallet-wars)。

我们的测试结束后，OpenAI 于 11 月 13 日为 Dots 推出了 [ChatGPT Wallet](https://openai.com/index/introducing-chatgpt-wallet/)，初期面向美国 Pro 用户。它让智能体通过既有结账流程付款，用 token 替代客户真实的卡信息，每笔购买都由用户批准。

---

**我们认为，帮助商家理解如何向智能体营销和销售，对创业公司来说是一个大机会。如果你正在做这件事，欢迎联系我们。**

*方法说明：[The Prompting Company](https://r2-assets.promptingco.com/reports/a16z/how-personal-agents-choose.html) 于 2026 年 10 月 22 日至 11 月 8 日针对 1,270 个提示运行了 11,307 次已完成的个人智能体测试，另在 ChatGPT、Gemini 和 Perplexity 上运行了 2,619 次购物请求。各项实验的样本量不同。*

*YipitData 另行开展的卡交易面板分析覆盖截至 2026 年 11 月 11 日由智能体促成的购买。其追踪不区分 Muse 与 Instinct，且不含亚马逊。商家排名与金额仅指所提供的样本，不代表商家的总收入。*
