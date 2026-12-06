来源：https://yoheinakajima.com/birth-of-babyagi/
取文：2026-12-06，直接下载

**Backstory**

Fascinated by the #HustleGPT movement, where people are using ChatGPT as their cofounder, I asked myself if we could build an “AI founder” that could run a company autonomously. I came up with a base architecture, which I described to ChatGPT and started building. About 50 prompts later, I shared [this working prototype](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=e97b50e85b&e=1666b938f5).

Interestingly, I found that you could provide any objective (not just to start a company). You can see it researching various ways to make the world a better place [here](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=968c497282&e=1666b938f5).

**Initial Response**

The response was wild. It started with one friend calling it AGI, then another calling it Skynet, then the AI doomers found it. I jokingly asked the autonomous agent to [create as many paperclips as possible](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=a1aba5e054&e=1666b938f5) – interestingly, it found out about the AI paperclip apocalypse and started by generating a safety protocol. This got [picked up](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=199b5f7452&e=1666b938f5) by the author of the theory himself, who liked the AI’s approach to safety.

[![](images/img-01-a8a34b.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image.png)

**Task-Driven Autonomous Agent**

After some AI safety reading, and speaking with folks – I decided to share how it was built, introducing it as the “[Task-Driven Autonomous Agent](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=9da0e1ffef&e=1666b938f5)“.

You can read the above thread for details, but here’s how it works: the user provides an initial objective and task. An execution agent completes the task, a task creation agents creates follow-up tasks based on the result, and a prioritization agent adjusts the task list before sending the next task to the execution agent. We store task/result pairs in Pinecone as embedded vectors, and pull the most relevant ones as context for task execution and creation. It’s a simple architecture that allows for an AI agent to continually create and execute tasks.

[![](images/img-02-e00d7e.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image-1.png)

**Future Improvements**

The initial version only used a search capability, but we’ve since then added Zapier NLA, which allows the agent to connect with a number of apps – we’ve already tested it’s ability to look up information from our Airtable CRM, create and update Google Drive files, and text us when it needs help. Still lots of work to do before these work seamlessly together.

[![](images/img-03-9c375b.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image-2.png)

Some more core improvements to be made include adding safety/security measures, tracking task serialization, running parallel tasks, and adding a module to gather live updates such as checking emails and texts for new tasks and information.

[![](images/img-04-a7ca7d.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image-3.png)

**Fun Fact: It was all ChatGPT**

What’s most fascinating about this whole ordeal is that the entire project, including code, research paper, flow chart, and Twitter thread took about 3 hours over the course of two days.

ChatGPT (GPT-4) wrote the code (about 50 prompts). I fed the code to ChatGPT to write the research paper. The code was also used to generate two of three flow charts in the paper (I generated the one with colors). Finally, the research paper was used to generate the tweet.

[![](images/img-05-9c9e96.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image-4.png)

**Did we build AGI?**

No, I don’t think so. Though what we did do was share one of the first publicly available processes describing how to build a perpetually autonomous agent using available technology. This has led to incredible conversations, insights, and something new and fun to work on. Some people seem to think this is AGI, and it is fascinating to [compare our agent to Yann LeCun’s AGI proposal](https://untapped.us8.list-manage.com/track/click?u=c13e63263a3831f6570cdd541&id=c44e09432a&e=1666b938f5).

[![](images/img-06-c5c669.png)](https://yoheinakajima.com/wp-content/uploads/2023/05/image-5.png)

---
