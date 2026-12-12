来源：https://www.paintos.com/blog/overnight-migration/
取文：2026-12-12，直接下载后用 extract.py 抽取

Chris Kiefer · December 11, 2026

On Tuesday night I handed a client's QuickBooks Desktop migration to a Grok Bot and went to sleep. When I woke up, it was done.

**Want the whole playbook?** Every step, the prompts the bot used, diagrams, the QuickBooks AMA video and a free checklist.

[Read the full migration guide →](/blog/quickbooks-desktop-migration/)

![Cartoon: a painting company owner asleep on the couch while small robots in painter's caps carry file folders from an old desktop computer to a glowing laptop, with the sun coming up in the window](images/robots-overnight.jpg)

**30 min**of prompting before bed

**36 to 40 hrs**of work done overnight

**$0.34**an hour for the computer it set up

**$3,000**what we used to pay for each migration

## The job I've done about 25 times

Over the last five years I've moved painting companies from an old system to a new one about 25 times. The first one was when I worked at Webfoot. I started on a Friday at 4 PM, worked until midnight, was back at it at 7 AM Saturday, went to church Sunday and worked the rest of the day, and barely had it done by Monday morning.

The ones since have been faster, and just as tedious. Export, import, test, check, find what copied wrong, export again.

## What I did on Tuesday night

1. **I gave it the whole file.** A backup of the client's QuickBooks Desktop company file, about a gigabyte.
2. **I gave it one objective.** Figure out how to get everything into HubSpot while I sleep. I want to wake up with it done.
3. **I let it work out the how.** It worked out that it needed QuickBooks Desktop running somewhere, so it set up a virtual computer in our Google Cloud account for about 34 cents an hour.
4. **I answered its questions before it asked them.** I told it, "The answer to all questions is yes. You can proceed." A couple of times before bed I nudged it along.
5. **I put a second bot on the night shift.** My main bot checked on the migration bot once an hour to make sure it was still working. As far as I can tell it checked once and approved one thing it was waiting on.

I woke up the next morning in a great mood. The data was in HubSpot, and it checked out. Realistically that's 36 to 40 hours of work from about 30 minutes of prompting.

## Why it worked

**It had a safe place to be wrong.** The client isn't using HubSpot yet, so nothing was at stake. If it got the whole thing wrong, we'd run it again the next night. That's what made "yes to everything" a reasonable instruction. I wouldn't hand it the keys to live books the same way.

**I asked for the outcome.** I told it what I wanted to see in the morning and let it figure out the steps, including the ones I hadn't thought of.

**It had its own computer to work on.** Grok Bot runs on a computer in the cloud, so it kept going after I closed my laptop. That's the main reason I reach for it when I want something done while I'm away.

## The part I care about more

The same day, a second client needed the same migration. I was about to pay an accounting firm $3,000 to do it, which I thought was a good price. Instead I told the bot to set up everything from the night before for the new file.

The bigger change is the cost. The vendor we used before charged us $3,000 each time we wanted to migrate data. When a migration costs $3,000, you do it once and live with it. When it costs almost nothing, you can run it daily. So for a company still on QuickBooks Desktop, its data can show up in its other systems daily, without anyone typing it in twice.

**If your books are on QuickBooks Desktop,** your data isn't stuck there. It can be moved, and kept in step with the rest of your systems, for far less than it used to cost.

What changed in Desktop this year and whether to move: [QuickBooks Desktop in 2026: what's true and what to do](/blog/quickbooks-desktop/). How to do the migration, with the bot template we used: [the QuickBooks Desktop migration guide](/blog/quickbooks-desktop-migration/).

## Want to try this yourself?

Start with something low stakes, like a test copy of a spreadsheet or a report you rebuild each month. Then give it the outcome, the answers to its likely questions, and a place to make mistakes. My breakdown of which AI to start with is here: [Grok Bot, ChatGPT or Claude: a December 2026 breakdown](/blog/which-ai-december-2026/).
