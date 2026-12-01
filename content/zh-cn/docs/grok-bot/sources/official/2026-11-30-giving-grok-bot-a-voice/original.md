来源：https://x.ai/bot/guides/giving-grok-bot-a-voice
取文：2026-11-30，直接下载（页面 301 跳转到 https://grok.com/guides/bot/giving-grok-bot-a-voice 后下载 HTML 再抽取）

Giving Grok Bot a Voice

How to use voice with Grok Bot, from a quick dictated message to a Bot that makes calls and sits in on meetings for you.

---

I first came to appreciate voice while delegating design work to my Bots on the go. I could talk through ideas as they came to me, without stopping to craft the perfect prompt.

In one study, people dictated short English messages on a smartphone at 153 words per minute, compared with 52 by typing. Nearly three times faster.

And yet, voice hasn't quite become second nature everywhere. Voice messages are commonplace on WeChat in China, but here in the U.S., most of us still default to typing.

While designing the voice experience for Grok Bot, I've been exploring how it might fit into the many ways we already communicate, from quick messages to phone calls and meetings. What happens when a Bot can take part in each?

Here's how to use voice with Grok Bot, from a quick dictated message to a Bot that makes calls and sits in on meetings for you.

## When you know what you want to say

Sometimes you have the whole request in your head. You just want to get it to the Bot quickly.

Dictation lets you do that in the middle of the chat you're already having, preserving continuity.

[视频：Demo: dictation in an existing chat.](https://media.x.ai/v1/website/mobile-voice-note-drag-3fbd2cb7.mp4)

Keeping it in the composer makes voice easy to reach for without committing to an ongoing call. It's the same chat, just a faster way to contribute.

Interestingly, we've seen surprising adoption of the reverse: people asking their Bots to send voice memos back. Turns out there's value in receiving a spoken response, too.

![Bot sending a voice memo.](images/img-01-d33abc.avif)Bot sending a voice memo.

## When you want to think out loud

Other times, exchanging messages isn't quite enough. You want to work through something together, starting with a rough idea and figuring out what you actually want as the conversation develops.

This is where we leaned into the Bot's character. It already had an expressive face, and giving it a customizable voice opened up another dimension of personality to explore.

[视频：Demo: voice selector exploration.](https://media.x.ai/v1/website/voice-selector-2c6d8469.mp4)

One direction gave the character a larger, more dynamic presence, with room to react throughout the conversation.

[视频：Character-led exploration.](https://media.x.ai/v1/website/desktop-overlay-call-waudio-688499b1.mp4)

But when I'm talking through a design with a coworker, we're rarely staring at each other the entire time. We're pulling up files, looking at prototypes, or making changes as we talk. I wanted the same freedom when working with my Bot.

Another direction took a more conservative approach, keeping the call inline with the chat and borrowing from familiar calling conventions.

[视频：Inline exploration.](https://media.x.ai/v1/website/inline-call-with-voice-1c152b01.mp4)

One detail I particularly liked was having the call leave something useful behind. I've had plenty of conversations where we arrived at a good idea, only to forget how we got there. A summary in the chat captures the takeaway, while the full transcript lets you revisit the reasoning.

We eventually landed somewhere in between, preserving the Bot's personality while prioritizing multitasking. You could configure your Bot, keep chatting, or even close the app without ending the call.

[视频：Modal exploration.](https://media.x.ai/v1/website/floating-modal-e52059ca.mp4)

On mobile, I explored the same balance with less room: giving the character enough presence to feel like your Bot, while making the call itself immediately understandable.

[视频：Mobile voice explorations.](https://media.x.ai/v1/website/mobile-voice-call-f9bc93b6.mp4)

## When you're on the move

One of the useful things about working with a Bot is that you don't have to be sitting in front of your computer for it to get started. I often get ideas while walking around the city. For someone else, that lightbulb moment might happen during their daily commute.

CarPlay and Tesla bring that same opportunity to the car. You can tell your Bot what you need while on the road, then pick up where you left off once you reach your destination.

![CarPlay Bots.](images/img-02-854083.avif)CarPlay Bots.

Here, the screen becomes optional. Rather than recreating the desktop experience, we leaned into the car's familiar interface, communicating just enough through audio and glanceable feedback without demanding attention.

## When you've got a call to make

Sometimes the next step requires talking to another person. We recently built a way for Grok Bot to make those calls on your behalf.

That could mean asking a business about availability or following up on something you'd otherwise have to get on the phone for. The interesting part is that you can hand over the conversation itself.

The UI follows that intent. Instead of a full call screen, the call lives in an inline program card alongside the Bot's other work.

![Outbound-call card.](images/img-03-84136f.png)Outbound-call card.

Trust matters on both sides. The person receiving the call should know who's calling and why. Meanwhile, the requester wants the result without having to supervise the conversation, but needs confidence that the Bot won't overstep on their behalf.

So we emphasized approval controls, a clear recap of what happened, and access to the full conversation when needed. You can delegate the call without losing control of its outcome.

## When you want your Bot to listen in

And sometimes you want to be present in the conversation yourself.

A Bot listening in on Google Meet can help you participate without worrying about capturing every detail. Here, we wanted it attentive; present but not prominent.

![Google Meet listening exploration.](images/img-04-e428a7.png)Google Meet listening exploration.

Most of the value comes afterward, when you can return to the decisions, open questions, and follow-ups without having to reconstruct the meeting yourself.

## When you haven't found a reason to use voice yet

I didn't set out to make voice my primary way of working with Bots. It started as something convenient in a particular moment, and gradually became useful in more situations.

That raises an interesting question: how could we help others discover the same value, especially people who aren't accustomed to talking to their devices? One idea was to start with voice during onboarding, rather than a blank chat.

[视频：Voice onboarding prototype.](https://media.x.ai/v1/website/onboarding-with-voice-ac57f854.mp4)

The first conversation has a purpose right away. You're introducing yourself, something we're already accustomed to doing through speech, while giving the Bot context it could put to use.

I don't expect everyone to start speaking out loud to their devices all day. But you don't have to change the way you work to give voice a try. Next time you reach for the keyboard, try saying it instead. Start with one quick message to your Bot and see where it goes.

Open Grok Bot, tap the mic, and tell your Bot what you need. That's all it takes to start.

—  
Written by John Bai
