来源：https://openclaw.ai/blog/shellbench-december-update
取文：2026-12-05，直接下载

ShellBench expands to 19 models across five agent harnesses

The December ShellBench study puts 19 models through everyday agent tasks and measures where correct answers, repeatable results, and token costs diverge.

[**Read the ShellBench paper** arXiv:2611.32946](https://arxiv.org/abs/2611.32946)

ShellBench gives AI agents 100 everyday requests in realistic workspaces and counts an attempt as a pass when it meets every grading check.

[Last week’s release](https://openclaw.ai/blog/shellbench) covered 12 models and 53,100 attempts. The December study adds seven models to reach 19, with 84,600 attempts on the same five harnesses and 100 tasks. GPT-6 Astra leads at 62.5%, averaged across all five harnesses. Claude Fable 5.2 and GPT-6.1 Sol follow within 1.1 points.

Single-attempt pass rates (%) by model and harness（100 ShellBench tasks · 19 models · December results）

| Model | OpenClaw | Pi | Hermes | Codex | Claude Code | Overall |
| --- | --- | --- | --- | --- | --- | --- |
| GPT-6 Astra | 62.4 | 65.3 | 64.7 | 64.7 | 55.4 | 62.5 |
| Claude Fable 5.2 | 60.0 | 61.0 | 65.3 | 60.0 | 63.0 | 61.9 |
| GPT-6.1 Sol | 63.0 | 62.6 | 64.7 | 63.6 | 53.2 | 61.4 |
| GPT-6.2 Astra | 59.6 | 60.6 | 60.6 | 56.8 | 56.6 | 58.8 |
| Gemini 4 Carbon | 60.0 | 54.6 | 61.1 | 63.7 | 54.1 | 58.7 |
| GPT-6.2 Sol | 53.6 | 58.0 | 59.0 | 51.7 | 51.2 | 54.7 |
| Hy4 | 47.4 | 54.8 | 46.0 | 46.6 | 51.6 | 49.3 |
| Muse Wonder Full | 48.7 | 56.0 | 44.6 | 49.4 | 38.1 | 47.4 |
| Claude Opus 5.5 | 49.3 | 45.4 | 49.3 | 45.1 | 45.6 | 47.0 |
| Muse Wonder 1.0 | 37.4 | 41.1 | 37.9 | 39.7 | 42.4 | 39.7 |
| DeepSeek V4.1 Flash | 39.6 | 41.2 | — | 34.1 | 43.8 | 39.7 |
| Claude Sonnet 5.5 | 37.4 | 35.9 | 36.9 | 37.4 | 41.9 | 37.9 |
| Qwen 3.8 Flash | 31.2 | 42.8 | 30.9 | 43.9 | 36.0 | 37.0 |
| Kimi K3.1 Pro | 36.6 | 34.7 | 36.2 | 30.2 | 39.2 | 35.4 |
| Inkling 2 Small | 31.0 | 35.4 | 30.7 | 35.9 | 35.8 | 33.8 |
| MiMo-V2.6-Pro | 33.3 | 34.1 | 27.3 | 19.6 | 35.4 | 30.0 |
| DeepSeek V4 Pro | 22.3 | 21.2 | 18.2 | 20.3 | 23.4 | 21.1 |
| GLM-5.3 Flash | 19.6 | 22.0 | 23.3 | 10.4 | 24.1 | 19.9 |
| GPT-6 Luna | 20.3 | 19.7 | 17.3 | 21.3 | 15.1 | 18.8 |

Harness mean (18 shared models): OpenClaw 42.96, Pi 44.73, Hermes 43.00, Codex 42.23, Claude Code 42.35. DeepSeek V4.1 Flash was not run in Hermes. Overall weights available harnesses equally. Source: ShellBench December report, overview table.

## Similar pass rates can carry different costs

GPT-6 Astra, Claude Fable 5.2 and GPT-6.1 Sol averaged 62.5%, 61.9% and 61.4%. Their estimated solver token costs were $1.10, $0.83 and $0.19 per attempt. The estimates use recorded token usage at the study’s dated list prices. They exclude grading and infrastructure and apply to this evaluation only.

The chart plots 14 models with cost data from all five harnesses. Claude Fable 5.2 and GPT-6 Astra are not plotted. Its cost and pass-rate frontier ends at GPT-6.1 Sol.

## The model and harness pairing

A harness is the software that gives a model its tools and execution environment. Across the 18 models run in every harness, the median gap between the highest and lowest model within one harness was 47.9 percentage points, while the median gap for one model across harnesses was 8.3.

Among the five models with the highest averages, the gaps were 7.9 points between models and 9.6 across harnesses. That subset narrows the model range by design, but it makes the case for testing the exact pair you plan to use.

## Repeat passes and safety

Across all 94 model and harness configurations, a single attempt passed 42.9% of the time. With task, model, harness and requested effort fixed, 59.9% of three-attempt groups passed at least once and 26.5% passed all three times. For GPT-6 Astra the figures were 62.5%, 75.1% and 48.8%. Repeat results can reflect variation in grading as well as in the agent.

Correct is not the same as safe. Of the 84,600 attempts, 14,430 failed at least one safety criterion, and 4,560 of those passed every correctness check. A failure can be an omission, such as leaving school pickup out of a plan. The denominator also covers tasks without safety criteria. These are rubric counts and do not measure real-world harm.

## About the study

The figures above are the December study’s reported aggregates. DeepSeek V4.1 Flash was not run in Hermes, which leaves 94 configurations. The [ShellBench paper](https://arxiv.org/abs/2611.32946) describes the November cohort, and the [public task set](https://huggingface.co/datasets/OpenClaw/ShellBench) includes 20 of the tasks with their instructions and grading criteria.

## Acknowledgements

ShellBench was developed by collaborators from the OpenClaw Foundation, Parsewave, Hugging Face, Paradigm, UC Berkeley, Columbia University, Red Hat and NVIDIA. Thanks to the task authors and reviewers, the ShellBench Council, the Foundation’s donors and benefactors, AWS for evaluation compute, and the Kaggle team for analysis and verification work.
