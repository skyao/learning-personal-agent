来源：https://www.howtogeek.com/morning-routine-now-runs-on-one-gemini-prompt-instead-of-five-apps/
取文：2026-12-06，直接下载

![Gemini Task 功能配图](images/img-01-cover.avif)

Every morning, I find myself juggling five different apps to kick-start my day. I open Weather to check the forecast, Google News to catch up on what's happening, Google Tasks, Gmail, and Google Calendar to look at my schedule. I know I rely on a hell of a lot of Google apps every day, but that's the situation for most Android users who have been accustomed to using Google apps from day one.

Anyway, that's finally starting to reap benefits with the integration of the Gemini AI assistant across Google apps. As a consumer, I hardly bought into the whole idea of agents planning and doing my work for me. But after [moving away from Google Assistant](https://www.howtogeek.com/i-ditched-google-assistant-for-gemini-and-the-change-caught-me-off-guard/), which was useful for basic commands, to Gemini, which can actually do things, I've started believing in the agentic AI era. I've set up routines that brief me on my day and even manage a five-day workout schedule, complete with logic to reschedule missed sessions, instead of juggling five different apps.

## Gemini Chat vs. Task: What's the difference?

### One answers questions; the other gets things done

![Gemini Task 演示动画](images/img-02-animation.gif)
Credit: Google

If you've recently opened Gemini, you might have noticed a new toggle above the prompt box that lets you switch between Chat and Task. Google originally introduced this feature as Gemini Spark but has since renamed it to Task and added it to the main Gemini interface.

The difference between Gemini Chat and Task is fairly straightforward. Chat is where you ask Gemini a question and it answers, while Task is designed to take action on your behalf. You can describe what you want done and even schedule tasks to run automatically.

Tasks basically rely on connected apps such as Calendar, [Gmail](https://www.howtogeek.com/i-finally-cleared-years-of-gmail-clutter-using-gemini-and-built-in-tools/), Google Tasks, and a few [third-party apps](https://www.howtogeek.com/gemini-finally-brought-back-my-favorite-google-assistant-feature/) to take action. As of now, it works particularly well with Google's own apps, while the company continues to add more third-party connectors.

On Android, you can access Task mode either by opening the Gemini app or invoking Gemini through the assistant by long-pressing the power button. Both interfaces have the same Chat and Task toggle, making it easy to start building your own workflows.

Automating tasks with Gemini Task mode across Google Workspace apps requires you to enable the Google Workspace connectors under **Settings -> Personal Intelligence -> Connected Apps**.
## I automated my morning briefing with Gemini Tasks

### One prompt brings together updates from five different apps

![一只手拿着智能手机，显示 Gemini 生成的晨间简报，包括 Google 日历日程与未读邮件更新](images/img-03-morning-briefing.avif)
![一只手拿着智能手机，Gemini 以 Task 模式打开，显示建议任务与输入框上方的 Chat 与 Task 切换开关](images/img-04-task-mode.avif)
![智能手机上的 Gemini 导航菜单，显示新建对话、资料库、图片与 Scheduled 等选项](images/img-05-nav-menu.avif)
![一只手拿着智能手机，显示 Gemini 的 Scheduled 分区，其中有管理健身计划与准备晨间简报的两项每日自动化](images/img-06-scheduled.avif)
![一部智能手机显示主屏幕上的 Gemini 助手浮层，语音输入栏上方可见 Chat 与 Task 模式选项](images/img-07-assistant-overlay.avif)

To test out how Gemini Task works, I started by automating my morning briefing. Every morning, it brings together information I would otherwise have to check across multiple apps, like Weather, News, Tasks, Calendar, and emails.

Setting it up was fairly straightforward. I gave Gemini a prompt in Task mode asking it to prepare a consolidated morning briefing, organize the information into separate sections, and highlight anything that needed my attention. You can try it yourself with this starter prompt:

> Every weekday at {Preferred Time}, generate my 'Daily Morning Brief.' Check my Google Calendar for today's agenda, fetch the current local forecast, and pull the top three regional news headlines for {Your City/Region} from reputable local news sources. Next, scan my Gmail for unread emails received in the last 12 hours, highlighting only urgent items requiring a reply before noon and summarizing any package delivery updates. Finally, cross-reference my calendar commitments with my flagged emails to generate a suggested, prioritized to-do list for today arranged into high, medium, and low urgency.

Instead of jumping between five apps, I can start my day with a single overview of what's happening and what I need to get done.
## I let Gemini manage my five-day workout routine

### It tracks my workouts and reschedules missed sessions automatically

![Gemini 的 Scheduled 分区显示两项进行中的自动化：每日健身计划与每日晨间简报](images/img-08-scheduled-workout.avif)

![Gemini 确认一次错过的肩部训练已改期到次日早晨，并更新了 7–8 点的日历活动、Google Tasks 条目与健身记录](images/img-09-workout-rescheduled.avif)

One problem I often run into with a five-day workout split is losing track of where I left off the previous week, especially after a few days off. If I finish my shoulder workout on Thursday and return to the gym only on Monday the following week, I often lose track of which workout comes next.

I already had my five-day routine saved in a Google Keep note. I simply invoked Gemini, told it that I had completed my shoulder workout, and asked it to follow the routine from then on. It asked me to specify the following workouts and the order in which they should repeat. It then created Google Tasks entries and Calendar events for each workout between 7 AM and 8 AM.

Gemini Task also wrote an Apps Script to check every night at 9 PM whether I had completed that day's workout. If I leave it incomplete or don't mark it as done, it carries the session forward and adjusts the next day's schedule automatically.

This eliminated the need to juggle Keep, Tasks, and Calendar to manage my daily workout routine.

## I can still manage and modify my Gemini routines

### Scheduled tasks give me a way to intervene whenever needed

![一只手拿着智能手机，显示 Gemini Task 模式，提示要求把一项定时安排从早上 7 点改到 8 点](images/img-10-edit-task.avif)

The best part is that these routines created through Gemini Task aren't entirely out of my hands. All my routines — the morning briefing and workout scheduler — are listed under the Scheduled section in the Gemini app, accessible through the hamburger menu in the top-left corner.

I can open the scheduled tasks anytime, interrupt a routine, or modify its instructions. If something doesn't work as expected, I can also interact with Gemini to make corrections. This gives me a fallback instead of leaving everything to run unattended.

### One AI assistant instead of five different apps

I started this experiment to avoid juggling multiple apps in the morning to stay ahead of my day, and I kind of love this approach. From checking my daily schedule to keeping my workouts on track, these little everyday frictions are now streamlined into one process. You can also try Gemini Task and come up with unique ways to schedule your day and manage your work.
