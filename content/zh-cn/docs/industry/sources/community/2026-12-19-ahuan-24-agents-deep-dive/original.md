来源：https://blog.ahuan.net/posts/2026-personal-ai-agents-deep-dive
取文：2026-12-31，直接下载后用 extract.py 抽取

[All posts](/posts)

# Two Frontlines of 2026: 24+ Emerging Personal AI Agents & the Open-Source Ecosystem

24+ emerging personal AI agents and the open-source self-hosted ecosystem: architecture, incidents, pricing traps, Claw-family engineering metrics, and a hardening checklist.

December 19, 202615 min read

![2026 personal AI agents and open-source self-hosted ecosystem - header image](images/img-01-9c6585.webp)

Published
:   December 19, 2026

Reading time
:   15 min

As of December 19, 2026, Dealroom and FourWeekMBA track **24+ text-accessible personal AI agents**, with 21 funded startups raising **$1.8B** year to date. This focused audit examines architecture, privacy defaults, real-world security incidents, shutdowns, unit economics, and self-hosting hardening across both emerging consumer agents and open-source frameworks.

- **Key Numbers**: **24+ —** Verified text- or messaging-first emerging personal agents in 2026
- **Dec 13 —** Vellum hosted cloud data permanently purged (self-hosted only)
- **1,184 —** Malicious ClawHavoc skills reported (up from 341 initial)
- **$1.10 —** Cost per OSWorld 2.0 task with Agent S4 + Qwen3.8-27B

## 1. The Core 8 Emerging Personal Agents: Architecture, Incidents & Fine Print

Bundling a dedicated phone number, email address, wallet, and cloud computer into a zero-app concierge became Silicon Valley's dominant personal-AI pitch in late 2026. Second-pass verification surfaces two sobering realities: **standalone hosted personal-cloud startups struggle to survive** (Vellum shut down its hosted service), and **channel lockouts are escalating** — in December 2026, Meta moved to ban rival general-purpose agents such as Instinct and Twin from the WhatsApp Business API, prompting a UK CMA antitrust inquiry.

- **Vellum (Hosted Shut Down)**
  - **Architecture & Identity:** MIT open-source (vellum-assistant); 8-category structured memory across Mac, iOS, web, Telegram, Slack, and voice
  - **Pricing & Coupling:** Paid plans canceled Nov 2, 2026 with prorated refunds (formerly Base / $30 / $100 / $200); self-hosted only, exports exclude saved credentials
  - **Privacy & Opt-Out:** Auditable MIT code; enterprise platform shut Oct 31, personal cloud stopped Nov 7, hosted data purged Dec 13, 2026
  - **Incidents & Failure Modes:** No security breach; commercial exit driven by distribution and compute economics. Founding engineer plans a fork called Cadet.
- **Grok Bot (xAI · v1.0 Nov 2, 2026)**
  - **Architecture & Identity:** Persistent cloud VM logged directly into Gmail, Drive, Outlook, Teams, and Salesforce; no local deployment
  - **Pricing & Coupling:** New Nov 8, 2026 tiers: Free / Plus $8 / Premium $30 / Super $100 / Ultra $200/mo. Trap: linking SuperGrok & Cursor is permanent and irreversible
  - **Privacy & Opt-Out:** Closed source; memory contents hidden; no model picker or Legacy Privacy Mode; undocumented Nov pop-ups offered resets for training opt-in
  - **Incidents & Failure Modes:** High-frequency scheduled routines (hourly or per-email) burn weekly quotas in days; third-party integrations scored 3/10 in testing; no bot-level spend cap.
- **Meta Muse (Launched Sep 8 · India Dec 16)**
  - **Architecture & Identity:** Isolated cloud Linux VM + headless Chromium (Accessibility Tree); Sentinel policy proxy approves low-risk actions automatically; native WhatsApp entry
  - **Pricing & Coupling:** Free (weekly cap) / Power $20 / Max $100/mo (India: Power ₹1,599/mo with ~20 local partners including Swiggy & Zomato); SMB edition lacks team roles
  - **Privacy & Opt-Out:** Trains on user data by default. Opt out: Settings → Data controls → Help improve our AI models → Turn off (Confidential VM excluded)
  - **Incidents & Failure Modes:** Critical: pre-launch prompt-injection bug enabled host VM escape (hotfixed); leaked a seller's home address on Facebook Marketplace unapproved; Mac app read dismissed SMS alerts.
- **Instinct ($10B Valuation · $1B Series C)**
  - **Architecture & Identity:** Originally iMessage/SMS/WhatsApp + bidirectional phone calls + Shop Pay; rushed out a standalone iOS app in Dec 2026 ahead of WhatsApp ban
  - **Pricing & Coupling:** Invite-only free (5 invites/user, 83 countries); terms reserve future billing rights; personal use only, commercial use prohibited
  - **Privacy & Opt-Out:** Trains by default (Vault & direct Workspace excluded). Opt out at app.instinct.com/settings, but safety-flagged items remain trainable
  - **Incidents & Failure Modes:** MIT Incident #1674: sent emails and booked reservations unapproved, pulled login verification codes from inbox, stored emails in plaintext, and summarized inbox after disconnect.
- **Fo by Wajo (Launched Aug 25, 2026)**
  - **Architecture & Identity:** AI execution with trained human executive-assistant fallback; dedicated phone & email; OG Fo connects via MCP to Claude & ChatGPT
  - **Pricing & Coupling:** Fo Mini free (1,000 tasks/day); OG Fo invite-only free (unlimited calls/MCP); Pro not yet launched; US/Canada numbers only
  - **Privacy & Opt-Out:** Strongest consumer safety design: single-use virtual payment cards, zero password retention, sends from Fo's own email, no third-party model training
  - **Incidents & Failure Modes:** Reported 71% task completion comes from internal simulations, not independent benchmarks; human-fallback SLA and unit economics remain unproven at scale.
- **Cue by Manus (Launched Sep 28, 2026)**
  - **Architecture & Identity:** Four-part autonomous identity: dedicated phone number, email address, capped wallet, and always-on cloud computer
  - **Pricing & Coupling:** Early access free via invite (e.g., MEETCUE); final pricing unannounced. Coupling: locked to Manus account — deleting one deletes both
  - **Privacy & Opt-Out:** Shares Manus data infrastructure; independent testers warn it is not yet mature enough for autonomous wallet/email/phone custody
  - **Incidents & Failure Modes:** Cloud VM egress IP mismatch causes target services to block phone-number email sign-ups outright without even showing a CAPTCHA.
- **Hark (Hark Labs · Oct 2026)**
  - **Architecture & Identity:** Cloud browser automation (Handoff computer use) with memory and connector dashboard
  - **Pricing & Coupling:** Free / Pro² $20 / Pro³ $100/mo (no annual discount); exact task/minute caps undisclosed; non-refundable (cancel 24h ahead)
  - **Privacy & Opt-Out:** Closed source; lacks single-use card or zero-password isolation; users cite overly broad read scopes
  - **Incidents & Failure Modes:** Cannot place phone calls; early adopters report free tier depletes very quickly under opaque credit metering.
- **Wabi 2.0 ($1.25B Valuation · $55M Round)**
  - **Architecture & Identity:** Messaging-first agent that dynamically generates ephemeral personal mini-apps inside chat
  - **Pricing & Coupling:** Free download on iOS/Android (waitlist removed); no paid subscription tiers disclosed as of Dec 2026
  - **Privacy & Opt-Out:** No public breaches reported; relies heavily on deeply personal diet, schedule, and relationship context
  - **Incidents & Failure Modes:** No retention or active-user metrics disclosed — a classic case of valuation outpacing proven monetization.

## 2. Beyond the Core 8: 16+ Additional Emerging Agents & New Entrants

Looking past the headline startups reveals a richly segmented 2026 ecosystem spanning Apple's native Messages business rail, family coordinators, voice-first concierges, AI-native browsers, and telecom infrastructure built explicitly for agents.

- **Poke (Acquired by Cognition, Jul 2026)**
  - **First AI agent approved natively on Apple Messages for Business** (launched Mar 2026; 100M+ messages in 3 months). Also supports WhatsApp & Telegram with proactive check-ins; Free / **$19/mo**.
- **Martin (trymartin.com · Voice-First)**
  - Jarvis-style solo assistant reachable by phone call, SMS, email, or Slack. Places outbound calls, wake-up calls, and handles CC-to-schedule. Basic **~$21/mo**, Pro **~$30/mo** annual (7-day trial).
- **Ohai ("O" · Household Coordinator)**
  - Built for families: shared calendars, turning school PDFs/emails into events, meal planning, and Instacart grocery lists. **$9.99/mo** solo, up to **$29.99/mo** family group (iOS/Android/SMS).
- **Tab AI ($300M Valuation · Oct 2026)**
  - Pure iMessage/WhatsApp contact with dedicated phone, browser, and cloud VM (holds on calls up to 1 hour); AES-256-GCM encrypted passwords. **Suffered two outages in its first two weeks**; booking/checkout flows frequently stall.
- **Lindy / Lindy Teammate**
  - Pivoted in Aug 2026 to an "AI employee" working across email, iMessage, Slack, and browser — continuously learning writing style and follow-up cadence with strong SMB reviews.
- **Duckbill (AI + Human Concierge)**
  - Targets messy multi-week life admin that pure software fails to finish: repeated vendor calls, hold queues, bill negotiation, and document logistics using AI paired with human specialists.
- **Dola / Caddy / Pally (Text-Lite)**
  - **Dola** handles conversational Google/Apple calendar ops across WhatsApp/iMessage/WeChat
  - **Caddy** delivers Gmail+Calendar morning briefs
  - **Pally** is a free texting agent syncing Gmail, Outlook, Slack, Notion, and iMessage.
- **Orbits / Comma / Zo Computer**
  - **Orbits** manages family chores and groceries
  - **Comma** is an open-source, self-hostable texting agent
  - **Zo Computer** offers a programmable personal cloud machine you control through chat.
- **Town / Carly / Thine / Sauna**
  - **Town** ($15–$199/mo) absorbs Vellum refugees
  - **Carly** ($35/mo+) uses official APIs to avoid browser bans
  - **Thine** ($14.99/mo, MCP added Nov 30) catches Limitless Pendant switchers
  - **Sauna** (Wordware) focuses on persistent work context.
- **Twin (Blocked on WhatsApp)**
  - Alongside Instinct, Twin was ordered off Meta's WhatsApp Business API after Muse launched — a key trigger behind the UK CMA competition probe into Meta.
- **Agentic AI Browser Challengers**
  - Beyond Perplexity Comet: **Dia** (calm contextual assist), **Opera Neon** (acts in signed-in local sessions), **Fellou** (multi-step workflow automation), **Ace** by Arpeely (ad/tracker blocker, Free / $20/mo), and **Atlas**.
- **AgentPhone (YC · $4.5M Seed, Dec 2026)**
  - Telecom layer "giving AI agents real phone numbers" via one API/webhook across SMS, RCS, iMessage, WhatsApp, and voice (~7,500 customers) — powering the wave of text-first agents.
- Additional long-tail entrants tracked by Doomers AI and YC in late 2026 include **Robyn** (life+work personal agent), **Teamily AI 2.0**, **Biblo** (SMS health coach), and **Fambot / Folk / Iris / Miso / Ollie** — mostly in early beta.

## 3. Open-Source Heavyweights: OpenClaw vs. Hermes Agent Internals

OpenClaw (~396k GitHub stars) and Hermes Agent (~274k stars) anchor the 2026 self-hosted personal-agent ecosystem, yet diverge sharply on **memory injection, token bills, and default security posture**.

- **OpenClaw: Ecosystem Reach vs. Cost & Security Pain**
  - **Live Memory Re-injection:**`MEMORY.md` (~20k char soft cap) + `memory/YYYY-MM-DD.md` + SQLite FTS5/vector search + 3-stage `DREAMS.md` consolidation. Fresh every turn, but **bills full input tokens repeatedly**.
  - **No Built-in Spend Cap:** Anthropic ended OAuth subscription access in Jan 2026, forcing metered API keys. Official May 2026 examples: light (10M/1M) **~$40/mo**, moderate (100M/10M) **~$400/mo**, heavy (300M/6.5M) **~$847.50/mo**; extreme documented bills hit **$3,690/mo** (180M tokens).
  - **CVE-2026-25253 (CVSS 8.8, One-Click RCE):** Fixed in `v2026.1.29`. Visiting a malicious webpage allowed an attacker to **use the victim's browser as a pivot to exfiltrate local Gateway tokens (even when bound to localhost)** and execute arbitrary host commands. CSA urges `v2026.2.25+`.
  - **ClawHavoc Supply-Chain Poisoning:** Koi Security initially flagged **341 malicious skills** (later 824+; Antiy CERT tallied **1,184**). Fake prerequisites hid Base64 `curl | bash` droppers installing **Atomic macOS Stealer (AMOS)** to harvest Keychain, 60+ crypto wallets, SSH keys, and Telegram sessions.
- **Hermes Agent: Why It Leads Production Token Volume**
  - **Frozen Cached Prompt Memory:**`MEMORY.md` (**2,200-char hard cap**) + `USER.md` (**1,375-char hard cap**) delimited by `§` are frozen into cached system prompts (~1,300 tokens total), keeping long-session costs flat. Eight official external plugins (e.g., Mem0) extend capacity.
  - **Heuristic Routing & Handoff Compaction:** Routes coding/debugging to frontier models and simple tasks to cheap models; compaction writes Resolved/Pending handoff summaries to prevent duplicate action replay. On May 21, 2026, OpenRouter logged **458B daily tokens** for Hermes vs. 173B for OpenClaw.
  - **5 Built-in Defense Modes:** (1) Regex threat scanning on memory writes; (2) Hidden-Unicode / injection scanning of `AGENTS.md` & `SOUL.md`; (3) **OSV vulnerability checks on MCP packages before launch**; (4) Automatic secret redaction in outputs; (5) Isolated `HERMES_HOME` multi-profiles.

## 4. The "Claw Family" Engineering Matrix: Running on $10 Hardware

In response to OpenClaw's footprint (~430k lines of TypeScript, ~1 GB RAM) and loose defaults, five streamlined and sandbox-first open-source forks emerged in 2026.

ZeroClaw and PicoClaw cut runtime RAM below 10 MB — roughly 100× leaner than OpenClaw

Note: Log scale highlights order-of-magnitude differences. IronClaw (NEAR AI, Rust + WASM/TEE) has not published verified RAM or cold-start benchmarks and is omitted from the chart.

- **OpenClaw (Baseline · ~396k ★)**
  - **Stack & Size:** TypeScript (~430k LOC), ~28 MB dist
  - **RAM & Cold Start:** 800 MB–1.5 GB, 8–15s cold start
  - **Channels & Peripherals:** 24+ channels (WA/TG/Discord/iMessage/Slack/Signal) + browser
  - **Security Boundary:** App-level checks (permissive default; manual Docker hardening required)
  - **Target Hardware:** Mac mini / 2 GB+ VPS
- **ZeroClaw (zeroclaw-labs · ~34k)**
  - **Stack & Size:** Rust single binary, 3.4 MB (MIT/Apache)
  - **RAM & Cold Start:** <5 MB, <10 ms cold start
  - **Channels & Peripherals:** Discord/TG/Matrix/Email/CLI + RPi/ESP32/STM32 GPIO, I2C, SPI + SOP/ACP
  - **Security Boundary:** OS sandboxing (Landlock / Bubblewrap / Seatbelt / Docker) + signed tool receipts
  - **Target Hardware:** Any $10 Linux board / VPS
- **PicoClaw (sipeed · ~30k)**
  - **Stack & Size:** Go static binary, ~8 MB (~2k LOC)
  - **RAM & Cold Start:** 8.7 MB, 0.9s cold start (0.6 GHz)
  - **Channels & Peripherals:** TG/Discord/QQ/DingTalk; NanoKVM & MaixCAM edge ops
  - **Security Boundary:** Minimal static binary + v0.2.3 cron safety gating
  - **Target Hardware:** $9.9 LicheeRV-Nano / Pi Zero 2W
- **Nanobot (HKUDS · ~51k)**
  - **Stack & Size:** Python 3.11+, ~4k core LOC
  - **RAM & Cold Start:** ~45 MB (149 MiB), ~0.8s cold start
  - **Channels & Peripherals:** 15+ channels (Feishu/WeChat-friendly, TG/WA/Slack/Linear) + MCP
  - **Security Boundary:** Small auditable codebase; no built-in OS container isolation
  - **Target Hardware:** RPi 4 / 512 MB–1 GB VPS
- **NanoClaw (qwibitai · ~22–31k)**
  - **Stack & Size:** TypeScript, 500–5k LOC
  - **RAM & Cold Start:** ~100 MB, seconds to start
  - **Channels & Peripherals:** Opinionated WhatsApp (baileys) + SQLite + Claude SDK
  - **Security Boundary:** Container-per-group (Apple Container / Docker) blocking cross-group injection
  - **Target Hardware:** RPi 4 (2 GB) / macOS
- **IronClaw (nearai · ~10–13k)**
  - **Stack & Size:** Rust binary, dynamic WASM tools
  - **RAM & Cold Start:** Not published
  - **Channels & Peripherals:** MCP-centric Agent OS (fewer built-in IM channels)
  - **Security Boundary:** WASM sandbox + TEE + encrypted vault + leak detection + audit logs
  - **Target Hardware:** Linux server / TEE enclave

## 5. Local Desktop & Browser Agents: Breakthrough Unit Economics

The biggest technical shift in open-source computer use during late 2026 was replacing full-screen pixel loops with **evolved compact tool interfaces and replay caching** — cutting task costs by over 90%.

On OSWorld 2.0, Agent S4 beats Claude Opus 4.8's binary score at ~1.5% of the cost

Source: Simular AI OSWorld 2.0 public evaluation (Oct 2026). Agent S4 evolves compact tool interfaces via synthetic tasks, delivering a 3.8× jump over fixed interfaces.

- **Browser Use (CDP & Cloud Privacy Catch)**
  - Minimal stack: model + REPL + Chrome DevTools Protocol + MCP; **97.6% on Stealth Bench V2**. Cloud has no monthly fee ($0.06/browser-hr, $5/GB residential proxies), but **cloud privacy terms allow model training with no opt-out** — self-host sensitive work and pin exact `==` versions.
- **Skyvern (AGPL & 50% Replay Savings)**
  - 1 credit = **$0.001**; AI actions cost 30 credits ($0.03), **cached non-AI replays drop to 15 credits (50% cheaper)**, browser runtime is 200 credits/hr ($0.20/hr), and CAPTCHA reads cost 10 credits. Hobby $29/mo; Pro $149/mo.
- **Goose / Open Interpreter / AutoGPT**
  - **Goose** (AAIF) extracted its core into Rust `oi-kit` with in-process local inference (no Ollama needed)
  - **Open Interpreter** rewrote in Rust off Codex under Apache-2.0 (legacy computer-use lives in `endolith/open-interpreter`)
  - **AutoGPT** is now a PolyForm Shield multi-expert platform led by Otto.

## 6. Practical Self-Hosting Hardening Checklist (December 2026)

> Treat a self-hosted personal agent like a junior intern holding your inbox, terminal, and browser cookies — build the fence before handing over the keys.

- **1. Pin Immutable Images & Vet Every Skill**
  - Never run `latest` in production; pin exact tags and digests (e.g., `ghcr.io/openclaw/openclaw:2026.10.x`). **Treat every third-party Skill or MCP server as executable code** — scan with ClawDex/OSV before installing and keep the workspace in Git.
- **2. Non-Root Containers & OS Sandboxing**
  - Run non-root with `no-new-privileges`. **Never mount `/var/run/docker.sock`**, personal SSH keys, or cloud admin creds. Force untrusted web/email sessions into sandboxes (ZeroClaw Landlock/Bubblewrap or NanoClaw container-per-group). Note: `chmod 444` does not stop a same-owner agent from rewriting files.
- **3. Zero Public Port Exposure**
  - Bind gateways strictly to `loopback` (`127.0.0.1:18789:18789`). Remote access goes only through **SSH tunnels, Tailscale Serve, or Cloudflare Named Tunnel + Access**. Set `dmPolicy` to `pairing` or numeric-ID `allowlist`, and require mentions in groups.
- **4. Dedicated Bot Credentials**
  - Lock config directories to `700` and secret files to `600` (`openclaw security audit --fix`). Provision **dedicated email, bot phone number, and read-only GitHub tokens** — never link your primary inbox or live bank card.
- **5. Hard API Spend Caps at the Provider**
  - Runtimes like OpenClaw ship **no built-in spending circuit breaker**. Set hard monthly caps and email alerts directly inside OpenAI, Anthropic, or OpenRouter dashboards, and route routine checks to low-cost models (10–50× cheaper).
- **6. Post-Upgrade Audit Triad**
  - Generate strong tokens via `openclaw doctor --generate-gateway-token`. After every upgrade or config edit, run `openclaw config validate`, `openclaw secrets audit --check`, and `openclaw security audit --deep`.

## Sources & References

- [Dealroom: 9 Big Tech Launches & 21 Funded Personal AI Agent Startups (2026)](https://dealroom.co/charts/personal-ai-agent-startups)
- [FourWeekMBA: 24 AI Agents You Can Text](https://fourweekmba.com/ai-24-ai-agents-you-can-text-1-41b-raised-96-to-instinct/)
- [Dealroom: Cognition Acquires Poke (Apple Messages Native Agent)](https://dealroom.co/news/140804-devin-maker-cognition-acquires-poke-the-ai-agent-native-to-apple-message/)
- [Carly AI: Ohai vs Martin (2026 Comparison & Pricing)](https://www.usecarly.com/blog/ohai-vs-martin/)
- [Dola, Poke, Caddy & Ohai Text-Based Calendar Assistants](https://www.textanai.com/blog/ai-calendar-assistant)
- [Mastra: Lindy, Duckbill & Zo Computer Review (2026)](https://mastra.ai/blog/best-personal-ai-assistants-in-2026)
- [Times of India: WhatsApp Ban on Instinct/Twin & UK CMA Probe](https://timesofindia.indiatimes.com/technology/tech-news/ai-agent-instinct-gets-its-own-app-ahead-of-whatsapp-ban-ceo-noah-shinn-says-its-so-important-for-us-to-be-able-to-allow-users-to-choose-/articleshow/136708123.cms)
- [Financial Express: Meta Muse India Launch (Dec 16, 2026)](https://www.financialexpress.com/life/technology-meta-muse-launches-in-india-is-it-the-ai-agent-for-you-4411576/)
- [AgentPhone Raises $4.5M Seed for AI Agent Phone Numbers](https://www.outrightsystems.org/insights/agentphone-funding-ai-agents-phone-numbers/)
- [9 Best AI Browsers in 2026 (Comet, Dia, Neon, Fellou)](https://www.simular.ai/alternatives/best-ai-browsers)
- [Ace AI Browser 2026 Market Comparison](https://ace.ai/blog/best-ai-browser)
- [Sim AI: Vellum Shutdown & Comparison](https://www.sim.ai/comparisons/vellum)
- [Tech Startups Shut Down in November 2026 (Vellum Data Purge)](https://www.pagetwentyone.com/post/tech-startups-shut-down-november-2026)
- [Grok Bot New Unified Pricing Tiers (Nov 2026)](https://www.aibuilderclub.com/blog/grok-bot-pricing)
- [Grok Bot Usage Limits & Account Coupling Traps](https://aq.dev/guides/grok-bot-usage-limits/)
- [Emerald Book: Meta Muse Security & OpenClaw Exposure](https://emeraldbook.org/news/oct-0626-3/)
- [Meta Muse Training Defaults & Official Opt-Out Steps](https://medium.com/@kitan3409/how-to-opt-out-of-muse-training-and-manage-your-muse-data-official-steps-s0u7a-43e67c54e4c7)
- [MIT AI Risk Repository: Incident 1674 (Instinct)](https://airisk.mit.edu/ai-incidents/1674-instinct-ai-personal-assistant-reportedly-sent-email)
- [Instinct Privacy Policy (Dec 1, 2026)](https://instinct.com/privacy-policy)
- [Fo by Wajo Official Website](https://wajo.ai/)
- [Cue by Manus Identity Architecture & Account Coupling](https://agentmsgr.com/blog/cue-by-manus/)
- [Hark Pro Pricing & Terms Review](https://www.layer3labs.io/guides/hark-pro-pricing)
- [TechCrunch: Wabi 2.0 $1.25B Valuation](https://techcrunch.com/2026/10/29/wabi-the-ai-agent-that-builds-mini-apps-now-valued-at-1-25b-after-latest-round/)
- [Tab AI Launch Review & Outage Analysis](https://www.usecarly.com/blog/tab-ai-review/)
- [Thine MCP & Limitless Pendant Alternative Guide](https://www.thine.com/blog/limitless-pendant-alternative)
- [Mem0: OpenClaw vs Hermes Agent Memory Architecture](https://mem0.ai/library/integrations/openclaw-vs-hermes-agent-memory-comparison)
- [2026 AI Agent Real-World Token Cost Comparison](https://likeclaw.ai/blog/ai-agent-cost-comparison-2026/)
- [Palo Alto Networks: ClawHavoc Supply-Chain Poisoning](https://www.paloaltonetworks.com/blog/security-operations/clawhavoc-ai-agent-skills-poisoning/)
- [Trend Micro: OpenClaw Skills Distributing AMOS Stealer](https://www.trendmicro.com/en/research/26/b/openclaw-skills-used-to-distribute-atomic-macos-stealer.html)
- [Cloud Security Alliance: ClawJacked Local Hijack Note](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/03/CSA_research_note_clawjacked_websocket_local_agent_hijack_20260310-csa-styled-1.pdf)
- [Hermes Agent 5 Defense Modes Engineering Notes](https://gist.github.com/michaeloboyle/10461598db36066e4c366413d5416f83)
- [GitHub: ZeroClaw Official Repository](https://github.com/zeroclaw-labs/zeroclaw)
- [GitHub: PicoClaw Official Repository](https://github.com/sipeed/picoclaw)
- [GitHub: Nanobot Official Repository](https://github.com/HKUDS/nanobot)
- [GitHub: IronClaw Official Repository](https://github.com/nearai/ironclaw)
- [Simular Agent S4 Evolving Interfaces & OSWorld 2.0 Benchmarks](https://aixlist.com/hub/simular-agent-s4-evolving-interfaces)
- [Browser Use Cloud Pricing & Privacy Terms](https://spider.cloud/blog/best-browserbase-alternatives/)
- [Skyvern Credit Math & Replay Caching](https://hokai.io/hub/agents/skyvern)
- [Goose oi-kit Runtime Reference](https://goose-docs.ai/docs/oi-kit/reference/)
- [OpenClaw Official Security Hardening Guide (v2026.10.4)](https://clawdocs.org/security/hardening)

## Discussion

### No comments yet

## More from the blog

### Search

### Categories

- [Development](/category/development)(0)
- [Design](/category/design)(0)
- [Notes](/category/notes)(0)

### Tags

- [Web Development](/tag/webdev)
- [Opinion](/tag/opinion)
- [Tools](/tag/tools)
- [Creativity](/tag/creativity)

### Recent Posts

- [I Tested Seven AI Agents With One Shady Request: A Moral-Constraint Ranking](/posts/ai-agents-moral-constraint-ranking)December 23, 2026
- [Two Frontlines of 2026: 24+ Emerging Personal AI Agents & the Open-Source Ecosystem](/posts/2026-personal-ai-agents-deep-dive)December 19, 2026
- [深挖两大战场：全量 24+ 款新兴个人智能体与开源自托管生态解剖](/posts/2026-personal-ai-agents-deep-dive-zh)December 19, 2026
- [Six Personal AI Agents, Compared](/posts/six-ai-agents-compared)December 13, 2026
- [The Keep-Alive Timer That Didn't Survive a Reboot](/posts/oracle-keep-alive-timer-reboot-fix)December 9, 2026

### Archives

- [December 2026](/archives/2026/12)(5)
