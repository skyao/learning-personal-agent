来源：https://speakerdeck.com/x5gtrn/beyond-the-chatbot-the-rise-of-always-on-personal-ai-agents
取文：2026-12-06，下载 PDF 后以 pdftotext 抽取文本层

## Beyond the Chatbot

The rise of always-on personal AI agents

A technical field guide to 10 autonomous agent platforms

DECEMBER 2026

Always on

Autonomous

Outcome-first

Runs continuously, 24/7

Plans, decides, acts

Owns work to completion

## Evolution

From conversation to continuous execution
Broader capabilities, a new execution model
01

Conversational chatbot
Responds to each input in the moment

02

Tool-using assistant

Traditional chatbot

Input

Inference

Output

Combines search, calculation and code execution
One exchange at a time; no persistent state
03

Task-oriented agent
Breaks goals into multi-step actions

04

Proactive personal agent
Keeps context and acts without being asked

05

Always-on agent

Monitor

Plan

Act

Remember

Persistent autonomous agent
Stays on, monitoring, remembering and reporting

Report
Runs without a request, retaining state and context

## Architecture

What makes an agent always-on
10 building blocks across 3 deployment categories

Interaction channels

Orchestrator

Tool execution layer

Reasoning engine (LLM)

Browser and PC control

Permission and approval gate

Chat
Voice

Monitoring and run logs

Email

Long-term memory

External APIs and connectors

Scheduler / events

Runtime (cloud or local)

Slack / Teams
Mobile apps

Audit and data retention

Managed cloud

Local-first or hybrid

Self-hosted or open source

Runs continuously on the vendor's VM

Splits work between device and cloud

Operated on your own infrastructure

Categories overlap; some cloud products still reach local machines

## OpenAI Dots

OpenAI dots
A personal agent that keeps working
Dedicated Linux cloud PC
Work continues after your device powers off

Gmail, Slack, GitHub, Microsoft 365 and more

dots

Delegates to Codex / ChatGPT Work

ALWAYS-ON

10,000+ plugins

Hands coding and file processing to specialist agents

Included from ChatGPT Plus ($20/mo)
Available in Japan; 18+, not on Free or Go

10,000+

1

$20

Plugins

Cloud PC

Starting price

An always-on agent built into ChatGPT

Source: OpenAI, “Introducing dots” (checked Dec 4, 2026) [S01]

## OpenAI Dots

Persistent context, managed execution
Per-dot cloud VM, memory and approval gates

ChatGPT / Slack / Voice / SMS

TECHNICAL CAPABILITIES

Isolated runtime per dot
Persistent memory inherited from ChatGPT
Cloud Linux VM

dot runtime

Scheduled runs and event monitoring
Chrome / file system
Shell / persistent state

Long-term + ChatGPT memory

Remote MCP through plugins
Browser control and local PC access
Auto-review runs outside the runtime

Auto-review gate

Example: watch project updates → gather context from connected tools
→ draft a technical briefing → deliver before the meeting

Source: OpenAI, dots documentation (checked Dec 4, 2026) [S01]

Local PC (optional)

Strengths

Constraints

Plugin breadth, Codex handoff
Available in Japan

No public API, no self-hosting
Some sites blocked

## SpaceXSI Grok Bot

Grok Bot
An always-on AI teammate
Bots your team can share
Templates, parallel teams and a marketplace

One US micro VM per user
Browser, shell and /workspace shared by all Bots

Bot

Lives in Slack, Teams and meetings

TEAM OF AI AGENTS

Routines fire from Slack, GitHub, Sentry, PagerDuty

Bundled with X Premium ($30/mo)
1.0 GA in Nov 2026; X Plus ($8) excluded

2026.11

1

$30

1.0 GA

Shared micro VM

Starting price

SpaceXSI's (formerly xAI) agent for teams

Source: SpaceXSI, “Grok Bot overview” (checked Dec 4, 2026) [S02]

## SpaceXSI Grok Bot

Agent coordination and autonomous runs
Primary Bot, event-driven routines, shared VM

Shared micro VM (US)

Research worker

Primary Bot (tracks progress)
Implementation planner

Browser / shell / /workspace /
Vault (credentials)

Reviewer

ROUTINE TRIGGERS
Slack

GitHub

Linear

Sentry

PagerDuty

Email

Webhook

Security note

GUARDRAILS

All Bots share one computer; Bot isolation is not a security boundary

Auto Review approvals; background approvals expire in ~30 min
Vault separates credentials from the model

Example: parallel research → implementation plan → review

Source: SpaceXSI, Grok Bot docs (checked Dec 4, 2026) [S02]

Enterprise adds SSO, SCIM, DLP and audit logs

## Meta Muse

Meta Muse
A personal AI that reaches beyond chat
Initiates conversations
Turns goals into trackable plans and keeps working after the app closes

A Muse Secure VM per user
Dedicated Linux, browser, files and terminal

Muse

7 markets; Japan since Oct 23, 2026

PERSONAL AI AGENT

iOS / Android / Web / macOS / WhatsApp in some markets

Free tier; Power at $20/mo
Maximum is $100/mo; 18+, no Windows app

7

2026.10

$20

Markets

Japan launch

Starting price

Meta's personal AI agent

Source: Meta, “Introducing Muse” (checked Dec 4, 2026) [S03]

## Meta Muse

Proactive support across your digital life
Secure VM, Sentinel, editable memory

TECHNICAL CAPABILITIES

iOS / Android / Web / macOS / WhatsApp

Cloud-first execution on a persistent VM
Muse Secure VM

Sentinel

Sandboxing with systemd-nspawn
Editable, file-based memory

Browser / files / terminal

Approvals and egress control

MEMORY.md

by a separate agent

Browser automation and PC control on macOS
Triggered by calendar and email events
Confidential VM option
Third-party skills not supported

MEMORY.md (editable, selective forgetting)

Gmail / Calendar / GitHub / Notion and more

Example: plan a conference → research → book travel → organize contacts

Source: Meta, Muse documentation (checked Dec 4, 2026) [S03]

Strengths

Constraints

Broad distribution, transparent memory
Japan partner

7 markets only, no Windows app
AI training on by default

## Anthropic Claude Duet

Claude Duet
An AI partner for ongoing work
Starts the conversation
Delivers a morning brief across email and calendar

Dedicated cloud VM and browser
Keeps working after the app closes; no local execution

Duet

6,000+ connectors

PROACTIVE AGENT

Inherits Claude Marketplace skills and plugins

Included with Pro ($20/mo)
Research preview in US, India, Indonesia, Brazil and Japan

5

2026.11

6,000+

Preview markets

Japan access

Connectors

Anthropic's always-on agent

Source: Anthropic, “Claude Duet” product page (checked Dec 4, 2026) [S04]

## Anthropic Claude Duet

Context understanding with human oversight
Cloud-only execution, approval cards, two classifiers

Claude Duet app (iOS / Android / Web)

TECHNICAL CAPABILITIES

Cloud-only; no local files
Anthropic cloud VM

6,000+ connectors

Inherits Claude memory, skills and connections
Periodic app checks (interval polling)

Agent runtime / dedicated browser VM

Gmail / Calendar / Drive / Slack /
Stripe and more

MCP-based connectors
Fixed to Claude Opus 5.5
No multi-agent orchestration

Approval gate

No manual browser takeover

Shows action, destination, content and recipient before execution

CLASSIFIERS
auto-mode: validates intent outside the model
Outgoing classifier: blocks credentials, card numbers, government IDs

Strengths

Constraints

Clear approval design
6,000+ connectors, morning brief

Waitlist
Can miss urgent items

Example: update technical docs → prepare design review → draft follow-ups

Source: Anthropic, Claude Duet documentation (checked Dec 4, 2026) [S04]

## Google Gemini Tasks

Gemini Task
An agent inside the Google ecosystem
Formerly Gemini Spark (renamed Oct 2026)
Reached through the Chat / Task toggle in the Gemini app

Free in 190 countries
Free in Japan since Nov 17, 2026; EEA and UK excluded

Task

Gmail / Calendar / Drive / 60+ apps

TASKS IN GEMINI

Docs, Sheets, YouTube, Maps, Google Pay and more

15 concurrent tasks; AI Plus $4.99/mo
Free tier: one schedule per day, 10 active schedules

190

15

Free

Countries and regions

Concurrent tasks

Base price

Google's agent mode

Source: Google, Tasks in Gemini blog and help center (checked Dec 4, 2026) [S05]

## Google Gemini Tasks

Automation wired into Google services
Agent Compute Engine, Workspace, time and topic triggers

Gemini app (Android / iOS / Web / macOS)

TECHNICAL CAPABILITIES

Cloud-first, plus Mac PC control (US)
Agent Compute Engine

Workspace + 60 apps

Task threads and schedules persist
Task memory limited to AI Pro / Ultra

Per-account hardware-isolated VM /

Gmail / Calendar / Drive / Docs /

browser / code execution

Sheets / Slides

Permissions: once / per chat / always
Capped payments via Agent Payments Protocol
15 parallel tasks; remote data deletion

Time-based schedules

Gmail filters / topic monitoring

Custom MCP servers (US only) / SKILL.md import

Example: project email + Docs + calendar → a daily engineering briefing

Source: Google, Tasks in Gemini help center (checked Dec 4, 2026) [S05]

Public agent API undocumented

Strengths

Constraints

Free to start, Workspace context
Available in Japan

Experimental, regional memory limits
No Windows app

## Manus Cue

Manus Cue
Your own digital workspace
Own email, phone number, wallet and PC
The agent has its own identity

Agents split roles through conversation

Cue

iMessage / WhatsApp / Telegram / LINE / Slack

AGENT IDENTITY

Multi-agent group chats and handoffs

Web, macOS, Windows, iOS and Android

Invite-only early access (Japan supported)
Free with a code; Cue Plus is $20 (billing period not stated)

4

5

Invite

Owned resources

Messaging channels

Access model

Manus AI's personal agent

Source: Manus AI, “Introducing Manus 2.0” and Cue (checked Dec 4, 2026) [S06]

## Manus Cue

From task execution to a digital agency
Agent ID, hosted workspace, approvals and budget

Agent ID
Email address
Phone number (¥1,500 in Japan)

Hosted workspace
Browser / files / apps
Skills / routines

TECHNICAL CAPABILITIES

Cloud-hosted and always on
Agent-to-agent conversations and handoffs

Wallet

Condition monitoring triggers runs

Dedicated computer

Payments require approval
Agents exposed through Manus API v2

Approval boundary and wallet budget

Gmail / Notion / Slack / Trip.com

Cue-specific isolation and retention undisclosed
No self-hosting or local execution

Security implication
A separate messaging ID and payment ability widen the impact of impersonation, mistaken
payments and phishing

Example: competitor research → vendor outreach → tool evaluation → recurring progress reports

Source: Manus AI, Cue site and Manus API v2 (checked Dec 4, 2026) [S06]

Strengths

Constraints

Pioneering identity layer
Multi-agent, Japanese phone number

Invite-only, phone and payment gaps
Thin documentation

## Genspark Claw

Genspark Claw
An AI agency across cloud and local
Cloud mode

Messaging-first operation
Nine channels including WhatsApp, LINE, Slack, Teams and Telegram

A 24/7 Cloud Computer

A dedicated Genspark Cloud Computer
runs continuously, with a fixed IP,
remote desktop and custom-domain hosting.

Fixed IP, remote desktop, terminal and files

30+ skills and self-extension
Claw can create, test and install its own skills

Local mode
The desktop app on macOS (Apple Silicon)

Cloud Computer from $9.99/mo (promo)

or Windows (x64) operates local files,

75% off the regular $40; Japan launch Mar 13, 2026

apps, the screen and the browser.

Both modes run at once on the same account

Source: Genspark, Genspark Claw product page (checked Dec 4, 2026) [S07]

## Genspark Claw

Cloud autonomy or local access
Heartbeat, cron, long-term memory and skill creation

WhatsApp / LINE / Slack / Teams / Telegram and more

TECHNICAL CAPABILITIES

Hybrid execution (cloud or local)
Cloud Computer

Claw agent

24/7 / fixed IP
Browser and terminal

Long-term memory across channels
Switchable models and optimized skills
30+ skills; custom skills supported

Local desktop
Local files / apps / screen control

Email allowlists and DM pairing
SOC 2 Type II / ISO 27001:2022
Public API and MCP undocumented

Heartbeat (periodic checks)

cron (natural language or cron syntax)

Example: weekly research → local file processing → automated report

Source: Genspark, Genspark Claw help center (checked Dec 4, 2026) [S07]

Strengths

Constraints

Both modes at once, nine channels
Available in Japan

Local mode needs the PC on, credits
One Claw per person

## Z.AI AutoClaw

Z.ai AutoClaw
A consumer on-ramp to autonomous agents
One-click OpenClaw install
An installer that removes the technical setup

Windows 10+ / macOS / Linux

AutoClaw

iOS and Android; Kylin OS in China

GLM-5.3 / 5.4 + OpenAI-compatible models

LOCAL-FIRST AGENT

Also DeepSeek, Kimi, MiniMax and others

Free daily credits; Lite at $6/mo
From ¥29 in China; no Japanese UI

50+

3 OS

$6

Built-in skills

Desktop platforms

Starting price

Z.ai's (Zhipu AI) desktop agent

Source: Z.ai, AutoClaw site and docs (checked Dec 4, 2026) [S08]

## Z.AI AutoClaw

Local-first made easy
Local execution, Goal Mode, Agent Cluster, self-evolution

TECHNICAL CAPABILITIES

AutoClaw desktop app

Own implementation built on the OpenClaw kernel
Local execution

Only inference goes to the cloud

Local-first; cloud mode in China
50+ skills and a skill store

Files / browser / local tools

File processing stays on the device

Extended through MCP servers and connectors
Custom OpenAI-compatible models
Allow / Deny on delete and overwrite

Goal Mode

Agent Cluster

Hermes self-evolution

Approved learnings stored in MEMORY.md, AGENTS.md, SKILL.md and TOOLS.md

Example: inspect a local macOS project → research → weekly automated report

Source: Z.ai, AutoClaw documentation (checked Dec 4, 2026) [S08]

OS-level sandbox undocumented

Strengths

Constraints

Easy setup, model choice
50+ skills

PC must stay on; China-only cloud
No Japanese UI

## Openclaw

OpenClaw
An open-source personal agent platform
MIT license (formerly Clawdbot, Moltbot)
Renamed in Jan 2026; run by a non-profit foundation

Run the Gateway on your Mac, Windows, Linux or VPS

Claw

Kept alive by launchd, systemd or Windows Scheduled Task

33 chat channels

SELF-HOSTED GATEWAY

WhatsApp, Telegram, Slack, Discord, Teams, Signal, LINE

Model-agnostic; the software is free
You pay only for inference and hardware

33

MIT

$0

Chat channels

License

Software cost

OpenClaw Foundation

Source: OpenClaw site and GitHub (checked Dec 4, 2026) [S09]

## Openclaw

Control, extensibility and responsibility
Gateway, memory, sandbox and operations

Tools

Chat
WhatsApp

Browser / exec / files / MCP

Gateway

Agent

Slack

WebSocket /

Tool calls / exec

Discord

TypeScript, Node /

approvals /

session management

model switching

Telegram

Teams
Signal

OPERATIONS

Hosting
Secret management
Updates and patching

Sandbox (optional)
Docker / Podman / SSH
OpenShell

Monitoring and alerts
Backup
Security hardening
Sandbox off by default
Prompt injection unsolved

USER.md / MEMORY.md / daily notes + SQLite search

openclaw security audit

Example: watch GitHub → review technical updates → run scheduled jobs → notify Slack

Source: OpenClaw Docs, Gateway architecture and Security (checked Dec 4, 2026) [S09]

## Nous Research Hermes Agent

Hermes Agent
An agent that learns from experience
MIT license, model-agnostic
Runs on Hermes models or third-party models

MEMORY.md and self-written skills

Hermes

Reuses knowledge and procedures from finished work

20+ channels, 10 parallel subagents

LEARNING AGENT

Telegram, Slack, Teams, LINE, email, SMS and more

Self-hosted or Hermes Cloud
Tokyo region available; Portal from $20/mo

20+

10

MIT

Messaging channels

Parallel subagents

License

Nous Research

Source: Nous Research, Hermes Agent site (checked Dec 4, 2026) [S10]

## Nous Research Hermes Agent

Persistent memory and reusable skills
The learn loop: execute, evaluate, retain, skill, reuse

Execute

Evaluate

Retain

Create skill

Reuse

Memory

Skills

Execution backends

MEMORY.md (2,200 chars)

agentskills.io standard / /learn

Local / Docker / SSH / Daytona

USER.md (1,375 chars)

skill_manage / Skills Hub

Modal / Vercel Sandbox

SQLite FTS5 search

Why engineers like it

Constraints

Combines cron, webhooks, /loop and /goal
Accumulates operational knowledge
and improves workflows over time

Memory is deliberately small; capability depends on
tool-capable models; mobile is in beta

Source: Nous Research, Hermes Agent documentation (checked Dec 4, 2026) [S10]

## Matrix

Ten agents, ten capability profiles
Nine criteria, verified as of December 4, 2026
Product

Always-on

Proactive

Memory

Scheduled

Browser

Local

Integrations

Extensible

Self-host

dots

●

●

●

●

●

●

●

●

○

Grok Bot

●

●

●

●

●

◐

●

●

○

Meta Muse

●

●

●

●

●

◐

●

◐

○

Claude Duet

●

●

●

●

●

○

●

◐

○

Gemini Task

●

◐

●

●

●

?

●

●

○

Cue

●

●

●

●

●

?

●

●

○

Genspark Claw

●

●

●

●

●

◐

●

●

○

AutoClaw

●

◐

●

●

●

◐

●

●

○

OpenClaw

●

●

●

●

●

●

●

●

●

Hermes Agent

●

●

●

●

●

●

●

●

●

● Confirmed

◐ Partial or extra setup

Source: vendor documentation, S01–S10 (checked Dec 4, 2026)

○ Not supported

? Not documented

AutoClaw: no self-hosting

## Deployment

Where does the agent actually run?
A deployment spectrum and four trust domains

Cloud-only

Cloud-first with local reach

Hybrid

Local-first

Self-hosted

Duet
Cue

dots
Grok Bot
Muse / Gemini

Genspark Claw

AutoClaw

OpenClaw
Hermes Agent

Cloud and local

Device is the main runtime

on one account

Cloud is China-only

Runs entirely inside the vendor

You operate the Gateway

Cloud by default

cloud

Local as an add-on

TRUST BOUNDARY

User

Agent runtime

AI provider

External apps

Isolation differs within the same category. Bots on one Grok VM and agents behind one OpenClaw Gateway share a single trust domain.

Source: vendor documentation, S01–S10 (checked Dec 4, 2026)

## Security & TCO

Autonomy comes with security and operating costs
Six controls and five cost drivers to review before delegating
SECURITY CONTROLS

COST DRIVERS

Credential handling

Vault, OS keychain or .env

Subscription

Plans from $0 to $200/mo

Least privilege

Approval gates and tool allowlists

Credits

Consumed with execution volume

Untrusted input

Design for prompt injection

Inference API

Token price × call count

Data boundary

Sandboxing and network control

Hosting

VPS or an always-on machine

Audit

Run logs and action tracing

Maintenance

Updates, monitoring, incidents

Data retention

Opt out of model training

Cheaper plans shift weight to operations and monitoring

ENTRY PRICE / MONTH (USD)
dots

Grok Bot

Meta Muse

Claude Duet

Gemini Task

$20

$30

$20

$20

Free

Cue

Genspark Claw

AutoClaw

OpenClaw

Hermes Agent

$20

$9.99

$6

$0

$20

Source: vendor pricing pages, S01–S10 (checked Dec 4, 2026)

## Use Cases

Matching agents to engineering workflows
Nine practical scenarios and a requirement-based guide
USE CASES

DECISION GUIDE

Daily briefing

GitHub monitoring

Docs maintenance

dots / Duet

Claw / OpenClaw

Cue / Duet

Already using ChatGPT / Codex
Working in Slack / Teams

dots
Grok Bot

Competitor research

Dependency watch

Incident tracking

Google Workspace at the core

Gemini Task

Muse / Gemini

OpenClaw / Hermes

Grok / Cue

Want a proactive chief of staff

Duet / Muse

Prefer messaging-first use

Cue / Claw

Meeting prep

Personal knowledge

Local dev automation

Gemini / Duet

Hermes / Muse

AutoClaw / dots

Prioritize security and self-hosting
One-click local install

OpenClaw / Hermes
AutoClaw

Start with one repetitive task. Keep permissions minimal and widen them as you
review the logs.

PILOT CHECKLIST
Task frequency and time cost

Impact and recovery if it fails

Required permission scope

Human fallback

Source: vendor documentation and use cases, S01–S10 (checked Dec 4, 2026)

## Conclusion

The next interface is not a chat window — it is an agent
Six questions to settle before adopting an always-on agent
01

02

03

Always-on becomes the baseline

Memory becomes the differentiator

Isolation determines safety

Agents run on persistent VMs and runtimes, not sessions

What to remember, how to retrieve it and when to forget

VMs, sandboxes and shared runtimes differ sharply

04

05

06

Proactivity and permission design

Ecosystem and extensibility

Costs move to usage-based

How much runs automatically, and where humans approve

Connectors, skills, MCP and APIs define the reach

Add subscriptions, credits, inference and operations

Delegate one repetitive task first, then widen scope as you review permissions and logs
SOURCES
[S01] OpenAI dots
[S02] SpaceXSI Grok Bot
[S03] Meta Muse [S04] Anthropic Claude Duet
[S05] Google Tasks in Gemini

[S06] Manus Cue [S07] Genspark Claw
[S08] Z.ai AutoClaw
[S09] OpenClaw
[S10] Nous Research Hermes Agent

Verified December 4, 2026. Prices, availability and features may change. See the separate bibliography for full sources.
