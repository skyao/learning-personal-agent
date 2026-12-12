来源：https://haroon.pro/articles/ai-agent-everyday-life
取文：2026-12-12，直接下载后用 extract.py 抽取

I have used Instinct, a personal AI agent I text on WhatsApp, for six weeks. It tracks my parcels, summarises my email a few times a day, drafts my complaints and flags emails that look wrong. I build AI agents myself, so I went back through each of those moments with a builder's question: what has to exist underneath for an agent to behave like that?

The short version

- **Every fact needs its source stored with it.** "Delivered, according to the shop" is a record with a source field. A chat history alone cannot say it.
- **Approval has to be bound to the exact words.** Gmail has no permission for "write drafts but never send", so the brake lives in the agent's own code or nowhere.
- **Mail authentication proves the domain, not the bank.** SPF, DKIM and DMARC can all pass on a scam domain. "Did you ask for this?" checks the one thing an attacker cannot forge.
- **Agents should talk to each other in fields, not prose.** Free text from another agent is untrusted input, the same as a stranger's email.
- **The chat app is only a pipe.** Meta is cutting Instinct off WhatsApp in India on 14 December. What the agent knows has to live behind the pipe.

How to read this

I do not know how Instinct is built inside, and I will not guess. Three kinds of sentences follow, and I keep them apart: what I saw in my own chats, what I was told (by Instinct, a shop or the news, with a link), and how I would build the same behaviour myself, with the standard or paper behind it.

01 · WHAT IT DOES

## What does a personal AI agent *actually do?*

Instinct is an AI agent you text, the way you text a person. It is invite-only. In six weeks it has done four kinds of work for me.

- It keeps one page of my orders, one card each, and I tick a card when the thing is in my hands.
- A few times a day it sends me a short summary of my email.
- It drafts complaints and replies, and shows them to me before anything goes out.
- It flags emails that look wrong, and asks me before it does anything with them.

Take the chat away and each job is ordinary software with a language model in the middle. The model reads a message, picks a tool (read the inbox, open a tracking page, write a draft), reads what the tool returns, and either acts again or replies. What made me trust Instinct sits outside that loop: where facts come from, when it stops, what it is allowed to touch. I call that layer the harness, and I wrote a whole piece on it in [Agent Harnessing](/articles/agent-harnessing).

This is what each job needs underneath, as I would build it.

| Job | What it needs underneath | What goes wrong without it |
| --- | --- | --- |
| Order cards | One record per order, each status stored with who said it | A shop's wrong date becomes your truth |
| Mail summaries | Read access to the inbox, a schedule, and hidden text stripped before the model reads | An attacker's invisible line rewrites the summary |
| Drafts | A prepare step and a separate send step, with you in between | A yes to one draft quietly sends another |
| Flags | The mail's authentication results, and a question back to you | A passing check gets read as "safe" |

#### The quiet part: the summaries

The mail summaries are the quietest part. I cannot point to one dramatic thing they caught. They just mean I know what is waiting for me without opening every email.

They are also the part with the most plumbing. If I built them on Gmail, I would not poll the inbox every few minutes. The [Gmail API can push a notice](https://developers.google.com/workspace/gmail/api/guides/push) to a Google Cloud Pub/Sub topic when a mailbox changes, and the app then calls `history.list` to fetch only what changed since the last `historyId` it saw. The catch is in Google's own docs: the watch has to be renewed at least every 7 days, and Google recommends once a day. Forget that and the summaries stop with no error anywhere. The digest itself is a scheduled job over the new messages, a few times a day.

The rest of this piece is four moments that taught me what an agent like this is good for, one change to the chat app it lives in, and where it stops.

02 · THE PARCEL

## What happens when a shop says *delivered?*

In late October I ordered a lot of things in a few weeks. LEGO sets, a monitor, a gaming accessory, a chair, body wash. I know. Then I did what most people do. I lost track.

So I asked Instinct for one page where each order has a card, and I tick the card when the thing is actually in my hands. Not when a shop says so. When I say so.

One shop emailed that a parcel was delivered, and printed a delivery date that came before the shipping date. The date was impossible. Instinct did not use it. It told me the shop said delivered, marked the card "delivered, according to the shop", and left the last tick to me.

#### A status is a claim with an author

An agent can only say "according to the shop" if it kept who said it. In a plain chat history, "your parcel was delivered" is just words with no owner. To keep the owner, each order has to be a record, and each status on it a claim with a source.

This is how I would store one card. It is my design, with made-up values, not Instinct's.

Order record, illustrative

```
{
  "order": "order-07",
  "status": "delivered_per_seller",
  "claims": [
    { "says": "shipped",   "date": "2026-10-28", "source": "seller_email", "ref": "msg-81f2" },
    { "says": "delivered", "date": "2026-10-26", "source": "seller_email", "ref": "msg-93ac",
      "check": "failed: delivered before shipped, date not used" }
  ],
  "received": null,
  "received_set_by": "me only"
}
```

- **Claims, not facts.** The record holds what each party said, with a pointer to the email it came from. The W3C provenance standard, [PROV-O](https://www.w3.org/TR/prov-o/), has a property for exactly this, `prov:wasAttributedTo`: this thing came from that agent. You do not need the full standard. You need a source field and the habit of filling it.
- **A check on every new claim.** Some things cannot be true: delivered before shipped, refunded before ordered. One comparison per claim catches them. When a check fails, the claim stays in the record with the failure attached, and its date is not used. Deleting it would hide that the shop's data is broken. Using it would make my card wrong.
- **One field only I can write.** `received` moves only on my message. No email can set it, however official it looks. The last tick I kept is, in code, a permission on one field.

Researchers have taken the same idea much further. Google DeepMind's [CaMeL](https://arxiv.org/abs/2503.18813) tags every value an agent handles with where it came from and who may read it, and checks those tags before each tool call. My order card is the small, boring version of that. Boring is fine for a list of parcels.

A tool that says done is easy to build. A tool that says the shop says done, you decide, is the one I trust.

03 · THE REFUND

## Does it send messages *in my name?*

One order, a chair from Flipkart, never arrived. The tracking stopped at a transit hub and sat there. Flipkart had promised a fix by a date. The date passed.

Instinct kept checking, and told me when that date passed with nothing. It offered a firmer message to Flipkart and showed me the words first. I read it and sent it as it was.

The refund came. When I told Instinct the money had arrived, it dropped the refund watch and took the chair off my list.

Notice what it did not do. It did not send anything in my name without showing me. It did not tell me the refund was in my account. It only had my word, and it said so.

#### The watch: a timer that outlives the chat

A language model does not wake up on its own. "Told me when that date passed" means something outside the model held the date and fired when it came. I would store the promise as a record (which order, what was promised, by when, who promised it) with a durable timer for that date. Durable means it survives restarts and deploys. A reminder that dies with a server is worse than none, because you stop watching yourself.

When the timer fires, the agent should read the tracking page and the latest email again before it says a word, so it reports the state now and not the state from three days ago. And when I said the money had arrived, the right move was to cancel the timer and close the record. That is what I saw it do.

#### The send: two steps with me in the middle

Sending in my name is the one action here I cannot take back. An email that is out is out. So the send has to be split in two, prepare and then commit, with me between them, the way a database commits a transaction only after its checks pass.

The Gmail API is already shaped like this. [`drafts.create` puts a draft in your mailbox and `drafts.send` sends it](https://developers.google.com/workspace/gmail/api/guides/drafts). The trap is in the permissions. Google describes `gmail.compose`, the scope that lets an app write drafts, as "Manage drafts and send emails", and lists it as a [restricted scope](https://developers.google.com/workspace/gmail/api/auth/scopes). There is no Gmail scope for "write drafts but never send". So "it always shows me first" cannot be a setting in your Google account. It is code in the agent, or it does not exist.

This is the approval I would build, so that a yes means something.

Approval record, illustrative

```
{
  "action": "send_email",
  "to": ["support@seller.example"],
  "subject": "Order 4471: refund overdue",
  "body_sha256": "9f2c41...e01a",
  "approved_by": "me",
  "approved_at": "2026-11-12T10:42:00+05:30",
  "uses_left": 1
}
```

- **Bind the yes to the bytes.** Hash the exact body, recipients and subject I was shown. The send step recomputes the hash. If the model changed one word after my yes, the hashes differ and it has to ask again.
- **Spend it once.** One approval, one send, with an idempotency key, so a retry after a network timeout cannot send the complaint twice.
- **Write it down.** Who approved which text, and when. OWASP's top ten risks for LLM applications call the failure [Excessive Agency (LLM06)](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) and ask for exactly this: a human approves high-impact actions before they are taken.

#### How much I let an agent do in my name

| Rung | What the agent may do | Who presses send |
| --- | --- | --- |
| 1 | Show me the text in the chat | Me, from my own app |
| 2 | Put a draft in my mailbox | Me |
| 3 | Send once, after a yes bound to those exact words | The agent |
| 4 | Send on a standing rule I set | The agent, inside the rule |
| 5 | Send on its own judgement | The agent |

Everything Instinct wrote for my complaints stayed on rung three or below: I saw the exact words before anything went out. The one standing rule I set is in section 06. Rung five I do not give to anything.

Who said what

I saw the tracking stop. Flipkart told me the date. I told Instinct the refund arrived. It kept those three apart the whole time, so I can too. In record terms that is three claims with three sources: the carrier's page, the seller's email, and me.

An email that is out is out. The only place a brake works is before the send.

04 · THE BANK EMAIL

## Can an AI agent tell a scam email *from a real one?*

In early December an email landed saying an email-update verification had started on my bank account, and I had seven days to confirm it.

I did not remember asking for it. Instinct was not sure either. The sender address did not match my bank's main website. That does not prove a scam. It is a reason to slow down.

It did not open the link. It did not reply. It asked me one plain question: did you ask your bank to change your email?

That question made me stop and think, and then I remembered. I had. I said yes, it was genuine, and we moved on.

If I had not, the advice was the same: skip the link in the email and check in the bank's own app. Instinct could not tell me the email was real. It could only tell me not to trust it until I knew.

#### What a machine can check in an email

Every email arrives with a header the receiving server writes, `Authentication-Results` ([RFC 8601](https://www.rfc-editor.org/rfc/rfc8601)). It records three checks.

- **SPF** ([RFC 7208](https://www.rfc-editor.org/rfc/rfc7208)): was the server that sent this on the list of servers the envelope domain publishes in its DNS?
- **DKIM** ([RFC 6376](https://www.rfc-editor.org/rfc/rfc6376)): does the signature in the header verify against the public key the signing domain publishes, so the signed parts were not changed on the way?
- **DMARC**: did SPF or DKIM pass for a domain that matches the From address you actually see, and what does that domain's owner want done when it does not? DMARC moved onto the IETF standards track in May 2026 as [RFC 9989](https://www.rfc-editor.org/rfc/rfc9989), replacing RFC 7489.

Here is what a passing header can look like. The domains are placeholders.

Authentication-Results, illustrative

```
Authentication-Results: mx.google.com;
  dkim=pass header.i=@alerts.bank.example header.s=s1;
  spf=pass smtp.mailfrom=bounce@mailer.example;
  dmarc=pass (p=REJECT) header.from=alerts.bank.example
```

Look at the SPF line. The envelope came from `mailer.example`, a mail vendor, and SPF passed for the vendor, not the bank. DMARC still passed, because DKIM passed for the bank's own domain, which matches the From line. That setup is common. Companies send a lot of their mail through vendors and separate domains, which is why "the sender did not match the main website" is a reason to look closer and not a verdict. In Gmail you can see these results yourself: open the email, the three-dot menu, then Show original.

| Check | A pass proves | A pass does not prove |
| --- | --- | --- |
| SPF | The server was allowed to send for the envelope domain | That the envelope domain is your bank's |
| DKIM | The signing domain signed it, and the signed parts are unchanged | That the signing domain is your bank's |
| DMARC | The From domain you see stands behind this mail | That the From domain is your bank's, or that the request in it is real |

A scammer who registers a lookalike domain can set up all three on it, and all three will pass. Mail authentication answers "did this domain send it?" It never answers "is this domain my bank?"

India adds one signal a scammer cannot copy. In April 2025 the Reserve Bank of India [told banks to move to the `.bank.in` domain](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12837) by 31 October 2025, with IDRBT as its only registrar, so only banks can hold one. A link or sender under `.bank.in` belongs to a bank. It still does not tell you it is your bank, or that you asked for what the email says.

#### Why the question worked

"Did you ask for this?" checks the one thing no header carries: intent. The email claimed a change had started on my account. If I had started it, I would remember. Security teams call this checking through a separate channel. Here the separate channel was my own memory, and it cost one message.

The useful question was never "is this a scam?" It was "did you ask for this?"

05 · READING EMAIL

## Is it safe to let an AI agent *read your email?*

Every email an agent reads was written by someone else, and some of those people are attackers. A language model reads an instruction as easily as it reads a fact. That is prompt injection, and OWASP ranks it first, [LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), in its top ten risks for LLM applications.

Email is where it has already landed.

- **EchoLeak, CVE-2025-32711, rated 9.3 out of 10.** Aim Security showed that one crafted email could make Microsoft 365 Copilot leak data it had access to, with no click from the user. Microsoft fixed it on its servers in May 2025 ([The Hacker News](https://thehackernews.com/2025/06/zero-click-ai-vulnerability-exposes.html)).
- **Gemini's Gmail summaries, July 2025.** A researcher reporting through Mozilla's 0DIN bug bounty hid white, tiny text in an email. When the reader asked Gemini for a summary, the summary carried a fake warning that their Gmail password was compromised, with a phone number to call. It was a proof of concept, and no victims were reported ([BleepingComputer](https://www.bleepingcomputer.com/news/security/google-gemini-flaw-hijacks-email-summaries-for-phishing/)).

Simon Willison named the shape of these attacks in June 2025: [the lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/). An agent with access to private data, exposure to untrusted content and a way to communicate externally can be turned against its owner. A mail agent has the first two by definition. The third is any outbound action: a reply, a forward, a message to another agent, even opening a link, because a URL can carry stolen data inside it.

Meta turned that into a design rule in October 2025, the [Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/). Within one session an agent should have no more than two of these: [A] it processes untrustworthy inputs, [B] it has access to sensitive systems or private data, [C] it can change state or communicate externally. When a task needs all three, a human approves.

#### The bank email, in those terms

The bank email was [A], untrusted content. Instinct had [B], my inbox. And it took no outbound action [C] on its own. It did not click and did not reply. It asked me. Whatever it does inside, what I saw matches the pattern the Rule of Two asks for: I was the human who could approve the third step, and I approved nothing.

#### How I would build the reader

In June 2025 fourteen researchers published [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837). Two of their patterns fit a mail agent well, and I would add two plain rules of my own.

- **Plan, then read.** Decide which actions are possible from my request before reading any email. The email's text can fill in values, like an order number, but it cannot add steps.
- **Quarantine the raw text.** One model reads the untrusted email and returns only fields: sender, amount, date, "asks me to act: yes or no". The model that can call tools never sees the raw text. CaMeL builds on this split, and its authors report solving 77% of the AgentDojo benchmark's tasks with provable security, against 84% with no defence at all.
- **Strip what a person cannot see.** Zero-size fonts, white-on-white text and hidden elements go before the model reads anything. That alone defeats the trick in the Gemini demo.
- **Nothing new in a summary.** A summary may not contain a link or phone number that is not visible in the original email.

An agent that reads my email should be able to tell me anything and do almost nothing on its own.

06 · TWO AGENTS

## What happens when two agents *share your plans?*

I had invites to share, so I gave one to my girlfriend. Now her Instinct and mine pass notes. When I am in a meeting or tied up with work plans, mine tells hers, so she knows I am busy without waiting for me to reply.

This is the one place it does not ask me first. I set it up once, and it shares on its own. On the ladder in section 03, it is rung four.

That sounds like the opposite of everything above. It is not. I drew the line myself: one person, one kind of information, my meetings and plans. Everything else it says to anyone in my name, it still shows me first.

#### How I would build the pipe between two agents

I do not know what Instinct uses between our two agents. If I built it, the pipe would be narrow on purpose.

Availability note, illustrative

```
{
  "type": "availability",
  "busy": true,
  "until": "2026-12-11T16:30:00+05:30",
  "kind": "meeting"
}
```

- **Fields, not prose.** No meeting title, no attendees, no free text. Only what she needs to know: busy, until when, and roughly why.
- **One way.** My agent publishes. It does not take instructions from hers. Her agent's words are untrusted input to mine, the same as a stranger's email. An agent that holds my calendar, can message out, and reads free text from another agent has all three legs of the trifecta, just spread across two agents.
- **Scoped and revocable.** One grant, for one person and one kind of note, that I can withdraw, with a log of every note sent.

There is now a standard for agents talking to each other. Google released the Agent2Agent protocol (A2A) in April 2025 and gave it to the Linux Foundation that June. In April 2026 the project said [more than 150 organisations](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year) support it. In the [spec](https://a2a-protocol.org/latest/specification/), each agent publishes an Agent Card that says what it can do and how to authenticate, and work moves as tasks with states. Two of those states are `TASK_STATE_INPUT_REQUIRED` and `TASK_STATE_AUTH_REQUIRED`. Stopping to ask is part of the protocol.

I wrote about the wider patterns, how agents hand work to each other and who stays in charge, in [How Agents Communicate](/articles/agent-communication-explainer).

If the message has no field for a secret, it cannot leak one.

07 · THE WHATSAPP CUTOFF

## What happens when the chat app *shuts the door?*

The day after I first published this piece, the ground moved. On 10 December Instinct's founder, Noah Shinn, posted that Meta is restricting how personal assistants can use WhatsApp from 14 December. Instinct stays on WhatsApp only in Europe, Brazil and Turkey ([Digital Trends](https://www.digitaltrends.com/social-media/instinct-could-lose-whatsapp-on-december-14-but-you-can-still-text-it-elsewhere/), [Business Standard](https://www.business-standard.com/technology/artificial-intelligence/meta-blocks-ai-assistant-instinct-from-whatsapp-ahead-of-muse-s-launch-126121101028_1.html)). I use it from India.

#### Why Meta can do this

To WhatsApp, an agent you text is a business. It reaches you through the WhatsApp Business Platform, the same API a shop uses for order updates. Meta announced in October 2025 that its Business API terms would bar general-purpose AI assistants, and the rule applied to everyone from 15 January 2026 ([TechCrunch](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform/)). Meta told Engadget that general-purpose AI assistants cannot use the WhatsApp Business API. Regulators are pushing back: the European Commission is investigating, and on 9 December the UK's competition regulator, the CMA, said it is minded to order interim measures while it looks at the case.

#### Two platform rules that shape any agent on WhatsApp

- **Who pays.** Since 1 July 2025 Meta [charges per message](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing), and only for messages from a business to a user. Your messages to the agent are free. Its messages to you are billed.
- **The 24-hour window.** A business can send free-form messages only within 24 hours of your last message. After that it can reach you only with a pre-approved template. An agent that wants to speak first, with something like "the refund date passed", runs straight into this rule.

The first rule explains an outage users reported on 1 November. Instinct could still receive WhatsApp messages but could not send them. One user got only emoji reactions, and others got their answers by email or iMessage instead ([OfficeChai](https://officechai.com/ai/instinct-isnt-working-on-whatsapp-for-many-users-reportedly-over-a-billing-issue/)). Shinn [said](https://x.com/noahrshinn/status/2117063819931590784) a configuration issue on their side had interrupted payments to one of their service providers, and that it had been fixed. Meta's [error list](https://developers.facebook.com/documentation/business-messaging/whatsapp/support/error-codes) has a code for exactly this kind of failure, 131042: "There was an error related to your payment method." I do not know which error Instinct saw. The pattern fits the pricing: when the business side of billing breaks, only the business's messages stop.

#### The channel is a pipe

The engineering lesson is an old one: never let the transport own your state. For an agent that means four things.

- Your identity lives in the agent's own system. A WhatsApp number, an RCS number, a Telegram ID and an app login all map to one user.
- Memory, connected accounts and running tasks, like my refund timer, sit behind that identity. A new channel is a new adapter, not a new agent.
- Each adapter carries its own rules, such as WhatsApp's window and templates. Speaking first works differently on every channel.
- When one channel fails, say so on another. Users saw Instinct do something like this in November, over email and iMessage.

Instinct says your memory, linked accounts and running tasks come with you to RCS (in the US for now), Signal, Telegram or its new app, which is on Android now and in early access on iPhone. That is what I was told. I have not tested the move yet.

Whatever the agent knows has to live behind the pipe, because pipes get cut.

08 · WHERE IT STOPS

## Where does a personal AI agent *stop?*

I want to be fair about this part, because it is the reason I would recommend it to a friend. Each limit below comes from where the agent sits, and a better model would not remove it.

- **It cannot touch the real world.** It has no camera on my doorstep and no view of my bank balance. It reads emails and pages, so the strongest status an email can earn is "according to the sender". When the email is wrong, the agent can be wrong with confidence, which is why it tells me the source.
- **It asks before it speaks as me.** Anything that goes to another person in my name, it shows me first, apart from the one rule I set up. That is slower. I have decided slower is right.
- **It cannot prove an email is real.** Authentication proves a domain sent it. It cannot prove the domain is my bank, or that I wanted what the email asks for. A human with a phone still has to check.
- **It only knows what I tell it.** When I said the refund came, that was the whole evidence, one claim from one source. If I had been wrong, it would have been wrong with me.
- **It lives on someone else's platform.** Meta can close WhatsApp to it with a change of terms. The agent survives that only if its state lives somewhere else.

09 · THREE QUESTIONS

## What should you ask *before you trust one?*

If you want an agent to help with your errands, do not ask what it can do. Ask three things.

- **When it tells me something is done,** does it say who said so?
- **When it is about to speak for me,** does it stop and show me?
- **When it is not sure,** does it say so, or does it guess?

Those three questions matter more than any feature list. Everything else is a demo. If you build agents, each question maps to something you can build and test.

| Question | What to build | Section |
| --- | --- | --- |
| Who said so? | Claims stored with sources, a check on every new claim, fields only the user can write | 02 |
| Does it stop and show me? | Prepare and send as two steps, an approval bound to the exact text, used once and logged | 03 |
| Does it say when it is not sure? | A "not sure" answer the agent is allowed to give, and tests that reward it | 04, 05 |

The third is the hardest to build. Researchers at OpenAI and Georgia Tech [argued in September 2025](https://arxiv.org/abs/2509.04664) that standard training and evaluation reward guessing over admitting uncertainty. On the chat on this site I made "I do not know" a written rule. Every fact in an answer carries a number that points at its source, the links are attached by the server and not written by the model, and when nothing supports an answer it says "Haroon hasn't shared that" and offers a call.

The layer behind all three questions is what I wrote about in [Agent Harnessing: From Prompting to Harness Engineering](/articles/agent-harnessing), and the plainer version of it is in [Before You Build an AI Agent](/articles/build-ai-agent).

I am an AI engineer, and what impressed me was not the tricks. It was how often it said, I do not know.

Disclosure

I have invites to share for Instinct, and one of them went to my girlfriend.

10 · FAQ

## Questions people ask about *personal AI agents*

Track orders and deliveries, summarise your email a few times a day, draft complaints and replies for you to approve, and flag messages that look suspicious. It works from emails and web pages, so it cannot confirm things only you can see, like a parcel in your hands. A good one stores where each fact came from and tells you.

It can read the SPF, DKIM and DMARC results and spot warning signs, such as a sender domain that does not match the company's own site. A pass only proves that a domain sent the email, not that the domain is your bank. Check through the company's own app or website, never the link in the email.

Only after you see the words. A draft you approve is useful, as long as the approval is tied to that exact text and used once. An agent that sends for you unseen can put you in a spot that is hard to undo. If you let it share anything on its own, keep that to one person and one kind of information.

Only with limits. An email can carry hidden instructions for the agent, which is called prompt injection. An agent with your private data, untrusted email and a way to send things out can be turned against you. Look for one that asks before any reply, forward or link click, and that strips hidden text before it reads.

Since 15 January 2026, Meta's WhatsApp Business API terms bar general-purpose AI assistants. From 14 December 2026 Instinct stays on WhatsApp only in Europe, Brazil and Turkey. Elsewhere it moves to RCS in the US, Signal, Telegram and its own app, and Instinct says your memory and running tasks move with you.

11 · REFERENCES

## Sources

Everything I did not see myself traces back to one of these.

1. [Instinct could lose WhatsApp on December 14, but you can still text it elsewhere ↗](https://www.digitaltrends.com/social-media/instinct-could-lose-whatsapp-on-december-14-but-you-can-still-text-it-elsewhere/)  
   Digital Trends · digitaltrends.com · Dec 10, 2026
2. [Meta blocks AI assistant Instinct from WhatsApp ahead of Muse's launch ↗](https://www.business-standard.com/technology/artificial-intelligence/meta-blocks-ai-assistant-instinct-from-whatsapp-ahead-of-muse-s-launch-126121101028_1.html)  
   Business Standard · business-standard.com · Dec 2026
3. [Instinct isn't working on WhatsApp for many users, reportedly over a billing issue ↗](https://officechai.com/ai/instinct-isnt-working-on-whatsapp-for-many-users-reportedly-over-a-billing-issue/)  
   OfficeChai · officechai.com · Nov 2, 2026
4. [An update on WhatsApp service ↗](https://x.com/noahrshinn/status/2117063819931590784)  
   Noah Shinn · x.com · Nov 2026
5. [WhatsApp changes its terms to bar general-purpose chatbots from its platform ↗](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform/)  
   TechCrunch · techcrunch.com · Oct 18, 2025
6. [Pricing on the WhatsApp Business Platform ↗](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)  
   Meta · developers.facebook.com · docs
7. [WhatsApp error codes ↗](https://developers.facebook.com/documentation/business-messaging/whatsapp/support/error-codes)  
   Meta · developers.facebook.com · docs
8. [Configure push notifications with the Gmail API ↗](https://developers.google.com/workspace/gmail/api/guides/push)  
   Google · developers.google.com · docs
9. [Create and send draft emails ↗](https://developers.google.com/workspace/gmail/api/guides/drafts)  
   Google · developers.google.com · docs
10. [Choose Gmail API scopes ↗](https://developers.google.com/workspace/gmail/api/auth/scopes)  
    Google · developers.google.com · docs
11. [RFC 8601: Message Header Field for Indicating Message Authentication Status ↗](https://www.rfc-editor.org/rfc/rfc8601)  
    IETF · rfc-editor.org · May 2019
12. [RFC 7208: Sender Policy Framework (SPF) ↗](https://www.rfc-editor.org/rfc/rfc7208)  
    IETF · rfc-editor.org · Apr 2014
13. [RFC 6376: DomainKeys Identified Mail (DKIM) Signatures ↗](https://www.rfc-editor.org/rfc/rfc6376)  
    IETF · rfc-editor.org · Sep 2011
14. [RFC 9989: Domain-Based Message Authentication, Reporting, and Conformance (DMARC) ↗](https://www.rfc-editor.org/rfc/rfc9989)  
    IETF · rfc-editor.org · May 2026
15. [Migration to '.bank.in' domain ↗](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12837)  
    Reserve Bank of India · rbi.org.in · Apr 22, 2025
16. [PROV-O: The PROV Ontology ↗](https://www.w3.org/TR/prov-o/)  
    W3C · w3.org · Apr 2013
17. [LLM01:2025 Prompt Injection ↗](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)  
    OWASP Gen AI Security Project · genai.owasp.org · 2025
18. [LLM06:2025 Excessive Agency ↗](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)  
    OWASP Gen AI Security Project · genai.owasp.org · 2025
19. [Zero-click AI vulnerability exposes Microsoft 365 Copilot data without user interaction ↗](https://thehackernews.com/2025/06/zero-click-ai-vulnerability-exposes.html)  
    The Hacker News · thehackernews.com · Jun 2025
20. [Google Gemini flaw hijacks email summaries for phishing ↗](https://www.bleepingcomputer.com/news/security/google-gemini-flaw-hijacks-email-summaries-for-phishing/)  
    BleepingComputer · bleepingcomputer.com · Jul 2025
21. [The lethal trifecta for AI agents ↗](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)  
    Simon Willison · simonwillison.net · Jun 16, 2025
22. [Agents Rule of Two: A Practical Approach to AI Agent Security ↗](https://ai.meta.com/blog/practical-ai-agent-security/)  
    Meta AI · ai.meta.com · Oct 31, 2025
23. [Design Patterns for Securing LLM Agents against Prompt Injections ↗](https://arxiv.org/abs/2506.08837)  
    Beurer-Kellner et al. · arxiv.org · Jun 2025
24. [Defeating Prompt Injections by Design (CaMeL) ↗](https://arxiv.org/abs/2503.18813)  
    Debenedetti et al., Google DeepMind · arxiv.org · Mar 2025, updated
25. [A2A Protocol specification ↗](https://a2a-protocol.org/latest/specification/)  
    A2A project, Linux Foundation · a2a-protocol.org · v1.0
26. [A2A Protocol surpasses 150 organizations in its first year ↗](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year)  
    Linux Foundation · linuxfoundation.org · Apr 9, 2026
27. [Why Language Models Hallucinate ↗](https://arxiv.org/abs/2509.04664)  
    Kalai, Nachum, Vempala, Zhang · arxiv.org · Sep 2025
