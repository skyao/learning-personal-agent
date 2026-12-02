来源：https://www.allthingsmuse.com/articles/muse-tens-of-millions-graviton-cores/
取文：2026-12-01，直接下载

In his re:Invent keynote, AWS CEO Matt Garman said Meta's Muse agent runs on tens of millions of Graviton cores, Amazon's own ARM server processors, under an April deal that made Meta one of the largest Graviton customers in the world.

Muse runs on tens of millions of AWS Graviton cores, AWS CEO Matt Garman said during his keynote at re:Invent in Las Vegas on Tuesday.

“One customer that leans heavily on Graviton for powering their agents is Meta,” Garman said. “Their agent, Muse, which launched just a few months ago, uses tens of millions of Graviton cores to power the agentic workflows behind Muse, enabling them to scale efficiently to billions of people worldwide.”

Graviton is Amazon’s own line of server processors, built on ARM designs and sold on efficiency, more computing work for every watt of power. The current generation, Graviton5, packs 192 cores onto a single chip, so tens of millions of cores adds up to hundreds of thousands of processors running Muse’s agent work. Garman said Graviton is used by more than 180,000 customers, including over 98 percent of AWS’s top 1,000 EC2 customers. AWS is also installing more Graviton capacity than all of its other CPUs combined because customers keep asking for it, [Constellation Research reported](https://www.constellationr.com/insights/news/aws-trainium-graviton-nitro-aimed-one-thing-lowering-ai-costs).

## Agents Are CPU-Hungry

Garman called agents “the new super users of our services” and said they “bring traffic patterns and load that our existing systems were just never built for.” A chatbot’s heavy lifting happens inside the AI model, on GPUs. An agent spends much of its time on ordinary processors instead, breaking a request into steps, planning the next one, running code, checking results, and storing what it learned. AWS put it plainly on a keynote slide: “Agentic workflows are CPU-heavy.”

![AWS CEO Matt Garman on stage at re:Invent in front of a slide reading 'Agentic workflows are CPU-heavy,' with agent orchestration, reasoning, code execution, and result evaluation each shown running on CPU](images/img-01-740d50.webp)

Garman on stage at re:Invent, in front of a slide breaking an agent workflow into steps that run on CPUs. (Photo: Constellation Research)

## The April Deal Behind the Keynote Line

Meta signed the agreement in April, announcing it would bring tens of millions of Graviton cores into its compute portfolio and become one of the largest Graviton customers in the world. The first workloads were CPU-intensive agentic AI, real-time reasoning, code generation, search, and multi-step task orchestration. “Expanding to Graviton allows us to run the CPU-intensive workloads behind agentic AI with the performance and efficiency we need at our scale,” Santosh Janardhan, Meta’s head of infrastructure, said at the time.

Neither company said in April which products those cores would run. Garman’s keynote answered that for Muse. The Graviton capacity is part of a wider mix of hardware Meta is assembling for its agent, including its own data centers and custom chips, Nvidia’s Grace processors, a data center CPU built with Arm, and [AMD’s EPYC processors, which power computing environments behind Muse](/articles/amd-meta-muse-epyc-helios-partnership/).

## The Footprint Behind the Growth

Evercore ISI puts [Muse at 5.2 million daily active users in late November](/articles/muse-5-2-million-daily-active-users/), with downloads running at about 600,000 a day. Each of those users can hand the agent tasks that keep processors busy long after a chat ends, researching, comparing prices, and working through multi-step errands. That work has to run somewhere, and Meta is renting a large share of it from Amazon.

Garman also used the keynote to launch six new Graviton5 instance types for agent workloads. Muse, only a few months old, was the consumer product he chose to name from the stage.
