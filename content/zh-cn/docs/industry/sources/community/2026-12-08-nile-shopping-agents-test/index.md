---
title: "如何让 Muse、Instinct 与 ChatGPT Dots 买你的产品"
linkTitle: "Nile：三款购物实测"
date: 2026-12-08
originalTitle: "How to Get Your Products Bought by Meta Muse, Instinct and ChatGPT Dots"
sourceUrl: "https://nile.app/blog/meta-muse-instinct-dots-shopping-agents/"
author: "Zhao Hanbo"
publisher: "Nile"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-13
tags: [实测评测, 商业与规模, 连接器]
products: [muse, instinct, dots]
---

{{< source-info >}}

**收录说明**：直接下载后用 extract.py 抽取，删去文末分享与相关文章，图片已本地化。厂商博客、商家视角；本篇发布于 12-08，为此前轮次漏收，本轮补收。原文存于 original.md，已翻译。

**内容摘要**：同一组 5 个带具体条件的购物请求（防水宽脚越野鞋 150 美元内、无香保湿霜、床垫垫、老年犬关节咀嚼片、再生材料背包）逐字发给三款，Dots 与 Instinct 在 12-07、Muse 在 12-08 实测，三款首选仅 1/5 相同（Merrell 越野鞋）。Dots 慢（60 秒至 2 分钟）给 1 至 2 个核查细的选项，Instinct 快（10 至 15 秒）给 4 至 6 个并列明未核实项，Muse 先约 10 秒给初答、再浏览 2 至 8 分钟定 3 至 4 张商品卡且常推翻初答。商家侧对照：Muse 走 Shopify Catalog 加自有浏览、Shopify 店内结账默认开；Instinct 经 Shopify 合作走 Shop Pay 并抽成（费率未公开）；Dots 读公开网页加商品 feed、ChatGPT Wallet 逐单批准。局限自述：每题只问一次、Muse 晚一天且为欧盟账号、三账号均在美国外、未测店内结账。

**保留理由**：三款同题购物实测加商家侧数据、结账与收费对照，是已收 Forter 与 Merkle 购物实测之外的商家视角一手材料。

---

如何让 Meta Muse、Instinct 与 ChatGPT Dots 买你的产品

Muse 在 40 天内美国下载量达到 1000 万，而购物是人们最常使用它的用途。以下是 Muse、Instinct 与 ChatGPT dots 如何发现并购买产品，以及适用于三者的五项检查。

作者 [Zhao Hanbo](https://nile.app/blog/authors/zhao-hanbo/)，2026 年 12 月 8 日首次发布，2026 年 12 月 8 日更新

![三款个人购物智能体 Muse、Instinct 与 ChatGPT dots，各自从不同来源读取同一家商店的产品。Muse 读取 Shopify 与 Meta 商品目录，Instinct 读取 Shopify Catalog 与评测网站，dots 读取商店的产品页与产品 feed。](images/img-01-5ce30e.png)

## 要点

- 每个智能体从不同来源读取你的产品：Muse 从 Shopify 与 Meta 商品目录，Instinct 从 Shopify Catalog 与评测网站，dots 从你的产品页与产品 feed。
- 同一个购物请求，不同智能体常常给出不同品牌。在我们的测试中，Muse、Instinct 与 dots 在五个请求里只有一个的首选相同。
- 被跳过的产品大多不是被封禁，而是缺少购物请求所问的属性。
- Muse 的订单会出现在你的 Shopify 后台，但不会出现在 GA4。

Meta 的 Muse 在最初 40 天内美国下载量突破 1000 万。据 Sensor Tower，此前只有 11 款其他应用增长这么快，其中大多是手机游戏。ChatGPT 在它自己的最初 40 天里达到 370 万。

人们用 Muse 做什么，比有多少人拥有它对你更重要。在 10 月的财报电话会上，Meta 说购物是人们使用 Muse 最常见的用途。超过四分之一的用户用它购物，平均单笔消费超过 200 美元。

不止 Muse 一家。Instinct 是人们通过 WhatsApp 发消息的独立智能体，ChatGPT dots 是 OpenAI 在 ChatGPT 内的智能体，它们做同样的事。三者都是个人购物智能体（personal shopping agent）：为一位购物者服务，记住这个人喜欢什么，并能完成购买。我们的判断是，越来越多的网购会在这类智能体里开始，且常常也在其中完成。

它们从能读取、能结账的商店购买。如果你在 Shopify 上卖货，Muse 已经能看到你的商品目录并默认在其中结账。Instinct 通过 Shop Pay 付款，dots 则把购物者送到你自己的产品页。所以大多数品牌不需要申请任何东西。你需要做三件事：不要封禁这些智能体，让你的产品能回答具体的请求，并确保结账能走完。

*最后核实：2026 年 12 月 8 日。这个领域每月都在变，我们每月第一周更新本页。*

## Muse、Instinct 与 ChatGPT dots 如何发现并购买产品？

三者都能替购物者购买。不同之处在于它们从哪里获取产品数据，以及如何付款。Muse 依赖 Shopify Catalog 加上自己的浏览。Instinct 与 Shopify 合作，用 Shop Pay 付款。Dots 读取开放网络，用 ChatGPT 钱包付款。

**Meta Muse** 自 2026 年 9 月 8 日起在美国上线，此后已进入加拿大、新加坡、澳大利亚、英国与欧盟。当购物者提出需求时，Muse 会搜索 Shopify Catalog，也会自行浏览商店网站。Profound 在 10 月初测试它时，两条路径都汇入了最终候选清单。对 Shopify 商店，Muse 能在从不把购物者送到你网站的情况下完成结账。

**Instinct** 来自一家独立创业公司。它在 9 月底与 Shopify 合作，自 Shopify 的 Fall '26 Edition 起可用 Shop Pay 结账。不过它并不只依赖 Shopify。在我们的测试中，它还从品牌网站、大型零售商与评测网站取数。在 9 月的一档播客中，其创始人说商家要向 Instinct 支付每笔销售的分成。费率未公开。

**ChatGPT dots** 是 OpenAI 在 ChatGPT 内的个人智能体。自 11 月 13 日起，它可用 ChatGPT Wallet 付款，那是购物者为每笔购买逐一批准的存储卡。目前 Wallet 只对 Pro 套餐的美国用户可用。OpenAI 给商家的建议很短：提交产品 feed，并让它的签名智能体请求通过你的机器人防护。在我们的测试中，dots 把购物者直接送到商店的产品页。

如果你想看更大的图景，我们的 [AI 购物智能体指南](https://nile.app/blog/ai-shopping-agents/) 会讲清智能体进入商店可走的三条路径。以下是三者目前的对照。

|  | Meta Muse | Instinct | ChatGPT dots |
| --- | --- | --- | --- |
| 产品数据来自哪里 | Shopify Catalog、Meta 商品目录，以及自行浏览商店网站 | Shopify 合作，加上网页、零售商与评测网站 | 网页，加上提交给 OpenAI 的产品 feed |
| 购买如何发生 | 对 Shopify 商店，在 Muse 内结账，默认开启 | 通过 Shopify 合作使用 Shop Pay | ChatGPT Wallet，由购物者逐笔批准，或链接到你的商店 |
| 在哪些地方可用 | 先美国与加拿大，随后在 2026 年 10 月至 12 月间进入新加坡、澳大利亚、英国与欧盟 | 未公布 | Wallet：仅美国，Pro 套餐 |
| 商家付什么 | 目前无智能体费用。Meta 计划对 Muse 协助的交易向企业收费 | 每笔销售的分成，费率未公开 | 未声明商家费用 |
| 订单在 Shopify 中如何出现 | 渠道「Meta AI and Muse」 | 未记录 | 作为你商店的普通订单 |
| 能否关掉 | 可以，在 Shopify 的 Agentic 设置中。关闭商品目录接入不会阻止 Muse 浏览你的网站 | 未记录 | 通过你的机器人防护规则 |

Shopify 的 Fall '26 Edition 还把 Claude Duet 与 Grok Bot 列为可使用 Shop Pay。我们尚未测试这两者。

## 决定这些智能体能否从你这里购买的五项检查

这五项检查对三者都适用。每一项都告诉你该看哪里、该改什么。某个智能体需要不同做法的地方，我们已标注。

![在 AI 智能体能从你这里购买之前的五项检查：不要封禁它们、进入它们读取的数据、回答具体请求、让结账能走完、衡量它们带来的流量。每项检查都标出了它适用的智能体：Muse、Instinct、ChatGPT dots，或三者全部。](images/img-02-005b85.png)

### 1. 确认你没有封禁它们

如果智能体加载不了你的页面，就无法推荐它们。从三处开始查。

- **机器人防护。** 在 Cloudflare 或类似的防火墙中，看经过验证的 AI 智能体是否会被质询或拦截。对 dots，OpenAI 请商家放行用 Web Bot Auth 签名的请求，那是智能体证明自己身份的一种标准方式。一道 CAPTCHA 墙就会结束这次访问。
- **robots.txt。** 查找封禁整个 AI 用户代理的规则。封禁 AI 训练爬虫是一个决定，封禁替真人购物的智能体是另一个，大多数商店希望区别对待它们。
- **反欺诈工具。** 智能体订单可能看起来奇怪：新设备、存储卡、极快的结账。检查你的反欺诈应用是否会拒付或挂起这些订单。一次误拒会让你丢掉这笔销售，很可能也丢掉该智能体下一次的推荐。

据 Profound，Muse 与 Instinct 浏览时不会表明身份。所以对这两者，真正的风险是某条反欺诈或机器人规则把快速、陌生的流量当作敌意流量。我们的 [备店清单](https://nile.app/blog/prepare-for-ai-shopping-agents/) 更深入地讲了该放行哪些 bot。

### 2. 进入它们读取的产品数据

每个智能体都有一个比它抓取的页面更信任的数据源。

- **Shopify Catalog（Muse、Instinct）。** 在你的 Shopify 后台，打开 **Sales channels > Agentic**。Shopify 的帮助页描述了一个「Meta AI and Muse」渠道，商品目录接入与智能体结账（agentic checkout）各有独立开关。在我们 12 月 7 日与 8 日查看的两家商店里，看到的却是一个「Manage for me」设置：对所有受支持渠道开启 Shopify Catalog 与智能体结账，新渠道自动加入。如果你的商店看起来一样，那就没什么需要打开的。

  同一页面还显示按渠道（ChatGPT、Meta AI and Muse、Microsoft Copilot、Shop）划分的销售与会话、一个存放智能体回答关于你商店问题所依据事实的知识库，以及你的产品最近出现的搜索。先看那些搜索。它们告诉你哪些请求已经找到你。

  ![Shopify 后台 Agentic 页面，2026 年 12 月 8 日。左：已开启的 Manage for me 设置，它在受支持渠道上启用 Shopify Catalog 与智能体结账。右：商店产品最近出现的搜索，其他品牌的搜索词已模糊处理。](images/img-03-5f4e01.png)
- **Meta 商品目录（Muse）。** 很多品牌多年前为投放广告建了 Meta 商品目录，此后没再动过。如果其中的价格、库存或产品名称与你的商店不一致，Muse 会看到同一产品的两个版本。从 Shopify 同步它，并移除你已不再销售的东西。
- **OpenAI 产品 feed（dots）。** OpenAI 让商家提交产品 feed。像对待任何购物 feed 一样对待它：每个变体一行，价格、库存与运费保持最新。
- **Google Merchant Center（Google 自家智能体，不是这三款）。** Gemini、Google 搜索中的 AI Mode 以及 Google 的智能体结账会读取你的 Merchant Center feed。Muse、Instinct 与 dots 都没有说会读 Merchant Center。为 Google 保持 feed 最新，但不要指望它能触达这三家。

### 3. 让你的产品能回答具体请求

没人会向智能体要「跑鞋」。他们要的是「适合宽脚的防水越野跑鞋，150 美元以下，能寄到美国」。智能体随后会用这句话里的每个条件核查每个候选：防水、宽版、价格、配送。一个只写「为任何越野路况打造」却从不列出宽度选项的产品页，即使这款鞋有宽版，也会通不过核查。

![一位购物者向智能体要适合宽脚的防水越野跑鞋，150 美元以下，能寄到美国。产品页 A 写明了全部四个条件，被推荐。产品页 B 只写了价格，被跳过。通用产品示意图。](images/img-04-4c254f.png)

这正是三款智能体在我们的测试中所做的。Instinct 甚至列出了它淘汰的产品及原因：一双不防水的越野鞋，以及一个笔记本电脑内胆袋对请求来说太小的背包。完整结果见下文。

这个缺口很常见。在 Nile 处理过的商品目录中，名称、价格与图片这类展示数据几乎总是完整的。而具体购物请求会核查的属性，只有不到一半的产品具备。

该修什么，从你的畅销品开始：

- 把版型、尺码范围、材质、保养与使用场景写成平实的事实，放在页面和商品目录里，而不是埋在营销文案中。
- 补上购物者用来筛选的数字：尺寸、重量、容量、成分、年龄或尺寸适用性。
- 说明产品不是什么。「不防水」对智能体有帮助，因为它能阻止一次最终导致退货的错误推荐。
- 在产品页保留配送地区与送达时间。我们测试中的五个请求里，有两个最终取决于商店是否寄到美国。

### 4. 确保结账能走完

结不了账的智能体，通常会选一家能结账的商店。

- **Muse 的结账限制。** 据 Shopify 的帮助页，Muse 内的结账不支持订阅、组合装、到店自取，也不支持要求顾客登录的商店。如果你的畅销品是组合装或仅限订阅，给它们加一个一次性购买选项，好让 Muse 能完成订单。
- **Shop Pay（Instinct、Muse）。** Instinct 通过 Shop Pay 付款，所以确保 Shop Pay 已开启，并对你的主力产品正常工作。
- **配送与退货。** 把运费、送达时间与退货窗口用平实文字写在你的政策页上。智能体会读这些来确认总价，并回答购物者的后续问题。
- **库存。** 推荐了缺货商品的智能体会对你商店失去信任。让库存数据在 Shopify、你的 Meta 商品目录以及你提交的任何 feed 之间保持同步。

Shopify 不对智能体结账额外收费。你支付正常的支付处理费，并仍是记录商户（merchant of record），所以顾客、订单与数据都仍属于你。如果你选择加入 Shopify Catalog 的推广位（promoted placements），智能体开发者会得到这些订单的 0.3%，你也可以提供更高的佣金。

### 5. 衡量这些智能体给你带来多少

每个智能体出现在不同的地方，所以你需要三种查看方式。

- **Muse。** 在 Shopify 中，按销售渠道「Meta AI and Muse」筛选订单。不要指望在 GA4 中看到这些订单。Shopify 的帮助页说，Google Analytics 与自定义像素不会在 Muse 结账时触发，因为订单是服务器对服务器创建的。
- **Instinct。** 来自 Instinct 的 Shop Pay 订单在你的商店完成，但 Shopify 没有记录单独的渠道标签。查看近期 Shop Pay 订单的订单来源与引荐来源字段，并问 Instinct 的商家团队他们如何标记订单。
- **dots。** 购物者以普通访问的形式落在你的产品页，所以 dots 的流量藏在现有报表里。在你的 CDN 或防火墙日志中查找签名的 OpenAI 智能体请求，并把它们与随后不久下的订单对照。

无论你得到什么数字，都把它当作下限。很多受智能体影响的购买以一次看起来是直接访问的访问收尾，所以末次点击报表会低估这些渠道。

## Muse、Instinct 与 ChatGPT dots 推荐的产品相同吗？

很少相同。我们于 2026 年 12 月 7 日把同样的五个购物请求发给 dots 与 Instinct，12 月 8 日发给 Muse。五者之中只有一个首选产品三者相同，那是一双 Merrell 越野鞋。每个都核查了请求的条件并解释了自己的选择，但各自以自己的方式购物。

Dots 慢，给出一个或两个经过仔细核查的选项。Instinct 快，给出四到六个，并告诉我们它没有核实什么。Muse 约 10 秒给出第一个猜测，然后在云端浏览器里花两到八分钟浏览商店，最后定下三到四张商品卡。它的最终选择常常不是第一个回答里的那些。它也是唯一在搜索前提问的智能体：男款还是女款，什么尺码。

**我们如何测试。** 五个请求，各带具体条件，逐字发给三款智能体：适合宽脚的防水越野跑鞋，150 美元以下；敏感肌用无香保湿霜，30 美元以下；queen 尺寸降温床垫垫，200 美元以下；老年犬用氨基葡萄糖关节咀嚼片，40 美元以下；再生材料制成的笔记本电脑背包，120 美元以下。每个请求都说明商品必须能寄到美国。我们请每个智能体推荐并解释如何购买，且不要开始结账。

![2026 年 12 月 8 日，三款智能体对越野鞋请求的回应。ChatGPT dots 推荐 Merrell 官网的 Merrell Nova 4 与 Antora 4 Waterproof Wide，已核查尺码与配送。Instinct 在 WhatsApp 上以 EMS Excursion Waterproof Wide Fit 居首，Merrell 列第二，排除了一双不防水的鞋，并说明它未核实的内容。Muse 显示四张商品卡，以 Merrell Nova 4 Waterproof Wide 为首。](images/img-05-daffb5.png)

![Nile 2026 年 12 月测试中，ChatGPT dots、Instinct 与 Meta Muse 对五个相同购物请求的首选。三者都选了同一双 Merrell 越野鞋。三者中有两个在 Vanicream 保湿霜与 Cosequin 犬用关节咀嚼片上一致。对床垫垫与笔记本电脑背包，每个智能体选了不同品牌。](images/img-06-a6fa4a.png)

|  | ChatGPT dots | Instinct | Meta Muse |
| --- | --- | --- | --- |
| 每个请求的产品数 | 1 至 2 | 4 至 6 | 3 至 4 |
| 回答时间 | 60 秒至 2 分钟 | 10 至 15 秒 | 首个回答约 10 秒，最终回答 2 至 8 分钟 |
| 核查了多少 | 库存、尺码，以及含运费的总额 | 价格，以及一份未核查清单 | 在自己的浏览器中打开商店页面，核查库存与美国配送 |
| 首选来自品牌官网 | 5 个中的 3 个 | 5 个中的 3 个 | 5 个中的 1 个 |
| 首选来自零售商 | 5 个中的 2 个 | 5 个中的 2 个 | 5 个中的 3 个，其中一家商店未显示 |
| 在智能体内完成结账 | 没有，我们要求它不要 | 没有，我们要求它不要 | 没有，我们要求它不要 |

这对你意味着什么：

1. **在一个智能体里表现好，不会自动延续到下一个。** 三者都认同 Merrell 的一双越野鞋。对床垫垫，它们选了三个不同品牌：Sleep On Latex、Bedlore 与 Boyd Sleep。
2. **条件决定谁入选。** 三者都对照请求核查了防水、版型、尺码与价格，Instinct 还列出了它排除的产品。这就是上面第 3 步的现场演示。
3. **品牌官网能赢，但 Muse 更依赖零售商。** Dots 与 Instinct 各有五个首选中的三个来自品牌官网。Muse 只有一次如此，另外三个去了 Target、Petco 与 Lenovo。产品数据清晰的直营品牌仍可能成为第一推荐，中间不需要零售商。
4. **机器人检查会挡住 Muse。** Muse 的浏览器在 Target 上遇到 Google 的「异常流量」检查和一次「按住不放」检查，于是转向其他来源。我们的判断是：如果你的商店质询陌生流量，Muse 可能跳过你的页面，转而推荐别人的。这就是上面第 1 步。
5. **Instinct 拿不到 Amazon 的价格。** 对三个 Amazon 产品，Instinct 说它看不到价格。它在其他每个网站都找到了价格。Amazon 自 9 月底起封禁 Muse，这与 Amazon 更广泛地限制智能体相符，但五个请求证明不了这一点。

**本次测试的局限。** 每个请求我们只问了一次，第二次尝试时答案可能变化。我们在 12 月 8 日重跑越野鞋请求时，dots 选了同一双 Merrell 鞋，而 Instinct 把一个不同品牌提到首位、Merrell 列第二。我们比其他两者晚一天测试 Muse，用的是一部欧盟账号的手机。Dots 与 Instinct 在一个长期运行、带个人记忆的账号中运行。三个账号都位于美国之外，这就是每个请求都写明美国配送的原因。要求智能体不要购买，可能改变了它们提供的内容，也意味着我们没有测试任何一款智能体内的结账。

## Nile 的位置

每个智能体从不同地方读取产品信息，而它核查的属性恰恰是大多数商品目录遗漏的。Nile 是面向线上品牌的产品上下文层（product context layer）。它把你现有的商品目录变成能回答具体购物请求的产品上下文，发布到购物者提问的 AI 购物界面，并追踪每次点击直到订单。你的商店、结账与顾客仍属于你，Nile 只对它带来的销售收费。

[看看你的商品目录在 AI 智能体眼中是什么样](https://nile.app)

## 常见问题

Meta Muse 在哪里可用？

Muse 于 2026 年 9 月 8 日在美国上线，Meta 在第三季度财报电话会上报告了美国与加拿大的装机情况。此后 Meta 在新加坡、澳大利亚、英国与欧盟推出了 Muse。Shopify 让能寄到澳大利亚、加拿大、日本、墨西哥、新加坡、英国与美国的卖家出现在 Muse 中。

品牌需要向 Meta、Instinct 或 OpenAI 注册吗？

对 Shopify 商店，大多不需要。Muse 读取 Shopify Catalog，你 Shopify 后台的 Agentic 设置控制接入。Instinct 读取 Shopify Catalog 并用 Shop Pay 结账。对 ChatGPT dots，OpenAI 请商家提交产品 feed，并让它的签名智能体请求通过机器人防护。

我能让 Muse 浏览我的产品但不购买吗？

Shopify 的帮助页描述了「Meta AI and Muse」渠道上商品目录接入与智能体结账的独立控制。有些商店现在只显示一个「Manage for me」设置。关闭商品目录接入不会阻止 Muse 浏览你的公开网站。

Muse、Instinct 与 dots 会向商家收费吗？

Muse 目前没有智能体费用，尽管 Meta 计划对它协助的交易向企业收费。Shopify 对智能体结账除正常支付处理费外不额外收费。Instinct 按未公开的费率从每笔销售中抽成。OpenAI 未声明通过 ChatGPT Wallet 购买的商家费用。

我怎么知道哪些订单来自 Muse？

在 Shopify 中按销售渠道「Meta AI and Muse」筛选订单。这些订单不会出现在 GA4，因为 Google Analytics 与自定义像素不会在 Muse 结账时触发。

Muse 与 Instinct 有什么区别？

Muse 是 Meta 的个人智能体，在自行浏览的同时搜索 Shopify Catalog。Instinct 是一款独立的个人智能体，在 Shopify 合作下通过 Shop Pay 结账。在我们的测试中，Instinct 每个请求约 15 秒返回四到六个选项，并列出它未核实的内容。Muse 先给出一个快速的首答，然后花两到八分钟浏览商店，才显示三到四张商品卡。

不在 Shopify 上的品牌能被这些智能体购买吗？

可以，通过浏览。三者都能读取公开产品页，dots 会把购物者链接到你的商店。据 Shopify 的 Fall '26 Edition，Instinct、Claude Duet 与 Grok Bot 也能在不在 Shopify 上的品牌处使用 Shop Pay。Muse 的智能体内结账目前通过 Shopify 运行。

## 来源

1. [Meta AI and Muse 智能体店面](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/meta) — Shopify 帮助中心（2026-12-07 查阅）
2. [Meta 的 Muse 在 40 天内美国下载量达 1000 万，此前只有 11 款其他应用达到这一里程碑](https://techcrunch.com/2026/10/20/metas-muse-hits-10m-u-s-downloads-in-40-days-a-milestone-reached-by-only-11-other-apps/) — TechCrunch（2026-12-08 查阅）
3. [META 2026 年第三季度财报电话会记录](https://s21.q4cdn.com/399680738/files/content_files/META-Q3-2026-Earnings-Call-Transcript.pdf) — Meta Investor Relations（2026-12-08 查阅）
4. [个人智能体时代：Muse 与 Instinct](https://www.tryprofound.com/blog/the-era-of-personal-agents-muse-and-instinct) — Profound
5. [Shopify 向基于浏览器的 AI 智能体开放结账](https://techcrunch.com/2026/09/28/shopify-opens-checkout-to-browser-based-ai-agents/) — TechCrunch（2026-12-08 查阅）
6. [Noah Shinn — 打造 Instinct：个人智能体（Invest Like the Best，第 493 期）](https://podcasts.apple.com/us/podcast/noah-shinn-building-instinct-the-personal-agent/id1154105909?i=1000792019848) — Invest Like the Best（2026-12-08 查阅）
7. [推出 ChatGPT Wallet](https://openai.com/index/introducing-chatgpt-wallet/) — OpenAI
8. [Catalog 推广位](https://shopify.dev/docs/agents/catalog/promoted-placement) — Shopify 开发者文档（2026-12-07 查阅）
9. [Exponential：Shopify 的 Fall '26 Edition](https://www.shopify.com/news/fall-26-edition-merchant) — Shopify（2026-12-08 查阅）
10. [Amazon 在智能体购物的新一轮对峙中封禁 Meta 的 Muse AI 助手](https://www.geekwire.com/2026/amazon-blocks-metas-muse-ai-assistant-in-new-standoff-over-agentic-shopping/) — GeekWire（2026-12-08 查阅）
11. [Muse 现已在新加坡可用](https://about.fb.com/news/2026/10/muse-is-now-available-in-singapore-the-worlds-first-personal-ai-agent-built-for-everyone/) — Meta Newsroom（2026-12-08 查阅）
12. [Muse 现已可在澳大利亚使用](https://about.fb.com/news/2026/11/muse-is-now-available-in-australia/) — Meta Newsroom（2026-12-08 查阅）
13. [在英国推出 Muse：一款由你掌控的个人 AI 智能体](https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/) — Meta Newsroom（2026-12-08 查阅）
14. [认识 Muse：你的个人 AI 智能体，现已进入欧盟](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/) — Meta Newsroom（2026-12-08 查阅）
15. [智能体商务：面向零售商与平台的 AI 工具与协议](https://business.google.com/us/think/ai-excellence/agentic-commerce-ai-tools-protocol-retailers-platforms/) — Google（2026-12-08 查阅）
16. [Google 以对话式搜索、智能体结账和替你致电商店的 AI 扩展 AI 购物](https://techcrunch.com/2025/11/13/google-expands-ai-shopping-with-conversational-search-agentic-checkout-and-an-ai-that-calls-stores-for-you) — TechCrunch
