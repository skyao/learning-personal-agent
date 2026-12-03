---
title: "拆解 Instinct 的记忆：git 管理的 Markdown 文件，不用向量检索"
linkTitle: "Supermemory 拆解 Instinct 记忆"
date: 2026-09-20
originalTitle: "Reverse-engineering Instinct's memory"
sourceUrl: "https://supermemory.ai/blog/reverse-engineering-instinct-memory/"
author: "Dhravya Shah"
publisher: "Supermemory（博客）"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-12-02
tags: [记忆与上下文, 运行环境, 实测评测]
products: [instinct]
updatedAt: "2026-10-08"
---

{{< source-info >}}

**收录说明**：Supermemory 创始人 Dhravya Shah 通过 iMessage 界面黑盒探测，还原 Instinct 记忆系统的文章，2026-09-20 发布、10-08 更新；直接下载全文，封面图已本地化。作者在文中声明未见源码、部分推断可能有误；文末附约 60 行用 Supermemory 复现该记忆模式的代码，属作者自家产品演示。窗口外补收（发表于 9 月 20 日，此前轮次未发现）。

**内容摘要**：作者通过多日探测发现，Instinct 的记忆以 git 管理的 Markdown 文件保存，按 entities、knowledge、comms、timeline、workstreams 等目录组织，文件带 ID 与别名并以 [[链接]] 互联，另有约 4250 token 的用户画像、约 8750 token 的压缩回顾与待办看板在每次回答时注入模型。检索不用向量或 BM25，只靠关键词与 grep 式匹配，别名正是为此而设；作者用 pasta、takeout、拼写错误等查询验证了这一点。记忆约每 24 小时摄取一次，对代理本身只读，旧信息保留在 git 历史中，自动遗忘尚未实现。作者按单事实回忆、多跳、时效、更新与矛盾、遗忘等维度给了实测评分，结论是显式检索下可用、自然个性化不一致、遗忘保障未解决。

**保留理由**：目前已收资料中唯一对 Instinct 记忆机制的系统性黑盒拆解，给出了文件结构、token 规模、检索方式与摄取周期等已收官方资料没有的一手细节。

---

Instinct 把记忆保存在 git 管理的 Markdown 文件中，用 grep 而不是向量检索来查找。下面是黑盒探测所能还原的整个系统，以及如何用约 60 行代码在 supermemory 上重建它。

[Dhravya Shah](/blog/author/dhravya/)，创始人兼首席执行官，2026 年 9 月 20 日，2026 年 10 月 8 日更新，阅读时长 10 分钟

![一台正面朝向、略带模糊的 iPhone，屏幕上的 iMessage 气泡连接到三张并排排列、发光的记忆便签，背景为颗粒感蓝色，旁边是标题《拆解 Instinct 的记忆》。](images/img-01-6068ae.webp)

过去两周，Instinct 风靡一时——它是我用过的最好的 iMessage 助手之一。和对待每个产品一样，我决定拆解 Instinct 的记忆，弄清它到底是怎么工作的。

过去 3 年我一直在做智能体记忆（agent memory），我是 supermemory 的创始人。这个行业一直在变化，「如何做智能体记忆」没有标准答案。每个产品都有不同的需求与约束。出乎意料的是，Instinct 的记忆与我们对记忆的看法一致，而且你可以用 supermemory 完整复现它——方法见文末。

因为做这行太久了，我对记忆系统通常如何运作多少有些直觉，所以只需在智能体的表面（iMessage 界面）探测，就能拆解记忆系统。

这篇文章会有点长。

## Instinct 由 git 管理的 Markdown 文件驱动

从本质上说，记忆以 [git 管理的 Markdown 文件](/blog/filesystem-memory-design/)保存，但为让它无缝且快速，做了大量支架（harness）层面的专门工程。

回答模型（很可能是开源权重模型）接收以下内容：

- 当前对话上下文
- 用户的身份「画像（profile）」
- 一份记忆单页（memory one-pager），记录当前进展
- 一份压缩回顾（compaction recap）
- 一个待办/任务看板

```
Conversation messages ────────────────→ Current conversation context
        │                                         │
        └→ Background processing [unknown]         │
                      │                           │
             Accessible Markdown files            │
                 │              │                 │
       One-pager generation     Search / reads    │
       [mechanism unknown]      [on demand]       │
                 │              │                 │
                 └──────────────┴─────────────────┤
Identity profile + todo index + compaction recap ─┤
                                                  ↓
                                            Agent's answer
```

> 注意
>
> 我们通过大量提问探测、从一般假设出发再逐一验证，重建了这套系统。其中大部分应该是正确的，但因为我没见过他们的代码，有些地方可能有误。

除了这些文件，Instinct 还有约 4,250 token 的某种「画像」和约 1 万 token 的压缩对话上下文（显然，这取决于对话内容）。

那就从这里开始。

| 区块 | 报告内容 | 报告的规模/时间 |
| --- | --- | --- |
| 身份画像（Identity profile） | 姓名、时区、账号邮箱 | 极小；无时间戳 |
| 记忆单页（Memory one-pager） | 生活背景、自主性校准、渠道沟通风格 | 约 4,250 token；标注为源自文件系统记忆、每日更新；无生成时间戳 |
| 进行中的待办（Active todos） | ID、负责人标记、标题；详情需用待办工具查看 | 本快照中约 25 项待处理、7 项进行中；无时间戳 |
| 压缩回顾（Compaction recap） | 对话锚点、未完事项、精确标识符、已完成工作 | 约 8,750 token；本实例覆盖 9 月 19 日；标注为智能体在压缩时写就 |
| 会话标识符（Session identifier） | 当前聊天会话的标识符 | 一个标识符 |

## 画像与记忆单页

画像本质上是模型*始终*需要了解的关于用户的要点。Instinct 的画像包括：

- **生活背景（Life context）：** 精选的用户处境及相关人物或工作的摘要。
- **自主性校准（Autonomy calibration）：** 关于助手何时应行动、何时应提问的精选偏好。
- **渠道沟通风格（Channel communication style）：** 关于如何沟通的精选偏好。

这些就是 Instinct 看到的「标题（headers）」。

> 附注：supermemory 内置了画像功能——见[用户画像（user profiles）](https://supermemory.ai/docs/concepts/user-profiles)——并且有同样的经验。我们把画像拆分为静态部分和动态部分。

## 这些画像是如何形成的？

我能找到的最有依据的重建结果是：它是已保存记录的派生摘要。我们不知道生成器读取的是全部文件、变更的文件、搜索结果、更早的摘要，还是独立存储的事实。生成器（或 dreaming、或 learning）模型、提示词、调度、冲突处理以及对遗忘请求的响应都仍然未知。

在智能体可访问的副本中没有找到完整的单页支撑文件；这并不能确定它实际存储在哪里。所以这份画像很可能不是一个文件，而只是某种临时创建的缓存。

这份画像的更新也不及时。在某些情况下，我发现画像滞后了 2 天，但因为其中带有日期，智能体能够推断它并非完全可信。

> 在 supermemory 中，画像是自动形成的，并且始终保持最新。

## 文件与文件夹

现在来看 Instinct 使用的文件结构。在我使用它的几天里，它生成了如下文件结构：

| 位置 | 内容 |
| --- | --- |
| `entities/people/` | 人物及其关系 |
| `entities/orgs/` | 组织 |
| `knowledge/facts/` | 持久事实 |
| `knowledge/preferences/` | 用户偏好 |
| `knowledge/decisions/` | 决策及其背景 |
| `comms/phone/` | 对话摘要 |
| `timeline/daily/` | 每日事件摘要 |
| `timeline/weekly/` | 每周摘要 |
| `workstreams/active/` | 进行中的工作 |
| `workstreams/completed/` | 已完成的工作 |

我发现了大量冗余、过时或重复的信息，但这很可能只是帮助智能体更好地找到答案。

> Instinct 报告称，提交 `899f88a` 把这条偏好加入了通讯摘要、每日时间线和餐饮笔记。README 描述了原始、每小时和每月三级时间线，但这些目录在其可访问的副本中并不存在。

## 文件结构

据报告，文件使用结构化标题头，后接散文与列表。下面是一个示例：

```
---
id: dining
type: preference
aliases: [food, lunch, restaurants, takeout, delivery, dining]
---
- **Pasta:** Loves pasta; stated on 2026-09-15.
- Related context: [[related-record-id]]
```

从文件结构可以看出几点：

- 文件有名称，也有 ID。
- 在我的账号里大约有 4 种类型：偏好（preference）、人物（person）、组织（organization）和对话（conversation）。
- 信息本身以**事实（facts）**列表的形式存在，尽管它保存在文件里。
- `[[链接]]`按 ID 连接相关文件。

所以没错，这是一组高度互联的文件，链接让它像一张图。

文件里还包含别名——原因稍后在支架相关部分再讲。

## 创建、更新与整理信息

调和提交（reconciliation commits）似乎不只是追加信息：

- 把临时细节移入工作流（workstreams）。
- 缩短持久记录，同时链接到更完整的笔记。
- 把具体例子提炼为更宽泛的特征。
- 删除偶然的细节。
- 用带日期的更正替换错误的事实。

| 修订 | 报告的变更 |
| --- | --- |
| `c12e56c` | 把待处理转账的细节从人物记录移入工作流 |
| `59b7f36` | 压缩叙述并把一个行为例子泛化 |
| `61fb47e` | 把字面的一次性验证码替换为通用表述 |
| `7e9e1c2` | 把一条旅行费用的说法替换为更正表述 |

### 版本管理

旧信息可以保留在 git 历史中。即使当前事实文件已经更改，旧信息也可以保留在带日期的笔记里。只有模型明确查找旧版本时，这些信息才会被带回来。

> supermemory 的摄取（ingestion）以类似的方式工作，由专门的模型完成。我们还会自动包含旧版本，这样模型就不必自己去查找。

### 遗忘

Instinct 确实会根据摄取运行的时间遗忘一些东西，但目前这还不是「自动」的。

所以，明确的「这件事不会发生」*会*被遗忘，但「我这周末要考试」会留在记录里，除非模型注意到它并选择删除。

> supermemory 把遗忘机制内置于系统中，因此事物会自动遗忘和演变，而不需要智能体来处理。

## 摄取究竟何时发生？

目前摄取每 24 小时运行一次。我这样推断是因为，一条偏好从发出消息到报告的提交大约用了 23 小时 16 分钟。顺便说一句，如果你在 24 小时内给 Instinct 发太多消息，它真的会让你明天再来，因为超过一定的 token 阈值就无法再压缩了。

所以它很可能是一个每天运行的定时任务（cron job），负责维护这组文件并编辑现有文件。

## 支架：把记忆交给智能体

好了，现在我们知道了 Instinct 如何组织文件。但智能体实际是如何使用这些信息的呢？

### 没有向量索引，也没有 BM25 搜索

Instinct 实际上就是用关键词匹配/grep 式查询在文件系统中查找。这就是为什么[每个文件都关联了*别名（aliases）*](/blog/entity-resolution-agent-memory-graphs/)，这样智能体查找时每个文件都有很大机会出现。

我是通过用不同方式运行多个不同的查询发现这一点的。

| 查询 | 报告结果 |
| --- | --- |
| `pasta` | dining 文件排第一 |
| `Italian noodles I enjoy` | 在上限 5 和 50 时均无命中 |
| `takeout` | dining 文件排第一 |
| `pazta` | 无命中 |
| 已知人物的名字、`my gf`、`romantic partner` | 同一个人排第一 |
| 人物名字多一个字符 | 同一个人排第一 |

### 完整结构

Instinct 似乎在使用类似 bash 的工具来做 grep、列出文件和检查 git，此外还有几个管理待办列表的工具。

1. 对话开始时，注入一份画像。
2. Instinct 利用可用工具查找更多信息。画像的一部分是可用内容的索引。

**记忆是只读的，至少对智能体而言是这样。**

> 这是我个人非常认同的一点。整合的工作由后台进程完成，而不是主智能体。

## Instinct 记忆的性能

从智能体表面很难做基准测试，不过这是我给 Instinct 记忆的体感测试评分表：

| 能力 | 结论 |
| --- | --- |
| 单一事实回忆（Single-fact recall） | ✅ |
| 跨会话多跳（Multi-hop across sessions） | 弱 ☑️ |
| 时效/新近性（Temporal / recency） | ✅ |
| 更新与矛盾处理（Update & contradiction） | ✅ |
| 拒绝回答（Abstention） | ✅ |
| 遗忘/衰减（Forgetting / decay） | 部分——缺少自动遗忘，但有剪枝 |
| 在超过 1M token 或数月后的性能（Performance at >1M tokens or months） | 未测试，但感觉不错 ☑️ |
| 程序性/技能记忆（Procedural / skill memory） | ❌ 不存在——我们找到的记忆中没有一条是方向性的（译注：原文为 "directional"，按字面译出；此处语义含糊） |
| 测试时学习（Test-time learning） | ✅ 对话内纠正了行为；持久学习未经验证 |
| 隐式个性化（Implicit personalization） | ❌ 「给我买台显示器」应该知道我是刚搬进新办公室的创始人，并推荐高端选择 |
| 显式个性化（Explicit personalization） | ✅ |
| 多模态（Multimodal） | ❌ 弱——「你知道我的房间是什么样子，我该买什么颜色的毯子？」 |
| 写入成本（Write-side cost） | ☑️ 可能很贵，但无法验证 |

关于写入成本：我们知道，随着智能体必须通读现有信息才能写入更多信息、并加以整合和管理，写入对智能体来说会越来越贵。这对个人智能体的使用场景应该没问题，但我们还不确定。

**总体：显式检索指令下表现尚可，自然个性化不一致，遗忘保障尚未解决。**

真的非常好。

## 用 supermemory 实现它

在这里使用 supermemory 有一些好处，而且实现起来其实非常简单。

1. **实体与关系的桶（Buckets）。** supermemory 支持画像桶（profile buckets）。每个用户可以拥有自己的一组桶，而且是动态的。这就像拥有一个 LLM 可以访问的信息文件夹——见[画像桶（profile buckets）](https://supermemory.ai/docs/user-profiles/buckets)。
2. **对话开始时的画像（Profile）。** supermemory 内置了画像系统，所以对话开始时就会包含画像。
3. **搜索工具（Search tools）。** 给智能体搜索工具。标准工具处理常规回忆；如果需要显式的已遗忘记忆或关系上下文，使用服务端拥有的 SDK 操作——见 [v5 搜索（v5 search）](https://supermemory.ai/docs/v5/api-reference/search)。
4. **每 1 天摄取一次对话（Ingest every 1-day conversation）。** 类似 Instinct 的界面可以使用 `add(namespace, { content, id })`，以当天日期作为对话的 ID。复用 ID 会追加内容，因此应发送新的对话轮次，而不是反复追加完整 transcript。下面的工具封装处理对话捕获。supermemory 的摄取负责调和与冲突解决——见[dreaming 让图保持鲜活（dreaming keeps the graph alive）](https://supermemory.ai/docs/concepts/graph-memory#dreaming-keeps-the-graph-alive)。它还支持多模态摄取。

supermemory 专注于记忆，因此运行成本低得多、速度也快得多，同时[完全可组合（fully composable）](/blog/composable-memory-interface-contracts/)。我们不用 git，而是拥有自己的版本系统，内嵌于数据结构之中。我们不使用完整文件，而是按需构建文件，这也保证了信息始终最新。

> <https://twitter.com/DhravyaShah/status/2101535378557874196>

下面是用 `supermemory@5.0.1`、`@supermemory/tools@3.0.0`、AI SDK 5 和 Zod 4 在 supermemory 中实现的同样的基本记忆模式。Tools 3 导出的工具使用 AI SDK 5 类型；中间件也支持 AI SDK 6，但不要混用这些工具类型。这不是 Instinct 内部实现的证据；它只是一个小巧、可组合的起点。

```
npm install supermemory@5.0.1 @supermemory/tools@3.0.0 ai@5.0.273 @ai-sdk/openai@2.0.133 zod@4.1.5
```

```
import { streamText, tool } from "ai";
import { openai } from "@ai-sdk/openai";
import { withSupermemory, searchMemoriesTool, addMemoryTool } from "@supermemory/tools/ai-sdk";
import Supermemory from "supermemory";
import { z } from "zod";

const API_KEY = process.env.SUPERMEMORY_API_KEY!;
const userId = "user_alex";
const todayId = new Date().toISOString().slice(0, 10);
const memory = new Supermemory({ apiKey: API_KEY });

const model = withSupermemory(openai("gpt-5"), {
  apiKey: API_KEY,
  namespace: userId,
  id: todayId,
  mode: "full",
});

const listBucketsTool = tool({
  description: "List the profile buckets configured for this user",
  inputSchema: z.object({}),
  execute: async () => memory.profiles.getBuckets(userId),
});

const createBucketTool = tool({
  description: "Add or refine a namespace-owned topical bucket for this user's profile",
  inputSchema: z.object({
    key: z.string().regex(/^[a-z0-9_-]+$/),
    description: z.string().min(1),
  }),
  execute: async ({ key, description }) => memory.profiles.setBuckets(userId, {
    buckets: { [key]: description },
  }),
});

const searchTool = searchMemoriesTool(API_KEY, {
  namespace: userId,
});

const result = await streamText({
  model,
  prompt: "What buckets do we have for me, and what's changed recently?",
  tools: {
    listBuckets: listBucketsTool,
    createBucket: createBucketTool,
    searchMemories: searchTool,
    addMemory: addMemoryTool(API_KEY, { namespace: userId }),
  },
});
```

固定的用户仅用于本地示例；在已部署的应用中，应从经过身份验证的服务端状态派生命名空间。`getBuckets` 返回名称到描述的映射，`setBuckets` 添加或更新命名空间拥有的条目，而不会删除被省略的桶。组织拥有的桶保持受保护状态。直接读取画像的方法是 `memory.profile(userId)`；封装器会自动检索画像上下文。

所以没错——这就是我们在 Instinct 中观察到的记忆模式，以及你如何用 supermemory 构建类似系统。
