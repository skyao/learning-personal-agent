来源：https://nz365guy.com/blog/copilot-autopilot-browser-access
取文：2026-12-10，直接下载

Copilot Autopilot should have had a browser on day one. Mine still cannot open a web page

I asked Ray, my Copilot Autopilot, to open example.com and tell me the page title. It is about the simplest web page there is.

Ray could not do it. Then I asked Copilot Cowork the same thing, in the same Edge window, and it had the answer in six seconds.

Every setting I could find was on. I am disappointed, and I am going to say so, because this is not a hard feature and it is not a new one.

## Browser tasks

I want Ray to be my executive assistant, and a lot of my work is not in Microsoft 365. It is in websites, portals, and business tools.

Think about what you would hand to an assistant. Check a portal for an update. Get some information out of a service you already pay for. Fill in a form and leave it for you to review.

All of those need a browser. Without one, Ray gets halfway through the job and hands it back to me.

Autopilot is meant to do this. Where it is enabled, it can work in [Microsoft Edge](https://learn.microsoft.com/en-us/copilot/autopilot/edge) on your own computer, using the sites you are already signed in to.

## The settings

The first one is for your administrator. In the Microsoft 365 admin centre, go to **Copilot**, then **Settings**, and open [Browser use in Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/cowork/cowork-manage-local-browser). Mine was on for all users.

![The Browser use in Microsoft Copilot setting in the Microsoft 365 admin centre. Local browser use is ticked, and it is set to All users.](images/img-01-27a821.jpg)

The second one is in Edge. Go to **Settings**, then **Copilot and AI**, and look for **Allow Copilot to use your Edge browser**. Mine was on in my work profile.

![The Copilot browser access setting in Microsoft Edge. Allow Copilot to use your Edge browser is switched on.](images/img-02-7252f6.jpg)

Edge and Copilot were signed in with the same work account, Edge was up to date, and Ray had a spending policy.

## The test

I picked example.com because nothing can go wrong there. There is no sign-in, no business system, and nothing to change. Use something like it for your own first test:

Output

```
Use my Edge browser to open example.com. Tell me the page title and the first sentence. Do not sign in to anything or submit anything.
```

I first asked Ray on 8 December. It said it had no Edge connection. I went back over the admin setting and tried again, and got the same answer.

On 11 December I ran the test again, side by side. One Edge window, signed in with my work account, Copilot open on the web. I asked Cowork first, then Ray, a minute apart.

Cowork opened the page and gave me the title and the first sentence. Its workspace panel shows the **Local browser** plugin it used and the page it opened.

![Copilot Cowork's answer. It opened example.com in the browser, gives the page title Example Domain and the first sentence, and the Workspace panel shows the Local browser plugin and the Example Domain page.](images/img-03-040116.jpg)

Ray searched for its local browser tool and came back blocked.

![Ray's answer to the same prompt. Blocked: no Edge connection is available to me in this chat. Title and first sentence unverified. Nothing was opened, signed into or submitted.](images/img-04-f95934.jpg)

I will give Ray credit for that answer. It did not guess what was on the page, and it did not fetch the page some other way instead.

Example.com proves the connection works. It does not prove the tool is useful, so I gave Cowork a real job. I asked it to go to cloverbase.com, find the contact page, and tell me every field on the form, without filling anything in.

It found the page by itself, even though it is called Talk to us and not Contact us. It listed all six fields in order, which ones are required, and the three choices in the drop-down, including the one already selected. I checked it against the live page. Every detail was right, and it did not press Send.

![Copilot Cowork's report on the Cloverbase contact page. It gives the web address, the heading, a table of the six form fields and which are required, the three drop-down choices, and the other ways to get in touch. The Workspace panel shows the Local browser plugin with the Talk to us page open.](images/img-05-ef3039.jpg)

That is the job I want Ray doing.

## Why it does not work

Nothing on my side looks wrong. Cowork proves the admin setting, the Edge setting, and the sign-in all work. My best explanation is that browser use for Autopilot has not reached me yet.

[Browser use for Autopilot](https://learn.microsoft.com/en-us/copilot/autopilot/edge) is still rolling out during the preview and might not be available to you.

Then, on 10 December, Microsoft told administrators that browser use will be on by default in Cowork. Frontier tenants start getting it from 15 December, and everyone else from late January. That notice does not mention Autopilot.

So if you have Autopilot, your settings are right, and it still cannot reach your browser, you are not doing anything wrong either. You are most likely waiting too.

## Everyone else had it

This is where my disappointment comes from. Browser use is not new.

| When | Who | What they shipped |
| --- | --- | --- |
| August 2025 | Anthropic | [Claude for Chrome](https://claude.com/blog/claude-for-chrome), an agent that works in your own Chrome |
| January 2026 | Anthropic | [Cowork](https://claude.com/blog/cowork-research-preview) in the Claude desktop app, able to use the browser from its first release |
| April 2026 | OpenAI | A browser and computer use built into the [Codex app](https://openai.com/index/codex-for-almost-everything/) |
| June 2026 | Microsoft | [Copilot Cowork](https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/whats-new) using your local Edge, in Frontier |
| November 2026 | Microsoft | Copilot Autopilot, with browser use still rolling out |

Look at the June line. Microsoft's own Cowork could use Edge five months before Autopilot arrived. In my tenant it still can. Same company, same admin setting, same browser, a minute apart.

And Autopilot is [built on OpenClaw](https://ignite.microsoft.com/en-US/sessions/BRK212). OpenClaw has its own [browser tool](https://docs.openclaw.ai/tools/browser) that can open tabs, read pages, click, and type.

Microsoft is not a start-up. It should include browser use from the first release. A capability that already works in its other products should arrive with the first build, on day one, for everyone who gets the product.

## Before you switch it on

When browser use does reach you, this is what Autopilot [can see and do](https://learn.microsoft.com/en-us/copilot/autopilot/edge):

- It works only in the tabs it is using for that conversation. It does not see your other tabs.
- The page content it reads goes to its cloud model. That includes whatever is showing on a page you are signed in to.
- Your passwords and cookies stay in Edge.
- It asks you before it pays for something, changes an account, permanently deletes something, or sends personal information or a message to an outside site.
- You have to ask for it yourself, in your private chat in Copilot or Teams. Routines do not use your browser.

That last one matters if you were planning to have it check a portal every morning. It cannot do that on a schedule.

## Next for Ray

From 15 December I will try again every day.
