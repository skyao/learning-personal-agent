来源：https://medium.com/@ayush.girme/my-first-day-with-claude-duet-an-ai-chief-of-staff-that-asks-before-it-sends-9c6b3f121198
取文：2026-12-11，作者 Medium RSS 全文（原站直接下载返回 403）

My First Day With Claude Duet: An AI Chief of Staff That Asks Before It Sends

![](images/img-01-3e991a.png)

I connected my Gmail and Google Drive to Claude Duet on December 11. About two hours later, a follow-up email I’d been waiting on had gone out, a LinkedIn post was live, and my Discord server’s bot had a plan to go from 10 posts a day to 3.

Claude Duet is an app where Claude works like a chief of staff. You connect your apps, it reads what’s going on, suggests what it can take off your plate, and does the work in the background. The rule that matters most: anything that goes out in your name waits for your OK.

Here’s everything it did on day one, including the parts it couldn’t do.

![](images/img-02-fc47c6.png)

### Step 1: It read my apps and told me how I work

My calendar was empty, so it worked from my mail and Drive. A few minutes later it sent me a short read of how I work. It said I learn by building, hand repeat work to automation, and follow up when answers are slow. Then it said what that meant for me: “I’ll bring you finished drafts to review rather than more steps to do.”

It was a little strange to be summed up by an app that had only read my inbox for a few minutes. But it was right.

It asked me to tell it if anything sounded off. Then it suggested three tasks it could start right away. I started all three.

### Step 2: A follow-up I’d been waiting on

Weeks earlier I had sent some documents to an organization and followed up once, with no reply. Claude found the thread, read it, and drafted a firmer follow-up with the dates of my earlier emails.

It didn’t send it. The draft showed up as a card with a Send button. I read it, pressed Send, and Claude sent it as a reply in the same thread.

That’s when I understood how this app works. It does the writing, but the Send button stays mine.

### Step 3: A security checklist it was honest about

Relevance AI, a tool I signed up for, had emailed a security notice. It asked users to rotate API keys they had connected through Pipedream.

Claude searched my mail and Drive for the services I had connected. It couldn’t find any, and it said so instead of guessing. So the checklist starts with my own lists:

1. Check Relevance’s connectors for anything connected with an API key.
2. Revoke those keys on each service’s site, and make new ones if I still use them.
3. Reconnect through a verified connector where there is one.
4. Change any keys saved in my own Pipedream account too.

It didn’t sign in anywhere or change any keys, and it told me that too.

### Step 4: From blog draft to LinkedIn post

My automation writes a Medium blog draft every 2 days with Google Apps Script. The newest one was about AI agents getting their own phone numbers.

Claude turned it into a LinkedIn post. First it checked the facts against news reports: AgentPhone, a YC-backed startup, raised a $4.5M seed round to give AI agents their own numbers, and agents already make over a million calls and texts a day through it. Then it told me which lines were its guess at my voice, so I could fix them.

I posted it myself the same day.

When I asked what was next in my LinkedIn plan, it found the plan in a Claude chat from the day before. Next up was an invite post for AI Builders Guild, the Discord server I co-run. Before writing it, Claude asked me two questions: how many members we have, and what they do there.

My honest answer: 38 members, and nobody active yet.

### Step 5: Fixing my Discord server’s bot

That answer turned one post into a bigger task. Claude wrote an activity and growth plan for the Guild:

* Message each member myself, and add channels for intros and for showing builds
* Run the first build challenge from December 15, with entries due December 21
* Hold the first live session on December 21 at 7 PM IST, showing how I built the Guild’s news bot

It couldn’t open the Discord server itself, so it read my Autopost sheet, the Google Sheet that feeds the bot. That’s where it found the real problem. 10 channels were posting every day, about 70 bot posts a week for 38 people. It also found two channels sharing one webhook, and that day’s AI news post had failed because Discord blocked posts sent too fast.

It asked before changing anything. I said yes, and it cut the sheet to 3 daily channels (ai-news, ai-tools and careers-internships) and 4 weekly ones, posting on Monday, Tuesday, Wednesday and Friday. Three channels are paused.

![](images/img-03-45f0db.png)

### Where it stopped and handed things to me

Two changes were out of its reach. This is the part I liked most: it didn’t just say it couldn’t. It gave me exactly what to paste.

The routine that writes the daily posts was set up in another Claude chat, so Claude Duet couldn’t edit it. It gave me the new instructions to paste on the Scheduled page in the Claude app.

The posting script lives in Apps Script, which it couldn’t open either. So I pasted my code into the chat. Before I did, it told me to delete any webhook link in it, because those let anyone post to your server.

It found that the script only posts for channels marked active, so the new weekly posts would have been skipped. The first fix drops that check:

```
if (name && r[2]) hooks[name] = String(r[2]).trim();
```

The second fix adds a 3-second pause after each post, so Discord stops blocking them:

```
Utilities.sleep(3000);
```

Two lines, ready to paste.

### What I learned

* **It asks before it acts for me.** The email went out only after I pressed Send. The sheet changed only after I said yes.
* **It says what it couldn’t check.** No made-up list of keys, and a warning on every line where it guessed my voice.
* **It brings finished work, not more steps.** A draft to send, a post to publish, two lines of code to paste.
* **It has real limits.** It couldn’t open my Discord server, my Apps Script or a routine from another chat. Each time, it handed me the exact steps instead.

Claude Duet says it will show me one new tool each day from tomorrow. I’ll write about what it does with my week, good or bad.

If you’re building with AI, whether it’s agents, n8n workflows or something half-broken, come build with us in AI Builders Guild: <https://discord.gg/jyjBYKYe2> Share what you’re making, ask for help, and join the first challenge on December 15.

What would you hand to an AI chief of staff first?