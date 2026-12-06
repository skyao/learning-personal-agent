来源：https://www.allthingsmuse.com/articles/my-christmas-list-is-a-website-now/
取文：2026-12-06，直接下载

For over a decade, I have made my Christmas list as outrageous and unrealistic as I possibly can. This year, with Muse, I turned it into a real website, with falling snow, Christmas music, and over 100 gifts.



For over a decade, I have made it my mission to make my Christmas list as outrageous and unrealistic as I possibly can, in an effort to spice up the tedious, sometimes even stressful, task of gift-giving for my family.

Private islands have graced these wishlists. So have glamorous office decorations like a USS Constitution Replica and autographed Tom Brady jersey, rare antiques and collectibles, 1st-edition novels, and plenty of supercars. This effort, which originally began as a pen & paper operation for me, became more colorful and design-focused with time, before being made digital with Notion last year.

This year, it became a website.

The list now lives at its own address ([https://barts-2026-christmas-list.vercel.app](https://barts-2026-christmas-list.vercel.app/)) with falling snow, a search box, and even a Christmas music playlist that can be toggled. All of this, I built in Muse.

Here is how it was put together, and why I think it points at something bigger.

## Step 1: Build It Like a Real Site

When I told Muse I wanted the list as a website, the first decision was to build it properly: a real code repository, deployed on Vercel, live at its own address. Not a screenshot of a list, not a page that disappears when an app closes. Every change is a real update to the site, and the link I send my family is just a link. No logins, no app to install.

## Step 2: Feed It One Link at a Time

The list went in the way I actually shop: one find at a time. I would send Muse a link, name the size or variant and the category, and it would add the item, check it had appeared on the live site, and tell me the new count. That rhythm got us to over 100 gifts.

## Step 3: Design It Like a Store

A large list of items needs navigation, so the homepage is a grid of category tiles, one for each category, each with its own page, plus a browse-all view and a search box. Big Ticket gets its own treatment: a dark green panel with a white serif title and a gold underline, because the most unrealistic gift ideas should get a bit of special treatment visually - why not? Most of the design direction happened from my phone, one screenshot at a time: move this, match that exactly, make this one look like that one.

## Step 4: Add the Parts a List Cannot Do

This is where a website earns it. Snow falls across the whole site. Five Christmas carols, public-domain recordings performed by the US Air Force Band, sit behind a small music popup that slides up ten seconds after the page loads, with play and pause, a dismiss button, and a little floating toggle if you close it while the music is playing.

## Step 5: Fix What Breaks

At one point the music simply stopped working, with no error and no explanation. The cause turned out to be a matter of ordering: the audio element sat below the script that controlled it, so the script ran, found nothing, and died quietly. Moving the element above the script fixed it. I include that story because it is the honest shape of building this way. Most of it is fast and fun, then something breaks in a way that takes real debugging, and Muse does that part too, as long as you show it the symptom.

## The Takeaway

The list is a joke I take seriously enough to put meaningful effort into it, but the point underneath it is something that really gives me a sense of where AI is heading for the average person.

AI tools like Muse mean nothing ever needs to be basic or boring again. Your Christmas wishlist can be a website with snow falling and Christmas music playing. Your workout routine can go from your phone’s notes app into a custom-built app. If you’re posting food reviews on Instagram, the marginal cost of synthesizing those posts into a bespoke website with quality blogs is low. Instead of paying for SaaS, you can custom-build bespoke software for your business, fine-tuned to your exact needs.

For years, the bespoke version of anything was the expensive version, so most of us settled for the generic tool and bent our habits around it. And god forbid you try to build multiple related “products” in parallel, that was seen as a lack of focus, a way to squander resources, and ultimately spin your wheels while pursuing progress.

That trade is flipping. The custom thing, the one shaped exactly like the job, is increasingly the easy thing to make. And you can make everything you want, all at once.

My Christmas list is a small, silly proof of that. And as a bonus, my grandma thinks I’m a genuis for building it, and said she “let the music play for an hour or so” on the site.

While I’m certainly no genius, being able to leverage Muse to give a joyful experience to one of the most important people in my life is priceless, especially around the holidays.

So if you’re deep in preparation for the holidays, I encourage you to spend some time trying to build something new. You’ll learn a thing or two (I sure did), and if you ask me, your list deserves better than a notes app.
