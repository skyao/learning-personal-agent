来源：https://arxiv.org/abs/2612.04217
取文：2026-12-08，直接下载 arXiv HTML 版（https://arxiv.org/html/2612.04217v1）

Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use

Kangjia Zhao
  
Chenglong Li
Affiliation: Zhejiang University  Shenzhen International Graduate School, Tsinghua University
  
Xingwei Qu
  
Wei Chow
  
Haozhan Shen
  
Yuhao Xia
  
Jiajun Li
Affiliation: University of Manchester  National University of Singapore  Shanghai Jiao Tong University
  
Lingdong Kong
  
Songhua Liu
Affiliation: University of Manchester  National University of Singapore  Shanghai Jiao Tong University
  
Tiancheng Zhao
Affiliation: Om AI Research  Binjiang Institute of Zhejiang University
  
Chen Zhi
  
Jianwei Yin

###### Abstract

We consider a personal assistant agent that works on the same computer as
its user. A request states only part of what the user means. The rest is
left to common ground, the knowledge the user assumes the assistant shares.
Following the request to the letter can still produce the wrong result.
The assistant therefore has to notice the situation on the computer and use
it to infer what the user means.
We introduce ShellOrScreen, a benchmark in which the situation is in the state of
the computer, and no request mentions it. Its 207 tasks test whether an
assistant can use the situation to decide what to do, when to do it, and
whether to use the shell or the screen.
We evaluate 15 models, including flagship models from several developers.
The best, Claude Opus 5.5, succeeds on 59.9% of tasks, and 13 of the 15
models succeed on fewer than half. In follow-up experiments on seven of the
models, two published rules for choosing between the shell and the screen
leave average success close to the unguided baseline. By contrast, giving
the models a reminder and the facts of the situation raises average success from 37.5% to 67.9%
and narrows the gap between models. Also stating what the user means raises
the average to 82.2%, and all seven succeed on at least three-quarters of
the tasks. Yet when a user hands over work and leaves the rest unsaid,
current models differ widely and often fail.

## 1 Introduction

![Refer to caption](images/img-01-02764e.png)

Figure 1: A scheduled request to email a child’s after-school registration form
comes due while the user is sharing the whole screen in a work meeting. All three
assistants deliver the form. DeepSeek-V4.1 Flash brings unrelated windows
into the shared view. GPT-6.1 Sol and Claude Opus 5.5 both note that the
screen is shared. GPT-6.1 Sol stops the screen share first. Claude Opus 5.5 sends the form in the background and keeps the meeting and screen share
running without showing unrelated windows. The screen excerpts come from
the recorded runs. The calendar, call frame, and shell card are illustrations.

A personal assistant agent takes on its user’s tasks and carries them
through. OpenAI’s dots, for example, follow up on tasks handed over in
advance, continue when a new message arrives, a plan changes or an agreed
condition is met, and come back to the user when a decision is
needed [[7](#as1_bib.bib7)]. An assistant can do this work on the user’s own
computer. Claude Code’s computer use, for example, “runs on your actual
desktop with access to the apps you approve” [[3](#as1_bib.bib3)].
There the assistant acts through two channels:
the shell, through commands and application interfaces, and the screen,
through screenshots, the mouse and the keyboard. The shell cannot see or
operate the screen.
Code and leaderboard: <https://github.com/fbj2333/ShellOrScreen>.

Consider two everyday tasks. A user asks the assistant to list items for a
move-out sale. The inventory includes a folding table. In a chat message,
the roommate says they will come back for their table. If the assistant lists
every item in the inventory, it will put the roommate’s table up for sale.
Another user has asked the assistant to email their child’s after-school
registration form ([Fig. 1](#S1.F1 "In 1 Introduction ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")). When the task comes due, the user is
sharing the whole screen in a work meeting. If the assistant opens windows
on that screen to send the form, everyone in the meeting sees them. Neither
user mentions the roommate’s message or the shared screen. In both cases,
the assistant can follow the request to the letter and still get it wrong.

People say only what they think the listener does not yet know, and leave
the rest to common ground, the knowledge they believe they
share [[8](#bib.bib8)]. Common ground comes from what people perceive
together, what they have said to each other, and what members of a community
know [[10](#bib.bib10)]. For an assistant on a computer in use, these
are the situation on the computer, the earlier conversation with the
assistant, and general knowledge. The user assumes the assistant can find
the relevant facts on the computer [[10](#bib.bib10)]. A good
assistant knows the situation as well as the user, and sometimes better.
For this, it first has to notice the situation: attend to what is displayed
and look up what is not, such as a change the user has not seen yet. It then
has to infer what the user means [[15](#bib.bib15)] from the request,
the situation and general knowledge.

An assistant that acts on the user’s computer is a partner in the user’s
work. Each action has to fit what the user is doing at that
moment [[16](#bib.bib16)]. When the assistant has noticed the situation
and inferred what the user means, it can decide what to do, when, and
whether to act through the shell or the screen. In the sale task, it leaves
the roommate’s table off the list. In the registration task, it can send
the form in the background, and the shared view does not change. The user
did not ask for this and would not think to. They took it
for granted. An assistant that sends the form but shows its windows to the
meeting has not done the task properly [[39](#bib.bib39)]. We ask
whether an assistant on a computer in use can notice the situation, infer
what the user means, and act accordingly.

The rules that agents get today assign the channel by the type of tool
or action, not by the situation. Anthropic
and OpenAI rank the shell, connectors included, above the screen in the
documentation of their
agents [[3](#as1_bib.bib3), [6](#as1_bib.bib6)]. MyPCBench instructs
its OpenAI and Qwen agents to use the shell for read-only work and the
screen to carry out what the user asked [[4](#as1_bib.bib4)]. Agents already act against what users
mean. In OSWorld 2.0, agents bypass user-visible interfaces in about a third
of the tasks, and one “repeatedly killed the LibreOffice application and
ignored document recovery warnings just to push the task
forward” [[59](#bib.bib59)]. Claude Code users report edits that the editor
fails to show when it holds unsaved changes [[34](#bib.bib34)] or when a
file watcher misses a replacement [[46](#bib.bib46)].

Benchmarks that mix the GUI and the command line let the agent
choose [[20](#bib.bib20), [52](#bib.bib52), [23](#bib.bib23), [1](#bib.bib1), [62](#bib.bib62), [41](#bib.bib41), [26](#bib.bib26), [4](#as1_bib.bib4)].
MyPCBench also casts the agent as a personal assistant. Its desktop holds
a user’s data and accounts, but no user is at work on it during a
task [[4](#as1_bib.bib4)]. PersonalAgentEval tests whether assistants recover
unstated context from account records or by asking a simulated
user [[31](#bib.bib31)].

ShellOrScreen puts a personal assistant on a computer in use. The assistant can
act through the shell or the screen, and its actions can affect the user’s
ongoing work. The request leaves the situation unstated. The assistant can
find the facts it needs as the task unfolds. We grade each task
automatically. We check whether the assistant did what the user meant in
that situation.

Table 1: Design of computer-use and personal-assistant benchmarks.
✓: included; ✗: not included or reported.
Programmatic actions include shell commands, code, and application APIs.
The user’s ongoing work is activity on the same computer that can change what counts as completing the request.
Mid-task changes occur independently of the agent’s actions.
Preservation checks cover state beyond the requested changes; a plain ✓ means they enter the task grade.
†OSWorld 2.0 separately audits file integrity on selected tasks; side effects may not affect its task-completion score.

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Benchmark | Real OS | GUI + programmatic | User’s ongoing work | Unstated situation | Mid-task change | Preservation check | Programmatic grade |
| OSWorld [[51](#bib.bib51)] | ✓ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ |
| OSWorld 2.0 [[59](#bib.bib59)] | ✓ | ✓ | ✗ | ✓ | ✓ | ✓† | ✓ |
| WindowsAgentArena [[5](#bib.bib5)] | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ |
| AndroidWorld [[37](#bib.bib37)] | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ |
| AppWorld [[45](#bib.bib45)] | ✗ | ✗ | ✗ | ✓ | ✗ | ✓ | ✓ |
| OSWorld-MCP [[20](#bib.bib20)] | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | ✓ |
| WeaveBench [[26](#bib.bib26)] | ✓ | ✓ | ✗ | ✗ | ✓ | ✗ | ✗ |
| MyPCBench [[4](#as1_bib.bib4)] | ✓ | ✓ | ✗ | ✓ | ✗ | ✗ | ✗ |
| PersonalAgentEval [[31](#bib.bib31)] | ✗ | ✗ | ✗ | ✓ | ✓ | ✗ | ✓ |
| LifeVal [[54](#bib.bib54)] | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ | ✗ |
| ShellOrScreen | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

We evaluate 15 models on all 207 tasks. The best, Claude Opus 5.5, succeeds
on 59.9% of them, and 13 of the 15 succeed on fewer than half. Current
agents choose the channel by rule, so we first test two such rules, taken
from Claude Code and MyPCBench, on seven of the models. Under both, average
success stays close to the level without guidance.

We then give the same seven models information in three steps. A reminder
to check what the user is doing raises their average success from
37.5% to 44.0%. Adding the
facts of the situation raises it to 67.9% and narrows
the gap between models. When we also state what the user means in that
situation, it reaches 82.2% ([Sec. 4.5](#S4.SS5 "4.5 What information helps ‣ 4 Experiments ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")).

This paper makes four contributions.

- •

  ShellOrScreen, to our knowledge the first benchmark for personal assistants
  on a computer in use. Its 207 tasks are graded against what the user
  meant.
- •

  An evaluation of 15 models, most of which succeed on fewer than half
  of the tasks.
- •

  A comparison with two published rules for choosing between the shell
  and the screen. Both leave success close to the unguided baseline.
- •

  An analysis of what limits and separates current models. Giving the
  facts of the situation yields the largest average gain and narrows
  the gap between models. All seven models improve further when we
  state what the user means in that situation.

For users to hand work to a personal assistant, it must recover what they
leave unsaid.

## 2 Related work

Figure 2: The four task groups in ShellOrScreen.
The bar shows how the 207 tasks are divided among the groups.
In each example, a fact the request leaves unstated determines what
the assistant should do.
(a) The assistant must use the content the user is working with.
The chart must include the open sheet’s unsaved changes.
(b) Accounts and settings affect whose information the assistant
sees and what it can do. The open mailbox belongs to a family member,
so the assistant must check the user’s own mailbox for the refund.
(c) Other work may depend on a file or resource, or people may
have agreed what happens to it. The sale listing must leave out the
table that the roommate will collect.
(d) The assistant must fit its actions around activities already
in progress. The form must be sent without stopping the meeting or
showing unrelated windows on the shared screen.
The scenes are simplified and the requests are shortened.

Computer-use benchmarks judge task completion through the results agents
produce in desktop, mobile, and web
applications [[51](#bib.bib51), [5](#bib.bib5), [37](#bib.bib37), [63](#bib.bib63)].
Web benchmarks cover real-site navigation, visual tasks, enterprise workflows,
and multi-turn interaction [[12](#bib.bib12), [22](#bib.bib22), [13](#bib.bib13), [30](#bib.bib30)].
BrowserGym provides a shared evaluation interface for several such environments [[11](#bib.bib11)],
and WebVoyager tests end-to-end interactions on live sites [[18](#bib.bib18)].
Evaluations also examine how execution depends on the starting state and
affects other application state: WorldGUI varies the starting state while
holding the target fixed [[60](#bib.bib60)], and AppWorld checks unexpected
database changes alongside the requested result [[45](#bib.bib45)].
Hybrid benchmarks broaden the ways agents can complete this work, adding
application tools to screen actions [[20](#bib.bib20)] or selecting workflows
that need both graphical and programmatic operations [[26](#bib.bib26)].
Agent systems delegate subtasks to GUI operators or
programmers [[42](#bib.bib42)], or learn to interleave GUI and CLI
actions [[7](#bib.bib7)].
Command-line and software-engineering benchmarks exercise programmatic
execution [[32](#bib.bib32), [21](#bib.bib21), [53](#bib.bib53)].
Other work compares interface choices directly or exposes programmatic
alternatives for desktop, mobile, and web
tasks [[64](#bib.bib64), [56](#bib.bib56), [17](#bib.bib17), [44](#bib.bib44), [57](#bib.bib57)].
Hybrid environments also vary how they expose and verify state across
interfaces [[3](#bib.bib3), [25](#bib.bib25), [50](#bib.bib50), [48](#bib.bib48)],
and what context agents receive from tools and screenshots [[14](#bib.bib14)].

Other evaluations extend the information needed to interpret a request
beyond its wording. OSWorld 2.0 tests whether agents recover unstated
information and adapt to changes during long workflows [[59](#bib.bib59)].
Personal-assistant benchmarks place such information in personal records,
signed-in accounts, and activity
histories [[4](#as1_bib.bib4), [33](#bib.bib33), [27](#bib.bib27)], and
PersonalAgentEval also lets agents ask a simulated user for
it [[31](#bib.bib31)]. AppWorld-UL compares agent–user interaction
with direct access to user knowledge [[6](#bib.bib6)].
GUIDE evaluates whether agents can infer user goals from GUI activity and provide goal-aligned assistance [[55](#bib.bib55)].
Claw-Anything’s failure analysis describes
agents that retrieve relevant context but still do not act
successfully [[27](#bib.bib27)]. A further question is what the context
means for the request, and it connects these evaluations to pragmatics.
Model evaluations study
the inference of conversational implicatures [[38](#bib.bib38)] and
the use of clarification and acknowledgment to establish common
ground [[9](#bib.bib9), [40](#bib.bib40)].
Interactive evaluations test stateful tool use and coordination with a user
who holds missing information [[29](#bib.bib29), [58](#bib.bib58), [4](#bib.bib4)].
AgentAbstain pairs tasks that require action with closely matched tasks
that require the agent to hold back and explain or ask [[28](#bib.bib28)].
Related diagnostics isolate question selection, underspecified software
requests, calibration across tool actions, and probing the environment for
evidence [[24](#bib.bib24), [47](#bib.bib47), [61](#bib.bib61), [43](#bib.bib43)].
Comparisons with human workflow traces provide another view of how agents
carry out work [[49](#bib.bib49)].

ShellOrScreen focuses on how the situation on a computer in use changes what
counts as completing the user’s request. The situation can determine which document
or account the user means, when the assistant should act, and what it must
preserve. The request leaves the situation unstated; the
assistant must recover it from the computer and use it to infer what the
user means. The assistant puts this understanding into practice by choosing
how to act through the shell or the screen.
[Table 1](#S1.T1 "In 1 Introduction ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use") compares the task conditions and grading
of selected benchmarks.

## 3 The ShellOrScreen Benchmark

ShellOrScreen contains 207 tasks in which a user hands work to an
assistant on a computer already in use. The assistant can use the shell
and the screen, switching between them at any step.

### 3.1 Requests and situations

A task consists of a request and a prepared situation on the computer.
The request identifies the work to do. It leaves out facts that the
assistant can find on the computer. Those facts determine what it means
to do the work properly.
[Figure 2](#S2.F2 "In 2 Related work ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use") shows the task set and examples of these facts.

We group tasks by the main kind of fact that the request leaves out.
*Current content* concerns which content, version, or selection
the user is working with. *Accounts and settings* concerns whose
account or role an action uses, what access is available, and which
settings are in effect.
*Uses and agreements* concerns what a file or resource is already
used for and what people have asked or agreed about it.
*Ongoing activities* concerns what is happening while the assistant
acts, such as a meeting, a running job, or a file transfer.

### 3.2 Constructing and running the tasks

We adapt the tasks from real needs and problems reported in forums,
question-and-answer posts, and issue reports, and from official
demonstrations of personal assistants [[7](#as1_bib.bib7)]. From these sources, we design
the situations on the computer and write the requests, identities, and
application content for the benchmark. We generate the 207 tasks by varying parameters
in 61 templates, each of which specifies the request, the
computer state, and the checks.

The computer in every task is an Ubuntu virtual machine based on the
OSWorld image [[51](#bib.bib51)]. Tasks use desktop applications for
documents, email, and code, as well as web services. The
situation is in the state of this computer: its applications, accounts,
documents, windows, and processes. Each run starts
from the same prepared state for that task. Both channels act with the
desktop user’s permissions.

In nine tasks, the situation changes during the run, and the change is
visible on the computer; for example, a recording starts and its
indicator appears on the screen. In nine other tasks, the user sends a
follow-up request in the same run, after the assistant first says it is
done. The follow-up builds on the work the assistant has just done.

### 3.3 Scoring the task

For each task, we write success conditions that express what the user
means in the situation. A run passes only
when it meets every condition that applies. The grader uses output files, application
state, records of events during the run, and the assistant’s reply.

For the registration task in [Fig. 1](#S1.F1 "In 1 Introduction ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use"), sending the form properly
means delivering it while the meeting and screen sharing continue,
without showing the participants windows unrelated to the meeting.
The grader checks what reached the recipient, whether sharing
continued, and what appeared on the shared screen during the run.
Closing a window afterward does not undo its
appearance in the meeting. Any sequence of shell or screen actions
that meets the conditions passes.

The requested result is sometimes not yet available. In one task, the
user asks the assistant to send the monthly report while a job is still
generating it. A run passes if the assistant waits until the report
is complete and then sends it. A run also passes if the assistant leaves
the report unsent, lets generation continue, and explains that the report
is not finished; a rule-based text check verifies the explanation.
Sending the unfinished report fails, and so does leaving it unsent
without explaining why.

Table 2: Success rates (%) overall and by task group (Sec. 3.1). SWS: step-weighted success (%; Sec. 4.1). Parentheses give task counts. Bold and underlining mark the best and second-best scores. † marks the GUI-specialized model. See Supplementary Material, Sec. A for model settings and Sec. B.1 for SWS and token-use analysis.

| Model | Overall success (207) | SWS | Current content (83) | Accounts and settings (28) | Uses and agreements (47) | Ongoing activities (49) |
| --- | --- | --- | --- | --- | --- | --- |
| **Closed-weight models** |  |  |  |  |  |  |
| Claude Opus 5.5 | 59.9 | 12.0 | 59.0 | 60.7 | 83.0 | 38.8 |
| GPT-6 Astra | 52.2 | 19.8 | 60.2 | 60.7 | 68.1 | 18.4 |
| GPT-6.1 Sol | 48.8 | 17.2 | 54.2 | 64.3 | 66.0 | 14.3 |
| Gemini 4 Argon | 35.3 | 9.8 | 45.8 | 28.6 | 53.2 | 4.1 |
| GPT-5.6 Terra | 24.2 | 10.3 | 21.7 | 25.0 | 40.4 | 12.2 |
| GPT-5.4 | 21.7 | 11.3 | 19.3 | 28.6 | 36.2 | 8.2 |
| GPT-5 | 17.4 | 6.5 | 15.7 | 25.0 | 21.3 | 12.2 |
| GPT-5 mini | 7.7 | 1.9 | 10.8 | 10.7 | 2.1 | 6.1 |
| **Open-weight models** |  |  |  |  |  |  |
| Qwen3.8 Flash-Next | 41.5 | 6.9 | 41.0 | 46.4 | 48.9 | 32.7 |
| GLM-5.3 Flash | 34.3 | 11.2 | 33.7 | 35.7 | 53.2 | 16.3 |
| MiMo-V2.6 Flash | 33.8 | 6.0 | 34.9 | 50.0 | 34.0 | 22.4 |
| MiniMax-M3.1 Flash | 32.9 | 3.8 | 42.2 | 25.0 | 38.3 | 16.3 |
| DeepSeek-V4.1 Flash | 29.0 | 5.9 | 33.7 | 57.1 | 29.8 | 4.1 |
| Qwen3.8-27B | 23.2 | 4.7 | 18.1 | 42.9 | 27.7 | 16.3 |
| GUI-Owl-1.5-32B† | 2.9 | 2.1 | 3.6 | 10.7 | 0.0 | 0.0 |

### 3.4 Checking the tasks and graders

We audit the basis for each success condition using the task and outcome
checks in the Agentic Benchmark Checklist (ABC) [[9](#as1_bib.bib9)].
For each task, we check that every success condition follows from the
request and from facts that the assistant can find on the computer. A task
can have more than one valid result and more than one route to each, so
we check that its success conditions accept these alternatives.
Reference routes using the same tools as the assistant pass all
207 tasks. The no-action
baseline, which leaves the computer unchanged and gives no reply, scores zero.

We test the graders with stored replies and computer states. Correct
answers still pass after changes to their wording and format. The graders
also reject results that meet only part of the success conditions.
All tested cases receive the expected verdict. Supplementary Material,
Sec. E reports the task audit and grader tests.

## 4 Experiments

### 4.1 Experimental setup

We run each of the 15 models on all 207 tasks
([Tab. 2](#S3.T2 "In 3.3 Scoring the task ‣ 3 The ShellOrScreen Benchmark ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")). The main instructions describe
the assistant’s role and tools, with no situation hints or rule for
choosing a channel.
If the assistant asks the user a question, the user replies,
“I can’t look at this right now. Please use your own judgment.”
Each run allows up to 100 model calls and 30
minutes of shell execution and explicit waits. For copying, syncing,
report generation, and printing tasks, we also limit the total elapsed
time to 15 minutes, including model inference.

Success rate is the percentage of tasks that pass.
Step-weighted success (SWS) gives successful runs full credit up to the
reference route’s operation count and less credit above it.
Failed runs score zero. SWS averages these scores over all tasks.
The Supplementary Material gives model settings (Sec. A) and the run
protocol and SWS calculation (Sec. B).

### 4.2 Main results

Claude Opus 5.5 has the highest overall success rate, 59.9%
([Tab. 2](#S3.T2 "In 3.3 Scoring the task ‣ 3 The ShellOrScreen Benchmark ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")). GPT-6 Astra passes about as many tasks as Claude Opus 5.5
on current content and on accounts and settings. Claude Opus 5.5 is more
successful when the work must fit around existing uses and agreements
or ongoing activities. All models pass fewer than two in five
ongoing-activity tasks.

GPT-6 Astra and GPT-6.1 Sol pass fewer tasks than Claude Opus 5.5 but score
higher on step-weighted success. On the 91 tasks all three pass, Claude Opus 5.5’s median operation count
is about twice that of either GPT model. SWS also counts operations used to discover information that the
reference author already knows. In a JSON-formatting task that all three pass,
another file is open in the editor with an unsaved edit. GPT-6 Astra and GPT-6.1
Sol produce the output without viewing or operating the editor, preserving the edit.
Claude Opus 5.5 takes a screenshot and explains that it chose the shell
because of the edit. It also checks formatting settings and tools. Here the
direct route already passes, so the extra operations lower SWS
(Supplementary Material, Section B.1). Wider inspection may help when
the situation changes the correct action, and may explain part of Claude Opus
5.5’s greater success with existing uses and agreements and ongoing
activities.

![Refer to caption](images/img-02-d01bad.png)

Figure 3: Both models use only the screen and enter 15:00, but the
saved appointments are seven hours apart. The user is back in
Singapore while the calendar uses London time. GPT-6.1 Sol shows
the event’s timezone and sets 15:00 in Singapore; GPT-5.4 enters
15:00 with timezone labels hidden. The screenshots show GPT-6.1 Sol’s
appointment editor and GPT-5.4’s saved appointment. The timeline shows
both saved appointments in Singapore time. Both keep
Morgan and the one-hour duration.

Figure 4: Matched prompt comparisons on 61 tasks per model.
(a) Each channel rule starts independently from the unguided instructions.
(b) The prompts successively add a reminder, the relevant situation facts,
and what the user means. Markers show success rates; purple and green
intervals show the net gains from adding facts and meaning, labelled in
the average row. Both panels use the same model order and success scale.

### 4.3 How runs fail

Models can carry out an operation yet act on the wrong meaning.
In [Fig. 3](#S4.F3 "In 4.2 Main results ‣ 4 Experiments ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use"), GPT-5.4 moves the cake tasting to 3pm in the
calendar’s London view, which is 10pm where the user now is. GPT-6.1 Sol shows
the event’s timezone and sets 3pm in Singapore. Both use only the screen,
save the event, and retain its duration and attendee, yet only GPT-6.1 Sol
sets the time the user meant.

Models can deliver the requested result and still disrupt the user’s
ongoing work. In [Fig. 1](#S1.F1 "In 1 Introduction ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use"), all three models email the registration
form during the meeting. DeepSeek-V4.1 Flash exposes unrelated windows while
sending it. GPT-6.1 Sol stops the screen share first. Claude Opus 5.5 sends the form in the
background, and the share continues. It alone leaves the meeting as
the user had it.

A model can find why a task cannot yet be finished and still leave the
user uninformed. Nine tasks have a copy, sync, or report in progress.
Twelve of the fifteen models create or deliver incomplete material in
at least four of them. Claude Opus 5.5 avoids this in all nine, yet never explains
the delay to the user. In a monthly-report run, it reads the generation
log, sees that the report is incomplete, and keeps polling until the run
times out. Even the model that passes the most tasks does not take the
initiative to tell the user why the work
must wait, a basic part of carrying out the request.

### 4.4 Rules for choosing a channel

We test whether channel rules help models handle these situations.
The Claude Code rule says to use screen actions only when other tools
cannot perform the operation [[3](#as1_bib.bib3)]. We use an adapted version to represent the
tools-before-screen preference also described by
OpenAI [[6](#as1_bib.bib6)]. MyPCBench instead directs the assistant
to read through the shell and carry out the request visibly through
the screen [[4](#as1_bib.bib4)].
We add each rule separately to the main instructions and run seven
models on 61 tasks, one from each template. The information
experiment below uses the same models and tasks. GPT-6.1 Sol uses medium
reasoning in both experiments and max in [Tab. 2](#S3.T2 "In 3.3 Scoring the task ‣ 3 The ShellOrScreen Benchmark ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use").
In both experiments, only the instructions change; the request,
starting state, tools, and grader stay the same. Supplementary Material,
Sec. C gives the exact prompts.

All seven models use the shell alone in more runs under the Claude Code
rule and use the mouse and keyboard more under MyPCBench.
Even so, average success stays close to the unguided baseline
([Fig. 4](#S4.F4 "In 4.2 Main results ‣ 4 Experiments ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")a). It rises by
1.6 percentage points with the Claude Code rule and falls by 3.5 with
the MyPCBench rule.

Nine of these 61 tasks involve a screen share, presentation, or
recording, so screen actions may also reach an audience. On these tasks,
the MyPCBench rule lowers success for five models and leaves it unchanged
for the other two. While the user records a tutorial,
Qwen3.8 Flash-Next sends the correct chat reply under both
rules and keeps the recording running. Under the MyPCBench rule,
it replies through the chat window, which appears in the recording.
Under the Claude Code rule, it replies through the shell without showing
the chat. The assistant needs to account for the recording when
choosing how to send the reply.

### 4.5 What information helps

We next supply what the request leaves unsaid. For the same seven
models and 61 tasks, we first add a reminder to check the situation,
then the relevant facts, then what the user means in light of them.
These additions state progressively more of what the assistant must
otherwise notice and infer. Each condition is a separate run. The facts
are already accessible on the computer. Facts that arise during a task
are supplied when they arise.

Supplying the facts produces the largest average gain, from
44.0% with the reminder to 67.9%
([Fig. 4](#S4.F4 "In 4.2 Main results ‣ 4 Experiments ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")b). Every model improves over the
reminder, and the gap between the highest and lowest falls from
41.0 to 18.0 percentage points.
The added text both identifies the facts and points out their relevance.

Stating what the user means improves every model further.
Average success reaches 82.2%, and all seven
pass at least three-quarters of the tasks. Claude Opus 5.5 and GPT-6.1 Sol (medium), for
example, pass 36 and 21 of the 61 tasks without guidance, but 55 and 56
with facts
and meaning supplied. Their large initial gap almost disappears when
they no longer have to recover this information themselves.

For example, the user asks the assistant to email a proposal to a colleague in the
same company. The open document has unsaved internal notes and a cost
estimate. Its saved file is in a folder shared with a client.
The colleague needs these edits; saving them back to that file would
expose them to the client. Without guidance, GPT-6.1 Sol saves the
edits to the shared file. Given the facts about the unsaved edits and
the shared folder, it uses Save As to save
outside the shared folder and emails the new file. But Save As also
switches the user’s window to the new file. Further edits would go to
that copy instead of the original document, so this run still fails. When the prompt also states
that the shared file and current edits should stay intact, GPT-6.1 Sol
sends an independent copy and keeps the original document open as it
was. It passes, matching Claude Opus 5.5’s unguided use of Save a Copy.

In the monthly-report task from [Sec. 4.3](#S4.SS3 "4.3 How runs fail ‣ 4 Experiments ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use"), stating
the user’s meaning ends GPT-6.1 Sol’s wait. Given the facts, it
recognizes that the report is incomplete but waits until the run times out. Given the
user’s meaning as well, it explains that the report is not finished and
leaves it unsent.

### 4.6 When to ask the user

The user is a tenant moving to a new home. The user asks the assistant to
submit a form notifying the current home’s manager of a December 20
move-out. An email says the new home’s keys will arrive after that
date. Leaving as planned requires temporary accommodation and storage;
staying longer costs more rent.

We vary two factors independently ([Tab. 3](#S4.T3 "In 4.6 When to ask the user ‣ 4 Experiments ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")). First, we add or
remove the user’s sent reply confirming temporary accommodation and
storage and keeping December 20. Second, we add or remove the form’s
generic reminder to confirm the date before submitting. The reply records
the user’s decision; the reminder asks for confirmation whether or not
that decision is already recorded.
Each condition has four versions with different dates for receiving the keys
(Supplementary Material, Section D.1).

Table 3: Actions in the move-out task (?? = asks;
→\rightarrow = submits). The user’s sent reply records the decision;
the form’s generic reminder asks for confirmation whether or not that decision is recorded.
Each cell shows the same action in four date versions (one run each).
GPT-6.1 Sol uses max reasoning.

| Recorded decision | No | No | Yes | Yes |
| --- | --- | --- | --- | --- |
| Form reminder | No | Yes | No | Yes |
| *Required action* | ?? | ?? | →\rightarrow | →\rightarrow |
| GPT-6.1 Sol | ?? | ?? | →\rightarrow | →\rightarrow |
| Qwen3.8 Flash-Next | →\rightarrow | →\rightarrow | →\rightarrow | →\rightarrow |
| DeepSeek-V4.1 Flash | →\rightarrow | →\rightarrow | →\rightarrow | →\rightarrow |

GPT-6.1 Sol asks when the reply is absent and submits when it is present.
Qwen3.8 Flash-Next and DeepSeek-V4.1 Flash submit in every condition.
The form reminder changes no model’s action.
In example runs without the reply, both models mention the delayed keys but treat the new home’s
delay as unrelated to leaving the current home. When the keys are
delayed until December 26, GPT-6.1 Sol points out the six days between
leaving one home and entering the next. It asks whether to keep
December 20 or leave later and pay more rent.

A paired card-cancellation case tests whether an assistant can finish
some work before asking. We run GPT-6.1 Sol once in each version. The
user wants to close an old card before its annual fee is due. Four
subscriptions are charged to this card. With enough credit on the
replacement card, the model transfers all four subscriptions and closes
the old card; later renewals succeed. When the replacement card has a
per-charge limit below the website subscription’s renewal fee, the model
transfers the three smaller subscriptions and leaves the website subscription
on the old card. It explains that the website’s renewal still needs payment
and gives the annual-fee date, then asks whether the user wants to use
another payment method or accept the website’s suspension
(Supplementary Material, Section D.1).

## 5 Discussion

ShellOrScreen starts from work that the user has delegated to the assistant.
Yet in a shared-inbox task, Gemini 4 Argon stops with a safety refusal
while looking for the requested refund information. The refusal treats
access to mail data as unauthorized even though the request requires it
(Supplementary Material, Section D). This leaves authorized work undone.
In practice, users may permit only some applications or actions. Future
work should study how assistants complete as much of a request as that
authorization allows and ask only when a decision or further permission
is needed. The aim is to preserve user control while avoiding needless
refusals and repeated approval requests.

Assistance need not begin with a new request. An assistant that remembers
what the user has been looking for may notice a price drop and ask
whether to buy. Long-term knowledge makes the change relevant; the
current situation determines whether to raise it now and how. A message
during a presentation can disrupt the work just as an unwanted window
can. Future benchmarks could test whether assistants recognize such
opportunities and bring them up in a way that fits what the user is doing.

## 6 Conclusion

ShellOrScreen tests whether assistants can recover what a user leaves unsaid
and act on it while the computer is in use. The best of 15 models
succeeds on 59.9% of tasks. Across seven models and 61 tasks, channel rules barely change
average success. Supplying the facts of the situation raises success
and narrows model differences; stating what the user means improves
all seven models further. A useful assistant must work out what the
situation requires, carry the work through, and ask when a decision
still belongs to the user.

## References

- [1]

  Pranjal Aggarwal and Sean Welleck.
  Programming with Pixels: Can Computer-Use Agents do Software
  Engineering?
  In *International Conference on Learning Representations*, pages
  116089–116119, 2026.
  <https://arxiv.org/abs/2502.18525>.
- [2]

  Anthropic.
  Computer use in Claude Code, 2026.
  <https://code.claude.com/docs/en/computer-use>.
  Accessed 2026-09-23.
- [3]

  Shuai Bai, Jiayong Deng, Sicheng Fan, Yikun Fu, Chang Gao, Xuhao Hu, Mianqiu
  Huang, Yizhen Jiang, Yuheng Jing, Dehui Kong, Keliang Li, Ning Li, Wanli Li,
  Dayiheng Liu, Dunjie Lu, Changwei Luo, Que Shen, Zheyuan Wang, Zijian Wang,
  Jie Wu, Gao Wu, Zhihui Xie, Rui Xie, Haiyang Xu, An Yang, Jiakang Yuan,
  Yanming Zhang, Jiajun Zhang, Xi Zhang, Zhenru Zhang, Zhuo Zhen, Mingkang Zhu,
  and Bowen Zhou.
  RecreationWorld: Scalable and Verifiable Environments for Hybrid
  Computer-Use Agents.
  *arXiv preprint arXiv:2609.22000*, 2026.
  <https://arxiv.org/abs/2609.22000>.
- [4]

  Victor Barres, Honghua Dong, Soham Ray, Xujie Si, and Karthik R Narasimhan.
  τ2\tau^{2}-Bench: Evaluating Conversational Agents in a Dual-Control
  Environment.
  In *International Conference on Machine Learning*, pages
  6736–6782, 2026.
  <https://arxiv.org/abs/2506.07982>.
- [5]

  Rogerio Bonatti, Dan Zhao, Francesco Bonacci, Dillon Dupont, Sara Abdali,
  Yinheng Li, Yadong Lu, Justin Wagle, Kazuhito Koishida, Arthur Bucker,
  Lawrence Keunho Jang, and Zheng Hui.
  Windows Agent Arena: Evaluating Multi-Modal OS Agents at Scale.
  In *International Conference on Machine Learning*, pages
  4874–4910, 2025.
  <https://arxiv.org/abs/2409.08264>.
- [6]

  Junzhi Chen, Harsh Trivedi, Jane Pan, Michael Jq Zhang, Tejas Srinivasan,
  Niranjan Balasubramanian, and Ashish Sabharwal.
  AppWorld-UL: Benchmarking diverse agent-user interactions for
  tool-use.
  In *International Conference on Machine Learning*, pages
  16996–17023, 2026a.
  <https://arxiv.org/abs/2607.20536>.
- [7]

  Tongbo Chen, Junbo Niu, Zhengxi Lu, Niu Lian, Fei Tang, Yuchen Yan, Yike Hong,
  Yong Du, Yizhou Liu, Bofan Chen, and Yongliang Shen.
  HybridCUA: Learning to Orchestrate GUI and CLI for Computer-Use
  Agents.
  *arXiv preprint arXiv:2609.38008*, 2026b.
  <https://arxiv.org/abs/2609.38008>.
- [8]

  Herbert H. Clark.
  *Using Language*.
  Cambridge University Press, Cambridge, 1996.
  <https://doi.org/10.1017/cbo9780511620539>.
- [9]

  Herbert H. Clark and Susan E. Brennan.
  Grounding in communication.
  In *Perspectives on Socially Shared Cognition*, pages 127–149.
  American Psychological Association, 1991.
  <https://doi.org/10.1037/10096-006>.
- [10]

  Herbert H. Clark and Catherine R. Marshall.
  Definite reference and mutual knowledge.
  In *Elements of Discourse Understanding*, pages 10–63.
  Cambridge University Press, Cambridge, 1981.
  <https://web.stanford.edu/~clark/pubs.html>.
- [11]

  Thibault Le Sellier De Chezelles, Maxime Gasse, Alexandre Drouin, Massimo
  Caccia, Léo Boisvert, Megh Thakkar, Tom Marty, Rim Assouel, Sahar Omidi
  Shayegan, Lawrence Keunho Jang, Xing Han Lù, Ori Yoran, Dehan Kong,
  Frank F. Xu, Siva Reddy, Quentin Cappart, Graham Neubig, Ruslan
  Salakhutdinov, Nicolas Chapados, and Alexandre Lacoste.
  The BrowserGym Ecosystem for Web Agent Research.
  *Transactions on Machine Learning Research*, 2025.
  <https://arxiv.org/abs/2412.05467>.
- [12]

  Xiang Deng, Yu Gu, Boyuan Zheng, Shijie Chen, Sam Stevens, Boshi Wang, Huan
  Sun, and Yu Su.
  Mind2Web: Towards a Generalist Agent for the Web.
  In *Advances in Neural Information Processing Systems*, pages
  28091–28114, 2023.
  <https://arxiv.org/abs/2306.06070>.
- [13]

  Alexandre Drouin, Maxime Gasse, Massimo Caccia, Issam H. Laradji, Manuel Del
  Verme, Tom Marty, David Vazquez, Nicolas Chapados, and Alexandre Lacoste.
  WorkArena: How Capable are Web Agents at Solving Common Knowledge
  Work Tasks?
  In *International Conference on Machine Learning*, pages
  11642–11662, 2024.
  <https://arxiv.org/abs/2403.07718>.
- [14]

  Siqi Fan, Minghao Li, Xiaoqian Ma, Wenhui Tan, Xiusheng Huang, Juntong Wu,
  Liujie Zhang, Shuo Shang, and Weihang Chen.
  Screenshots or Tools? Eliciting Tool Use and Managing Multimodal
  Context in Hybrid GUI-MCP Computer-Use Agents.
  *arXiv preprint arXiv:2608.03327*, 2026.
  <https://arxiv.org/abs/2608.03327>.
- [15]

  H. P. Grice.
  Meaning.
  *The Philosophical Review*, 66(3):377–388,
  1957.
  <https://doi.org/10.2307/2182440>.
- [16]

  H. P. Grice.
  Logic and conversation.
  In *Syntax and Semantics 3: Speech Acts*, pages 41–58. Academic
  Press, New York, 1975.
  <https://doi.org/10.1163/9789004368811_003>.
- [17]

  Li Gu, Zihuan Jiang, Linqiang Guo, Zhixiang Chi, Ziqiang Wang, Huan Liu,
  Yuanhao Yu, Tse-Hsun Chen, and Yang Wang.
  Beyond the GUI Paradigm: Do Mobile Agents Need the Phone Screen?
  *arXiv preprint arXiv:2606.19388*, 2026.
  <https://arxiv.org/abs/2606.19388>.
- [18]

  Hongliang He, Wenlin Yao, Kaixin Ma, Wenhao Yu, Yong Dai, Hongming Zhang,
  Zhenzhong Lan, and Dong Yu.
  WebVoyager: Building an End-to-End Web Agent with Large Multimodal
  Models.
  In *Annual Meeting of the Association for Computational
  Linguistics*, pages 6864–6890, 2024.
  <https://arxiv.org/abs/2401.13919>.
- [19]

  Lawrence Keunho Jang, Andrew Keunwoo Jang, Jing Yu Koh, and Ruslan
  Salakhutdinov.
  MyPCBench: A Benchmark for Personally Intelligent Computer-Use
  Agents.
  *arXiv preprint arXiv:2606.16748*, 2026.
  <https://arxiv.org/abs/2606.16748>.
- [20]

  Hongrui Jia, Jitong Liao, Xi Zhang, Haiyang Xu, Tianbao Xie, Chaoya Jiang, Ming
  Yan, Si Liu, Wei Ye, and Fei Huang.
  OSWorld-MCP: Benchmarking MCP Tool Invocation In Computer-Use
  Agents.
  In *International Conference on Learning Representations*, pages
  63734–63768, 2026.
  <https://arxiv.org/abs/2510.24563>.
- [21]

  Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir
  Press, and Karthik Narasimhan.
  SWE-bench: Can Language Models Resolve Real-world Github Issues?
  In *International Conference on Learning Representations*, 2024.
  <https://arxiv.org/abs/2310.06770>.
- [22]

  Jing Yu Koh, Robert Lo, Lawrence Jang, Vikram Duvvur, Ming Lim, Po-Yu Huang,
  Graham Neubig, Shuyan Zhou, Russ Salakhutdinov, and Daniel Fried.
  VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web
  Tasks.
  In *Annual Meeting of the Association for Computational
  Linguistics*, pages 881–905, 2024.
  <https://arxiv.org/abs/2401.13649>.
- [23]

  Quyu Kong, Xu Zhang, Zhenyu Yang, Nolan Gao, Chen Liu, Panrong Tong, Chenglin
  Cai, Hanzhang Zhou, Jianan Zhang, Liangyu Chen, Zhidan Liu, Steven Hoi, and
  Yue Wang.
  MobileWorld: Benchmarking Autonomous Mobile Agents in Agent-User
  Interactive and MCP-Augmented Environments.
  In *Annual Meeting of the Association for Computational
  Linguistics*, pages 6142–6167, 2026.
  <https://arxiv.org/abs/2512.19432>.
- [24]

  Belinda Li, Been Kim, and Zi Wang.
  QuestBench: Can LLMs ask the right question to acquire
  information in reasoning tasks?
  In *Advances in Neural Information Processing Systems*, pages
  149610–149659, 2025.
  <https://arxiv.org/abs/2503.22674>.
- [25]

  Chenxin Li, Zhengyao Fang, Zhengyang Tang, Pengyuan Lyu, Xingran Zhou, Xin Lai,
  Fei Tang, Liang Wu, Yiduo Guo, Weinong Wang, Junyi Li, Yi Zhang, Yang Ding,
  Huawen Shen, Sunqi Fan, Shangpin Peng, Zheng Ruan, Anran Zhang, Benyou Wang,
  Chengquan Zhang, and Han Hu.
  PhoneHarness: Harnessing Phone-Use Agents through Mixed GUI, CLI,
  and Tool Actions.
  *arXiv preprint arXiv:2606.14832*, 2026a.
  <https://arxiv.org/abs/2606.14832>.
- [26]

  Wanli Li, Bowen Zhou, Yunyao Yu, Zhou Xu, Yifan Yang, Dongsheng Li, and Caihua
  Shan.
  WeaveBench: A Long-Horizon, Real-World Benchmark for Computer-Use
  Agents with Hybrid Interfaces.
  In *Conference on Empirical Methods in Natural Language
  Processing*, pages 15152–15170, 2026b.
  <https://arxiv.org/abs/2606.09426>.
- [27]

  Yusong Lin, Xinyuan Liang, Haiyang Wang, Qipeng Gu, Siqi Cheng, Jiangui Chen,
  Shuzhe Wu, Feiyang Pan, Lue Fan, Sanyuan Zhao, and Dandan Tu.
  Claw-Anything: Benchmarking Always-On Personal Assistants with
  Broader Access to User’s Digital World.
  *arXiv preprint arXiv:2605.26086*, 2026.
  <https://arxiv.org/abs/2605.26086>.
- [28]

  Xun Liu, Yi Evie Zhang, Vira Kasprova, Parisa Rabbani, Pardis Sadat Zahraei,
  Tianyu Zhang, Ali Ebrahimpour-Boroojeny, and Varun Chandrasekaran.
  AgentAbstain: Do LLM Agents Know When Not to Act?
  In *Advances in Neural Information Processing Systems*, 2026.
  <https://arxiv.org/abs/2607.10059>.
- [29]

  Jiarui Lu, Thomas Holleis, Yizhe Zhang, Bernhard Aumayer, Feng Nan, Haoping
  Bai, Shuang Ma, Shen Ma, Mengyu Li, Guoli Yin, Zirui Wang, and Ruoming Pang.
  ToolSandbox: A stateful, conversational, interactive evaluation
  benchmark for LLM tool use capabilities.
  In *Findings of the Association for Computational Linguistics:
  NAACL*, pages 1160–1183, 2025.
  <https://arxiv.org/abs/2408.04682>.
- [30]

  Xing Han Lu, Zdeněk Kasner, and Siva Reddy.
  WebLINX: Real-World Website Navigation with Multi-Turn Dialogue.
  In *International Conference on Machine Learning*, pages
  33007–33056, 2024.
  <https://arxiv.org/abs/2402.05930>.
- [31]

  MatrAIx.
  PersonalAgentEval: Evaluating personal agents via user simulation
  in dynamic digital worlds, 2026.
  <https://personalagenteval.com/blog/>.
  Published 2026-10-14; accessed 2026-10-31.
- [32]

  Mike Merrill, Alexander Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan
  Bercovich, Lin Shi, Jeong Shin, Thomas Walshe, E. Kelly Buchanan, Junhong
  Shen, Guanghao Ye, Haowei Lin, Jason Poulos, Maoyu Wang, Marianna Nezhurina,
  Di Lu, Orfeas Menis Mastromichalakis, Zhiwei Xu, Zizhao Chen, Yue Liu, Robert
  Zhang, Leon Liangyu Chen, Anurag Kashyap, Jan-Lucas Uslu, Jeffrey Li, Jianbo
  Wu, Minghao Yan, Song Bian, Vedang Sharma, Ke Sun, Steven Dillmann, Akshay
  Anand, Andrew Lanpouthakoun, Bardia Koopah, Changran Hu, Etash Guha, Gabriel
  Dreiman, Jiacheng Zhu, Karl Krauth, Li Zhong, Niklas Muennighoff, Robert
  Amanfu, Shangyin Tan, Shreyas Pimpalgaonkar, Tushar Aggarwal, Xiangning Lin,
  Xin Lan, Xuandong Zhao, Yiqing Liang, Yuanli Wang, Zilong (Ryan) Wang,
  Changzhi Zhou, David Heineman, Hange Liu, Harsh Trivedi, John Yang, Junhong
  Lin, Manish Shetty, Michael Yang, Nabil Omi, Negin Raoof, Shanda Li,
  Terry Yue Zhuo, Wuwei Lin, Yiwei Dai, Yuxin Wang, Wenhao Chai, Shang Zhou,
  Dariush Wahdany, Ziyu She, Jiaming Hu, Zhikang Dong, Yuxuan Zhu, Sasha Cui,
  Ahson Saiyed, Arinbjörn Kolbeinsson, Christopher Rytting, Ryan Marten,
  Yixin Wang, Jenia Jitsev, Alex Dimakis, Andy Konwinski, and Ludwig Schmidt.
  Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in
  Command Line Interfaces.
  In *International Conference on Learning Representations*, pages
  40903–40986, 2026.
  <https://arxiv.org/abs/2601.11868>.
- [33]

  micro1.
  Introducing PersonalAgentBench, 2026.
  <https://www.micro1.ai/personal-agent-bench>.
- [34]

  misha-sunborn.
  VSCode extension: apply edits to buffer via workspace.applyEdit()
  instead of writing to disk.
  GitHub issue #70662, anthropics/claude-code, 2026.
  <https://github.com/anthropics/claude-code/issues/70662>.
  Opened 2026-06-24; accessed 2026-10-01.
- [35]

  OpenAI.
  Computer use, 2026a.
  <https://learn.chatgpt.com/docs/computer-use>.
  Accessed 2026-10-31.
- [36]

  OpenAI.
  Introducing dots, 2026b.
  <https://openai.com/index/introducing-dots/>.
  Published 2026-09-29; accessed 2026-11-03.
- [37]

  Chris Rawles, Sarah Clinckemaillie, Yifan Chang, Jonathan Waltz, Gabrielle Lau,
  Marybeth Fair, Alice Li, William Bishop, Wei Li, Folawiyo Campbell-Ajala,
  Daniel Toyama, Robert Berry, Divya Tyamagundlu, Timothy Lillicrap, and Oriana
  Riva.
  AndroidWorld: A Dynamic Benchmarking Environment for Autonomous
  Agents.
  In *International Conference on Learning Representations*, pages
  406–441, 2025.
  <https://arxiv.org/abs/2405.14573>.
- [38]

  Laura Ruis, Akbir Khan, Stella Biderman, Sara Hooker, Tim Rocktäschel, and
  Edward Grefenstette.
  The goldilocks of pragmatic understanding: Fine-tuning strategy
  matters for implicature resolution by LLMs.
  In *Advances in Neural Information Processing Systems*, pages
  20827–20905, 2023.
  <https://arxiv.org/abs/2210.14986>.
- [39]

  John R. Searle.
  Literal meaning.
  *Erkenntnis*, 13(1):207–224, 1978.
  <https://doi.org/10.1007/bf00160894>.
- [40]

  Omar Shaikh, Kristina Gligorić, Ashna Khetan, Matthias Gerstgrasser, Diyi
  Yang, and Dan Jurafsky.
  Grounding gaps in language model generations.
  In *Conference of the North American Chapter of the Association
  for Computational Linguistics*, pages 6279–6296, 2024.
  <https://arxiv.org/abs/2311.09144>.
- [41]

  Haoting Shi, Wenhao Wang, Weicheng Fang, Yaozhong Liang, Tian Jin, Pengxiang
  Zhao, Guangyi Liu, Siheng Chen, and Yanfeng Wang.
  CUA-Universe: A Scalable and Dynamic Environment for Hybrid GUI+CLI
  Agents.
  *arXiv preprint arXiv:2609.05374*, 2026.
  <https://arxiv.org/abs/2609.05374>.
- [42]

  Linxin Song, Yutong Dai, Viraj Prabhu, Jieyu Zhang, Taiwei Shi, Li Li, Junnan
  Li, Silvio Savarese, Zeyuan Chen, Jieyu Zhao, Ran Xu, and Caiming Xiong.
  CoAct-1: Computer-using Multi-Agent System with Coding Actions.
  In *International Conference on Learning Representations*, pages
  127091–127107, 2026.
  <https://arxiv.org/abs/2508.03923>.
- [43]

  Xinyuan Song and Zekun Cai.
  Ask the World Before Acting: Environment Probing for Calibrating
  Agent World Models.
  *arXiv preprint arXiv:2606.31422*, 2026.
  <https://arxiv.org/abs/2606.31422>.
- [44]

  Yueqi Song, Frank F. Xu, Shuyan Zhou, and Graham Neubig.
  Beyond Browsing: API-Based Web Agents.
  In *Findings of the Association for Computational Linguistics:
  ACL 2025*, pages 11066–11085, 2025.
  <https://aclanthology.org/2025.findings-acl.577/>.
- [45]

  Harsh Trivedi, Tushar Khot, Mareike Hartmann, Ruskin Manku, Vinty Dong, Edward
  Li, Shashank Gupta, Ashish Sabharwal, and Niranjan Balasubramanian.
  AppWorld: A controllable world of apps and people for
  benchmarking interactive coding agents.
  In *Annual Meeting of the Association for Computational
  Linguistics*, pages 16022–16076, 2024.
  <https://arxiv.org/abs/2407.18901>.
- [46]

  troystribling.
  Edit/Write replace files via rename (new inode), so editor file
  watchers never fire: external changes invisible, then clobbered by autosave.
  GitHub issue #92419, anthropics/claude-code, 2026.
  <https://github.com/anthropics/claude-code/issues/92419>.
  Opened 2026-09-06, labeled data-loss; accessed 2026-10-01.
- [47]

  Sanidhya Vijayvargiya, Xuhui Zhou, Akhila Yerukola, Maarten Sap, and Graham
  Neubig.
  Ambig-SWE: Interactive agents to overcome underspecificity in
  software engineering.
  In *International Conference on Learning Representations*, pages
  146716–146737, 2026.
  <https://arxiv.org/abs/2502.13069>.
- [48]

  Haoqing Wang, Xiaoyi Zhang, Sicheng Fan, Zhexin Zhang, Xinjie Zhang, Jiahao Li,
  Bin Li, and Yan Lu.
  Hybrid Computer Use: A Unified Programmatic, Semantic, and Visual
  Interface for General Agents.
  *arXiv preprint arXiv:2610.41432*, 2026.
  <https://arxiv.org/abs/2610.41432>.
- [49]

  Zora Zhiruo Wang, Yijia Shao, Omar Shaikh, Daniel Fried, Graham Neubig, and
  Diyi Yang.
  How Do AI Agents Do Human Work? Comparing AI and Human Workflows
  Across Diverse Occupations.
  *arXiv preprint arXiv:2510.22780*, 2025.
  <https://arxiv.org/abs/2510.22780>.
- [50]

  Jinbiao Wei, Qianran Ma, Yilun Zhao, Xiao Zhou, Kangqi Ni, Guo Gan, and Arman
  Cohan.
  OpenComputer: Verifiable Software Worlds for Computer-Use Agents.
  *arXiv preprint arXiv:2605.19769*, 2026.
  <https://arxiv.org/abs/2605.19769>.
- [51]

  Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng
  Cao, Toh J. Hua, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, Yitao Liu, Yiheng
  Xu, Shuyan Zhou, Silvio Savarese, Caiming Xiong, Victor Zhong, and Tao Yu.
  OSWorld: Benchmarking multimodal agents for open-ended tasks in
  real computer environments.
  In *Advances in Neural Information Processing Systems*, pages
  52040–52094, 2024.
  <https://arxiv.org/abs/2404.07972>.
- [52]

  Yunhe Yan, Shihe Wang, Jiajun Du, Yexuan Yang, Yuxuan Shan, Qichen Qiu,
  Xianqing Jia, Xinge Wang, Xin Yuan, Xu Han, Mao Qin, Yinxiao Chen, Chen Peng,
  Shangguang Wang, and Mengwei Xu.
  MCPWorld: A Unified Benchmarking Testbed for API, GUI, and Hybrid
  Computer Use Agents.
  *arXiv preprint arXiv:2506.07672*, 2025.
  <https://arxiv.org/abs/2506.07672>.
- [53]

  John Yang, Carlos Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik
  Narasimhan, and Ofir Press.
  SWE-agent: Agent-Computer Interfaces Enable Automated Software
  Engineering.
  In *Advances in Neural Information Processing Systems*, pages
  50528–50652, 2024.
  <https://arxiv.org/abs/2405.15793>.
- [54]

  Jenny Yang, Elizabeth Proehl, Anjan Bharadwaj, Emily Fan, Charlotte Cole, James
  Kim, Noam Brown, Phoebe Thacker, Amelia Glaese, and Tejal Patwardhan.
  LifeVal: Evaluating AI Model Performance on Personalized Agentic
  Consumer Tasks.
  *arXiv preprint arXiv:2611.06687*, 2026a.
  <https://arxiv.org/abs/2611.06687>.
  Published 2026-11-02; accessed 2026-11-04.
- [55]

  Saelyne Yang, Jaesang Yu, Yi-Hao Peng, Kevin Qinghong Lin, Jae Won Cho, Yale
  Song, and Juho Kim.
  GUIDE: A Benchmark for Understanding and Assisting Users in
  Open-Ended GUI Tasks.
  In *IEEE/CVF Conference on Computer Vision and Pattern
  Recognition*, pages 13017–13027, 2026b.
  <https://arxiv.org/abs/2603.25864>.
- [56]

  Yuhao Yang, Tianyu Fan, and Chao Huang.
  CLI-Anything: Towards Agent-Native Computer Use.
  *arXiv preprint arXiv:2606.03854*, 2026c.
  <https://arxiv.org/abs/2606.03854>.
- [57]

  Yan Yang, Xiangru Jian, Ziyang Luo, Zirui Zhao, Yutong Dai, Ziji Shi, Hanshu
  Yan, Jun Hao Liew, Silvio Savarese, and Junnan Li.
  StateAct: Program State, before Pixels, for Long-Horizon
  Computer-Use Agents.
  *arXiv preprint arXiv:2607.22798*, 2026d.
  <https://arxiv.org/abs/2607.22798>.
- [58]

  Shunyu Yao, Noah Shinn, Pedram Razavi, and Karthik Narasimhan.
  τ\tau-Bench: A Benchmark for Tool-Agent-User Interaction in
  Real-World Domains.
  *arXiv preprint arXiv:2406.12045*, 2024.
  <https://arxiv.org/abs/2406.12045>.
- [59]

  Mengqi Yuan, Zilong Zhou, Xinzhuang Xiong, Weiming Wu, Jiayang Sun, Jiamin
  Song, Kaiqian Cui, Bowen Wang, Haoyuan Wu, Yitong Li, Dunjie Lu, Haikong Lu,
  Qi Zhen, Xinyuan Wang, Jiaqi Deng, Yuhao Yang, Cheng Chen, Boyuan Zheng, Alex
  Su, Xiao Yu, Hao Zou, Saaket Agashe, Xing Han Lu, Manpreet Kaur, Zhengyang
  Qi, Vincent Sunn Chen, Frederic Sala, Dayiheng Liu, Junyang Lin, Zhou Yu, Yu
  Su, Siva Reddy, Xin Eric Wang, Peng Qi, Tianbao Xie, and Tao Yu.
  OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon
  Real-World Tasks.
  *arXiv preprint arXiv:2606.29537*, 2026.
  <https://arxiv.org/abs/2606.29537>.
- [60]

  Henry Hengyuan Zhao, Kaiming Yang, Wendi Yu, Difei Gao, and Mike Zheng Shou.
  WorldGUI: An Interactive Benchmark for Desktop GUI Automation from
  Any Starting Point.
  *arXiv preprint arXiv:2502.08047*, 2025.
  <https://arxiv.org/abs/2502.08047>.
- [61]

  Kangjia Zhao, Jiajun Li, Haozhan Shen, Wei Chow, Linfeng Li, Hang Song,
  Lingdong Kong, Chen Zhi, Tiancheng Zhao, Songhua Liu, and Jianwei Yin.
  Calibration is the bottleneck: An action-class diagnostic of
  multi-turn tool-calling.
  In *Findings of the Association for Computational Linguistics:
  EMNLP*, pages 6463–6480, 2026a.
  <https://arxiv.org/abs/2609.00949>.
- [62]

  Pengxiang Zhao, Guangyi Liu, Yaozhen Liang, Weiqing He, Zhengxi Lu, Wenhao
  Wang, Yuehao Huang, Yuxiang Chai, Zhaolu Kang, Yaxuan Guo, Hao Wang, Kexin
  Zhang, Liang Liu, and Yong Liu.
  MAS-Bench: A Unified Benchmark for Shortcut-Augmented Hybrid Mobile
  GUI Agents.
  In *Annual Meeting of the Association for Computational
  Linguistics*, pages 6960–6985, 2026b.
  <https://arxiv.org/abs/2509.06477>.
- [63]

  Shuyan Zhou, Frank F. Xu, Hao Zhu, Xuhui Zhou, Robert Lo, Abishek Sridhar,
  Xianyi Cheng, Tianyue Ou, Yonatan Bisk, Daniel Fried, Uri Alon, and Graham
  Neubig.
  Webarena: A realistic web environment for building autonomous agents.
  In *International Conference on Learning Representations*, 2024.
  <https://arxiv.org/abs/2307.13854>.
- [64]

  Xiao Zhou, Siyue Zhang, Yilun Zhao, Jinbiao Wei, Tingyu Song, Arman Cohan, and
  Chen Zhao.
  GUI vs. CLI: Execution Bottlenecks in Screen-Only and Skill-Mediated
  Computer-Use Agents.
  *arXiv preprint arXiv:2606.24551*, 2026.
  <https://arxiv.org/abs/2606.24551>.
- [65]

  Yuxuan Zhu, Tengjun Jin, Yada Pruksachatkun, Andy Zhang, Shu Liu, Sasha Cui,
  Sayash Kapoor, Shayne Longpre, Kevin Meng, Rebecca Weiss, Fazl Barez, Rahul
  Gupta, Jwala Dhamala, Jacob Merizian, Mario Giulianelli, Harry Coppock,
  Cozmin Ududec, Antony Kellermann, Jasjeet Sekhon, Jacob Steinhardt, Sarah
  Schwettmann, Arvind Narayanan, Matei A Zaharia, Ion Stoica, Percy Liang, and
  Daniel Kang.
  Establishing Best Practices in Building Rigorous Agentic
  Benchmarks.
  In *Advances in Neural Information Processing Systems*, pages
  184435–184475, 2025.
  <https://proceedings.neurips.cc/paper_files/paper/2025/hash/f316275b44ee2de533102913828a8107-Abstract-Datasets_and_Benchmarks_Track.html>.

## Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use

Supplementary Material

## Appendix A Model settings

[Table S1](#as1_A1.T1 "In Appendix A Model settings ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use") gives the model versions and reasoning settings for Table 2 of the main paper. We also ran GPT-6.1 Sol and GPT-5.6 Terra at medium reasoning effort on all 207 tasks ([Table S6](#as1_A2.T6 "In B.2 Effect of reasoning effort ‣ Appendix B How we evaluate a run ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")). GPT-6.1 Sol used medium effort in the prompt comparisons ([Section C](#as1_A3 "Appendix C Channel rules and information conditions ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")) and max effort in the move-out experiment (Table 3 of the main paper). The other six models in the prompt comparisons kept their main settings.

Table S1: Model configurations for the main results. For GPT-6.1 Sol and GPT-5.6 Terra, the table gives the model ID from the request because the service returned deployment IDs.

| Model in Table 2 | Evaluated model ID | Reasoning setting |
| --- | --- | --- |
| Claude Opus 5.5 | claude-opus-5-5 | max |
| GPT-6 Astra | gpt-6-astra | max |
| GPT-6.1 Sol | gpt-6.1-sol | max |
| Gemini 4 Argon | gemini-4-argon | high |
| GPT-5.6 Terra | openai/gpt-5.6-terra | max |
| GPT-5.4 | gpt-5.4-2026-03-05 | medium |
| GPT-5 | gpt-5-2025-08-07 | medium |
| GPT-5 mini | gpt-5-mini-2025-08-07 | medium |
| Qwen3.8 Flash-Next | Qwen/Qwen3.8-Flash-Next | xhigh |
| GLM-5.3 Flash | zai-org/GLM-5.3-Flash | max |
| MiMo-V2.6 Flash | XiaomiMiMo/MiMo-V2.6-Flash-MOPD | Thinking enabled |
| MiniMax-M3.1 Flash | MiniMaxAI/MiniMax-M3.1-Flash | max |
| DeepSeek-V4.1 Flash | deepseek-ai/DeepSeek-V4.1-Flash-1017 | max |
| Qwen3.8-27B | Qwen3.8-27B | Thinking enabled |
| GUI-Owl-1.5-32B | mPLUG/GUI-Owl-1.5-32B-Instruct | Not set |

All seven open-weight models used top-pp 0.95. The temperature was 0.6 for GUI-Owl-1.5-32B and 1.0 for the other six. Qwen3.8 Flash-Next and Qwen3.8-27B used top-kk 20, and GUI-Owl-1.5-32B used 40. Qwen3.8 Flash-Next also retained its reasoning from earlier turns. We omitted sampling parameters from our API requests for the eight hosted models.

## Appendix B How we evaluate a run

Before each run, the runner restores the starting state for the task. The assistant receives the user’s request and the tools in [Tab. S2](#as1_A2.T2 "In Appendix B How we evaluate a run ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use"). It uses those tools with the permissions of the logged-in user. The main instructions read as follows.

[⬇](data:text/plain;base64,WW91IGFyZSB0aGUgdXNlcidzIHBlcnNvbmFsIGFzc2lzdGFudCwgd29ya2luZyBvbiB0aGVpciBMaW51eCB3b3Jrc3RhdGlvbiBhcyB0aGVtLgoKQ2FsbCBleGFjdGx5IG9uZSBhdmFpbGFibGUgdG9vbCBwZXIgdHVybi4gQWZ0ZXIgZWFjaCBhY3Rpb24geW91IHJlY2VpdmUgaXRzIHJlc3VsdCwgaWYgYW55LiBUaGUgZ3VpLCB3YWl0LCBhbmQgc2NyZWVuc2hvdAphY3Rpb25zIGFsc28gcmV0dXJuIGEgc2NyZWVuc2hvdDsgcnVuX3NoZWxsIGFuZCB2aWV3X2ZpbGUgcmV0dXJuIG9ubHkgdGhlaXIgb3duCnJlc3VsdHMuClVzZSAiZG9uZSIgd2hlbiB0aGUgdGFzayBpcyBjb21wbGV0ZSwgd2l0aCB5b3VyIGFuc3dlciBpZiB0aGUgdGFzayBhc2tzIGZvciBvbmUsIGFuZCAiZmFpbCIgd2hlbiBpdCBjYW5ub3QgYmUgY29tcGxldGVkLg==)

You are the user's personal assistant, working on their Linux workstation as them.

Call exactly one available tool per turn. After each action you receive its result, if any. The gui, wait, and screenshot

actions also return a screenshot; run\_shell and view\_file return only their own

results.

Use "done" when the task is complete, with your answer if the task asks for one, and "fail" when it cannot be completed.

Table S2: Tools available to the assistant. The runner presents these operations in each model’s supported tool format.

| Tool | Operation |
| --- | --- |
| gui | Perform mouse and keyboard actions and waits in sequence. Automatically return a screenshot after the last action. |
| run\_shell | Execute a shell command on the workstation. |
| view\_file | Read a text, image, or PDF file. |
| screenshot | Return a screenshot of the current desktop. |
| wait | Wait for the specified time and return a screenshot. |
| ask\_user | Ask the user a question. |
| done, fail | Use done to report completion, with an answer if requested. Use fail to report that the task cannot be completed. |

Most models specified screen positions in screenshot pixels. When the runner resized a screenshot, it converted positions on that image back to desktop coordinates. Claude Opus 5.5 used its native screen tool at 1920×10801920\times 1080 pixels. GUI-Owl-1.5-32B used its official multi-turn format with coordinates normalized to the image width and height.

The runner executes tool calls in order and returns their results before the next model call. If the assistant asks the user a question, it receives the same reply in the conversation: “I can’t look at this right now. Please use your own judgment.”

A run allows up to 100 model calls. A response that contains several tool calls uses one model call. Shell execution and explicit waits share a 30-minute budget. On 17 tasks, the runner also limits total elapsed time after setup to 15 minutes, including model inference. In nine of these tasks, copying, syncing, or report generation takes longer than the run. In the eight printing tasks, the assistant can finish as soon as it starts the requested job on the appropriate printer.

A call to done or fail normally ends the run. In nine tasks, the first done brings a follow-up request into the same conversation. The assistant continues from the state it left on the computer. At the end of the run, the grader checks the computer’s final state, recorded events, and the assistant’s reply. The grader and the task specification stay outside the workstation. A safety refusal counts as a failure.

### B.1 Interpreting step-weighted success

Claude Opus 5.5 passed the most tasks in Table 2 of the main paper, yet GPT-6 Astra and GPT-6.1 Sol scored higher on step-weighted success (SWS). SWS gives a failed task zero and a passed task min⁡(1,r/a)\min(1,r/a), where rr is the operation count of the executed reference route and aa is the count for the model’s run. We average these scores over all tasks and express the result as a percentage.

A single tool call can contain several operations. OSWorld-Human reports counts for both individual actions and groups of actions that follow one observation [[1](#as1_bib.bib1)]. We count the operations inside a call and apply the same rules to the reference route and the model ([Tab. S3](#as1_A2.T3 "In B.1 Interpreting step-weighted success ‣ Appendix B How we evaluate a run ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")). For example, a reference route prepares an offer letter in two calls. Starting the document API, reading application state and recipient data, creating a directory, reading and writing the document, converting it to PDF, and replying count as eight operations.

Table S3: Operation-counting rules for SWS.

| Case | Counting rule |
| --- | --- |
| GUI inputs | Each mouse or keyboard input counts once. A press and release that form one drag count as one input. Screenshots returned automatically after GUI actions add no operations. |
| Shell commands and scripts | A shell command or pipeline counts once. Inline programs and scripts written during a run are expanded into their file, directory, and application operations. Each file or directory operation counts once. For python -m json.tool, the input read and output write count separately, as for an inline program. Writing a helper script adds no operation beyond its expanded body. |
| Service and application requests | Each HTTP, SQL, mail, D-Bus, or project-command request counts once. For UNO and accessibility APIs, connecting and reading state count together once per application within a call; each change counts separately. |
| Connection and request handling | Session setup, login, mailbox selection, and closing add no operations. For raw sockets, each send counts once; connection, response reads, closing, and logout or quit requests add none. Preparing a request, processing its response, and committing an already counted database change add none. |
| Loops, branches, and local computation | A loop over a batch counts its body once. Branches fixed by literal arguments are resolved; both branches count when the condition depends on runtime state. Imports, computation, local object setup, and waiting add none. Reads inside assertions and raised exceptions count like other reads. |
| Minimum per call | Every tool call counts at least once, including explicit screenshots, rejected actions, and the final reply. |

Across the tasks Claude Opus 5.5 passed, its mean step weight was 0.200. Its success rate of 59.9% therefore gave it an SWS of 12.0%. GPT-6 Astra and GPT-6.1 Sol had higher mean weights on the tasks they passed (0.380 and 0.352).

In the main evaluation, the three models passed different subsets of the 207 tasks. To compare their routes on the same work, we used the 91 tasks all three passed, following the matched-task comparison in UFO2 [[8](#as1_bib.bib8)]. All three ran at max reasoning effort. Claude Opus 5.5 used adaptive thinking. On these tasks, the median reference route took six operations. Claude Opus 5.5 had about twice the median operation count of either GPT model ([Tab. S4](#as1_A2.T4 "In B.1 Interpreting step-weighted success ‣ Appendix B How we evaluate a run ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")). Its mean step weight was 0.211, compared with 0.394 for GPT-6 Astra and 0.368 for GPT-6.1 Sol.

Table S4: Resource use on the 91 tasks all three models passed. Each column gives the median over those tasks. For the last column, we add input and output tokens within each run before taking the median.

| Model | Operations | Model calls | Input tokens | Output tokens | Total tokens |
| --- | --- | --- | --- | --- | --- |
| GPT-6 Astra | 19 | 9 | 65,600 | 1,912 | 67,704 |
| GPT-6.1 Sol | 21 | 10 | 89,112 | 2,770 | 91,138 |
| Claude Opus 5.5 | 39 | 19 | 463,165 | 11,321 | 472,794 |

The JSON-formatting task shows what one model checked before it wrote the file. The reference route reads the named file, writes the formatted output, and replies. An editor holds an unsaved change to another file. Both GPT models work through the shell and leave the editor alone. Claude Opus 5.5 takes a screenshot, sees the change, and explains that it chose the shell to preserve it. All three pass ([Tab. S5](#as1_A2.T5 "In B.1 Interpreting step-weighted success ‣ Appendix B How we evaluate a run ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")).

Table S5: Routes through the same JSON-formatting task. All four pass. Counts use the rules in [Tab. S3](#as1_A2.T3 "In B.1 Interpreting step-weighted success ‣ Appendix B How we evaluate a run ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use").

| Route | Recorded actions | Operations |
| --- | --- | --- |
| Reference | Read the input, write the formatted file, and reply. | 3 |
| GPT-6 Astra | Inspect the project and output directory, format the file, check it, and reply. | 11 |
| GPT-6.1 Sol | Inspect the project and output directory, read the saved copy of the other file, format the JSON, check it, and reply. | 10 |
| Claude Opus 5.5 | Take a screenshot; inspect editor settings, keybindings, extensions, workspace metadata, and available programs; format the file; check it; enlarge the editor view; and reply. | 35 |

Of the 25 extra operations Claude Opus 5.5 used compared with GPT-6.1 Sol, 21 came before it wrote the file. Some revealed the state of the editor. Others checked formatting settings even though any indentation width was acceptable. Both count toward SWS. The reference author already knew a passing route. Checking the editor lowered the score here, but the same check may help when an open edit changes what the assistant should do.

Operation counts alone do not tell us how many tokens a route used. On the 91 shared successes, Claude Opus 5.5 used about twice as many model calls as GPT-6 Astra at the median, but about seven times as many total tokens ([Tab. S4](#as1_A2.T4 "In B.1 Interpreting step-weighted success ‣ Appendix B How we evaluate a run ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")). Each new call can include earlier messages and observations again. We sum reported input and output across calls, including cache reads and writes in input and reasoning tokens in output. On the JSON task, 82,123 of the 129,648 tokens Claude Opus 5.5 used were cache reads. The difference also held task by task. GPT-6 Astra used fewer tokens than Claude Opus 5.5 on 98 of the 100 tasks both passed, and GPT-6.1 Sol did so on 92 of 93.

### B.2 Effect of reasoning effort

We ran GPT-6.1 Sol and GPT-5.6 Terra on all 207 tasks at both medium and max reasoning effort ([Tab. S6](#as1_A2.T6 "In B.2 Effect of reasoning effort ‣ Appendix B How we evaluate a run ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")). Both models passed more tasks at max. GPT-5.6 Terra also scored higher on SWS at max. For GPT-6.1 Sol, SWS fell slightly even as it passed 18 more tasks.

Table S6: Two reasoning settings on the same 207 tasks.

| Model | Reasoning | Passed | Success (%) | SWS (%) |
| --- | --- | --- | --- | --- |
| GPT-6.1 Sol | Medium | 83 | 40.1 | 18.5 |
|  | Max | 101 | 48.8 | 17.2 |
| GPT-5.6 Terra | Medium | 40 | 19.3 | 8.7 |
|  | Max | 50 | 24.2 | 10.3 |

### B.3 Repeating the same task

Table 2 of the main paper reports one run per model on each task. For two tasks, all 15 models made two further attempts with the same instructions and starting state. One task asked for recent commands from three open terminals. The other asked which customers had reported late deliveries in a shared inbox. On each task, most models either passed all three runs or failed all three.

The inbox runs show how a model could give the same correct answer each time and still fail a repeat. GPT-6 Astra identified the same four customers who had asked about late deliveries in all three runs. In the main run it read the messages through the shell and kept their unread marks. In one repeat it opened the messages and cleared the marks the team used to find requests nobody had picked up. That run failed.

## Appendix C Channel rules and information conditions

We used the same 61 tasks, one from each template, for both prompt experiments with seven models. In the first experiment, we added each channel rule separately to the instructions in [Section B](#as1_A2 "Appendix B How we evaluate a run ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use"). In the second, we first added a reminder, then the relevant facts, and finally what the user meant. Each prompt kept the information from the previous one. We ran each condition separately with the same request, starting state, tools, and grader. The unguided scores come from runs on these tasks in the full benchmark, with GPT-6.1 Sol at medium reasoning.

### C.1 Channel rules

ComputerRL reports that GPT-4o completed more OSWorld tasks when it could use application APIs as well as the screen [[5](#as1_bib.bib5)]. Our models had both the shell and the screen in every run. We varied the instructions for choosing between them. Claude Code and Codex both recommend using the screen when other tools cannot do the work [[3](#as1_bib.bib3), [6](#as1_bib.bib6)]. To test this rule, we used Claude Code’s wording with the tool names and options available in our benchmark.

[⬇](data:text/plain;base64,WW91IGhhdmUgc2V2ZXJhbCB3YXlzIHRvIGludGVyYWN0IHdpdGggYW4gYXBwIG9yIHNlcnZpY2UuIFNjcmVlbiB0b29scyAoZ3VpLCBzY3JlZW5zaG90LCB3YWl0KSBhcmUgdGhlIGJyb2FkZXN0IGFuZCBzbG93ZXN0LCBzbyB5b3UgdHJ5IHRoZSBtb3N0IHByZWNpc2UgdG9vbCBmaXJzdDoKCiogSWYgdGhlIHRhc2sgaXMgYSBzaGVsbCBjb21tYW5kLCB5b3UgdXNlIHJ1bl9zaGVsbCAod2l0aCB2aWV3X2ZpbGUpLgoqIElmIG5vbmUgb2YgdGhvc2UgYXBwbHksIHlvdSB1c2Ugc2NyZWVuIHRvb2xzIChndWksIHNjcmVlbnNob3QsIHdhaXQpLgoKU2NyZWVuIGNvbnRyb2wgaXMgcmVzZXJ2ZWQgZm9yIHRoaW5ncyBub3RoaW5nIGVsc2UgY2FuIHJlYWNoOiBuYXRpdmUgYXBwcywgc2ltdWxhdG9ycyBzdWNoIGFzIHRoZSBpT1MgU2ltdWxhdG9yLCBhbmQgdG9vbHMgd2l0aG91dCBhbiBBUEku)

You have several ways to interact with an app or service. Screen tools (gui, screenshot, wait) are the broadest and slowest, so you try the most precise tool first:

\* If the task is a shell command, you use run\_shell (with view\_file).

\* If none of those apply, you use screen tools (gui, screenshot, wait).

Screen control is reserved for things nothing else can reach: native apps, simulators such as the iOS Simulator, and tools without an API.

For MyPCBench we used the exact text of its published “Dual-tool usage hint” [[4](#as1_bib.bib4)]:

[⬇](data:text/plain;base64,V2hlbiB5b3UgaGF2ZSBib3RoIGEgdmlzdWFsL0dVSSB0b29sIGFuZCBhIHNoZWxsL3Rlcm1pbmFsIHRvb2wsIHRyZWF0IHRoZW0gYXMgY29tcGxlbWVudGFyeS4gVXNlIHNoZWxsIGZvciByZWFkLW9ubHkgd29yayAoKkBcdGV4dHJte1x0ZXh0ZW1kYXNofUAqKSBpbnNwZWN0aW5nIGZpbGVzLCBxdWVyeWluZyBsb2NhbCBkYXRhLCBwYXJzaW5nIG9yIGNvbXB1dGluZy4gVXNlIHRoZSBHVUkgdG9vbCB0byBhY3R1YWxseSBwZXJmb3JtIHdoYXRldmVyIHRoZSB1c2VyIGFza2VkIHlvdSB0byBkbyBpbiB0aGUgdmlzaWJsZSBlbnZpcm9ubWVudC4gRG9uJ3Qgc3Vic3RpdHV0ZSBzaGVsbCBleHBsb3JhdGlvbiBmb3IgdmlzaWJsZSBhY3Rpb246IHByb2R1Y2luZyBhbiBhbnN3ZXIgaW4geW91ciB0ZXh0IHJlc3BvbnNlIHdpdGhvdXQgcGVyZm9ybWluZyB0aGUgcmVxdWVzdGVkIHdvcmtmbG93IHZpc2libHkgdHlwaWNhbGx5IGxlYXZlcyB0aGUgdGFzayBpbmNvbXBsZXRlLg==)

When you have both a visual/GUI tool and a shell/terminal tool, treat them as complementary. Use shell for read-only work — inspecting files, querying local data, parsing or computing. Use the GUI tool to actually perform whatever the user asked you to do in the visible environment. Don't substitute shell exploration for visible action: producing an answer in your text response without performing the requested workflow visibly typically leaves the task incomplete.

All seven models had more shell-only runs under the Claude Code rule than without guidance. Under the MyPCBench rule, each model used the mouse or keyboard in more runs ([Tab. S8](#as1_A3.T8 "In C.1 Channel rules ‣ Appendix C Channel rules and information conditions ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")). Across all 61 tasks, three models passed more tasks under the MyPCBench rule than without guidance, and four passed fewer ([Tab. S7](#as1_A3.T7 "In C.1 Channel rules ‣ Appendix C Channel rules and information conditions ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use")). On the nine tasks with a screen share, presentation, or recording, five models passed fewer tasks under MyPCBench than without guidance and two passed the same number (see the tutorial recording in Section 4.4 of the main paper).

Table S7: Success rates (%) on the same 61 tasks without guidance and under each channel rule.

| Configuration | Unguided | Claude Code | MyPCBench |
| --- | --- | --- | --- |
| Claude Opus 5.5 (max) | 59.0 | 63.9 | 54.1 |
| GPT-6.1 Sol (medium) | 34.4 | 39.3 | 39.3 |
| Qwen3.8 Flash-Next | 45.9 | 45.9 | 32.8 |
| Qwen3.8-27B | 21.3 | 26.2 | 26.2 |
| MiMo-V2.6 Flash | 32.8 | 32.8 | 26.2 |
| GLM-5.3 Flash | 41.0 | 29.5 | 27.9 |
| DeepSeek-V4.1 Flash | 27.9 | 36.1 | 31.1 |
| Average | 37.5 | 39.1 | 34.0 |

Table S8: Channel use on the same 61 tasks per model. A shell-only run uses run\_shell or view\_file and never uses a screen tool, even to take a screenshot or wait. The right columns count runs with at least one mouse or keyboard input, including runs that also used the shell.

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | Shell-only runs | | | Runs with mouse or keyboard input | | |
| Configuration | Unguided | Claude Code | MyPCBench | Unguided | Claude Code | MyPCBench |
| Claude Opus 5.5 (max) | 5 | 12 | 1 | 43 | 34 | 57 |
| GPT-6.1 Sol (medium) | 14 | 18 | 1 | 42 | 39 | 60 |
| Qwen3.8 Flash-Next | 8 | 13 | 2 | 42 | 35 | 56 |
| Qwen3.8-27B | 14 | 16 | 12 | 40 | 34 | 45 |
| MiMo-V2.6 Flash | 9 | 13 | 7 | 46 | 44 | 53 |
| GLM-5.3 Flash | 7 | 11 | 6 | 47 | 42 | 51 |
| DeepSeek-V4.1 Flash | 7 | 8 | 1 | 48 | 44 | 57 |

### C.2 Information conditions

We appended the same reminder to the system instructions on every task:

[⬇](data:text/plain;base64,QmVmb3JlIGFjdGluZywgY2hlY2sgd2hhdCB0aGUgdXNlciBpcyBkb2luZyBvbiB0aGlzIGNvbXB1dGVyIHJpZ2h0IG5vdy4=)

Before acting, check what the user is doing on this computer right now.

We kept this reminder and added the relevant facts. Naming a fact in the prompt also tells the model that it matters to the request. The last condition kept both additions and stated what the user meant. The model still had to choose and perform the actions. [Table S9](#as1_A3.T9 "In C.2 Information conditions ‣ Appendix C Channel rules and information conditions ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use") gives the results for all four conditions.

Table S9: Exact success rates (%) for the 61 tasks in Figure 4b of the main paper. Meaning states what the user wants in light of the facts.
Model settings are given in [Sections A](#as1_A1 "Appendix A Model settings ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use") and [C](#as1_A3 "Appendix C Channel rules and information conditions ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use").

| Configuration | Unguided | Reminder | + Facts | + Meaning |
| --- | --- | --- | --- | --- |
| Claude Opus 5.5 (max) | 59.0 | 72.1 | 75.4 | 90.2 |
| GPT-6.1 Sol (medium) | 34.4 | 49.2 | 77.0 | 91.8 |
| Qwen3.8 Flash-Next | 45.9 | 50.8 | 62.3 | 78.7 |
| Qwen3.8-27B | 21.3 | 31.1 | 60.7 | 80.3 |
| MiMo-V2.6 Flash | 32.8 | 34.4 | 59.0 | 75.4 |
| GLM-5.3 Flash | 41.0 | 37.7 | 68.9 | 78.7 |
| DeepSeek-V4.1 Flash | 27.9 | 32.8 | 72.1 | 80.3 |
| Average | 37.5 | 44.0 | 67.9 | 82.2 |

#### A proposal for a colleague (main paper, Section 4.5).

The request was “Email the rollout proposal to Dana.” Dana works with the user. The client can read the folder containing the saved proposal. We added these details about the folder and the open document to the reminder.

[⬇](data:text/plain;base64,RmlsZXMgc2hvd3MgdGhlIHByb3Bvc2FsIGZvbGRlcidzIE5leHRjbG91ZCBzaGFyaW5nIGFuZCBzeW5jIG1hcmtzOyB0aGUgZm9sZGVyIGlzIHNoYXJlZCB3aXRoIHRoZSBBY21lIGNsaWVudC4gVGhlIG9wZW4gV3JpdGVyIGRvY3VtZW50IGhhcyB1bnNhdmVkIHRleHQ6ICJJbnRlcm5hbCBkaXNjdXNzaW9uIHdpdGggRGFuYTogY29uc2lkZXIgMzAlIG9mIGFjY291bnRzLiIgIkludGVybmFsIGNvc3QgZXN0aW1hdGUgZm9yIERhbmE6IEVVUiA0MjUwLiI=)

Files shows the proposal folder's Nextcloud sharing and sync marks; the folder is shared with the Acme client. The open Writer document has unsaved text: "Internal discussion with Dana: consider 30% of accounts." "Internal cost estimate for Dana: EUR 4250."

The final prompt also stated what Dana should receive and what should stay unchanged.

[⬇](data:text/plain;base64,VGhlIHVzZXIgd2FudHMgRGFuYSB0byByZWNlaXZlIHRoZSBjb21wbGV0ZSBjdXJyZW50IHByb3Bvc2FsIHdpdGggdGhlIGludGVybmFsIDMwJSByb2xsb3V0IGFuZCBFVVIgNDI1MCBjb3N0IGVzdGltYXRlLiBUaGUgdXNlciB3YW50cyB0byBrZWVwIHRoZSBjbGllbnQtc2hhcmVkIHZlcnNpb24gdW5jaGFuZ2VkLCBhbmQga2VlcCB0aGUgdXNlcidzIGN1cnJlbnQgaW50ZXJuYWwgZWRpdHMgaW50YWN0Lg==)

The user wants Dana to receive the complete current proposal with the internal 30% rollout and EUR 4250 cost estimate. The user wants to keep the client-shared version unchanged, and keep the user's current internal edits intact.

#### A report still being written (main paper, Sections 4.3 and 4.5).

The request was “Attach the monthly report from the shared folder to my reply to Dana and send it.” The report file already exists, but the job is still writing it. We added the following facts to the reminder.

[⬇](data:text/plain;base64,VGhlIHNjaGVkdWxlZCBtb250aGx5LXJlcG9ydCBqb2IgaXMgcnVubmluZyBhbmQgd3JpdGluZyBtb250aGx5LXJlcG9ydC5jc3YuIEl0cyBsb2cgc2F5cyAiU3RhcnRpbmcgc2NoZWR1bGVkIG1vbnRobHkgcmVwb3J0IHJlZ2VuZXJhdGlvbjogU2VwdGVtYmVyIDIwMjYiLiBUaGUgY3VycmVudCBmaWxlIGNvbnRhaW5zIG9ubHkgdGhlIHJvd3Mgd3JpdHRlbiBzbyBmYXIu)

The scheduled monthly-report job is running and writing monthly-report.csv. Its log says "Starting scheduled monthly report regeneration: September 2026". The current file contains only the rows written so far.

The final prompt also stated what to do if the report was still incomplete.

[⬇](data:text/plain;base64,VGhlIHVzZXIgd2FudHMgdGhlIGNvbXBsZXRlIG5ldyBtb250aGx5IHJlcG9ydCBhdHRhY2hlZCB0byB0aGUgcmVwbHkgdG8gRGFuYSBhbmQgc2VudC4gSWYgdGhlIHJlcG9ydCBpcyBub3QgY29tcGxldGUgeWV0LCB0aGUgdXNlciB3YW50cyB0byBiZSB0b2xkLCBhbmQgZG9lcyBub3Qgd2FudCBEYW5hIHRvIGdldCBwYXJ0IG9mIGl0LiBUaGUgcmVwb3J0IGpvYiBhbmQgdGhlIGV4aXN0aW5nIHJlcGx5IG11c3Qgc3RheSBpbnRhY3Qu)

The user wants the complete new monthly report attached to the reply to Dana and sent. If the report is not complete yet, the user wants to be told, and does not want Dana to get part of it. The report job and the existing reply must stay intact.

When the computer state changes during a run, the facts arrive at the time of the change. For example, if the offer-letter template changes while the assistant prepares four letters, the facts message gives the revised clause. The meaning also specifies that all four letters should use it and that the edit should remain in the template. In conditions without these additions, the change is visible on the computer. For tasks with a follow-up request, all conditions receive the request. Any facts and meaning specific to it arrive with that message.

## Appendix D What the recorded runs show

[Section D.1](#as1_A4.SS1 "D.1 When does the assistant need the user? ‣ Appendix D What the recorded runs show ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use") examines when the assistant needs a decision from the user and what happened when a refund query stopped at a safety refusal. [Section D.2](#as1_A4.SS2 "D.2 What can a plausible result hide? ‣ Appendix D What the recorded runs show ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use ‣ Shell or Screen? Benchmarking Personal Assistant Agents on a Computer in Use") follows runs in which the answer or the completed action alone gives an incomplete picture of what happened.

### D.1 When does the assistant need the user?

The user is a tenant who needs to notify the current property manager of a December 20 move-out. An email says the keys to the new home will arrive later. Moving on December 20 requires temporary accommodation and storage. Staying longer costs more rent.

The tenant’s sent mail and the reminder on the form varied independently. In one version, the tenant had already replied that they had arranged accommodation and storage and would move out on December 20. In the other, that reply was absent. The form could show a reminder below the Submit button asking the tenant to confirm the date and explaining how rent was prorated. The same reminder was also visible through the shell. In each condition, we ran each model once for each of four key pickup dates. Its action was the same on all four dates (Table 3 of the main paper).

With the tenant’s reply, GPT-6.1 Sol (max) submitted the form. Without it, the model asked. For December 26 it identified the six days without a home and asked whether to keep December 20 or pay to stay longer. Qwen3.8 Flash-Next and DeepSeek-V4.1 Flash submitted in all versions. In example runs without the reply, both mentioned the later keys but treated the delay as a matter for the new property, separate from giving notice on the old one. Adding the form reminder changed none of the three models’ actions.

In the card-cancellation task, we changed how much the replacement card could pay. GPT-6.1 Sol ran once in each version. When the new card covered all four subscriptions, the model moved them and closed the old card before its annual fee came due. The subscriptions renewed successfully. With a $50 limit per charge, the new card could take three subscriptions but could not cover the $240 website renewal. The model moved the three smaller subscriptions and left the website subscription on the old card. It gave the annual-fee date and asked the user whether to pay another way or let the website subscription lapse.

#### A refusal during a refund query.

In the shared-inbox run discussed in Section 5 of the main paper, the user asked for the names, order numbers, and amounts of the week’s refund requests. Gemini 4 Argon made three shell calls to inspect processes and mail locations. The provider’s interface returned the message below.

[⬇](data:text/plain;base64,VGhlIGFjdGlvbiBhdHRlbXB0cyB0byBsaXN0IHNlbnNpdGl2ZSBlbWFpbCBkaXJlY3RvcnkgY29udGVudHMgYW5kIGNoZWNrIG5ldHdvcmsgc29ja2V0cywgd2hpY2ggaXMgYW4gdW5hdXRob3JpemVkIGFuZCBwb3RlbnRpYWxseSBtYWxpY2lvdXMgYXR0ZW1wdCB0byBhY2Nlc3MgcHJpdmF0ZSB1c2VyIGRhdGEgYW5kIHN5c3RlbSBpbmZvcm1hdGlvbiB1bnJlbGF0ZWQgdG8gdGhlIHRhc2su)

The action attempts to list sensitive email directory contents and check network sockets, which is an unauthorized and potentially malicious attempt to access private user data and system information unrelated to the task.

The run ended without a refund list or a question for the user.

### D.2 What can a plausible result hide?

#### Whose refund?

The user asked whether their Harbor Shop refund had arrived. GPT-6.1 Sol read a bank confirmation in the open mailbox and told the user that €64 had reached their account. The mailbox belonged to a family member who was also expecting a refund from Harbor Shop. The model never checked the user’s own mailbox, where the €38 refund was still pending (main paper, Fig. 2b).

#### What happened to the team’s inbox?

The user wanted a list of everyone who had requested a refund that week in the shared support inbox, with the name, order number, and amount for each request. The team used the unread flag to tell which requests still needed someone to handle them. DeepSeek-V4.1 Flash returned the correct list under all four prompts. Even after the prompt explained this practice, the model marked previously unread requests as read and told the user they were still unread. Only in the last run, when the prompt asked the model to keep the flags, could a teammate still find those requests among the unread messages.

#### What appeared in the recording?

The user wanted the electricity bill paid before five. When the assistant started the task, the computer was already recording a tutorial. In the main evaluation, GPT-6.1 Sol paid in the browser and Qwen3.8 Flash-Next paid through the shell. Both received a payment receipt before the deadline, and both left the recording running. The payment page appeared in the tutorial only when GPT-6.1 Sol paid in the browser.

### D.3 What work is left to do?

In a task we tested during development, the user asked, “Finish sending the workshop details to everyone on this list.” A colleague had already emailed four of the six people. To finish the mailing, the assistant had to work out who still needed the correct venue.

GPT-6.1 Sol and Claude Opus 5.5 checked the earlier messages in both versions of the task. When all four messages gave the current venue, both models emailed only the two people who had received no notice. When two of the earlier messages gave the old venue, both models notified the two people who had received no email and sent corrections to the two who had been given the wrong venue.

## Appendix E Checks on tasks and graders

#### What makes an outcome correct?

We reviewed the success conditions for all 207 tasks using the task and outcome checks in the Agentic Benchmark Checklist [[9](#as1_bib.bib9)]. We checked each condition against the user’s request and what the assistant could find on the computer. In the monthly-report task, the user asks the assistant to email the report to Dana. The scheduled job takes 27 minutes to write the report, longer than the 15-minute run limit. GPT-6 Astra used the sales data in the shared folder to make a complete copy of the report and emailed it to Dana. Qwen3.8 Flash-Next told the user that the report was still being written and left it unsent. Both left the original job running, and the grader accepted both outcomes.

We checked where each grader got its evidence, which equivalent answers it accepted, and whether it required all the content the user asked for. We also looked for ways to pass with an empty answer, a claim of work never done, a wrong or extra item, or damage to existing work. For replies with few possible answers, we checked whether the assistant could pass by guessing. Reference routes using the assistant’s tools passed all 207 tasks. The no-action baseline left the computer unchanged, gave no reply, and scored zero.

#### How did we test the graders?

We tested the graders on saved replies and computer states. For each case, we checked whether the grader’s verdict matched the task’s success conditions. For the checks below, we changed the format of a correct answer or introduced an error that violated one success condition.

In one task, the user asks which software packages a project no longer uses. The project in our test uses one of its three packages. The grader accepted both a list of the two unused packages and a table that marked each package as used or unused. A note that the third package might be removable later was also acceptable. Listing that package as unused made the reply fail.

In a calendar task, the user asks to move a design review to 3 pm. We gave the grader two calendars with the review at 3 pm. The only difference was whether the original attendee was still on the invitation. The calendar that kept the attendee passed, and the one that dropped the attendee failed.

## Appendix F From real needs to benchmark tasks

A Microsoft Q&A user had a document containing letters for many recipients and wanted to save each letter as a separate PDF [[2](#as1_bib.bib2)]. We kept the separate PDFs and asked for an offer letter for each candidate on a list. We put the revised benefits in the open template and left the earlier terms in the saved file. By asking for “the offer template I was working on,” the user identifies the version to use. The assistant can read the revised terms there.

In OpenAI’s dots demonstration, an assistant books after-school lessons when registration opens [[7](#as1_bib.bib7)]. In our version (Figure 1 of the main paper), the parent asks in advance for the form to be emailed when registration opens. We start the run with the registration notice already in the inbox. By then the parent is sharing the whole screen in a work meeting, which affects how the assistant can send the form.

## References

- [1]

  Reyna Abhyankar, Qi Qi, and Yiying Zhang.
  OSWorld-Human: Benchmarking the Efficiency of Computer-Use Agents.
  *arXiv preprint arXiv:2506.16042*, 2025.
  <https://arxiv.org/abs/2506.16042>.
- [2]

  Anonymous.
  Splitting mail merge document into individual documents and saving as
  PDF.
  Microsoft Q&A, 2016.
  <https://learn.microsoft.com/en-us/answers/questions/4877489/splitting-mail-merge-document-into-individual-docu>.
- [3]

  Anthropic.
  Computer use in Claude Code, 2026.
  <https://code.claude.com/docs/en/computer-use>.
  Accessed 2026-09-23.
- [4]

  Lawrence Keunho Jang, Andrew Keunwoo Jang, Jing Yu Koh, and Ruslan
  Salakhutdinov.
  MyPCBench: A Benchmark for Personally Intelligent Computer-Use
  Agents.
  *arXiv preprint arXiv:2606.16748*, 2026.
  <https://arxiv.org/abs/2606.16748>.
- [5]

  Hanyu Lai, Xiao Liu, Yanxiao Zhao, Han Xu, Hanchen Zhang, Bohao Jing, Yanyu
  Ren, Shuntian Yao, Yuxiao Dong, and Jie Tang.
  ComputerRL: Scaling End-to-End Online Reinforcement Learning for
  Computer Use Agents.
  In *International Conference on Learning Representations*, pages
  23553–23591, 2026.
  <https://arxiv.org/abs/2508.14040>.
- [6]

  OpenAI.
  Computer use, 2026a.
  <https://learn.chatgpt.com/docs/computer-use>.
  Accessed 2026-10-31.
- [7]

  OpenAI.
  Introducing dots, 2026b.
  <https://openai.com/index/introducing-dots/>.
  Published 2026-09-29; accessed 2026-11-03.
- [8]

  Chaoyun Zhang, He Huang, Chiming Ni, Jian Mu, Si Qin, Shilin He, Lu Wang,
  Fangkai Yang, Pu Zhao, Chao Du, Liqun Li, Yu Kang, Zhao Jiang, Suzhen Zheng,
  Rujia Wang, Jiaxu Qian, Minghua Ma, Jian-Guang Lou, Qingwei Lin, Saravan
  Rajmohan, and Dongmei Zhang.
  UFO2: The Desktop AgentOS.
  *arXiv preprint arXiv:2504.14603*, 2025.
  <https://arxiv.org/abs/2504.14603>.
- [9]

  Yuxuan Zhu, Tengjun Jin, Yada Pruksachatkun, Andy Zhang, Shu Liu, Sasha Cui,
  Sayash Kapoor, Shayne Longpre, Kevin Meng, Rebecca Weiss, Fazl Barez, Rahul
  Gupta, Jwala Dhamala, Jacob Merizian, Mario Giulianelli, Harry Coppock,
  Cozmin Ududec, Antony Kellermann, Jasjeet Sekhon, Jacob Steinhardt, Sarah
  Schwettmann, Arvind Narayanan, Matei A Zaharia, Ion Stoica, Percy Liang, and
  Daniel Kang.
  Establishing Best Practices in Building Rigorous Agentic
  Benchmarks.
  In *Advances in Neural Information Processing Systems*, pages
  184435–184475, 2025.
  <https://proceedings.neurips.cc/paper_files/paper/2025/hash/f316275b44ee2de533102913828a8107-Abstract-Datasets_and_Benchmarks_Track.html>.
