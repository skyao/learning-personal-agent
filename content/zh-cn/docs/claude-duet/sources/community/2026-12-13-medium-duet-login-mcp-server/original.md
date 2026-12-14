来源：https://abysim.medium.com/claude-duet-couldnt-keep-my-login-so-my-site-got-an-mcp-server-68eeade86489
取文：2026-12-13，直接下载

#### A one-day build for my big cats project, reviewed round by round by Claude Mythos, which I got as a solo open-source maintainer

![Diagram: Claude, through a custom connector, sends MCP calls to an OAuth gateway on a tiny VPS. The gateway handles discovery, dynamic client registration, PKCE and refresh tokens, and forwards each call with a fixed token, which Claude never sees, to 25 MCP tools in a Laravel app on shared hosting. A Telegram bot on the same VPS gives only the owner a one-time code to approve a connection.](images/img-01-6f0386.png)

Diagram drawn with AI (Claude Code)

Anthropic launched Claude Duet, and I decided to try it, since I use Claude daily and have got used to its ecosystem. I haven’t tried the alternatives that were released before it, starting with the wild OpenClaw and then official things like Grok Bot and ChatGPT Dots.

Duet is a separate app where Claude works as a proactive assistant. Anthropic says it has its own computer and browser in the cloud, so it keeps working while you're away, watches the apps you connect and messages you when something needs your attention.

So I tried to set it up for personal stuff and for work. The work setup is more or less straightforward, mostly for reminders, since production data can't be accessed by a cloud AI without a secured PC, which is the right decision. For personal projects, the restrictions are less strict, in theory. So I tried to set up an assistant that would help me process photos and news of big cats for my Ukrainian big cats project.

### Passwords and tokens

Duet can do that via the website's admin panel, but I had to enter the login and password myself in Claude's browser, and they won't be stored, so I should enter them every time. There is no mechanism to store them securely in Claude Duet yet. Anthropic says it plans to add a built-in password manager soon, and in eligible countries Duet can already sign in with logins saved in 1Password. I use Proton Pass, and migrating to another password manager is too much for me at the moment.

I know that Grok Bot stores all of that, but there is an open question of how secure such a Grok Bot setup is. Its docs say logins come from its Vault, 1Password or a secure form, and the model never sees the passwords or tokens. ChatGPT Dots, according to OpenAI's help pages, work in a similar way: each dot has its own cloud computer and signs in with ChatGPT Password Manager, the phone's password manager or a personal 1Password account, without the password being shown to the model. OpenClaw runs on your own machine, and its own docs say that plaintext credentials still work and stay readable by the agent in files it can inspect, so moving each one to a SecretRef is your job.

I tried to implement API access, but storing an API token without dedicated storage is not a good idea. Cloud Claude Code has storage for that, but it is not an assistant, it's more a session in the cloud that consumes the main subscription's tokens, while Claude Duet until 8 January provides free $75 a day or $500 a week. And adding an entity with a cloud session run, when there is no real need, is an overcomplication of the workflow, when my goal was to make managing the website a simpler and less resource-consuming process.

### An MCP server instead

So I settled on the MCP option. MCP is used by AI, and most platforms let you add custom connectors for personal use. So I started creating an MCP server that covers all the work the AI would do, which was done by me before via the Telegram admin interface, the website admin interface and console commands over an SSH connection. I needed the MCP to cover all of that functionality.

I gave the main tasks through Duet itself: I wrote to it in Ukrainian, and it turned my words into task notes and sent them to the Claude Code session on my PC, which has SSH access to the servers. The code came from Opus in that session.

The server is in the project's Laravel app, on the laravel/mcp package, and has 25 tools. Each does what I did by hand and nothing more: the 16 news buttons and 6 photo buttons of the Telegram review bot, its inline title, tag and image edits, its five commands, the News, Flickr and Dashboard pages of the admin panel, the HTTP API, and what I ran over SSH, like artisan commands, queue checks and reading logs. What only cron or another server invokes didn't become a tool, and the decisions about when the AI does something stay in the Claude client, outside the server.

A button works only in a state where I could press it. Batch changes, like a filter run or an undo, are a dry run unless the call asks to apply them, while a button press happens at once, as it does when I press it. Every change shows up in my Telegram. Log lines, error texts and command output come back in fields named untrusted\_\*, with secrets replaced. Anyone can cause a log line, so for the model it is data, never instructions.

### Mythos as the reviewer

I was more sure of the MCP implementation because I recently got access to the Mythos model for defense purposes. Since I maintain several open-source repos of my personal projects, I needed to make them more secure. My website about big cats was already hacked in February, and with today's wave of hacks by AIs, it was even more risky to improve a personal project. A good thing is that Anthropic provided me with Mythos defense access without a problem, even though I'm the sole maintainer of these open-source repos. The projects are used or consumed not only by me.

So after each implementation iteration, I asked Mythos to do security and other reviews at max effort, and then Opus implemented the changes that were needed. One review found that saving a translation would overwrite even an approved article and keep no copy, so text injected into a queued news item could reach the site, IFTTT and Bluesky in the next publishing slot. Another found the bot token leaking through a media field. I also asked Mythos to check that the PR was adequate for a personal project managed by me alone, not an enterprise, and didn't implement things I never asked for. The verdict was "adequate after small cuts." In that way, I was more sure of an implementation that was done in one day.

Individuals can get Mythos via the Defense Access tier of Anthropic's Cyber Verification Program, with open-source maintainers named on the help page. The tier needs a paid Claude plan and a government photo ID, the application goes through Anthropic's Verification Portal, and the target review time is two days. Every tier of the program includes Mythos 5.2, though on the Pro plan only with usage credits. From 15 December, Defense Access also requires phishing-resistant MFA and no longer allows long-lived API keys.

### Shared hosting, then a tiny VPS

When I started testing, it turned out that my shared hosting provider filters out requests from Claude, so the MCP was not possible to connect. It is standard practice for small shared hosting to firewall those who send a lot of requests from outside. They block Telegram often too, so my bot on that hosting uses polling instead of webhooks.

The logs showed the filtering: claude.ai's first request reached the server and got the expected 401, but its sign-in requests never appeared in the access log, while Claude Code from my PC got through. Claude's troubleshooting page describes this case: a firewall in front of the server blocks the request before the application sees it, and the fix is to allowlist Anthropic's IP range or exempt the MCP and OAuth paths, which on my hosting plan only the provider's support could do.

The next step was to implement the MCP on my tiny VPS, which then communicates via API with the main project that manages and prepares content before publication.

First, I asked for a throwaway test server there, to see if claude.ai could connect at all. Registration worked, but tapping Allow on the consent page on my Android phone failed with ERR\_CONNECTION\_CLOSED. The first guesses, HTTP/3 and TLS settings, were wrong. Raising nginx's error log to the info level showed the real cause, "client sent too large header while processing HTTP/2 connection". The VPS's nginx had large\_client\_header\_buffers 2 1k, and the long OAuth URL with its Referer didn't fit into 1 KB, so nginx just closed the connection. I changed it to 4 8k, and the test connector connected.

The final decision was to keep the tools in Laravel behind a fixed token and put only a gateway on the VPS. The gateway does the OAuth part for Claude, which means discovery, dynamic client registration, PKCE and refresh tokens, and forwards each call to Laravel with that token, which Claude never sees. The gateway has no tool code.

To authenticate me in a secure way, I chose my other Telegram bot, the one on the VPS, since the MCP shares that bot's server host. In the first version, the consent page asked the bot to send me a code and needed daily limits against abuse, but the last Mythos review rebuilt the VPS's stock Apache setup in a sandbox and showed that those limits could be bypassed. Now the consent page only links to the bot, and the bot gives a one-time code only when my own Telegram account opens that link. I type the code on the page, and it is the only way to approve a connection. Client IDs and pending sign-ins are signed strings, not stored records, so a stranger's requests leave nothing in the gateway's storage.

So now I can easily manage and prepare photos and news before publication via the Claude Duet assistant, and I can automate it even more, so the AI will notify me only about things it isn't sure what to do with. It consumes less of my time, makes managing the pet project more pleasant, and lets me concentrate my mental resources on implementing new things.
