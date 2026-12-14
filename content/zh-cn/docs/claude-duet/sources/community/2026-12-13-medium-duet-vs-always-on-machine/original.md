来源：https://medium.com/@miu.aco.software/claude-duet-vs-an-always-on-claude-code-machine-price-speed-and-cost-9782ea87d8d1
取文：2026-12-13，直接下载

![](images/img-01-ac7cd4.png)

### Introduction

I’m Shu, a developer who builds web sites and apps. I mostly write Flutter and Java.

This started when I decided to build a marketing tool for my own app, Memotori. At the time, Claude Duet was included in my Pro plan at no extra cost and came with free credit. While I could try it for free, I wanted to see how it compares with the always-on machine I run at home, so I built the tool with Duet.

Memotori is a transcription and summary app that keeps recordings, notes, transcripts and summaries in one note, and it runs entirely on your device. Your audio and transcripts are never sent anywhere (I wrote about it in [this article](https://medium.com/@miu.aco.software/i-was-tired-of-switching-between-obsidian-and-my-transcription-app-so-i-rebuilt-it-as-a-notes-app-1c2c73b26500)). It’s available on the Microsoft Store for Windows and the Mac App Store, and the download links are at the end of this article.

#### What I built

On my first day with Claude Duet, I asked it about a web service of my own that collects marketing data. Within a few hours that afternoon, we had gone from deciding the spec to the database design, the API design, a skeleton that runs in Docker and connectors that pull real data, and it was running on my Ubuntu machine at home.

The service brings app and site downloads, page views, social media impressions and ad results into one place, and has AI suggest the next move. I’m starting by using it for Memotori myself, and designed it so other people can use it later.

In this article I give my conclusion first, then my reasons: pricing, how Duet compares with my always-on machine, model choice, and speed.

### Conclusion: worth using while the free credit lasts, then an always-on machine is better

- **Price:** While the free credit lasts ($500 a week, until January 8, 2027, 11:59 PM PT), Duet doesn’t use up your Pro allowance. Still, about $100 for one day of development felt expensive.
- **Speed:** It felt slower to me. Work that takes about 20 minutes on my VC65 felt like about 30 minutes on Duet.
- **Models:** On the Pro plan, you can’t choose the model or the effort level.
- **After the credit ends:** Duet and Claude Code on my VC65 will use the same Pro allowance. So I think the always-on machine is the better choice: I can choose models, it feels faster, and I can start my apps in Docker and check them. If you have money to spare and don’t want extra hardware at home, Duet is still worth it.

### Price: included in Pro, with free credit for now

Claude Duet is included in the Claude Pro, Max, Ultra and Team plans, with no separate subscription. It also uses the same usage limits as Claude on the web, the desktop app and Claude Code (as of December 13, 2026, from the [official pricing page](https://claude.com/pricing)).

Right now there’s also free credit just for Duet (from the [official help article](https://support.claude.com/en/articles/18709048)):

- **Amount:** $500 every week. Unused credit doesn’t carry over, and there may be a cap of $75 per 24 hours.
- **Period:** December 10, 2026 to January 8, 2027, 11:59 PM Pacific Time. Enterprise plans are not included.
- **Order of use:** Duet uses this credit before your plan’s limits, so your Pro allowance isn’t touched while credit remains.
- **Not covered:** Claude Code sessions that Duet starts (in my case, testing on my Ubuntu machine at home) and Claude Cowork sessions come out of your normal plan limits.

I’m on the Pro plan ($20 a month). Having Duet write the spec and source code for this web service used about $100 of credit, about a fifth of the weekly free credit. Here’s how much it produced (counted from the repository on December 14, 2026; line counts exclude blank lines):

![](images/img-02-b82615.png)

Still, about $100 for one day of development felt expensive.

### How it differs from an always-on AI machine

I had already set up an ASUS VC65 mini PC at home with Ubuntu Desktop as a dedicated, always-on Claude Code machine. Claude Code’s Remote Control runs on it, so I can have it work even when I’m away. I wrote about the setup in “[Turning a Spare Mini PC into an Always-On Claude Code Machine](https://medium.com/@miu.aco.software/turning-a-spare-mini-pc-into-an-always-on-claude-code-machine-remote-control-tmux-cron-3fb71110e126)” (also on [dev.to](https://dev.to/miura_acoustic_s1pro/turning-a-spare-mini-pc-into-an-always-on-claude-code-machine-remote-control-tmux-cron-2980)).

After using both, I found Duet isn’t so much a replacement for that machine as something that sits on top of it. Here’s how they compare.

![](images/img-03-b05651.png)

#### Cost

Claude usage costs the same for both: the Pro plan at $20 a month. The difference is the always-on machine’s electricity and hardware.

- **Electricity:** about $3–7 a month (estimate; ¥430–1,000, at ¥150 to the dollar). The VC65 series has a 35 W-class CPU and a 90 W power supply (configurations vary by model). Running 24 hours a day is 720 hours a month. At about $0.27 (¥40) per kWh (TEPCO’s Meter-Rate Lighting B second tier of ¥36.45 plus about ¥4 renewable energy surcharge, excluding the fuel cost adjustment), an average of 15 W comes to about $3 (¥430) a month, and a constant 35 W to about $7 (¥1,000).
- **Hardware:** about $65–165 used (¥10,000–25,000). The average winning bid on Yahoo! Auctions over the past 180 days was about $87 (¥13,000; 13 sales), and one with extra memory and an SSD sold for about $253 (¥38,000) (as of December 14, 2026).

The thing to watch is what happens after the free credit ends. There’s been no announcement that Duet will become a paid add-on; it stays included in Pro, but its usage will come out of your Pro allowance. That means Duet and Claude Code on the VC65 will share the same allowance.

It still feels expensive, so once the credit ends I’d rather save by matching the model to each task on my always-on machine.

#### How I split the work

In practice, the work split this way too: Duet did the design, and the always-on machine did the testing. Duet handled the design, the skeleton and the tests in the cloud. When I asked it to hand the work over to the VC65 for testing, Duet set up a Claude Code session on the VC65. When it found Docker wasn’t installed there, it asked me before installing it.

This boundary is also where I got stuck. After I restarted the VC65, Remote Control stopped, and Duet couldn’t reach it. At one point it showed as connected, but that was a stale status. In the end I restarted it from a terminal in front of the VC65, and had Duet set it up as a systemd service so it starts automatically after a reboot.

For things like starting an app in Docker and checking it in my own browser, the always-on machine is the better fit. Duet’s cloud computer can run Docker containers, but there’s no way to open the app from my browser at home, and the work environment gets cleared after a period of inactivity (I had Duet test this itself).

So while the free credit lasts, I’ll use Duet to save my Pro allowance, and keep using the always-on machine for testing.

### Models: you can’t choose on Pro

I couldn’t find a place to switch models in Duet’s chat. It turns out the plan decides whether you can (as of December 13, 2026, from the official help article “[Get started with Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)”):

- **Pro, Team Standard:** fixed to Claude Opus 5.5. Duet decides the reasoning effort based on the task.
- **Max, Ultra, most Team Premium:** you can switch to Claude Fable 5.2 and choose the effort in Settings. Choosing Fable 5.2 or a higher effort uses up your limits faster.

Claude Code sessions that Duet starts, though, let you choose the model with /model or --model, just like regular Claude Code (from the [Claude Code docs](https://code.claude.com/docs/en/model-config)).

I’m on Pro, so the model was fixed to Opus 5.5. Not being able to choose sometimes feels wasteful. That said, the answers are reasonably smart, so I have no complaints there.

### Speed: it felt a little slower than my VC65

This part is only my impression. I didn’t time and compare them. Writing source code felt like it took about 30 minutes on Duet, for work that takes about 20 minutes on my VC65.

Duet’s records show the web service’s skeleton (31 tests) took about 35 minutes, and the data connectors (64 tests) about 36 minutes. Replies to short questions took about 10–20 seconds.

I can’t say for sure why it felt slower, but there are two likely factors:

- **Where it runs and its steps:** According to the official help, Duet runs on its own computer in the cloud. When I asked Duet, it suggested it may be because of extra steps: long work is handed to a separate thread that starts by re-reading its instructions and memory, and it checks the task’s status before replying. (There’s no official confirmation of this.)
- **Model and effort:** On the VC65, Claude Code usually runs Opus 5.5 at low effort for planning and Sonnet at medium effort for implementation. The Claude Code docs say lower effort is faster for straightforward tasks. But I can’t see which effort Duet chose, so I can’t say that’s the reason.

It’s nice that Duet keeps working even after you close the app. Even so, the waits felt long.

### For reference: what I did with Duet in one day

My first message was “I want to develop an app. Can I do that with Duet?” Here’s how the day went from there.

![](images/img-04-8c4896.png)

#### Deciding one thing at a time, with options

When I wrote “First I want to pin down the spec. Let’s go one step at a time,” Claude really did ask one question at a time. Each time it gave 2 to 4 options, with the good points and concerns of each, plus a recommendation. I could move on just by replying with a number or “that’s fine.”

When I was unsure, I could take a detour. For the database design, I said I wanted to compare it with other layouts, and it laid out three: long, wide and per data source. Then I proposed my own idea, “keep raw data long and screen data wide, separately,” and it reworked the design around that.

#### Naming it together

I also had it suggest names for the service. For each candidate, it searched for existing services with the same name, and I passed on the ones that were taken. In the end I went with a name I’d suggested myself. It also added a note to check trademarks before going commercial.

#### Unfamiliar tech, explained in my own terms

Python and PostgreSQL’s row-level security (RLS) are outside my usual comfort zone. When I asked for a short explanation of RLS, the answer was: “It’s like the WHERE org\_id = ? you write every time in PHP to protect data, except the database enforces it.” That clicked immediately. Being able to keep digging, with questions like “Can’t I use a connection pool?” and “How far is this supported outside PostgreSQL?”, is something only a conversation gives you.

Since I only had to pick from the options, I never got stuck deciding, and it saved me a lot of typing.

#### All the way to building it

Once the design was in place, one line, “I want to start building,” kicked off the skeleton. Running it locally took just two commands, and it ran on my Ubuntu machine at home too. After that, it built the connectors for the stores and GA4, and a settings screen for entering credentials.

### Summary: Duet while the free credit lasts, then the always-on machine

To restate my conclusion: Claude Duet is worth using while the free credit lasts. Without touching my Pro allowance, I went from a conversation to a spec and source code in one go.

On the other hand, it felt slower than my always-on machine, and on the Pro plan you can’t choose the model or the effort. Once the credit ends, Duet and Claude Code share the same Pro allowance, so after that I plan to rely mainly on my always-on machine.

Still, being able to use it separately from my Pro allowance during the free credit period was a real help. My Pro allowance had been running out quickly lately, so having a separate place to work made a big difference.

### Memotori

Transcription and summaries run entirely on your device. In 2.0, I rebuilt it so memos, recordings, transcripts, and summaries live together in “notes.”

- Windows (Microsoft Store): <https://apps.microsoft.com/detail/9N7KPTFRFX2M?cid=medium-duet-en>
- Mac (App Store): <https://apps.apple.com/app/memotori/id6814051112?pt=359959&ct=medium-duet-en&mt=8>
- Questions, bug reports, and requests on Discord: <https://discord.gg/rrH2DnJJjr>

Previous dev log:

- #7 I Tried to Make WebView2’s Background Transparent in WinUI 3. It Took a Custom Host.: <https://medium.com/@miu.aco.software/i-tried-to-make-webview2s-background-transparent-in-winui-3-it-took-a-custom-host-761a8389e609>
