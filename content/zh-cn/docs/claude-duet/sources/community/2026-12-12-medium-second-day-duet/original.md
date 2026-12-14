来源：https://medium.com/@ayush.girme/my-second-day-with-claude-duet-it-checked-my-work-then-did-the-clicking-80f0258477f1
取文：2026-12-13，直接下载

![](images/img-01-a51a8a.png)

Day 2 with Claude Duet was a Saturday. By the end of it, my Discord server had a proper front door, 29 bot channels were out of the way, and a demo I had promised back in November was finally in the right inbox.

If you missed day 1: Claude Duet is an app where Claude works like a chief of staff. It reads the apps you connect, suggests what it can take off your plate, and does the work in the background. Anything that goes out in your name waits for your OK.

Day 1 was about it reading my apps. Day 2 was about it doing things in them, and checking my work along the way. Here’s how it went, including the part where I was wrong.

![](images/img-02-456163.png)

### Step 1: A morning brief with two things in it

At 8:21 AM I got my first morning brief. It didn’t list everything in my inbox. It picked two things:

- **Set up the new Discord channels for AI Builders Guild**, the server I co-run. Our first build challenge goes up on Monday, and it needs those channels in place.
- **Send the SWAYAM demo to the organizer of my AI learning community.** I had promised him a demo video and a write-up on November 17.

For the first one, it gave me six steps to do in Discord, about 20 minutes of work, with all the welcome text ready to paste.

### Step 2: I said I’d done it. I hadn’t.

I told Claude I had already done the Discord setup, and that it could check the server in its browser.

So it checked. None of the six steps were there. No Start here category, no new channels, nothing pinned. It didn’t change anything. It just told me what it saw, asked if I had made the changes in a different server, and pointed out that I could rename two channels I already had instead of making new ones.

I’d rather hear that on Saturday than find out on Monday, when the challenge goes up and nobody can find it.

This is the habit I didn’t expect. It doesn’t take my word for it, and it doesn’t take its own word either. It looks first.

### Step 3: “Do this by yourself”

That was my whole reply. Claude asked to use my Chrome, where I’m already signed in to Discord. I allowed it, and about 25 minutes later the server looked like this:

- The Welcome category became **Start here**, with everything a new member needs in one place.
- A new **weekly-challenge** channel. My old demos and beginner-questions channels became **show-your-builds** and **help-and-questions**.
- **start-here** is now read-only for members, but the Guild’s welcome bot can still post there.
- All **29 bot channels** moved into one **AI feed** category at the bottom of the list.

![](images/img-03-1f46b5.png)

It deleted nothing. Five categories are now empty, and it left them for me to remove.

It also stopped short of posting. The welcome message and my intro post are drafted, but they go up only when I approve them. My intro has a blank line, “Want to build next”, that only I can fill in.

### Step 4: The demo I’d promised in November

SWAYAM is my AI project manager. It’s a Python MCP server that lets a team plan work by talking to Claude, then saves the plan to Notion and GitHub. In November I sent a project report about it and promised a demo video and a write-up. Then the video sat in another Claude chat for a few days.

Claude drafted the reply in my voice and asked if it should share my write-up, a Google Doc, as view-only. My first answer was “Not now”, and it waited. A couple of minutes later I said yes, and asked to check the email before it went out. It shared the Doc and showed me the draft. Nothing was sent.

Then we hit a real wall. The video lives in my Swayam chat in Claude, and video files can’t be sent into Claude Duet’s chat. Claude couldn’t pull the file out of that chat either.

So it found a route around the wall instead of giving up:

1. It saved the reply as a draft in my Gmail, in the same thread as my November report.
2. It noticed the Doc link in the draft showed as a long Google redirect, and fixed it to the plain address.
3. I downloaded the video, attached it in Gmail and pressed Send myself, at 10:09 PM.

A few hours later he replied that he’d take a look. A promise from November, closed on a Saturday night.

### Step 5: Connecting Zoom, and saying no to n8n

On day 1, Claude Duet said it would show me one new tool each day. Day 2’s tool was connectors: linking the apps I already use. It suggested two, Zoom and n8n, because Zoom had said my meeting notes were ready.

I connected Zoom and asked for the notes from my latest meeting. The answer was honest, if not exciting. My latest session had a 73-minute recording, but only the host can open it, and there was no AI summary. The notes page Zoom said was ready turned out to be empty. It didn’t invent a summary to make me happy. It told me there was nothing to read.

Then I said no to n8n. I’m not using n8n for any automation right now, and when I do, it runs in a Docker container on my own machine, not in the cloud. Claude said it wouldn’t suggest it again, and it remembered the Docker part in case I go back to it.

Saying no turned out to be as useful as saying yes. It’s one less thing it will keep offering me.

### What I learned on day 2

- **It checks before it believes.** It checked my Discord server when I said I’d done the setup, and told me plainly that I hadn’t.
- **My OK is per step, not per task.** I said “Not now” to sharing a Doc, then yes two minutes later. It waited both times, and still didn’t send the email until I did.
- **When it hits a wall, it finds a route.** It couldn’t touch the video, so it set up a Gmail draft where I only had to attach it and press Send.
- **It can do the clicking.** With my Chrome, it reorganized a whole Discord server, and it deleted nothing on the way.
- **It takes a no.** One sentence about n8n, and it stopped suggesting it.

### What’s next

The welcome and intro posts are still waiting on me, and I need to fill in what I want to build next. The first Guild challenge goes up on Monday, December 14, with entries due Sunday, December 20.

If you’re building with AI, whether it’s agents, MCP servers or something half-broken, come build with us in AI Builders Guild: <https://discord.gg/NdgNjkXmz> Share what you’re making, ask for help, and join the first challenge.

Would you let an AI click around your Discord server for you?
