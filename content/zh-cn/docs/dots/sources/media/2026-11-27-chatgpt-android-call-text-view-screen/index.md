---
title: "ChatGPT 或将在安卓上打电话、发短信、查看屏幕"
linkTitle: "安卓版 ChatGPT 新能力"
date: 2026-11-27
originalTitle: "ChatGPT is eyeing Gemini's job on Android, with ability to make calls, send texts, and more"
sourceUrl: "https://mobile.androidauthority.com/chatgpt-android-call-text-view-screen-3740765/"
author: "Tushar Mehta"
publisher: "Android Authority"
language: en
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-30
tags: [设备, 交互渠道]
products: [dots]
---

{{< source-info >}}

**收录说明**：直接下载全文；删去页眉导航、推广声明与文末标签链接；代码块前的「Code」标签为页面元素，已删去。文内引用的字符串来自 ChatGPT Android 1.2026.328 版的 APK 拆解，属未发布代码，未证实是否上线。原文全文存于本目录的 original.md，网站上不显示；头图已下载到 images/。

**内容摘要**：Android Authority 对 ChatGPT Android 1.2026.328 版做 APK 拆解，发现字符串显示 ChatGPT 或将能在 Android 上查看通话记录、代拨电话、查找联系人、读写短信，并通过通知权限查找与控制媒体播放、识别曲名与艺人。另有字符串显示 ChatGPT 或能读取当前屏幕内容并以此作答，每次追问都会重新截图。专节讲 dots：代码中出现 Dot card，以及 allowedWhileLocked（锁屏可用）与 useDotAsAssistant（设为默认助手）两项配置，提示 dots 或能在锁屏时被唤起、或被设为手机默认助手。文章强调除字符串外没有功能实际运作的证据，上线时间不明。

**保留理由**：这是已收资料中首次记录 dots 在 Android 端的可能形态（锁屏可用、设为默认助手），以及 ChatGPT 在 Android 上接管电话、短信、媒体与屏幕查看的一手拆解证据。

---

它还可能偷看你的屏幕，以便更好地回答你的问题。

![Claude、ChatGPT 与 Gemini 的标志](images/claude-chatgpt-gemini-logos.jpg "Claude、ChatGPT 与 Gemini 的标志")

Stephen Radochia / Android Authority

要点速览

- OpenAI 正在为 Android 版 ChatGPT 应用测试更多功能，让它能控制你手机的部分功能。
- 根据我们发现的证据，ChatGPT 可能会打电话、收发短信、控制媒体播放，甚至查看你屏幕上的内容。
- OpenAI 也在测试 Dots 更广泛的用途，让它在 Android 上完成更多事情。

如果你喜欢 ChatGPT、[更愿意用它而不是 Gemini](https://www.androidauthority.com/gemini-vs-chatgpt-3413420/)，你已经可以[把它设为 Android 设备上的默认助手](https://www.androidauthority.com/chatgpt-default-assistant-on-android-3535089/)。但即便如此，它目前的能力仍限于语音模式和用文字回答你的提问。而现在，OpenAI 可能在着手让 ChatGPT 在你的 Android 设备上拥有更多控制权——在你允许的前提下。

OpenAI 似乎正在为 Android 打造更深度的 ChatGPT 集成，让这个助手很快不只是跟你聊天。我们挖出了 ChatGPT 即将具备的能力的相关引用：打电话、发短信、控制媒体，以及更多。

## ChatGPT 可能会打电话和回复消息

在 1.2026.328 版中，我们找到了与权限相关的字符串，ChatGPT 可能要在查看通话记录、代你拨打电话、查找联系人或读取和发送短信之前请求这些权限。

```
I need access to your phone’s contacts to finish this lookup.

Let ChatGPT read recent calls on this phone, including phone numbers and saved names.

Allow this workspace to place calls from your phone?

Allow this workspace to read and send text messages on your phone?

Let ChatGPT place phone calls from this phone when you ask.
```

（译注：以上是 APK 中提取的界面提示字符串原文，大意依次为「我需要访问你手机的联系人才能完成这次查询」「让 ChatGPT 读取此手机上的最近通话，包括号码和已保存的姓名」「允许此工作区用你的手机拨打电话？」「允许此工作区在你的手机上读取和发送短信？」「让 ChatGPT 在你要求时用此手机拨打电话」。）

## 它可能控制媒体播放

除此之外，还有一些字符串暗示可以让 ChatGPT 借助通知访问权限来查找和控制你手机上的媒体。根据以下字符串，ChatGPT 可以在 Android 设备上播放、暂停或跳过曲目。

```
Let ChatGPT find and control media playing on this phone

Allow this workspace to find and control media playing on your phone?

Allow notification access for ChatGPT in Android Settings, then return to this request to continue.

Pause, resume, or skip tracks on this phone. ChatGPT uses Android notification access to control playback.
```

另一条与权限相关的字符串显示，ChatGPT 或许能查找本地媒体播放器、判断它们当前的状态以及允许的操作。此外，ChatGPT 还能识别艺人和曲目，可能是为了了解你的偏好或推荐音乐。不过，如果这些信息在通知中不可见，它可能无法直接启动媒体播放器，也无法播放或继续某一特定曲目。

```
Read the current local media players on this Android phone, their playback state, supported actions, and available title and artist.

Resume means play the existing session; this tool does not open an app or choose new music.

After a verified resume, finish without any spoken follow-up so you do not interrupt the music.
```

使用时，ChatGPT 还可以核实结果是否符合预期。但由于可能打断媒体播放，也许不会有语音确认或后续追问。

## 或者读取你屏幕上的内容

除了控制媒体播放、代你打电话或发短信，ChatGPT 或许还能查看你屏幕上的内容，并把它作为上下文来帮你处理提问。

```
Read what is currently visible on this Android phone's screen. Call this tool again for every new question about the current screen, including follow-ups

Ask about your screen

Turn on “Use screen and app data”
```

与这项功能相关的字符串显示，对于每一个关于屏幕内容的后续提问，ChatGPT 都可能重新截取一张屏幕截图。

## 还能连接 Dots

我们发现的另外一些权限提到了 **Dot card**，很可能指的是 [ChatGPT 那款同名的常驻智能体](https://www.androidauthority.com/openai-chatgpt-dots-update-3731008/)，它执行任务时不需要你让应用保持运行。

```
Use the same Dot card. After granting notification access in Android Settings, return to that card and tap Connect if prompted, or Continue.
```

关于 Dots，我们还在代码中看到两项配置：

```
allowedWhileLocked

useDotAsAssistant
```

前者暗示 ChatGPT 也许能在手机锁屏时唤起 Dots，后者则暗示可能允许用户把某个特定的 Dot 用作手机的数字助手。

Dots 能在多大程度上访问 Android 设备，目前仍不清楚。除了这些字符串——以及基于文本的推测——我们没有证据表明这些功能具体会如何运作。我们不确定何时能看到它实际运行，一旦有进展会与大家分享。
