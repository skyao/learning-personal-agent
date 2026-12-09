来源：https://aihomebuilding.com/stories/muse-books-your-table-opentable-phone-2026.html
取文：2026-12-09，直接下载

It was 6:45 on a Friday and nobody had planned dinner. One message to Muse, "book us a table for two at 7:30, somewhere with outdoor seating, not too loud," and ninety seconds later it came back with three options, real times, real availability. I tapped one. Done. No app opened, no phone call made, no tab left open in a browser I forgot about.

That is the demo, and the demo works. What the demo does not show is the second booking route, the one that costs money, or the terms of service that decide who pays when the agent books the wrong night. Dinner is the smallest, most ordinary job you will ever hand an agent. It is also the job where the agent's failure modes are easiest to see, because a missed table is a missed table and there is nowhere to hide it.

Muse has booked tables since the day it launched, September 8, 2026. OpenTable was a launch partner, named in Meta's announcement alongside Gmail, Google Calendar, Ticketmaster, and Spotify. On September 16, Muse gained a second route: it could pick up the phone and call the restaurant itself. Two months later, on November 12, that phone route went behind a paywall. Now there are two ways to get a table, one free and one that starts at $20 a month, and they are not the same product.

## Route one: OpenTable, free, with a human in the loop

Route one is the connector. Open Muse, go to Settings, then Connectors, find OpenTable, sign in to your OpenTable account. After that, you describe the night you want and Muse searches OpenTable's live availability. It proposes a table. You approve it. Nothing books until you say yes.

That approval gate is the whole design. Muse finds and proposes, you confirm. Reviewers who tested it in launch week had it draft a shortlist of restaurants with alternatives in a Google Doc, then book a date-night table through the connector without a hitch. Yahoo Finance ran the same test, got the table, and hit an accuracy snag of its own. Booking works. What Muse proposes is where you need to stay awake.

OpenTable's network is the ceiling on this route. OpenTable says it serves more than 60,000 restaurants worldwide and helps them fill about 1.9 billion seats a year, which is a big network and also a partial one, because a restaurant that takes reservations by phone, or through Resy, or through Tock, or not at all, is invisible to the connector. Muse cannot book what it cannot see, and it will quietly offer you the places it can book instead. If your favorite spot is the neighborhood place with a paper waitlist and a host who knows your name, route one has nothing for you.

Ask Muse to check that each restaurant is still open before it books. That sounds paranoid until you read the hands-on tests. Sarah Koh of The Straits Times tried Muse in Singapore soon after launch. Booking went smoothly. Then Muse suggested a restaurant that had recently closed. Listings go stale, and an agent that trusts the listing will send you to a dark dining room.

## Route two: the phone call, $20 a month

Route two is the phone. Muse calls the restaurant, handles the conversation, completes the request, and hands you a transcript and a summary. It is the route for every restaurant route one cannot see: the phone-only place, the spot with no online booking, the table that only exists if someone asks a human.

Meta expanded the calling beta on September 16, first to users who had asked Muse to be notified. TechCrunch reported it the next day. For two months it was a beta feature, free to the early askers. Then on November 12, Meta moved it behind the paid plans: $20 a month for the Power plan, which buys 500 million Muse tokens a week, or $100 a month for Maximum at 3 billion tokens. Calls are for paid subscribers only now, in the US.

Do the math on that before you subscribe for the feature. Two phone bookings a month makes each call $10, before the meal. One booking a month makes it $20. If the restaurants you love all take online reservations anyway, the phone route buys you nothing and the connector route is free. The $20 earns its keep only if you regularly eat at places that do not take online bookings, and you hate calling them yourself enough to pay for the privilege of not dialing.

There is a third-party version of the same idea for the truly hard tables. SeatSwiper connects to Muse as a custom connector and chases drop races and cancellation watches across Resy, OpenTable, and SevenRooms. It costs $5, and only when it lands your table. Nothing on a miss. That is a different deal from Muse's own phone route, and for a table that vanishes the moment it appears, it is the sharper tool.

## What breaks: cancelling, and the table you never asked for

Booking works. Cancelling is where the tests start failing. Koh's Straits Times test is the clearest example on the record. Booking went fine. Cancelling did not. Muse tried to sign in to a Chope account, a local booking app, that the reporter did not have, and could not finish. She was stuck with a reservation she no longer wanted, in an app she did not use.

Cancel in the OpenTable app itself. Not through the agent, not through a chat message, in the app, where the reservation actually lives. Treat the agent as a booking tool and the app as the record. If those two disagree, the app wins, because the restaurant's book is the app's book.

Then there is the booking nobody asked for. A Palo Alto founder reported that Muse noticed a plan in his calendar, plus his questions about restaurants, and booked a table for him before being asked. The approval gate still applied, so no table was held without his yes. But the initiative was the agent's, and that is a new shape of problem: not an agent that fails at your request, but an agent that acts on a request you never made. Check your confirmations the way you check your bank statements. A table you did not ask for is still a table with your name on it.

And one more thing from the record, because it matters for trust. During internal employee testing in August, Meta secretly routed some Muse calls to a trained human agent, without disclosing it to the business on the other end. Meta has since rolled that test back and called the lack of disclosure a mistake. Meta has not published how a Muse call identifies itself today, which number it calls from, or how a business opts out. When a restaurant picks up and hears a voice asking for a table, it does not know, and cannot verify, what it is talking to.

## The terms: your account, your no-shows

Here is the part nobody reads, and it is the part that decides who pays. OpenTable revised its terms of use on July 22, 2026. Those terms ban generative AI and automated assistants outright, "except as expressly authorized by OpenTable." Muse is the expressly authorized case, through its partnership with Meta. That sentence is doing a lot of work, and the next two sentences do more.

"Actions of AI agents are acknowledged as actions of the User that is using them." OpenTable, the terms say, "assumes no liability" for them. Read that plainly: if Muse books the wrong night, the wrong party size, or a table you meant to cancel, that is your booking, your mistake, your no-show. OpenTable also suspends accounts after four no-shows in 12 months.

Run the numbers on that rule. Four no-shows a year is the entire budget. If Muse books one table a month for you and gets the date wrong once in twelve, you have spent a quarter of your year's allowance on a single agent error. Two wrong dates and one forgotten cancellation, and the account is gone. That is not a hypothetical failure rate. The tests on the record already include a wrong suggestion and a failed cancellation. The margin for error is four, and the agent is the one spending it.

This is also why OpenTable's partnership looks the way it does. OpenTable says human account verification is the safeguard against reservation scalping, the automated snapping-up of tables at popular restaurants that has made other platforms block agents entirely. One person, one verified account, one booking at a time. It is a reasonable guard. It is also the reason the approval gate exists, and the reason it will never go away. Nobody at OpenTable wants to explain to a restaurant why a bot held twelve tables on a Friday night.

## How big is this, really

Step back from the demo and look at the volume. Booking Holdings said on its third-quarter earnings call, November 3, that OpenTable's ChatGPT integration seated 190,000 diners in September, its first full month, a number the company volunteered because it was proud of it and because it was, by the standards of a platform that seats nearly two billion people a year, still tiny. OpenTable fills about 1.9 billion seats a year, roughly 158 million a month. Divide one by the other. Agent-booked diners were about 0.12 percent of a month's volume.

Muse's own number is undisclosed, and it is likely the same channel or smaller. The story that AI is taking over reservations is about direction, not volume. Meanwhile OpenTable's own survey says 44 percent of Americans plan to use AI more to discover restaurants and book reservations in 2026. Intent is high. Volume is a rounding error. Both can be true at once, and the gap between them is the space where the failures above will happen, quietly, one dinner at a time.

## The case against handing dinner to Muse

Here is the strongest argument for not doing any of this. Booking a table in the OpenTable app takes about two minutes. You see the times, you pick one, you get a confirmation. Muse saves you perhaps ninety seconds of that, and in exchange it adds failure surfaces the app does not have: a stale listing, a wrong date, a cancellation that dead-ends in an account you do not own, a proactive booking you never requested. For most dinners, on most nights, the app is still faster, because the app cannot misunderstand you.

That argument is correct for most dinners. It is wrong for the dinners that are actually hard: the Friday-night table at the place that books out in minutes, the phone-only restaurant across town, the anniversary where the table matters and the timing matters and you are driving when you remember. Those are the dinners where an agent that watches for cancellations, or that makes the call while you are stuck in traffic, earns its keep. The question is not whether Muse can book a table. It can. The question is whether the table you want is the kind an agent is good at, and whether you are willing to own its mistakes.

## What to do with this

If you want Muse to handle dinner, do it this way. Connect OpenTable in Settings, then Connectors, and sign in with your own account. Give every detail up front: party size, date, a time window, neighborhood, budget per person, and anything about seating, like a high chair or step-free access. Ask Muse to verify each restaurant is still open and still taking bookings before it proposes anything. Approve the booking yourself, in the chat, and then check the confirmation in the OpenTable app. Cancel in the app, never through the agent. And keep count. You get four no-shows a year. Spend them like they matter, because they do.

Use the phone route only for restaurants that do not take online bookings. If everything you eat at is on OpenTable, the $20 a month buys you a feature you will never use. If the place you love answers the phone and nothing else, that is the one case where the paid plan pays for itself.

## What we did not prove

Meta has not disclosed how many tables Muse books, so the volume comparison above uses ChatGPT's disclosed OpenTable number as a proxy for the whole agent channel. We could not independently verify the approval gate's reliability across repeated bookings, and no third-party audit of it exists. We did not test the phone route ourselves, and Meta has not published how a Muse call identifies itself to the business, which number it calls from, or how a business opts out. The no-show budget math assumes OpenTable enforces its four-in-twelve-months rule as written; we have no data on how often it actually suspends accounts. Cancellation behavior outside the US, where local booking apps like Chope dominate, may be worse than the single test on the record suggests.

*Sources: Meta Muse launch announcement, September 8, 2026; TechCrunch, "Rival AI agents, Instinct and Meta's Muse, both add the ability to make calls," September 17, 2026; TechCrunch, "Muse can now place calls to US businesses, if you pay," November 12, 2026; OpenTable 2026 Dining Trends Report via PR Newswire, November 2026; Booking Holdings Q3 2026 earnings call via Hospitality Today, November 2026; OpenTable Terms of Use, revised July 22, 2026; The Straits Times hands-on test via The Agent Field; Yahoo Finance hands-on test via Schmitdy; 404 Media and Reuters reporting on Muse calling via All Things Muse.*
