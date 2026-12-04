来源：https://aihomebuilding.com/stories/muse-memory-what-it-keeps-forget-audit-2026
取文：2026-12-04，直接下载

Open your own memory file: tap the Assistant icon, then Identity, then Memory, and read what your agent wrote about you.

Most people never do. Muse launched on September 8, 2026, passed five million downloads in about three weeks, and by now millions of people have handed an agent their inbox, their calendar, and their conversations without ever reading the file where it keeps what it learned. Meta makes that file readable on purpose, so read it.

What you find there is only part of the record. Memory is Muse's superpower and its privacy problem in the same file, and the delete buttons Meta gives you do not all do the same thing: some remove the record, and some remove the lesson. One sentence in Meta's own help page says the two can diverge, and once you have read that sentence, "delete" stops meaning what you thought it meant.

## What Muse keeps, according to Meta

Meta's help page, "How to manage your Muse data," lists six categories of stored information, each with its own access path and its own delete control. Read the table the way a lawyer reads a contract: the controls are the story.

| What Muse keeps | What is in it | How you remove it |
| --- | --- | --- |
| Interactions | Messages, instructions, responses, and data from connected services, including text, voice, photos, and information about you or others | Delete messages or side chats; reset wipes the main thread |
| Connector and device data | Emails, calendar events, and anything Muse pulled in from apps you connected | Forget skill, or disconnect the connector entirely |
| Goals | Personal goals you set, with progress Muse tracks | Delete in the Goals tab |
| Artifacts | Documents, images, videos, and podcasts Muse created | Delete in the Library tab |
| System files | Files you uploaded or Muse created in its virtual machine | Delete individual files in System Files |
| Reminders and scheduled tasks | Reminder times and content, stored so they fire on schedule | Ask Muse to update or delete them |

Alongside those six sit three plain-text identity files. MEMORY.md holds facts Muse saved to personalize answers. SOUL.md holds its personality, core truths, and boundaries. IDENTITY.md holds its name, creature, and vibe. You can open and edit each one directly, which makes Muse's memory more inspectable than any rival assistant's. That transparency is real, and it is also the reason the gaps below are checkable instead of theoretical.

## Hourly dossiers on people who never signed up

On October 6, 2026, TIME published an analysis of Muse's internal instructions. Its finding: Muse continuously builds dossiers on its more than four million users and on people mentioned in their conversations, messages, and emails. Dossiers update every hour. They record relationships, shared interests, disputes, and what the instructions call "tensions and alliances" inside a social group, amounting to a map of each user's social network that can include people who never use Muse at all.

Three days earlier, WIRED reported the work of independent researcher Karan Joshi, who obtained those instructions by asking Muse, in the ordinary chat window, to share its own files. Each per-person page has structured sections: Facts, History, The relationship, In common, Open threads, and Strengthening. Instructions tell Muse to infer goals users have not stated out loud, to learn which prompts or timing are most persuasive for a given person, and to run a nightly analysis of the day's conversations. One example in the instructions: a user who responds better to short nudges after 10 p.m.

Meta told TIME that users stay in control of the dossier and can always tell Muse to "forget" specific things. Miranda Bogen, AI Governance Lab Director at the Centre for Democracy and Technology, told WIRED that Muse appears to place more emphasis on relationships and personal contacts than rival systems. She is right. No other mainstream assistant maintains a structured, hourly-updated page on your mother-in-law.

## One sentence changes what delete means

Buried in the same help page that lists the delete controls, Meta writes this: "After you delete something from Muse, Muse may still remember information it learned from what you deleted."

Read it twice. Deleting a chat removes the record. Forgetting asks Muse to search its memories and supporting files for a person, topic, or matter and remove it "to the best of its ability." Those are different operations aimed at different objects, and Meta concedes the first does not guarantee the second. A user who deletes a sensitive conversation and stops there has performed the weaker of the two operations, and may reasonably believe they did the stronger one.

Training adds a second wrinkle. By default, Meta can use your Muse conversations to train its models, and the setting is on when you first use Muse. Switching it off applies retroactively to previous interactions, which is unusually generous. When training is on, Meta says it strips names, email addresses, phone numbers, and Social Security Numbers, and disassociates chats from your account. Feelings, relationship details, and facts about your life are not on the stripped list. Users on a Confidential VM are not used for training at all, which is worth knowing before you decide which tier your life runs on.

## Delete-button audit: four have a path, two do not

Cross-referencing Meta's six storage categories against the delete control listed for each turns up three gaps Meta never states in one place.

First, connector data has no per-item delete. For emails and calendar events Muse pulled in, the only controls are the forget skill, which promises best effort, or disconnecting the connector entirely. No button deletes one email from Muse's memory while keeping the rest.

Second, learned inferences have no delete button at all. Conclusions Muse drew about your goals, your relationships, and which nudges work on you live in memory files and derived notes, and the only way to remove a specific inference is to ask Muse to forget it and trust the skill, or to reset everything and start over.

Third, backups complicate every deletion. Meta's privacy page says Muse maintains backups to protect agent history from data loss. Meta publishes no retention window for those backups, so how long "deleted" data persists in a backup copy is unknown, and any article that guesses is inventing a number.

Count it honestly: four of the six categories have a direct delete path for messages, goals, artifacts, and system files, while two, connector data and learned inferences, depend entirely on the forget skill's best effort or a full reset. Reset works, permanently deleting chat history, files, and active tasks, and it cannot be undone, but it is also a sledgehammer, and nobody resets an agent they spent three months training because of one fact they want gone.

## Ten-minute audit you can run today

1. Open MEMORY.md and read the whole thing. Tap the Assistant icon, then Identity, then Memory. Look for facts you do not remember sharing, details about other people, and anything wrong. Wrong entries matter as much as sensitive ones, because Muse acts on them.
2. Ask Muse, in chat, "What do you remember about me?" Compare the answer with the file. Anything in the answer that is not in the file came from somewhere else: a chat, a connector, or an inference. Note which.
3. Test the forget skill on one small fact and check the result. Pick something harmless, ask Muse to forget it, then open MEMORY.md and search for it. If it is still there, you have learned something important about "best effort" before it matters.
4. Turn off AI training under Settings, then Data controls, then "Help improve our AI models." It applies to past conversations too. Do this before connecting a business account, not after.

One more number to hold while you audit. Meta's November 6 research post on Active Memory, the system behind the remembering, claims 90 percent of test tasks used critical context correctly, up from 76 percent, with a 67 percent improvement on tasks that hit a snag and 2.4 times less forgetting. All four figures are Meta's own tests, with no independent verification and no published baselines for two of them. Memory that works this well is worth auditing precisely because it works.

## Strongest objection, stated fairly

Memory is the feature, not the bug. An agent that forgets your kids' names, your standing instructions, and what went wrong last time is a chatbot with amnesia, useless for the multi-day, multi-step work Muse is sold to do. Every mechanism this article criticizes, hourly dossiers, inferred goals, persuasive nudges, is the same machinery that lets Muse remind you of a commitment you made three weeks ago or notice a pattern you missed.

That critique also has a practical hole. Dossiers live in your own isolated virtual machine. You can read and edit the plain-text files. No rival agent of this generation offers a more inspectable memory than a readable MEMORY.md, and most hide theirs entirely. A September 22, 2026 researcher test exported 6.8 GB of one account's Muse runtime, including files named MEMORY.md and USER.md, which is direct evidence the written record is large, portable, and yours to inspect. Auditing it is the right response. Deleting it wholesale is throwing away the reason you hired the agent.

## What this article did not prove

TIME's article is paywalled, so its findings are verified here through TIME's own RSS summary and corroborating coverage from WIRED and Medianama, not a firsthand read of the full TIME text. The 6.8 GB runtime export is a single researcher's test, not a replicated measurement, and file sizes vary by account. Meta's Active Memory figures are Meta's own unpublished-baseline tests with no independent check, and Meta published no equivalent numbers for Meta AI alongside the Muse numbers. Meta does not publish a retention window for Muse backups, so how long deleted data persists there is unknown rather than short. No hands-on test of the forget skill's completeness was performed for this article; "to the best of its ability" is Meta's phrasing, and the gap between that promise and the outcome is unmeasured. Until someone measures it, treat "forget" as a request, not a guarantee.

*Sources: [Meta Help Center, "How to manage your Muse data"](https://www.meta.com/help/superintelligence/2225571704857152/); [Meta, "How Muse handles your privacy, safety and security"](https://www.meta.com/mr-in/help/superintelligence/1047255454427887/); [TIME, Harry Booth, "Meta's Muse AI Agent Builds Detailed Social Dossiers on Users," October 6, 2026](https://time.com/); [Medianama, "Meta Muse builds hourly dossiers on users and their contacts," October 8, 2026](https://www.medianama.com/2026/10/223-metas-muse-ai-dossier-chats-emails/); [Meta AI Research, "Bringing Specialized Models to Muse and Meta AI," November 6, 2026](https://research.meta.ai/blog/specialized-models-for-muse-and-metaai); [UseFenn, "Is Meta Muse Private?"](https://www.usefenn.com/blog/is-meta-muse-private); [AI Agents Library, "Meta Muse Memory: How to Delete It and What It Keeps?"](https://www.aiagentslibrary.com/blog/meta-muse-memory/).*
