来源：https://grokshelf.com/news/grok-bot-computer-use-mac
取文：2026-12-31，直接下载

## Grok Bot computer use on Mac: what it does and how to stay in control

Grok Bot 1.17.0 can see your Mac's screen, move the mouse and type for you. How the permissions work, how to check if you have it, and what to keep it away from.

**In short:** Grok Bot can now use your Mac itself, not only its own cloud computer · it can see your screen, move the mouse and type · it's in version 1.17.0 of the Mac app and appears to be rolling out gradually · you choose whether it asks every time, gets two hours, or doesn't ask at all · Stop gives you back control · xAI hasn't put it in the changelog or the docs yet

Until this week, Grok Bot did its clicking somewhere else. It worked on a computer in the cloud, while your own Mac stayed mostly off limits. Version 1.17.0 changes that. With your permission, the Bot can now open the apps on your Mac and use them the way you would.

X account Tesla Hype [posted about it on December 31](https://x.com/TeslaHype/status/2138655528003702891), saying 1.17.0 is "rolling out now". xAI hasn't announced it in writing that we can find. So we opened up the 1.17.0 app on our own Mac and read what it tells people. The permission details below come from there. We haven't put the feature through a proper test yet, so this isn't a review.

## What can Grok Bot do on your Mac now?

The app's own description is short: "Grok Bot will see your screen and move your mouse and keyboard while it works. Press Stop to take back control."

The video in Tesla Hype's post shows the idea. Someone types "Make a flyer for Saturday's cookie sale in Pages". A second pointer with the Grok Bot face appears, adds a title, drops in a photo, changes the background to green and types the date and place. Then the Bot replies in chat that the flyer is ready. It's a polished clip, so expect real life to be slower and messier.

What makes this useful is everything that lives only on your Mac: a desktop app with no web version, a file that never went to the cloud, or a program where you're already signed in.

## How is this different from before?

Grok Bot could already do a few things on a Mac, which makes this confusing. There are three separate ways it works.

![Three ways Grok Bot can work. Its own cloud computer: Browses, runs apps and makes files (Your Mac isn't touched). Commands on your Mac: Runs commands and works with files (Doesn't see your screen). Control of your Mac: Sees the screen, clicks and types (New in 1.17.0).](images/img-01-28efa3.svg)

The third one is the new part.

**Its own computer.** By default a Bot works on a computer in the cloud. That one keeps going when your laptop is closed, and it's still the better choice for long jobs.

**Commands on your Mac.** A setting called Execution on this computer lets a Bot run commands and handle files on your machine. [xAI's docs](https://docs.grok.com/grok-bot/approvals-security-and-privacy) say it asks you each time by default. It can't see or click anything that way.

**Control of your Mac.** This is new. The Bot looks at the screen and uses the pointer and keyboard.

There are two neighbors worth knowing about too. In November, Grok Bot learned to work with [Messages, Mail, Notes and other Apple apps](https://grokshelf.com/news/grok-bot-mac-apple-messages-mail-notes), each with its own switch. And [version 1.11.1 added Point and Chat](https://grokshelf.com/news/grok-bot-1-11-1-update), where you point at something on your screen and ask about it. In that one, you do the pointing.

## How do you check if you have it?

**1. Update the app.** You need Grok Bot 1.17.0 on your Mac. If yours is older, use the update button in the app, or get it from [xAI's download page](https://grok.com/bot/download). Our [Grok Bot download guide](https://grokshelf.com/guides/grok-bot-download) has the direct links.

**2. Look in Settings.** Open Settings and look under Permissions and under Computer for a line about controlling this computer. The app's text points to "Settings > Permissions > Control this computer".

**3. Read what it says.** If it says "Not available on this computer", the feature hasn't reached you. Having 1.17.0 isn't enough by itself: the app contains an on and off switch for this feature, and it's off unless xAI turns it on for your account.

**4. Allow it in macOS.** Your Mac has its own say. The app asks for Screen Recording, so it can see the screen, and for a second permission to click and type in your apps. It also warns that "an admin of this Mac will need to approve". On a work Mac, that may be your IT team.

## How much control do you give it?

You decide, and the choices are far apart. These are the ones we found in the app.

![How much control you can hand over. Ask every time: It asks before each click or keystroke (Slowest, safest). For one turn: It can control the Mac for that reply (Good for a first try). For 2 hours: Lasts 2 hours idle, and Stop ends it (Good for one project). Without asking: No prompt until you turn it off in Settings (Most trust needed).](images/img-02-051a86.svg)

From most careful to least. The short names are ours, the behavior is from the app.

At the careful end, "Grok Bot asks before each click or keystroke on this computer". That's safe, but it will be tiring for anything longer than a few steps.

In the middle, you can let it work for two hours. The app calls it "2 hours idle", which we read as two hours without use before the permission runs out. It adds that "Stop ends access right away".

At the other end, it can use your computer "without asking". You can turn that off in Settings at any time.

Our advice: start with single approvals on something harmless, like tidying a folder or filling in a document. Move to the two hour option once you've watched it work. We'd leave "without asking" off on any Mac that holds things you can't afford to lose.

**Enjoying this?** Get Grok news like this in your inbox once a week. Free, and you can unsubscribe any time.

## Is it safe to let Grok Bot use your Mac?

It's a bigger step than letting it use the cloud computer. The cloud one starts empty. Your Mac is full of your life: open email, saved passwords, photos, maybe a banking tab. When the Bot can see the screen, it can see whatever is on it.

A few habits help a lot:

**Close what it doesn't need.** Before you start, shut your bank, your password manager and any private chats.

**Stay nearby.** Watch the first few jobs from start to finish, and press Stop the moment something looks wrong. The app also says you can tell it to stop in chat.

**Be careful with web pages and emails.** Text on a page can be written to trick an AI into doing something you didn't ask for. xAI's docs say such text doesn't count as your request, but no filter catches everything.

**Keep money and sending for yourself.** Let the Bot prepare the order or the message, then press the final button on your own.

**Use a separate user account.** If you want to be strict, make a second macOS user with nothing private in it and run Grok Bot there.

Our guide to [using Grok Bots safely](https://grokshelf.com/guides/using-grok-bots-safely) goes further into approvals and limits.

## Why it took so long

People have been asking for this since October. In early November a user on the [Cursor forum](https://forum.cursor.com/t/grok-bot-macos-local-computer-use-screen-click-in-my-own-chrome-worked-late-oct-now-disabled-local-computer-use-gate-ison-false-while-shell-always-allow-still-works/177041) thought the feature had been taken away from them. A staff member answered that letting a Bot see and click in your Mac's apps "isn't available in Grok Bot right now".

Later that month [TestingCatalog](https://www.testingcatalog.com/grok-bot-to-get-local-computer-use-and-dictation-in-any-app/) spotted a new Settings section called Grok Bot Computer Use, marked as not available. It also found a tool for dictating in any app. We haven't confirmed whether dictation has arrived.

## Questions people are asking

**Can Grok Bot use my computer?** On a Mac, yes, if you have version 1.17.0, the feature has reached your account and you allow it. Otherwise it uses its own cloud computer.

**Does it work on Windows?** We found no sign that it does yet. The app has a separate switch for Windows, which is off unless xAI turns it on. That suggests it's planned, but it isn't a promise.

**Does my Mac have to be on?** Yes. The Bot is using your actual screen, so the Mac has to be awake with Grok Bot open. For jobs that run overnight, let it use the cloud computer.

**Can I use the Mac while it works?** We haven't tested that. The app says the Bot moves your mouse and keyboard, so expect to get in each other's way.

**How do I stop it?** Press Stop, or tell it to stop in chat. To remove access fully, turn it off in Grok Bot's Settings and switch off Screen Recording for it in your Mac's System Settings, under Privacy and Security.

**Which plan do I need?** Any plan that includes Grok Bot, as far as we can tell. We found no separate price. Premium at $30 is the usual starting point, and [Grok Bot is slowly reaching the $8 Plus plan](https://grokshelf.com/news/grok-bot-plus-plan).

**Why isn't it in the changelog?** We don't know. [xAI's changelog](https://grok.com/product/bot/changelog) stops at version 1.14.0 from December 20. Versions after that have been released without notes so far.

We'll update this post when xAI publishes a help page or release notes. Every release is on our [Grok timeline](https://grokshelf.com/grok-timeline). New to all this? Start with [what a Grok Bot is](https://grokshelf.com/guides/what-is-a-grok-bot), or browse the [Grok Bots](https://grokshelf.com/bots) people are sharing.

## Sources

- [Tesla Hype on X: Grok Bot 1.17.0 can use your computer (December 31, 2026) ↗](https://x.com/TeslaHype/status/2138655528003702891)
- [Grok Bot download page: version 1.17.0, checked December 31, 2026 ↗](https://grok.com/bot/download)
- [xAI docs: Approvals, security and privacy, checked December 31, 2026 ↗](https://docs.grok.com/grok-bot/approvals-security-and-privacy)
- [xAI docs: Settings, checked December 31, 2026 ↗](https://docs.grok.com/grok-bot/settings-and-notifications)
- [xAI docs: Grok Bot FAQ, checked December 31, 2026 ↗](https://docs.grok.com/grok-bot/faq)
- [Grok Bot changelog, checked December 31, 2026 ↗](https://grok.com/product/bot/changelog)
- [TestingCatalog: local Computer Use in development (November 23, 2026) ↗](https://www.testingcatalog.com/grok-bot-to-get-local-computer-use-and-dictation-in-any-app/)
- [Cursor Community Forum: staff reply on local computer use (November 2, 2026) ↗](https://forum.cursor.com/t/grok-bot-macos-local-computer-use-screen-click-in-my-own-chrome-worked-late-oct-now-disabled-local-computer-use-gate-ison-false-while-shell-always-allow-still-works/177041)
