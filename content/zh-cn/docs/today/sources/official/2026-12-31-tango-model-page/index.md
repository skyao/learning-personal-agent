---
title: "Tango——面向实时交互的个人全模态模型"
linkTitle: "Tango 模型页"
date: 2026-12-31
sourceUrl: "https://tango.todayai.cn/"
author: "Today AI"
publisher: "Today AI"
language: zh
fidelity: 节选
translation: 不需要
collectedAt: 2026-12-31
tags: [模型, 运行环境]
products: [today]
dateNote: "页面无发布日期，以收集日期落页。"
---

{{< source-info >}}

**收录说明**：直接下载抽取仅取得页面评测部分（其余为脚本渲染），标为节选；评测数字中 0 为前端占位，以正文文字为准。

**内容摘要**：首次系统披露全双工模型架构：400ms 决策分支、独立输出分支、历史回填、delegate(query) 后台委派、训练数据构建与评测。

**保留理由**：与 Personal Agent 明确相关的模型架构披露。

---

真实应用评测

### Omni-Life

400 段真实录制的日常片段：297 段需要 Tango 在用户还来得及应对前主动提醒，103 段则考验它在无需多言时能否保持安静。

**0** 段需主动介入
**0** 段需保持沉默

**0**%

**主动介入成功率**297 段中完全做对 83 段；其余 6 个对比模型最高仅 9.76%。

Tango*27.95*

MOSS-VL*9.76*

Tango Lite*8.08*

Qwen*4.71*

Venus*3.70*

**首次正确预警耗时**片段开始后经过的秒数 · 0–15 s

前方井盖缺失

**1 s**Qwen · MOSS-VL：未预警

孩童靠近插座

**6 s**Qwen · MOSS-VL：未预警

户外高温暴晒

**4 s****Qwen**

老人不慎跌倒

**4 s****MOSS-VL**

小狗抓挠耳朵

**7 s****Venus****Qwen****Gander**

Tango其他模型

整段准确率主动介入成功恰当沉默成功
