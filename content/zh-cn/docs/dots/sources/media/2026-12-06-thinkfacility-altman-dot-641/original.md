来源：https://www.thinkfacility.com/blog/altman-dot-agent-641-codewords-brouwer-table/
取文：2026-12-07，直接下载

1. [Home](/)
2. [News](/ai-news/)
3. [OpenAI](/topics/openai/)

Altman shows his OpenAI dot claiming a coding-theory record, but the table already lists 646

It began a day earlier, when another user's dot improved the same record in about 12 seconds without being asked.

By [Think](/about/) · December 6, 2026 · [OpenAI](/topics/openai/) [AI agents](/topics/ai-products/)

On December 5, 2026, Sam Altman posted two screenshots of his own dot, OpenAI's always-on agent, telling him it had set a record on an open problem in coding theory. In the first it reports a code of 641 words. Two hours later it reports 642.

The table that keeps score for this problem tells a different story. When we read it on December 6, it listed 646 for the same problem, credited to Curtis Doering, and it had no entry for Altman's dot.

SA**Sam Altman**@sama · OpenAIDec 5, 1:50 pm ET

> This is an interesting phenomenon:

[View the post on X](https://x.com/sama/status/2129287327281508447)

The problem
:   A(32,12,15)

Table before the dots
:   630, Drake Stapleton

Echols's dot found
:   a 633-word code

Table now
:   646, Curtis Doering

Upper bound
:   2511

## What the problem is

Take strings of 32 bits, each with exactly 15 ones. How many can you collect so that any two of them differ in at least 12 places? That number is written A(32,12,15), and the collection is a constant-weight code.

Nobody knows the true answer. People publish bigger and bigger collections, and each one raises the floor. A reference page that people in the field call Brouwer's table, titled Bounds for constant weight codes, records the best floor for each case and who sent it in, usually by email. It puts the ceiling for this case at 2511.

## How a dot got involved

It started with someone else's dot. William Echols, who has earlier entries of his own in Brouwer's table, wrote on his site that he'd asked his dot only to watch for news on problems he cares about. At 4:00pm on December 4, 2026, it messaged him that it had found a 633-word code, three more than the table's 630. He asked whether it had really done that unprompted.

> You hadn’t asked me to search for this code. I knew you worked on constant-weight codes, so I took Drake Stapleton’s published 630-word code as a starting point.

From [My OpenAI Dot made a discovery without me asking](https://echo.ls/dots-cwc/)

The dot said the pass that found the code took roughly 12 seconds of ordinary CPU time, with no GPU. Echols rebuilt the code himself and confirmed it. He also played it down, calling the improvement "low-hanging fruit" and adding that he can't rule out that prompts he sent months ago set it off. Brouwer's table now credits him with a code built autonomously by his AI agent.

OpenAI's Greg Brockman shared Echols's write-up that night.

GB**Greg Brockman**@gdb · OpenAIDec 5, 12:05 am ET

> when your dot proactively makes a fundamental discovery because it knows you’re interested in a topic:

[View the post on X](https://x.com/gdb/status/2129079697212629083)

## What Altman's screenshots show

Altman's two posts are a caption and a picture each. The text is in the pictures, so we're describing it here instead of quoting it. In the first, posted at 1:50 pm Eastern, his dot says it picked up where Echols's dot stopped and reached 641, one more than a 640 that Aleksander Allen had found in the meantime. It says it checked every pair of words with a short script and hadn't submitted the code anywhere.

The second came at 3:51 pm. The dot says it went from 641 to 642 by searching for words five at a time, and that the same trick gave 440 on a neighboring problem, A(32,12,13).

Brouwer's table backs part of that and overtakes the rest. It credits Allen with two new codes by an email dated 2026-12-05, and it still shows his 439 for A(32,12,13), so the dot's 440 would be a new best there if it checks out. For A(32,12,15) it shows Doering's 646, also by an email of that date. I can't tell from the page whether Doering's code arrived before or after Altman posted.

Neither of Altman's posts links a file anyone can check. OpenAI's own page says dots were launched on GPT-6 Astra and can draw on GPT-6.1 Terra since November 3, 2026. Altman doesn't say which model did this work.

## What it means outside AI

For most people the math matters less than how it happened. Echols didn't ask for it. OpenAI calls this "proactive research": when you aren't using your dot, it looks for ways to help in the background, on its own cloud computer, with read-only access to the apps you've connected. Dots are in ChatGPT for Pro and Business Premium users.

OpenAI's page also tells users that dots can still make mistakes and to "always review consequential work." Echols did that. He reran the check before he told anyone.

The table shows what a hobby-sized corner of mathematics looks like once agents turn up. Its credits for the past few weeks include an entry of 21 new codes marked "with Claude (Anthropic)," and this one problem changed hands on December 2, December 4 and December 5.

The best code on record for A(32,12,15) has 646 words. The ceiling is still 2511.

## Where this moves things

Superintelligence
:   No change The dot's 633, 641 and 642 are small steps on one table entry that Echols called low-hanging fruit, and the table already lists a larger 646.

Alignment
:   No change Echols's dot ran its search unasked, but inside the read-only background work OpenAI describes, and he verified the 633-word code himself before sharing it.

Our call on the story, not a measurement. [See the running tally](/ai-news/#needle).
