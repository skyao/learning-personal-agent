---
title: "Personal Agent 分析"
linkTitle: "分析"
weight: 1
menu:
  main:
    weight: 30
    pre: <i class='fas fa-book'></i>
date: 2026-11-04
cascade:
- type: "docs"
description: >
  按主题分类分析 Personal Agent
---


| 主题 | 一句话结论 |
| --- | --- |
| [运行环境]({{< relref "/analysis/runtime" >}}) | 10 个产品以厂商云端环境为主、WorkBuddy 以用户电脑为主；「全天候」普遍是状态常驻、计算按需；隔离的共同做法是把凭据放在智能体环境之外；云端浏览器常被拦截，各家转向借用户的浏览器或公开身份 |
| [记忆与上下文]({{< relref "/analysis/memory" >}}) | 上下文大多来自所属平台的账号；记忆形态从可读可改的文件到看不见的厂商笔记都有；断开、关闭、「不再提及」普遍不等于删除；Dots 仍不能查看单条记忆，Grok Bot 只能在聊天中管理 |
| [持续执行]({{< relref "/analysis/continuous-execution" >}}) | 12 个产品都能按时间表在后台工作，分歧在事件触发、平台自发检查和无人在场时的批准；频率的实际上限是用量，主动消息缺少硬性控制 |
| [连接器]({{< relref "/analysis/connectors" >}}) | 连接器多继承宿主生态（ChatGPT、Claude、Cursor、Microsoft 365、Google），授权按读写划线、停在账号级，浏览器会绕过连接器的限制；能办成多少事取决于服务方开不开门，商家通道与 Poppy 协议刚起步 |
| [交互渠道]({{< relref "/analysis/channels" >}}) | 多数以自有 App 或宿主平台为主入口，再向消息应用、团队工具和电话延伸，只有 Instinct、Poke 只住在消息里；消息渠道的门握在苹果、Meta、运营商和微信手里；智能体对外用自己的邮箱号码还是用户的账号分两条路线，代打电话 9 月起成为标配但只打给商家 |
| [设备]({{< relref "/analysis/devices" >}}) | 10 个产品在厂商云端执行，终端退为入口、数据源和审批器；用户电脑正成为可选的第二执行场所（Dots、Grok Bot、Gemini Spark）；手机与 Mac 的本地权限由操作系统决定并开始收紧；手表、眼镜、车只做提醒和确认；只有 Meta 做了专用硬件 Muse Charm，业内多把 Agent 硬件看作过渡形态 |
| [模型]({{< relref "/analysis/models" >}}) | 有自家模型的厂商只用自家模型、不让用户选，第三方模型或固定一个、或按任务路由，只有 WorkBuddy、Gemini Spark 让用户自选；模型被用作订阅分层与降本手段；基准里模型差距大，但从业者多认为产品瓶颈已在模型之外 |
| [安全]({{< relref "/analysis/security" >}}) | 付款与对外发送是共同的硬关卡，其余动作的审批正从用户逐项确认转向模型之外的审查模型；凭证不进模型、付款改用一次性卡与钱包令牌；提示注入无人宣称解决，事件集中在 Muse、Grok Bot、Instinct，责任由条款留给用户 |
| [隐私]({{< relref "/analysis/privacy" >}}) | 多数产品的训练、保存、删除规则沿用宿主账户；个人默认训练或看设置、企业默认不训练；断开不等于删除、删除不等于忘记，保存期限普遍不公开；他人信息是共同薄弱处，争议与监管集中在 Muse；欧洲是开放范围的分界线，国内 42 号文要求调用应用须经应用方同意 |
