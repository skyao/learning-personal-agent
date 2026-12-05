来源：https://aihomebuilding.com/stories/muse-quitting-muse-what-you-keep-2026.html
取文：2026-12-05，直接下载

Download first, reset second: get that order wrong and the moving truck leaves with your stuff still inside it.

Reset wipes everything Muse knows about you, permanently, and it cannot be undone. Download is the button that saves a copy before the wipe. Both buttons live on the same screen, one tap apart, under Settings, then Data controls. One of them is a door and the other is a shredder.

Three months into life with a personal agent, that distinction starts to matter. Muse has your inbox, your calendar, your standing instructions, your kids' names, the way you like answers written, and a file full of facts it learned without you noticing. Yesterday's article audited what Muse remembers and found the delete buttons do not all do the same thing. Today is the follow-up question, and it is the one that decides how much of your life you should hand over in the first place: if you quit, what leaves with you?

Short answer: the diary moves, but the agent does not.

## Cancel, reset, delete: three different moves

Most people use these words interchangeably. Meta does not. Each one does exactly one job, and none of them does the other two.

| Move | What it does | What it does not do |
| --- | --- | --- |
| Cancel | Stops billing at the end of the current cycle | Deletes nothing; chats, files, and settings stay |
| Reset | Permanently deletes chat history, files, and active tasks | Does not cancel a subscription; cannot be undone |
| Delete the account | Deletes your Meta account, and Muse with it | There is no standalone Muse deletion; the whole login goes |
| Uninstall the app | Removes the app from your phone | Nothing else; billing continues, data stays, account stays open |

Cancel where you paid. If the App Store billed you, cancel in the App Store. If Google Play billed you, cancel in Google Play. If you subscribed on the web, cancel in Muse Settings. Meta's help page is blunt about the rule because the failure mode is so common: deleting the app, signing out, or resetting Muse does not stop a subscription, and Meta gives no credit or partial refund unless the law requires one. People discover this on their credit card statement, a month later, which is the worst possible place to learn how a settings screen works.

## What the download actually moves

Meta's export path is Settings, then Data controls, then Download your Muse data. Meta says the copy covers "your chats, files and other agent information." That sentence is doing a lot of work, because Meta publishes no itemized contents list for the download, no format, and no size. You find out what is inside by opening the file after you get it, which is a strange way to run an exit.

Moving the other direction is better documented, and the documentation is honest about its limits. Settings, then Data controls, then Import memory lets you upload a .zip exported from another assistant. Meta's own page says to export your chats from your previous assistant and upload the file. Third-party guides name ChatGPT, Claude, Gemini, and Meta AI as sources, and the capabilities reference puts a 100MB cap on the zip. Two limits matter more than the cap. Importing does not copy settings, and it does not restore conversations as live chats. What you bring over becomes context Muse can read, not a thread you can scroll back through and continue. A snapshot, not a transplant.

There is a second export, and it covers different ground. Accounts Center will export your Meta AI information as HTML or JSON, covering the Meta AI app, the meta.ai website, the Vibes app, and Meta AI glasses. Once the file is ready you have 4 days to download it, and Meta says it may take up to 30 days to email you the link. Anything you already deleted is excluded. That export is about your Meta AI account, not the Muse virtual machine where your agent actually lives, so treat it as a second drawer, not the whole desk.

## The exit audit: what transfers and what does not

Cross-reference Meta's documented import and export against the six storage categories from yesterday's audit and a pattern shows up. Some things move, some things move halfway, and the most valuable thing does not move at all.

| What Muse stores | Can you take it? | How |
| --- | --- | --- |
| Interactions (chats, messages) | Yes, as a file | Download your Muse data; import accepts chats from other assistants |
| Artifacts and system files | Yes, as a file | Download covers files; the memory files are plain text you can copy directly |
| Goals | No documented path | Meta names no export for goals or their progress |
| Reminders and scheduled tasks | No documented path | Reset deletes active tasks; nothing in the docs says they export |
| Connector data | No | Authorizations live in each app; you re-link every connector from scratch |
| Learned inferences | No | Conclusions about your goals, your relationships, and which nudges work on you have no export at all |

Count it honestly. Of the six categories, the download names two: chats and files. Goals, reminders, and connector data have no documented export. Learned inferences, the model of you that three months of use built, have no export either, and no import on the other side would know what to do with them. Your agent's understanding of you is the least portable part of the whole setup, which is a strange outcome for a product whose entire pitch is that it learns you.

That is the finding, and everything else in this article is procedure.

## The part that moves is the part you can read

There is a piece of good news, and it is the same piece of good news from yesterday's audit. MEMORY.md, SOUL.md, and IDENTITY.md are plain-text files sitting in your agent's virtual machine. You can open them, read them, and copy them out yourself, no export button required. MEMORY.md holds the facts Muse saved to personalize answers. SOUL.md holds its personality and boundaries. IDENTITY.md holds its name and vibe. A researcher test on September 22, 2026 exported 6.8 GB of one account's Muse runtime, including files named MEMORY.md and USER.md, which is direct evidence that the written record is large, portable, and yours to inspect. Copy those three files before you touch anything else. They are the portable core, and they are the only part of your agent that is already in a format another agent can read.

Moving to Muse from somewhere else works the same way, in reverse. Export your old assistant's chats, upload the .zip through Import memory, and read the export before you hand it over, because old buyers, old pricing, and drafts you would not send today all become Muse's context the moment the file lands. One honest warning from the guides that have done this: importing an archive is a snapshot, not proof of live synchronization. Your old assistant keeps learning after you leave. Muse gets the version from the day you exported.

## Four things to do before you leave

1. Download your data first. Settings, then Data controls, then Download your Muse data. Do this before the reset, not after. Reset cannot be undone, and there is no recycle bin.
2. Copy the three memory files out of the VM yourself. Open MEMORY.md, SOUL.md, and IDENTITY.md, read them, and save copies somewhere you control. If the download ever comes back thin, these are your backup.
3. Cancel where you paid, then reset separately. Cancel stops the billing. Reset wipes the data. Neither does the other's job, and uninstalling the app does neither, so do both, in that order, and check the next statement.
4. Turn off "Help improve our AI models" before you export or reset if you do not want past interactions used for training. The toggle sits on the same Data controls screen as Reset, and Meta says switching it off applies retroactively to previous interactions.

## Strongest objection, stated fairly

Portability of the raw record is not the same as portability of the agent, and maybe it should not be. A memory file without the virtual machine, the connectors, and the scheduled-task runner is a diary, not an agent. Nobody expects a moving truck to carry the plumbing. On the facts, Muse is also the most exit-friendly mainstream agent on this specific question: its memory is plain text you can read and copy, it documents an import path from named rivals, and it lets you switch off training retroactively. ChatGPT's export is a JSON dump you cannot feed back into a rival, and Gemini's saved info is a settings page, not a file. Muse gives you the diary in a format you can carry. What it keeps is the machinery that made the diary useful, and that machinery was always rented, not owned.

## What this article did not prove

No hands-on test of the Muse download was performed for this article. No account was reset and no export was requested, so the download's actual format, contents list, and size are Meta's description only, not a measured file. The 6.8 GB figure is a single researcher's runtime export, not the Settings download, and file sizes vary by account. Whether imported chats become searchable memory or inert context is documented only in a third-party capabilities reference, not on Meta's own page. Whether goals, scheduled tasks, and connector authorizations survive in the download is unstated by Meta, and this article treats "unstated" as "assume no" rather than guessing yes. Cancel and refund behavior, including "no credit or partial refund unless required by law," comes from AideDex's reading of Meta's terms, not a firsthand cancellation. TIME's October 6, 2026 dossier findings are verified through TIME's RSS summary and corroborating coverage from WIRED and Medianama, not a firsthand read of the paywalled full text. Meta publishes no retention window for Muse backups, so how long deleted data persists after a reset is unknown rather than zero. Until someone measures the download, treat "export" as a button, not a guarantee.

*Sources: [Meta Help Center, "How to manage your Muse data"](https://www.meta.com/help/superintelligence/2225571704857152/); [Meta Help Center, "How to customise Muse's personality and memories"](https://www.meta.com/en-gb/help/superintelligence/995796179982326/); [Meta Help Center, "Export a copy of your Meta AI and AI glasses device information"](https://www.meta.com/help/artificial-intelligence/1314808549771571/); [Built With Muse, "How to Cancel Muse and Delete Your Account"](https://builtwithmuse.com/blog/how-to-cancel-muse-delete-account); [AideDex, "How to cancel or delete an AI agent"](https://aidedex.com/guides/cancel-or-delete-ai-agent/); [MetaMuseAI.site, "How to Delete Muse Chats, Memories and Data (or Reset Muse)"](https://metamuseai.site/muse/manage-muse-data/); [Muse Capabilities Reference, docs.muse-dev.online](https://docs.muse-dev.online/capabilities.html).*
