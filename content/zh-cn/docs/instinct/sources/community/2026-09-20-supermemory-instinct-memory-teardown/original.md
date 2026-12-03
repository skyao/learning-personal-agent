来源：https://supermemory.ai/blog/reverse-engineering-instinct-memory/
取文：2026-12-02，直接下载

Instinct keeps its memory as git-tracked markdown files, found with grep rather than vectors. Here is the whole system as far as black-box probing can reconstruct it, and how to rebuild it on supermemory in about 60 lines.

[Dhravya Shah](/blog/author/dhravya/), Founder and CEOSeptember 20, 2026·Updated October 8, 2026·10 min read

![A softly blurred, front-facing iPhone with iMessage bubbles connects to three aligned glowing memory notes against a grainy blue background, beside the headline Reverse-engineering Instinct’s memory.](images/img-01-6068ae.webp)

Instinct has taken the world by storm over the last two weeks — it's one of the best iMessage assistants I've used. As with every product, I decided to reverse-engineer Instinct's memory to find out exactly how it works.

I've been working on agent memory for the last 3 years, and I'm the founder of supermemory. The industry is constantly changing and there's no right answer to "how to do agent memory". Each product has different needs and constraints. Surprisingly, Instinct's memory aligns with our views of memory, and you can fully replicate it with supermemory — how-to at the end.

Because I've been doing this for so long, I have somewhat of a good intuition of how memory systems typically work, so I can reverse-engineer memory systems by just probing on the surface of the agent (the iMessage interface).

This is gonna be a bit long.

## Instinct is powered by git-tracked markdown files

At its core, the memories are stored as [git-tracked markdown files](/blog/filesystem-memory-design/), but with a lot of harness-specific engineering done to make it seamless and fast.

The answering model (likely an open-weights model) receives:

- Current conversation context
- An identity "profile" of the user
- A memory one-pager (of what's going on)
- A compaction recap
- A to-do / tasks board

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

> Caveat
>
> We reconstructed this by a lot of probing with questions, navigating through general assumptions and then trying to verify them. Most of it should be correct, but because I haven't seen their code, some things may be wrong.

Apart from the files, Instinct has about 4,250 tokens of somewhat of a "profile" and ~10k tokens of compacted conversation context (which, obviously, depends on the conversation).

So let's start there.

| Block | Reported contents | Reported size / timing |
| --- | --- | --- |
| Identity profile | Name, timezone, account email | Tiny; no timestamp |
| Memory one-pager | Life context, autonomy calibration, channel communication style | ~4,250 tokens; labeled derived from filesystem memory and updated daily; no generation timestamp |
| Active todos | IDs, owner markers, titles; details require todo tools | ~25 pending and 7 in progress in this snapshot; no timestamps |
| Compaction recap | Conversation anchors, open loops, exact identifiers, completed work | ~8,750 tokens; this instance covered September 19; labeled written by the agent at compaction |
| Session identifier | Current chat-session identifier | One identifier |

## Profile and memory one-pager

A profile is essentially a gist of what the model *always* needs to know about the user. Instinct's profile has:

- **Life context:** a summary of selected user circumstances and relevant people or work.
- **Autonomy calibration:** selected preferences about when the assistant should act or ask.
- **Channel communication style:** selected preferences about how to communicate.

These are the "headers" that Instinct sees.

> PS: supermemory has profiles built in — see [user profiles](https://supermemory.ai/docs/concepts/user-profiles) — and has the same learnings. We split it into static and dynamic parts of the profile.

## How are these profiles formed?

The best-supported reconstruction I could find is a derived summary of saved records. We do not know whether the generator reads all files, changed files, search results, earlier summaries, or independently stored facts. The generator (or dreaming, or learning) model, prompt, scheduling, conflict handling and response to forget requests all remain unknown.

A complete one-pager backing file was not found in the agent's accessible copy; that does not establish where it is actually stored. So this profile is likely not a file, but just an ad-hoc created cache of sorts.

This profile is also not kept very fresh. In some cases I was able to find a 2-day profile lag, but because there are dates in it, the agent is able to assume that it's not fully trustable.

> In supermemory, the profiles are formed automatically and always kept fresh.

## The files and folders

Now let's come to the file structure that Instinct uses. In my few days of using it, here's the file structure it came up with:

| Location | Contents |
| --- | --- |
| `entities/people/` | People and their relationships |
| `entities/orgs/` | Organizations |
| `knowledge/facts/` | Durable facts |
| `knowledge/preferences/` | User preferences |
| `knowledge/decisions/` | Decisions and their context |
| `comms/phone/` | Conversation digests |
| `timeline/daily/` | Daily event summaries |
| `timeline/weekly/` | Weekly summaries |
| `workstreams/active/` | Ongoing work |
| `workstreams/completed/` | Completed work |

I was able to find a lot of redundant, stale or duplicate information, but that likely just helps the agent find the answer better.

> Instinct reported that commit `899f88a` added the preference to a communications digest, daily timeline and dining note. The README described raw, hourly and monthly timeline tiers, but those directories were absent from its accessible copy.

## File structures

Files reportedly use structured headers followed by prose and bullets. This is an illustrative example:

```
---
id: dining
type: preference
aliases: [food, lunch, restaurants, takeout, delivery, dining]
---
- **Pasta:** Loves pasta; stated on 2026-09-15.
- Related context: [[related-record-id]]
```

A few things stand out from the file structure:

- Files have names, but also IDs.
- There are about 4 types in my account: preference, person, organization and conversation.
- Information itself is in the form of a list of **facts**, despite it being in a file.
- `[[links]]` connect related files, by ID.

So yes, it's a densely interconnected set of files, and the links make it graph-like.

Aliases are included — we'll get to why in the harness-specific stuff later.

## Creating, updating, organizing info

It seems like the reconciliation commits do more than just append information:

- Move temporary details into workstreams.
- Shorten durable records while linking to fuller notes.
- Turn examples into broader traits.
- Remove incidental details.
- Replace incorrect facts with dated corrections.

| Revision | Reported change |
| --- | --- |
| `c12e56c` | Moved pending transfer detail from a person record to a workstream |
| `59b7f36` | Compressed narrative and generalized a behavioral example |
| `61fb47e` | Replaced literal one-time codes with generic wording |
| `7e9e1c2` | Replaced a travel-fee claim with corrective wording |

### Versioning

Old information can remain in git history. It can also remain in a dated note even after a current fact file changes. This info can only be brought back if the model explicitly looks for older versions.

> supermemory's ingestion works in a similar way, and is done by a specialized model. We also automatically include old versions, so the model doesn't have to look for them.

### Forgetting

Instinct does forget things based on when the ingestion runs, but this is not "automatic" right now.

So an explicit "this is not happening" *will* be forgotten, but "I have my exams this weekend" will remain in the records, unless the model looks at it and chooses to remove it.

> supermemory has forgetfulness embedded into the system, so things automatically forget and evolve instead of an agent having to do it.

## When does ingestion even happen?

Right now the ingestion works once every 24 hours. I'm assuming this because a preference took approximately 23 hours 16 minutes from message to reported commit. By the way, if you text Instinct too much in 24 hours it will quite literally tell you to come back tomorrow, since you can't compact beyond a certain token threshold.

So it's likely a cron job running every day to maintain the set of files and edit the current ones.

## Harness: bringing memory to the agent

Ok, so now we know how Instinct arranges the files. But how is the agent actually using this info?

### There's no vector indexing, or BM25 search

Instinct quite literally just uses keyword matching / grep-style queries to look things up in the file system. This is why [every file has *aliases* associated](/blog/entity-resolution-agent-memory-graphs/), so that every file has a good chance of showing up when the agent is looking for it.

I found out by running multiple different queries in different ways.

| Query | Reported result |
| --- | --- |
| `pasta` | Dining ranked first |
| `Italian noodles I enjoy` | No hits at limits 5 and 50 |
| `takeout` | Dining ranked first |
| `pazta` | No hits |
| Known person's name, `my gf`, `romantic partner` | Same person ranked first |
| Person's name with an extra character | Same person ranked first |

### Full structure

Instinct seems to be using bash-like tools to do grep, list and inspect git, plus a few tools to manage its todo list.

1. At the start of the conversation, a profile is injected.
2. Instinct makes use of the tools available to look up more information. A part of the profile is an index for the available things.

**Memory is read-only, at least for the agent.**

> This is something I'm personally a big believer in. A background process does the work of combining things, not the main agent.

## Performance of Instinct's memory

It's hard to benchmark from the agent surface, but here's my vibe-test rubric for Instinct's memory:

| Capability | Verdict |
| --- | --- |
| Single-fact recall | ✅ |
| Multi-hop across sessions | Weak ☑️ |
| Temporal / recency | ✅ |
| Update & contradiction | ✅ |
| Abstention | ✅ |
| Forgetting / decay | Partial — automatic forgetting missing, pruning present |
| Performance at >1M tokens or months | Untested, but good vibes ☑️ |
| Procedural / skill memory | ❌ Not present — none of the memories we could find were directional |
| Test-time learning | ✅ Corrected behavior within conversation; durable learning unverified |
| Implicit personalization | ❌ "Buy me a monitor" should know I'm a founder with a new office, and suggest premium choices |
| Explicit personalization | ✅ |
| Multimodal | ❌ Weak — "you know how my room looks, what colored blankets should I buy?" |
| Write-side cost | ☑️ Likely expensive, but untestable |

On write-side cost: we know writes will get exponentially more expensive for the agent to work through, as it has to read through current info to write more info, and consolidate and manage things. This should be fine for the personal agent use case, but we're not sure yet.

**Overall: capable under explicit retrieval instructions, inconsistent in natural personalization, with forgetting guarantees unresolved.**

Really, really good.

## Implementing it with supermemory

There are some benefits to using supermemory here, and it is actually super obvious to implement.

1. **Buckets for entities and relationships.** supermemory supports profile buckets. Each user can get their own set of buckets, which is dynamic. This is like having a folder of info that the LLM can access — see [profile buckets](https://supermemory.ai/docs/user-profiles/buckets).
2. **Profile at the start of the conversation.** supermemory has a profile system built in, so that would be included at the start.
3. **Search tools.** Give the agent search tools. The standard tools handle normal recall; use a server-owned SDK operation if you need explicit forgotten-memory or relationship context — see [v5 search](https://supermemory.ai/docs/v5/api-reference/search).
4. **Ingest every 1-day conversation.** An Instinct-like interface can use `add(namespace, { content, id })`, with the current day being the ID of the conversation. Reusing the ID appends content, so send new turns rather than repeatedly appending the full transcript. The tools wrapper below handles conversation capture. supermemory's ingestion handles reconciliation and conflict resolution — see [dreaming keeps the graph alive](https://supermemory.ai/docs/concepts/graph-memory#dreaming-keeps-the-graph-alive). It also supports multi-modal ingestion.

supermemory is specialized towards memory, so it is much cheaper to run and much faster, while being [fully composable](/blog/composable-memory-interface-contracts/) at the same time. Instead of git, we have our own versioning system that's embedded with our data structure. Instead of full files, we construct files on demand, which also makes sure that info is always fresh.



> <https://twitter.com/DhravyaShah/status/2101535378557874196>

Below is the same basic memory pattern in supermemory, using `supermemory@5.0.1`, `@supermemory/tools@3.0.0`, AI SDK 5 and Zod 4. Tools 3's exported tools use AI SDK 5 types; the middleware also supports AI SDK 6, but don't mix those tool types. It isn't proof of Instinct's internal implementation; it's a small, composable starting point.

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

The fixed user is only for a local example; derive the namespace from authenticated server state in a deployed app. `getBuckets` returns a name-to-description map, and `setBuckets` adds or updates namespace-owned entries without removing omitted buckets. Organization-owned buckets stay protected. A direct profile read is `memory.profile(userId)`; the wrapper retrieves profile context automatically.

So yes — that's the memory pattern we observed in Instinct, and how you can build a similar system with supermemory.
