来源：https://mobile.androidauthority.com/chatgpt-android-call-text-view-screen-3740765/
取文：2026-11-30，直接下载

It could also peek at your screen to answer your questions better.

![Claude、ChatGPT 与 Gemini 的标志](images/claude-chatgpt-gemini-logos.jpg "Claude ChatGPT Gemini logos")

Stephen Radochia / Android Authority

TL;DR

- OpenAI is testing more features for the ChatGPT app on Android to let it control parts of your phone.
- Based on the evidence we found, ChatGPT could make calls, send or receive SMSes, control media playback, and even view what’s on your screen.
- OpenAI is also testing broader utility for Dots to accomplish more on Android.

If you’re fond of ChatGPT and [prefer it over Gemini](https://www.androidauthority.com/gemini-vs-chatgpt-3413420/), you can already [assign it as the default assistant on your Android devices](https://www.androidauthority.com/chatgpt-default-assistant-on-android-3535089/). Even then, its current abilities remain limited to Voice mode and responding to your queries in text only. But now, OpenAI could be working on giving ChatGPT more control on your Android device — with your permission.

OpenAI appears to be working on deeper ChatGPT integration in Android, where the assistant could soon do more than just chat with you. We’ve dug up references to ChatGPT’s upcoming abilities to make calls, send text messages, control media, and so much more.

## ChatGPT could make calls and reply to messages

In version 1.2026.328, we found strings associated with permissions that ChatGPT could request before looking through your call history, placing calls for you, looking up your contacts, or reading and sending text messages.


```
I need access to your phone’s contacts to finish this lookup.

Let ChatGPT read recent calls on this phone, including phone numbers and saved names.

Allow this workspace to place calls from your phone?

Allow this workspace to read and send text messages on your phone?

Let ChatGPT place phone calls from this phone when you ask.
```

## It could control media playback

Along with these, certain other strings hint at the possibility of letting ChatGPT find and control media on your phone using notifications access. ChatGPT could play, pause, or skip tracks on Android devices, as per the following strings.


```
Let ChatGPT find and control media playing on this phone

Allow this workspace to find and control media playing on your phone?

Allow notification access for ChatGPT in Android Settings, then return to this request to continue.

Pause, resume, or skip tracks on this phone. ChatGPT uses Android notification access to control playback.
```

Another permissions-related string reveals ChatGPT might be able to look up local media players, determine their existing states, and the actions they allow. Along with that, ChatGPT could identify the artist and track, potentially to learn your preferences or recommend music. However, it may not be able to directly launch media players or play or resume a particular track if that information isn’t visible in notifications.


```
Read the current local media players on this Android phone, their playback state, supported actions, and available title and artist.

Resume means play the existing session; this tool does not open an app or choose new music.

After a verified resume, finish without any spoken follow-up so you do not interrupt the music.
```

When used, ChatGPT could also verify whether the outcome matches what was desired. However, there may not be a verbal confirmation or follow-up since that might interrupt media playback.

## Or read what’s on your screen

Besides controlling media playback and making calls or sending texts for you, ChatGPT might be able to view what’s on your screen and use it as context to help you with queries.


```
Read what is currently visible on this Android phone's screen. Call this tool again for every new question about the current screen, including follow-ups

Ask about your screen

Turn on “Use screen and app data”
```

The strings related to this feature suggest ChatGPT could pull up a new screenshot in response to every follow-up question about what’s on your screen.

## And connect to Dots

Certain other permissions we spotted cite a **Dot card**, likely referring to [ChatGPT’s eponymous always-on agent](https://www.androidauthority.com/openai-chatgpt-dots-update-3731008/) that executes tasks without requiring you to keep the app active.


```
Use the same Dot card. After granting notification access in Android Settings, return to that card and tap Connect if prompted, or Continue.
```

With reference to Dots, we also see two configurations in the code:


```
allowedWhileLocked

useDotAsAssistant
```

The former of the two suggests ChatGPT might be able to hail Dots even when the phone is locked, while the latter hints at the possibility of allowing users to use a particular Dot as the digital assistant on their phone.

The extent to which Dots might have access to Android devices remains unclear. Beyond these strings — and speculations based on the text, we don’t have evidence showing exactly how these features could function. We’re unsure when we might be able to see it in action, but we’ll share updates whenever it happens.
