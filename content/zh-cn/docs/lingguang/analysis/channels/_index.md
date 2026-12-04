---
title: "蚂蚁灵光：交互渠道"
linkTitle: "交互渠道"
weight: 50
analyzedAt: 2026-12-04
sourcesUntil: 2026-12-03
description: >
  灵光的主入口是灵光 App 与 LingGuang.com，提醒默认只在 App 内。2026-11-12 起可通过微信 ClawBot 在微信私聊、通过 QQ 机器人在 QQ 私聊和群聊里给灵光派任务、收回复，这是它第一次有 App 以外的对话渠道；灵光没有自己的号码或邮箱。
---

## 概要

- 主入口是独立的灵光 App（iOS、Android）和网页版 LingGuang.com，首页是聊天框，另有「我的生活」「帮我管」两个事务入口。支持语音对话和摄像头识别。
- 提醒默认只在 App 内：OFweek 一周实测发现，不显式要求系统推送时只在 App 内提醒，容易漏看。
- 2026-11-12 起，官方新增微信 ClawBot 与 QQ 机器人两个连接器：可在微信私聊里发任务、收回复，在 QQ 私聊和群聊里处理消息、经确认后定时推送。这是资料中灵光第一次有 App 以外的对话渠道，但还没有实测。
- 11-20 新增企业微信连接，功能未展开。
- 灵光没有自己的电话号码、邮箱或社交账号，对外沟通都借用户已授权的账号（钉钉、飞书、邮箱），而这些「发出去」的动作需要用户确认或被拦截（见[安全]({{< relref "/docs/lingguang/analysis/security" >}})）。

## App 与网页

App Store 简介写明支持语音对话和摄像头识别，最低要求 iOS 15.0（[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})）。2.0 把原来的「对话」tab 改名「灵光」，新增「我的生活」（[三哥：1.0 与 2.0]({{< relref "/docs/lingguang/sources/community/2026-10-13-chanpinbiji-1-0-vs-2-0" >}})）；OFweek 描述首页分为「我的生活」（当下待办）和「帮我管」（长期托管）两个入口（[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})）。霞光AI实验室称首页是聊天框，「乍一看，和豆包没有太大区别」（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})）。

林怿在访谈中称，灵光 1.0 就做 GUI 与对话的结合，2.0 延续这一点，他认为 GUI 不会消失，「点击可能比说话更方便」，输入多模态、输出结构化（[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})）。银杏科技的实测也提到，灵光的交付以类似看板的结构化卡片呈现（[银杏科技]({{< relref "/docs/lingguang/sources/media/2026-11-24-yinxing-lingguang-2-butler" >}})）。

## 提醒默认留在 App 内

任务完成或有变化时，App 弹窗或通知栏提醒，点击回到对应对话（[智东西]({{< relref "/docs/lingguang/sources/media/2026-10-28-zhidx-lingguang-2-hands-on" >}})、[光子星球]({{< relref "/docs/lingguang/sources/media/2026-10-27-guangzixingqiu-three-life-cases" >}})）。OFweek 一周实测发现，「若不显式要求系统推送，它默认仅在 App 内提醒，容易造成漏看」（[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})）。上一轮分析时，资料中的通知都发生在灵光 App 内。

## 微信与 QQ：11-12 起的消息渠道

据雷峰网刊发的灵光官方消息，11-12 新增六个连接器，其中两个是消息渠道（[雷峰网：六项连接器]({{< relref "/docs/lingguang/sources/media/2026-11-12-leiphone-six-connectors" >}})）：

| 连接器 | 官方描述的能力 |
| --- | --- |
| 微信 ClawBot | 在微信私聊中发送任务、接收回复，查询消息记录和发送状态 |
| QQ 机器人 | 私聊和群聊消息处理、主动通知、经确认的定时推送，示例是在 QQ 群里说「每天上午 9 点在群里推送今日提醒」 |

11-20 又新增企业微信，稿件只把它归在办公类，没有说明是否能作为对话渠道（[雷峰网：54 项]({{< relref "/docs/lingguang/sources/media/2026-11-20-leiphone-seven-connectors" >}})）。

在此之前，评测者都把「没有微信入口」视为灵光的短板：霞光AI实验室称 Today AI 可借微信这个高频入口收发消息，灵光没有（[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})，11-04）；OFweek 在 11-11 仍把微信列为缺席的高频应用（[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})）；中国テック番犬称学校微信群的通知因为没有官方 API 难以自动化（[中国テック番犬]({{< relref "/docs/lingguang/sources/media/2026-11-17-ant-lingguang-2-delegation-3-day-retention" >}})）。微信 ClawBot 是私聊渠道，能否读取微信群消息，资料没有说明。

## 没有自己的身份

资料中灵光没有自己的号码、邮箱或社交账号。它对外发消息都借用户授权的账号：钉钉、飞书回复在实测中要用户确认或被拦截，发短信要在对话框里多确认一轮（[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})、[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})、[极客公园]({{< relref "/docs/lingguang/sources/media/2026-10-31-geekpark-lingguang-2-hands-on" >}})）。QQ 机器人的群推送也写明「经确认」（[雷峰网：六项连接器]({{< relref "/docs/lingguang/sources/media/2026-11-12-leiphone-six-connectors" >}})）。

推断：微信 ClawBot 和 QQ 机器人让灵光从「用户打开 App 才能用」扩展到在常用聊天工具里派任务，正好补上评测者此前指出的入口短板；但官方稿只列了能力，没有使用门槛、机器人以什么身份出现、能否进群等细节，实际效果要等实测。

## 资料缺口

- 微信 ClawBot、QQ 机器人的实测：如何绑定、以什么身份出现、能否进入微信群、消息延迟。
- 企业微信连接器的具体能力。
- 系统推送的默认设置与调节方式。

## 主要资料

- 官方：[App Store 页]({{< relref "/docs/lingguang/sources/official/2026-11-05-app-store-listing" >}})，App 与网页入口。
- 媒体：[雷峰网：六项连接器]({{< relref "/docs/lingguang/sources/media/2026-11-12-leiphone-six-connectors" >}})，微信 ClawBot 与 QQ 机器人；[雷峰网：54 项]({{< relref "/docs/lingguang/sources/media/2026-11-20-leiphone-seven-connectors" >}})，企业微信；[OFweek]({{< relref "/docs/lingguang/sources/media/2026-11-11-ofweek-lingguang-hands-on" >}})，提醒默认在 App 内、微信缺席；[硅谷101：林怿访谈]({{< relref "/docs/lingguang/sources/media/2026-11-12-guigu101-linyi-interview" >}})，GUI 与对话结合；[中国テック番犬]({{< relref "/docs/lingguang/sources/media/2026-11-17-ant-lingguang-2-delegation-3-day-retention" >}})，微信群通知难以自动化。
- 行业：[霞光AI实验室]({{< relref "/docs/industry/sources/media/2026-11-04-xiaguang-lingguang-today-alice" >}})，与 Today AI 的微信入口对照；[光锥智能]({{< relref "/docs/industry/sources/media/2026-11-03-lingguang-vs-today-hands-on-tmtpost" >}})，发短信需确认。
- 社区：[三哥：1.0 与 2.0]({{< relref "/docs/lingguang/sources/community/2026-10-13-chanpinbiji-1-0-vs-2-0" >}})，2.0 的界面变化。
