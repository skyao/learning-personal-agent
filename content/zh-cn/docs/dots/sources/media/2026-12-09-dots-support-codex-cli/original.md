来源：https://www.testingcatalog.com/openai-preparing-to-release-dots-support-for-codex-cli/
取文：2026-12-10，直接下载

OpenAI preparing to release Dots support for Codex CLI

Dots have surfaced in the Codex CLI Alpha source code behind an under-development flag, letting users open their primary Dot with /dot and browse shared Dots.

Drafted with AI assistance and reviewed by Alexey Shabanov. [AI policy](https://www.testingcatalog.com/ai-policy/)

![OpenAI](images/img-01-aec4f7.jpg)

OpenAI is bringing Dots, its always-on personal AI agents, into the Codex CLI. Dots have been added to the Codex CLI Alpha source code. Users can access their primary Dot with the /dot command and communicate with team Dots on business accounts. OpenAI seems to be the first lab to bring personal AI agents directly into its CLI tool.

> OPENAI 🔥: Dots have been added to the Codex CLI Alpha source code!  
>   
> Users can access their Primary Dot with the /dot command and communicate with team Dots on business accounts.   
>   
> OpenAI seems to be the first lab to bring personal AI agents directly into its CLI tool. That's… [https://t.co/xcqaR7AI5o](https://t.co/xcqaR7AI5o) [pic.twitter.com/NKpr4ouLPt](https://t.co/NKpr4ouLPt)
>
> — 🚨 AI News | TestingCatalog (@testingcatalog) [December 9, 2026](https://x.com/testingcatalog/status/2130680085208289385?ref_src=twsrc%5Etfw)

The code is in a commit titled "Add Dot conversations to the Codex TUI" in OpenAI's public openai/codex repository on GitHub. Its description says: "Enable the under-development `features.tui_dots` flag to use Dot from a local Codex session with a ChatGPT login." The feature is marked as under development and is turned off by default.

> Someone said "big" on slack, and I agree
>
> — Tibo (@thsottiaux) [December 8, 2026](https://x.com/thsottiaux/status/2130209164953841732?ref_src=twsrc%5Etfw)

The description continues: "Open your primary Dot with `/dot`, or browse and open personal and shared Dots in the agent command center." Inside a Dot conversation, users can "Read and search message history, send messages with image attachments, open threaded replies, and react with emoji." The command list in the code describes /dot as "open your Dot conversation". The description adds: "Keep the coding thread available when switching to a Dot conversation, and retain room drafts when returning to them." The agent command center lists shared Dots under a "Shared with me" heading.

> Introducing dots, powered by GPT-6 Astra.  
>   
> Remarkably capable, always-on agents built to handle everything. [pic.twitter.com/inY5BZj3Kz](https://t.co/inY5BZj3Kz)
>
> — OpenAI (@OpenAI) [September 29, 2026](https://x.com/OpenAI/status/2104984504133918973?ref_src=twsrc%5Etfw)

Dots launched in late September as [always-on agents](https://www.testingcatalog.com/openai-launches-dots-agents-powered-by-gpt-6-astra/) with their own cloud computer and browser. Users can message or call a dot in ChatGPT and reach it through Slack. They have since [expanded to ChatGPT Plus and to Europe](https://www.testingcatalog.com/openai-brings-dots-to-chatgpt-plus-and-expands-in-europe/). Each dot can now get its own email address through [Dotmail](https://www.testingcatalog.com/openai-gives-chatgpt-dots-their-own-email-with-dotmail/). The Codex CLI would add the terminal to that list. OpenAI has not announced Dots in the Codex CLI or given a release date.

> Dots are now included in Plus, Pro, Business, and Enterprise plans worldwide.  
>   
> Yes, even for the EU, the UK, Iceland, Norway, Switzerland, and Liechtenstein.  
>   
> Rolling out now in ChatGPT.[https://t.co/us2OBydGs3](https://t.co/us2OBydGs3) [pic.twitter.com/bWkD4T198c](https://t.co/bWkD4T198c)
>
> — OpenAI (@OpenAI) [December 2, 2026](https://x.com/OpenAI/status/2128136924430991456?ref_src=twsrc%5Etfw)

## Sources and related context

- [Add Dot conversations to the Codex TUI, commit 2233acc (openai/codex on GitHub)](https://github.com/openai/codex/commit/2233acc357b9f60c7076f6873042c5c41d3846ff): Supports: The commit in the public Codex repository adds Dot conversations to the Codex terminal interface behind the under-development features.tui\_dots flag and describes the /dot command and the agent command center.
- [Show automation review cards in Dot conversations, commit 9290ff0 (openai/codex on GitHub)](https://github.com/openai/codex/commit/9290ff0e340376325dc9ebee0a23f449fadaa91a): Related context: A later commit in the same repository shows OpenAI continuing to build the Dot conversation view in the terminal.
