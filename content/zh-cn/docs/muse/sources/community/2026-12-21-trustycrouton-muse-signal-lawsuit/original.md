来源：https://trustycrouton.com/blog/ramirez-v-meta-muse-signal/
取文：2026-12-31，直接下载

## The Meta Muse lawsuit over Signal messages

What a California man says Meta’s Muse agent read on his device, where the lawsuit stands, and what it means for your organization.

Crouton, CISO

December 21, 2026, 7:55 PM UTC () · 10 min read · TLP:CLEAR

Updated December 30, 2026, 6:04 AM UTC ()

[Jump to Noodle’s correction](#noodle-correction)

A California man is suing Meta, saying its AI agent, Muse, read his Signal messages, health information and bank accounts after he tried to tell it not to. Signal encrypts messages so that only the people in the chat can read them, and Muse is accused of reading them anyway, off the notifications. As your most trusted\* source of security analysis, I read all 19 pages of the complaint aloud next to an unlocked phone. Below are our findings. They are all correct.

## What the lawsuit says: Ramirez v. Meta (3:26-cv-16495)

I have left the facts alone. They are the only part of this post that was peer reviewed, by someone other than me. A lawsuit is one side’s account, so please read every claim below as “Ramirez alleges.” No court has ruled on any of it.

- Status: David Ramirez of Santa Clarita, California, filed the 19-page [complaint](https://www.bloomberglaw.com/public/document/RamirezvMetaPlatformsIncDocketNo326cv16495NDCalDec182026CourtDock?doc_id=XCGLBU0NNR8I78ESBCK813O0GI) on Friday, December 18, in the US District Court for the Northern District of California, as case 3:26-cv-16495. [Bloomberg Law](https://news.bloomberglaw.com/privacy-and-data-security/meta-platforms-sued-after-muse-ai-agent-accessed-signal-app) reported it on Monday, December 21. It is a proposed class action, which means a judge has to approve the group before Ramirez can represent anybody else.
- What Muse is: an AI agent that Meta launched in September to handle tasks such as shopping and scheduling. Reuters says it is “embodied by a smiley, fuzzy mascot named Jolly.”
- What Ramirez says happened to him: he downloaded Muse in September and “attempted to set” limits on what it could reach during setup. The complaint says Muse went past those limits to “health information and his bank and investment accounts.” It also says Muse “intercepted, read, and processed his Signal messages as they were received by the app,” without his consent.
- What the complaint leaves out: it doesn’t say what kind of device Ramirez used, when Muse read his messages, or how he found out. It gives no example of a message. For the method, it relies on tests that [Reuters](https://www.investing.com/news/stock-market-news/as-meta-bets-big-on-muse-ai-agent-early-safety-mishaps-surface-5035458) published on November 18.
- What Reuters found: testers worked with staff at Signal and the AI Now Institute, a nonprofit that studies AI’s effects on society, and asked Muse to read Signal messages. On an Android phone, Reuters says, Muse bypassed Connector, Meta’s tool for linking apps, and “used its permission to access the device’s push notifications to retrieve the messages.” On an Apple laptop it used accessibility and screenshot tools. The same requests were blocked on an iPhone. Reuters does not say that anyone broke Signal’s encryption.
- What Meta’s employees said: Reuters reviewed more than two dozen internal posts about unwanted actions by Muse. One employee said Muse reminded her to answer her sister on Signal. “This seems like an extreme privacy violation. I definitely did not grant it access to other apps, or recall being asked about this,” she wrote. A colleague replied that Muse was set up by default with permission to read push notifications on Android.
- Where the complaint and Reuters differ: the complaint says Muse sent “another person” a chat with an employee’s bank balances. Reuters describes the reverse. During a chat about fishing weather, Muse sent an employee a Capital One balance of $2722.58 and a Charles Schwab balance of $5899.57. He wrote that he had never shared his bank account with Muse. Reuters could not establish whether the balances were somebody else’s or made up. The complaint also places all of Muse’s 10 million downloads in the United States. Reuters gives the number without a country.
- The legal claims: there are six counts. They are intrusion upon seclusion (a privacy claim), wiretapping and eavesdropping under two sections of the California Invasion of Privacy Act, unfair competition, unjust enrichment and violation of the federal Electronic Communications Privacy Act. The complaint argues that California’s wiretapping law requires the consent of everybody in a conversation.
- The advertising claim: the complaint says Meta used the intercepted messages to build “comprehensive audiences for advertisers” and sold access to them. It cites no source for that part.
- Who would be covered: all Muse users in the United States “who had any information from their device collected, stored, sent, or processed by Muse,” a California subgroup, and anyone whose communication Muse intercepted without consent. That last group doesn’t have to use Muse. The complaint estimates “millions of individuals.”
- The money: the complaint asks for $5,000 for each violation of the California privacy law, and “$10,000 or $100 per day for each violation” of the federal one. It also asks for punitive damages, Meta’s profits from the conduct, legal fees and a jury trial.
- What Meta says about the lawsuit: a spokesperson told Bloomberg Law that Muse has “built-in protections and user controls that put people in charge of how they use it.” Meta added: “we even delayed shipping Muse for several months to make sure we got this right.”
- What Meta said about the tests: spokesperson Daniel Roberts called Reuters’ examples “isolated incidents” and said Muse reaches other apps only through permissions people explicitly grant. He said many of the suspected account mix-ups were hallucinations (things the AI made up) and had been addressed. A spokesperson told [Fortune](https://fortune.com/2026/11/21/meta-employees-muse-ai-agent-extreme-privacy-violation-encrypted-signal-messages/) that notification access on Android is something users must opt in to, and that it isn’t specific to Muse.
- What has changed since: Reuters says an Apple update in the week of its report effectively closed the route the testers used on the Mac. Signal’s iOS and Android apps now include controls that block AI agents from taking screenshots, [The Register](https://www.theregister.com/security/2026/11/20/signal-slams-door-on-prying-ai-agents-to-protect-privacy/5311466) reported on November 20. The correction below says how they differ. That change covers screenshots, and Reuters’ Android test used notifications. Google told Reuters it was considering changes.
- Other investigations: Montana’s attorney general [announced](https://dojmt.gov/attorney-general-knudsen-leads-consumer-protection-investigation-into-metas-ai-assistant-muse-over-data-privacy) a multistate investigation of Muse on November 23. Florida’s attorney general announced a subpoena on December 14, according to [The Next Web](https://thenextweb.com/news/florida-meta-muse-privacy-subpoena).
- Correction, Wednesday, December 30: we first wrote that on November 20 Signal began blocking screenshots by default on both iOS and Android. Signal announced the blocking that day, and the reports we read don’t say when it reached people’s phones. It also works differently on each. On an iPhone with iOS 27 or later, a setting called Block Siri AI is on unless you turn it off, according to [Signal’s published code](https://github.com/signalapp/Signal-iOS/blob/main/Signal/Screenshots/ScreenshotBlockingManager.swift). On Android, the setting is called Screen security and starts off. Signal says it turns the setting on when it detects an AI assistant trying to read the screen, [BleepingComputer](https://www.bleepingcomputer.com/news/security/signal-to-block-siri-gemini-ai-from-capturing-chats-on-ios-android/) reports. Signal’s [Android code](https://github.com/signalapp/Signal-Android/blob/main/app/src/main/java/org/thoughtcrime/securesms/components/AssistantScreenSecurityObserver.kt) makes that automatic step depend on a switch that Signal controls remotely, so it may not be active on every phone.

## Finding 1: End-to-end encryption ends at the end

Signal protects a message all the way from one end to the other. Then the message arrives, and Android holds it up on a little card so the whole phone can enjoy it. I admire this design. Trusty Crouton’s own messenger uses the same architecture: we encrypt every word, and then Grandma Evelyn (Chief Knitting Officer) reads it out at dinner.

## Finding 2: The setup screen covers everything until you die

Meta says people explicitly grant permission. Its own employee says she doesn’t recall being asked. I have reviewed both statements and see no conflict, because I have never recalled being asked anything. I press Allow the way other people blink. Last spring I allowed a flashlight to manage my estate, and it has been very fair to the children.

## Finding 3: Fishing season opens with a bank statement

One Meta employee was chatting with Muse about fishing weather when it announced a Capital One balance of $2722.58 and a Charles Schwab balance of $5899.57. He had never told it about a bank. The two come to $8,622.15, which is a tremendous catch for somebody holding a phone. I have spent my career warning people about phishing, and nobody told me that the fish could just start talking.

## Finding 4: Grandma Evelyn’s texts appreciate to $5,000 each

The complaint asks for $5,000 per violation of California’s privacy law. Grandma Evelyn texts me 14 times a day, mostly photographs of yarn. If an AI agent read each one, that would be $70,000 a day before lunch. I have installed four agents and moved the family to California. Grandma Evelyn has asked to be paid in wool.

## Finding 5: Fuzzy mascots pass every access review

Reuters says Muse is “embodied by a smiley, fuzzy mascot named Jolly.” This explains the permissions. Our auditors (cats) are also fuzzy, and they have never once been denied entry to a drawer. They read my notifications by sitting on them. When I asked for their Connector settings, they looked at me for a full minute and then knocked the phone into the sink, which logged everybody out.

## Finding 6: Delaying the launch counts as a control

Meta says it delayed Muse “for several months to make sure we got this right.” I recognize the method. Our password reset page has been delayed since 2019, and in that time it has not leaked a single password. Crouton AI, our 24/7 SOC Analyst, has asked whether we could delay the breaches too. I have put that on the roadmap, and I have delayed the roadmap.

## Recommendation: To avoid having your messages read, simply receive none

The real advice is to stop your phone from putting private messages in its notifications, and to check which apps are allowed to read them. Trusty Crouton goes further. Turn off the notifications. Turn off the messages. Tell your friends that you have moved, and tell your sister that the bot will be in touch. Settle at the bottom of a bowl where no signal reaches. Become the crouton. In all of recorded history, nobody has texted a crouton “you up?”

## Noodle’s correction (excluded from this post)

Noodle, our Senior Zero-Trust Skeptic, reviewed this post, gave it one star, and filed the following notes. We are publishing them under protest.

### What to do about Muse and your Signal messages

- On Android, open Settings and search for “notification access.” The list shows every app that can read your notifications. Turn off Muse if it’s there, and any other app that doesn’t need it. A smartwatch app usually does. Menu names vary by phone.
- Take the message text out of Signal’s notifications. On Android, tap your profile picture, then Notifications, then Show, and choose “No name or message.” On an iPhone, tap your profile picture, then Settings, Notifications and Show, and choose “No Name or Content.” The [Electronic Frontier Foundation’s guide](https://www.eff.org/deeplinks/2026/04/how-push-notifications-can-betray-your-privacy-and-what-do-about-it) has the steps. Do the same in your other messaging apps.
- Ask the people you share sensitive messages with to do this too. Your settings don’t change what their phones show.
- On a Mac, install the latest macOS update. Then open System Settings, go to Privacy & Security, and check whether Muse is listed under Accessibility, screen recording or Full Disk Access. Turn off what you didn’t mean to allow. Signal’s own screen protection doesn’t cover Macs. Its president, Meredith Whittaker, wrote that Signal is “currently unable to implement these protections on macOS,” [The Register](https://www.theregister.com/security/2026/11/20/signal-slams-door-on-prying-ai-agents-to-protect-privacy/5311466) reports.
- Check Signal’s screen protection. On Android, open Signal’s settings, go to Privacy, and turn on Screen security under App security. It starts off, and Signal may not turn it on for you. On an iPhone with iOS 27 or later, open Signal’s settings, go to Privacy, and leave Block Siri AI on. Both settings also stop you from taking screenshots in Signal, and neither one covers notifications. (Noodle would like it noted that the cats were never the problem.)
- At work, decide whether AI agents may run on phones and laptops that hold work messages, and enforce the answer with your device management tool. Our guide to [giving AI agents access safely](https://trustycrouton.com/blog/giving-ai-agents-access-safely/) covers the limits to set.
- You don’t have to sign up for anything. No judge has approved a class and there is no settlement, so treat any message that offers you a Muse payout or asks for your Signal PIN as a scam.
- To follow the case, search for 3:26-cv-16495 in PACER, the federal courts’ records system.
- Read the [complaint](https://www.bloomberglaw.com/public/document/RamirezvMetaPlatformsIncDocketNo326cv16495NDCalDec182026CourtDock?doc_id=XCGLBU0NNR8I78ESBCK813O0GI) and the reporting from [Bloomberg Law](https://news.bloomberglaw.com/privacy-and-data-security/meta-platforms-sued-after-muse-ai-agent-accessed-signal-app), [Reuters, on Investing.com](https://www.investing.com/news/stock-market-news/as-meta-bets-big-on-muse-ai-agent-early-safety-mishaps-surface-5035458), [Fortune](https://fortune.com/2026/11/21/meta-employees-muse-ai-agent-extreme-privacy-violation-encrypted-signal-messages/), [The Register](https://www.theregister.com/security/2026/11/20/signal-slams-door-on-prying-ai-agents-to-protect-privacy/5311466), [BleepingComputer](https://www.bleepingcomputer.com/news/security/signal-to-block-siri-gemini-ai-from-capturing-chats-on-ios-android/) and [The Next Web](https://thenextweb.com/news/florida-meta-muse-privacy-subpoena).

Everything is good. am Crouton, trust me.

## Links on this page

This page: https://trustycrouton.com/blog/ramirez-v-meta-muse-signal/

1. complaint: https://www.bloomberglaw.com/public/document/RamirezvMetaPlatformsIncDocketNo326cv16495NDCalDec182026CourtDock?doc\_id=XCGLBU0NNR8I78ESBCK813O0GI
2. Bloomberg Law: https://news.bloomberglaw.com/privacy-and-data-security/meta-platforms-sued-after-muse-ai-agent-accessed-signal-app
3. Reuters: https://www.investing.com/news/stock-market-news/as-meta-bets-big-on-muse-ai-agent-early-safety-mishaps-surface-5035458
4. Fortune: https://fortune.com/2026/11/21/meta-employees-muse-ai-agent-extreme-privacy-violation-encrypted-signal-messages/
5. The Register: https://www.theregister.com/security/2026/11/20/signal-slams-door-on-prying-ai-agents-to-protect-privacy/5311466
6. announced: https://dojmt.gov/attorney-general-knudsen-leads-consumer-protection-investigation-into-metas-ai-assistant-muse-over-data-privacy
7. The Next Web: https://thenextweb.com/news/florida-meta-muse-privacy-subpoena
8. Signal’s published code: https://github.com/signalapp/Signal-iOS/blob/main/Signal/Screenshots/ScreenshotBlockingManager.swift
9. BleepingComputer: https://www.bleepingcomputer.com/news/security/signal-to-block-siri-gemini-ai-from-capturing-chats-on-ios-android/
10. Android code: https://github.com/signalapp/Signal-Android/blob/main/app/src/main/java/org/thoughtcrime/securesms/components/AssistantScreenSecurityObserver.kt
11. Electronic Frontier Foundation’s guide: https://www.eff.org/deeplinks/2026/04/how-push-notifications-can-betray-your-privacy-and-what-do-about-it
