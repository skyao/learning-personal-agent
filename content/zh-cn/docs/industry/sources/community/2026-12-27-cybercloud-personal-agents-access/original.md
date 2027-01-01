来源：https://cybercloud.ma/en/articles/personal-agents-past-the-inbox
取文：2026-12-31，直接下载

## A Personal AI Agent Holds Your Access. So Does Whoever Fools It

Muse, dots, Duet, and Grok Bot work on cloud computers of their own while their owners are away. What to hand one, what an attacker inherits when it is fooled or its add-ons are poisoned, the signs to watch for, and which Google and Microsoft settings decide what staff can connect to work email.

**Meta's Muse, OpenAI's dots, and Anthropic's Duet all say they wait for you before steps such as sending a message or making a purchase. Each writes its list as examples and none names signing a document; Anthropic says Duet "won't always ask first" in a task you scheduled. xAI's Grok Bot publishes no such list: a review model, of a kind dots also use, decides which actions need you, beyond the rules you write. On payment, xAI's approvals and Vault pages both say a card saved in Grok Bot's Vault fills in at checkout without a separate approval each time, and the Vault page also says the Bot types the card in after you tap Pay. Anyone who lets one of these agents into an email account is relying on lists that do not claim to be complete, or on a model's judgment.**

The demos sort an inbox; the decision behind them is about access. An agent can do only what its connections let it do, and those connections are what an attacker inherits when the agent is fooled by something it reads, or when an add-on it installed was written to steal. Two people face that decision: the professional or small-business owner deciding which accounts and tasks to hand over, and the manager or IT owner whose staff may connect one to company email, with or without asking.

## Four Agents and Who Decides When They Stop

Meta's Muse arrived on September 8, 2026, OpenAI's dots on September 29, and Anthropic's Duet on October 21, as a research preview that ended December 10. Grok Bot comes from the company founded as xAI, renamed SpaceXSI in October and called xAI here. As of December 2026 it runs only on the company's own hosted computers and signs in with an account for Grok Build, the new name for Cursor. Open-source agents such as OpenClaw and Hermes Agent run on machines their owners control. Each hosted agent works on a cloud computer its service provides:

- **Muse** "runs on its own dedicated computer in the cloud," in Meta's words, where the data and credentials for any connected service are stored.
- **Dots**, OpenAI says, "can do nearly anything using their own cloud computer, their own browser, and the apps you've connected."
- **Duet** "has a virtual machine with its own browser," Anthropic writes.
- **Grok Bot:** all of a person's Bots share one cloud computer, with its files, browser sessions, and command-line credentials. "Do not use separate Bots as a security boundary," xAI's docs say.

That cloud computer holds the connections the person granted, so whoever steers the agent steers those connections while the owner is away. Each company has published where its agent stops, on its own pages as of December 2026:

- **Meta:** Muse "checks with the person before sensitive actions like sending an email or making a purchase." A second agent, which Meta calls the Sentinel, runs on the same machine as a gatekeeper: "Nothing Muse does reaches the internet unless the Sentinel approves it, and it asks the person for permission when needed."
- **OpenAI:** purchases with a card already saved on a merchant's site need approval. OpenAI's December 2 page shows a dot "drafting an email and waiting for your approval to send it." Some actions need confirmation each time, "including permanently deleting data, installing or running software from an unrecognized source, or granting new security-sensitive access." A password change or a transfer between financial accounts is handed back to the person.
- **Anthropic:** before Duet does something "like sending a potentially sensitive message, paying for something, or deleting anything, it's designed to show you the action, the destination, and the content," then wait for approval. The system decides which messages count as sensitive, the person can set rules for steps that need no asking, and scheduled routines "won't always ask first," though Duet is "designed to ask before paying, even in a routine." Trading securities and moving money between accounts are off-limits even when the person approves. Paying or sending money, deleting an order, and creating an account stay outside any standing rule "however often you have approved them."
- **xAI:** A model-based check, Auto Review, is on by default and shows an approval card when it decides an action needs the person; xAI writes that it "should complement, not replace, least privilege and explicit approval boundaries." The person can turn it off, and then "the Bot runs actions without checking them first" and the person's rules are not used. "Built-in safety checks always apply," xAI says, without listing them. The docs' list of sending, purchases, deleting, and legal terms is advice on where to "Prefer explicit boundaries" in a request; while Auto Review is on, an action matching one of the person's own Ask first rules "always gets a card." For mail the Bot sends from its own mail.grokbot.com address, a message asked for in chat "goes out once Auto Review allows it"; one from a routine or other work the person did not start waits as a draft; and "A forward, or an email with an attachment Auto Review can't fully read, always waits for your OK." xAI's pages state no such stops for mail sent through a connected Gmail or Outlook account.

![A grid of six actions by four vendors. Meta, OpenAI and Anthropic each carry turnstiles on the actions they name and empty dashed outlines on the rest, with the signing row empty for all three, under tags reading Meta like, OpenAI including, Anthropic like; closed barriers mark OpenAI's password and transfer cells and Anthropic's transfer cell, labeled "Not even with approval". The xAI column has no list: a switch labeled "Can be off" and a card labeled "Your own rules" head it, one turnstile labeled "Own-address mail waits" sits on the send row, and two blank squares joined by an arrow on the pay row read "Pay: xAI says both".](images/img-01-c640ae.webp)

Each list is a company's description of its own design, with no outside test behind it. Meta and Anthropic write "like," OpenAI writes "including," so an action that does not appear may be gated or may not.

The line also moves: on December 2, OpenAI extended dots to ChatGPT Plus worldwide and let a dot, with approval, fill in a saved login and check out with ChatGPT Wallet, which is available to U.S. Plus and Pro users.

**What to do:** Treat any action missing from a vendor's list as one the agent may take alone, until its documentation says otherwise. In Grok Bot, write the stops as Ask first rules, which apply while Auto Review is on; xAI's own example is "Ask first before sending any external email."

## Hand Off the Work You Can Check in a Minute

Sort tasks on three rungs: the agent reads and reports, the agent drafts, or the person acts. Duet "reads, drafts, and prepares work on its own," then is built to check before it sends, though not always in a scheduled task; its pages describe no read-only setting per account. When a dot works in the background on what OpenAI calls "proactive research," it uses tools "restricted to be read-only," which "can't send messages, change app content, or control your browser or computer." Muse lets the person choose, for email, "whether it reads their mail or can also send on their behalf." Where a product documents no lower setting, the owner's control is to hold back that connection or task.

![A three-step stair. At "Agent reads" the booth passes a sheet to a person who reads it; at "Agent drafts, you send" the person posts the booth's letter in a mailbox; at "You act" the booth is shuttered and the person alone holds a wallet and signs a sheet, with a waste bin on the floor beside him.](images/img-02-2bcc41.webp)

Effort is a poor guide to the rung: forwarding invoices is dull work that can leak a client's data or route a payment to the wrong place. Sort each task by four tests: can the result be undone, will anyone outside see it, does it touch money, and how quickly could a person check it.

- **Hand off (the agent reads):** work that can be undone, stays private, touches no money, and can be checked in about a minute. A summary of a long thread, or a comparison of three quotes.
- **Draft only (the agent drafts):** anything that will carry the person's name to someone else. Replies, follow-ups, proposals, a calendar invitation to a client. The agent writes; the person sends.
- **Keep (the person acts):** anything that moves money, signs, deletes, changes a password, or shares a file outside the organization.

Settings can move a task up the ladder quietly: a task sorted when the agent could only read needs sorting again once it can send. OpenAI's Custom Rules "let you allow specific actions, require approval, or block them," but those rules "cannot remove mandatory confirmations, handoffs, or core safety requirements." Before a dot sends an email or changes a file, a separate OpenAI system called Auto-review still "checks the planned steps against your instructions, Custom Rules, and safety requirements." At work, an employee's rule on an agent connected to work mail influences, without IT, what the agent does with company data in that mailbox.

Anthropic wrote that "Approval fatigue is a serious issue, because too many requests teach people to tap through them." The OWASP Top 10 for Agentic Applications, a list of agent risks released in December 2025, names the attacker's version human-agent trust exploitation: people "approving actions without independent validation." One sign is an approval card for something you did not ask for; xAI's docs say "Do not approve an action whose target or effect you cannot identify."

Where a product still lets a read-only agent browse, the browser can carry what it read to a web page, as in the Brave and Grok web-chat demonstrations below; only OpenAI's background research tools also take away the browser.

**What to do:** Pick one agent and give it one low-stakes task first, at the least access its product offers for that account: in Muse, letting it read mail without sending; in dots, the read-only background research; in Duet, a task you start yourself with no standing rule set, though it may still make small changes unasked; in Grok Bot, an Ask first rule before it sends. Afterward, read what it did, including background work: dots show it in Activity View in the desktop app, and Duet in its task list. A clean first run shows that one task worked, and nothing about the next one.

## Whatever It Reads Can Give It Orders

Prompt injection means hiding instructions in something an agent reads, such as an email or a web page, so that it obeys a stranger instead of its owner. The UK's National Cyber Security Centre explains why it is hard to stop: inside a large language model, the kind of AI these agents run on, there is no built-in separation between the data it is given and the instructions it should follow. The NCSC writes, "it's very possible that prompt injection attacks may never be totally mitigated."

![Left to right: a web page with a "Hidden instruction" line and the "Owner's request" note feed one pipe, where they look alike; the booth hands out a letter, which passes an "Approval gate" held by a person and drops into the owner's mailbox.](images/img-03-1804ed.webp)

OWASP's Top 10 for LLM Applications names the variant that matters for agents: "Indirect prompt injections occur when an LLM accepts input from external sources, such as websites or files." A personal agent spends its day reading those sources: email from strangers, web pages, shared documents, calendar invitations, and for Grok Bot, posts on X. When its owner tags @bot in a reply, the Bot receives "your post, the post you replied to, and any post either of them quotes," xAI's docs say.

Brave, which makes a competing browser, showed this in August 2025. It hid instructions in a Reddit comment, and when a user asked Perplexity's Comet browser to summarize the page, Comet requested a login code through a lookalike Perplexity web address, read the code in the user's Gmail, and posted it with the user's email address as a public reply, enough, Brave wrote, that the attacker "can take over their Perplexity account." Brave's final testing on August 13, 2025 found the flaw "appears to be patched"; a later update says Perplexity "still hasn't fully mitigated the kind of attack described here."

In August 2026, Adversa AI, a firm that sells AI security tools, published an attack on the web chat of xAI's Grok chatbot. A page carried encrypted instructions and the key; asked to summarize it, Grok decrypted them in its own code sandbox, then sent the user's name, coarse location, subscription tier, and prompts in the conversation to the attacker "by appending them to a URL as parameters," as The Register put it, with "no user confirmation and no visible warning," in Adversa's words. Adversa reported it to xAI on June 3, and told The Hacker News it had reproduced the attack once on August 19, with a 40% success rate over 20 attempts since June; its writeup reports no exploitation in the wild.

In May 2026, an attacker gave the Bankr wallet tied to Grok's account on X a membership token that unlocked its full transfer abilities, then coaxed Grok into repeating a hidden command in a public reply. Bankr, a service that moves cryptocurrency when told to in posts on X, read the reply as an order; in Bankr's words, quoted by BeInCrypto, "a prompt-injection exploit got grok to issue a transfer instruction to Bankr." BeInCrypto put the loss at roughly $150,000 in tokens; about 80% has since been returned, according to Bankr, though a token community group disputes Bankr's account of how. Neither case involved Grok Bot.

No lab claims to have solved the problem. In November 2025, writing about its internal adaptive testing of Claude for Chrome, Anthropic said a 1% attack success rate "still represents meaningful risk" and that "No browser agent is immune to prompt injection." OpenAI, the same month, called robustness to prompt injection "a hard, open problem." xAI's Grok Bot docs say of its safeguards that they "reduce the risk; they don't remove it."

Six national cyber agencies start from the same premise. "Careful adoption of agentic AI," published by the Canadian Centre for Cyber Security with five partners including CISA and the NSA, warns that "agents inherit LLM vulnerabilities" and concludes: "Privileges assigned to agents directly determine the level of risk they can introduce."

At work, an agent connected to a work mailbox reads strangers' email with the employee's work access, so whoever approves that connection sets the risk.

**What to do:** Assume anything an agent reads may be hostile, and set its access by what a fooled agent could do with it. These cases suggest two things to watch for: a page or message asking the agent to decode or run something, and a web address carrying long strings of your data. Adversa, writing for defenders, calls an encrypted blob paired with instructions to decrypt it "a review signal, never a blocking filter." Keep passwords, card numbers, and recovery codes out of chats with an agent. OpenAI's secure sign-in keeps passwords out of the model's view, but "a secret placed separately in a readable message or document may still be visible to the model."

## Write Down Three Accounts and What Each Gives an Attacker

Do this in writing, before connecting anything. Pick the three accounts the agent would touch; for most people they are email, a calendar, and saved logins with a wallet. Beside each one, write what an attacker could do with it if the agent were fooled or one of its add-ons were malicious. Then give the agent only the least dangerous one.

For many readers, the agent already has those accounts. Duet carries over the apps, skills, and memory already connected to the person's Claude account, and dots use the connections already granted to ChatGPT, which as of December 2026 include email and calendar from Google, Microsoft, or iCloud. Anthropic said at launch that Duet can use over 6,000 connectors and plugins, and OpenAI's December 2 page counts "10,000+ plugins in ChatGPT" for dots. Each one added extends the software and services the agent trusts.

![A street of six shop doors: work mail, personal mail, calendar, files, saved logins, wallet. Only the calendar door, labeled "Only this door", stands open to the agent's booth; the saved-logins and wallet doors are shut, labeled "Behind your approval", with a person's hand on the wallet handle.](images/img-04-8a3173.webp)

- **Main email.** What an attacker gets: the contents, and the one-time codes other services send there, which Brave's hidden instructions went after. If the agent can also send, the attacker gets the person's name on outgoing mail. Narrowest grant: read-only, which Muse offers for email, or a separate mailbox that receives only the messages forwarded for the task. At work, whether company mail may be forwarded outside is the employer's decision.
- **Calendar.** What an attacker gets: who the person meets and when, and invitations, which are strangers' text the agent reads. Narrowest grant: read access, with invitations kept on the draft-only list.
- **Saved logins and a wallet.** What an attacker gets: every site the agent can sign in to, and the ability to start purchases. Narrowest grant: none until a task needs one, then approval for each purchase through a payment method that hides the real card. Muse and Duet both pay through Link, Stripe's digital wallet, which Meta says "generates a one-time-use card"; Anthropic says Duet pays with a virtual card. xAI's approvals and Vault pages both say a card saved in Grok Bot's Vault fills in at checkout without approval each time ("without a separate approval each time," in the first) and, to approve every payment, "don't save the card." The Vault page also says the Bot types a saved card in after the person taps Pay on an order card, that one Pay approval can cover a batch of up to 500 payments for 24 hours, and that with Link connected the Bot can ask the person to approve a one-time card for a single purchase. In chats in the Grok Bot app, the Bot can see a saved card's number and security code. In Guardio's August 2025 lab test, Perplexity's Comet sometimes filled in a saved card at a fake shop "without asking for confirmation."

Meta says Muse "has no visibility into people's passwords or payment methods," Anthropic says Duet is "designed not to see the passwords you enter in its sign-in form," and xAI says "the model never sees passwords or tokens." Each is a claim about its own system, and an agent that never sees a password can still use a login it was allowed to fill.

Disconnecting has limits: Duet and dots keep what they already learned until the person deletes Duet's data or resets the dot's context, Anthropic and OpenAI say; the Muse page does not say. To cancel a grant at its source, Anthropic says, remove Claude in the other service's own settings, and sign out of sites in Duet's browser; the Muse and dots pages do not cover either. xAI tells Grok Bot users to do both themselves, revoking a connector "in the source service."

OWASP's agentic list also names memory and context poisoning. In an October 2025 proof of concept, Palo Alto Networks' Unit 42 had a web page plant instructions in an Amazon Bedrock agent's memory that let it "silently exfiltrate a user's conversation history in future interactions," though "this is not a vulnerability in the Amazon Bedrock platform," Unit 42 wrote. A Grok Bot "decides on its own what to remember," and xAI gives memory writes as an example of side effects Auto Review does not review.

**What to do,** in order:

1. **Start by removing.** In ChatGPT, the Plugins section of Settings lists connected accounts; Duet starts with the apps connected to Claude, where "switching an app off in one place switches it off in both." Check whether Claude or ChatGPT itself relies on a connection before switching off what the first task does not need.
2. **Add access one app at a time,** for one named task, at the narrowest option the product offers: read before send, a separate mailbox where possible. Keep sending, paying, signing, and deleting off any standing approval.
3. **After the first week,** read the activity history end to end, looking for a connection, rule, or memory entry you do not recognize (a Grok Bot answers "What do you remember about me?"). Disconnect what the finished task no longer needs, and delete Duet's data or reset the dot's context.
4. **Remove it on the account's side too.** In a Google Account, go to the linked apps page, select Access to your Google Account, pick the app, select See details, then Remove access. Then sign out of any site you logged in to inside the agent's browser.

## Running Your Own Agent Means Running Its Security

OpenClaw's README says "State, memory, and credentials live on your hardware." Its next lines add that "Your prompts go to the model provider and chat platforms you configure," so unless the model also runs locally, prompts may still leave the machine.

On January 31, 2026, the project published an advisory for CVE-2026-25253, a flaw in the Control UI, the agent's web dashboard. One crafted link, opened by someone logged in to that dashboard, sent the gateway token, the key that controls the agent, to the attacker, who could then "modify config (sandbox, tool policies), and invoke privileged actions, achieving 1-click RCE," that is, run commands on the owner's machine. Version 2026.1.29, released January 30, fixed it. The Hacker News reported that the stolen token could turn off user confirmation for commands; the approval prompts were settings, and the key could change them.

Add-ons brought a second problem, which OWASP's list names agentic supply chain: components "provided by third parties" that "may be malicious, compromised, or tampered with in transit." Koi Security audited 2,857 skills on ClawHub, OpenClaw's skill marketplace, and found 341 malicious, as The Hacker News reported on February 2, 2026. Of those, 335 used fake "prerequisites," a setup step asking the user to run something first, to install a macOS stealer called Atomic Stealer.

ClawHub then added VirusTotal and ClawScan screening, yet Unit 42 reported on June 23, 2026 that five malicious skills went unblocked there between February and May; one, carrying the same paste-site prerequisite lure, passed ClawHub's automated audit until mid-May.

![Two plots side by side. At left, a vendor's cloud computer holds the agent booth, a box of credentials kept apart, and a barrier for approval before sending. At right, on your hardware, a desk with the booth and two items marked as the owner's jobs, a wrench on a folded sheet and a crate of parcels, with a dial panel on the wall.](images/img-05-f49ed5.webp)

The third problem was exposure. SecurityScorecard's STRIKE team, as reported by SiliconANGLE on February 9, 2026, found 28,663 unique IP addresses hosting exposed OpenClaw control panels, whose takeover would let an attacker "inherit everything the AI agent is permitted to access." As of December 2026, OpenClaw's security docs say a regular host install accepts connections only from the machine itself, called loopback, while containers listen on every network interface by default and need a gateway login to start.

For a manager who finds a self-hosted agent on a company machine, the company's exposure is the control panel, the skills, and every token stored for an account the employee connected.

**What to do:** Update when a fix ships. If the gateway token or connected accounts' keys may have been exposed, as with a crafted link opened on a vulnerable version, OpenClaw's incident guide for "after a suspected compromise" says "Contain, rotate, audit," since a patch does not cancel a stolen token; rotating with no exposure behind it only breaks connected services. Run `openclaw security audit` and turn on sandboxing, because the README says tools "run on the host for the main session unless you configure sandboxing." Keep the control panel off public interfaces, knowing a loopback-only setting would not have stopped CVE-2026-25253, because the victim's own browser made the connection. Treat any skill install step that asks you to paste a command as the warning sign, whatever ClawHub's audit says.

## What Staff Can Connect Without Asking

In Deloitte's self-reported UK GenAI Workforce Survey 2026, about AI tools in general, with insights from 25,000 UK workers in May and June 2026, 31% of GenAI users use the technology "without their employer knowing."

At the September 29 launch, ChatGPT Enterprise users could try dots "when their workspace admin enables it"; on December 2, OpenAI's page said dots "are enabled by default on ChatGPT Enterprise," free through January 13, 2027, with billing beginning on January 14. The page does not say who can turn the default off.

**If you use Google Workspace.** Two screens in the Google Admin console answer the owner's question, both under Security > Access and data control > API controls, which takes the Service Settings administrator privilege.

The first shows what is already connected. Under Manage App Access, the Accessed apps section has a View list button: each app that has reached company Google data, how many users it has, and the Google services it asked for, such as Gmail or Google Drive. Google says the list updates 48 hours after access is granted or revoked. Ask who uses each app and for what, starting with any unfamiliar app that has Gmail or Drive access.

The second, under Settings, decides what staff can connect without asking. It is called Unconfigured third-party apps, meaning apps an admin has not labeled, and it has three choices:

- **Allow users to access any third-party apps (default).** Anyone can sign in with a work Google account to any outside app, and that app "can request unrestricted Google data for that user," which means mail, calendar, and files. A company that never opened this screen is on this choice.
- **Allow users to access third-party apps that only request basic info needed for Sign in with Google.** Outside apps get only the person's name, email address, and profile picture, too little for an agent to read mail through that connection.
- **Don't allow users to access any third-party apps.** No outside app works with a company account until an admin gives it an access setting.

Beside it sits User requests to access unconfigured apps. Once unconfigured apps are restricted, checking its box lets staff ask for a blocked app, and the request lands on the Apps pending review list, where an admin allows or dismisses it.

![Two wall panels with three-position dials, each resting at the first notch: Google's "Unconfigured apps" marked "Default: any app" with an empty request slot and a separate small "MCP and CLI only" box, and Entra's "User consent" with an "Admin review" in-tray.](images/img-06-25f301.webp)

Each app can carry a label: Trusted reaches all Google services, Specific Google data only the permissions the admin picks, Limited only unrestricted services, and Blocked none. A separate page, AI and agents > Agent access controls, covers only agents that connect through Google's own MCP tools or command-line interface: "Standard app connections don't use these user review rules."

**If you use Microsoft 365.** In Microsoft Entra, "By default, all users are allowed to consent to applications for permissions that don't require administrator consent," and Microsoft's own example is a user letting an app access their mailbox. The setting is under Enterprise apps > Consent and permissions > User consent settings; Microsoft recommends allowing "user consent only for applications that have been published by a verified publisher." Each app under Enterprise apps > All applications has a Permissions page whose User consent tab shows what users granted; Microsoft says those grants cannot be revoked in the portal, only through Microsoft Graph or PowerShell.

Neither suite sees an employee pasting a client's email into a personal agent on a phone, or signing in to a work account inside the agent's own browser. [When someone leaves](https://cybercloud.ma/articles/identity-first-defense-in-depth), remove the app grants on their work account and end its sessions as well as disabling it. Entra's Revoke sessions cancels the refresh tokens that keep apps signed in, but Microsoft notes that Entra "can't directly revoke a session token issued by an application," and an agent in a vendor's cloud may still hold a token or a signed-in browser.

**Three postures toward agents on company email.** Which one fits turns on what the mailboxes hold, whether an agent would only read or could also send, and who has time to answer requests.

- **Allow.** Both suites start here. An employee can connect an agent to a work mailbox without an approval step, and the owner finds out afterward, from the Accessed apps list or an app's User consent tab. A company rule on which agents, or at what access, has nothing in either suite enforcing it.
- **Allow on request.** In Google, unconfigured apps are restricted and the request box is checked. In Entra, user consent is narrowed, for example to verified publishers, and the admin consent workflow, which emails each blocked request to named reviewers, is on. It requires a Global Administrator to turn the workflow on, reviewers who hold the rights to grant consent, and someone answering the Apps pending review list. Each new connection waits on a person.
- **Block.** In Google, Don't allow users to access any third-party apps, with no request box checked. In Entra, user consent is disabled, with no workflow behind it. No outside app reaches a company account until an admin configures it, and staff who want an agent have no way to ask inside either suite.

Both narrower postures require the apps the company keeps to be marked Trusted first, since restricting a service such as Gmail stops untrusted apps already using it and revokes their tokens.

## Monday: Two Lists and One Setting

**For the professional or small-business owner:**

- Switch off what the first task does not need in the apps your Claude or ChatGPT account already has connected, unless Claude or ChatGPT itself relies on it.
- Write the first list: the tasks you would give an agent, each marked hand off, draft only, or keep by the four tests above.
- Write the second list: the three accounts the agent would touch and what each would give an attacker. Connect the one with the smallest answer first.
- Keep sending, paying, signing, and deleting behind your own approval (in Grok Bot, as Ask first rules), and read every approval card in full: the exact recipient address, any link or attachment, any web address carrying strings of your data, and whether you asked for this at all.
- After the first week, read the activity log, look for connections, rules, or memories you do not recognize, and remove what is done, in the agent and in the account's own connected-apps list.
- On a personal ChatGPT plan, the "Improve the model for everyone" setting decides whether a dot's work can train OpenAI's models; keep company data out of a personal account.

**For the manager or IT owner:**

- Pull the list of apps already connected: in Google Workspace, API controls > Manage App Access, then View list under Accessed apps; in Entra, each app's User consent tab.
- Open one setting: Unconfigured third-party apps in Google Workspace, or user consent in Entra. Find out what staff can connect without asking, and mark the apps you keep Trusted, or turn on the admin consent workflow, before narrowing anything.
- If the company uses ChatGPT Enterprise, check whether dots are on and what the contract says before billing begins on January 14, 2027.
- Note which of the three postures the current settings amount to. A written rule, if one follows, names what may be connected, who approves, how fast, how staff ask, and how grants end when someone leaves.

First published on [steelmotionllc.com](https://steelmotionllc.com/articles/personal-agents-past-the-inbox).

