---
title: "Muse 云端浏览器的两个出口：数据中心回线与家庭宽带"
linkTitle: "云浏览器双出口"
date: 2026-11-28
originalTitle: "Museのクラウドブラウザには出口が2つある ―― Environment 1と2を実測したら、データセンター回線と家庭向け回線だった"
sourceUrl: "https://muse.emma-muse.com/articles/cloud-browser-env"
author: "えま"
publisher: "えまのMuse活用ガイド"
language: ja
fidelity: 全文
translation: 已翻译
collectedAt: 2026-11-28
tags: [运行环境, 实测评测]
products: [muse]
dateNote: "按日本时间记 2026-11-28"
---

{{< source-info >}}

**收录说明**：直接下载全文（div.article-body 容器）；头图为装饰图，未收。

**内容摘要**：2026 年 11 月 28 日 14 时 41 分（日本时间），作者在 Muse 云端浏览器的 Environment 1 与 Environment 2 同时打开 ipinfo.io 实测并记录显示值。Environment 1 为 IP 104.29.193.*、AS13335 Cloudflare, Inc.、仙台显示、无 hostname；Environment 2 为 IP 121.115.9.*、AS4713 NTT DOCOMO BUSINESS, Inc.、弘前显示、hostname 含 plala.or.jp。作者据此判定 Environment 1 为数据中心系、Environment 2 为家庭宽带系。切换环境不保留登录状态、IP 无固定保证、官方无出口 IP 一览；数据中心系 IP 易被 bot 对策拦截，两环境来回切换易被判为可疑登录。

**保留理由**：提供了两环境出口 IP、ASN 与 hostname 的同期实测值，以及切换环境不保留登录状态、IP 无固定保证、官方无出口 IP 一览的记录。

---

※本文基于 2026 年 11 月 28 日时的实测。出口 IP 不保证固定，今后可能变化。

本文的结论

- 环境有两套：Muse 的云端浏览器有 Environment 1 与 Environment 2 两个环境，每项作业都可以选其中哪一个。
- 出口性质完全不同：Environment 1 的出口是 Cloudflare（数据中心／CDN 系），Environment 2 的出口是ぷらら（plala）的家庭宽带系。
- 分用能成为对策：按站点固定环境，在涉及登录的作业中不来回切换环境，是避开拦截与异常登录判定的实务对策。

## 实测方法与结果

在云端浏览器的各个环境里打开 IP 地址确认服务 ipinfo.io（<https://ipinfo.io/json>），原样记录显示出来的值。这不是推测或过去的值，而是 2026 年 11 月 28 日 14 时 41 分（日本时间）在两个环境同时进行的实测。

- IP 地址
  - **Environment 1**：104.29.193.\*（末尾掩去）
  - **Environment 2**：121.115.9.\*（末尾掩去）
- hostname（主机名：网络上的设备名）
  - **Environment 1**：无记载
  - **Environment 2**：i121-115-\*-\*.s41.a009.ap.plala.or.jp（部分数字掩去）
- 国家与地区
  - **Environment 1**：JP（宫城县仙台市附近）
  - **Environment 2**：JP（青森县弘前市附近）
- org / ASN（网络的识别编号与组织名）
  - **Environment 1**：AS13335 Cloudflare, Inc.
  - **Environment 2**：AS4713 NTT DOCOMO BUSINESS, Inc.

补充一点，两者的时区都是 Asia/Tokyo。另外，Environment 2 是家庭回线池的出口，所以 IP 地址末尾、hostname 中的数字这类可能定位到具体线路的高精度信息，本文予以掩去。

还有，这些 IP 地址不是用户个人家里回线的地址。它们是云端浏览器这一共用基础设施的出口，并不具有把用户住址或家里线路透露给访问目标的性质。

## 判定的依据——为什么能说是「数据中心系」与「家庭系」

### Environment 1 ＝ 数据中心系

- **org 是 Cloudflare（AS13335）**：Cloudflare 是 CDN（内容分发网）与云基础设施的运营商，在官方 IP Ranges 页面上公开自家使用的 IP 地址段。它不是面向家庭的互联网接入服务。
- **没有 hostname**：家庭回线通常会像后文所述那样，带上像是用户线路的反向解析名（由 IP 地址反查得到的域名），而这里连显示本身都没有。

从这两点，判定 Environment 1 的出口是数据中心／云基础设施侧的线路。即便显示的地名是仙台，也不意味着实体是普通家庭的线路。

### Environment 2 ＝ 家庭宽带系

- **hostname 是 plala.or.jp**：ぷらら（plala）是 NTT DOCOMO 作为「ドコモ光」提供商向个人介绍的互联网接入服务。
- **hostname 的形状是用户线路型**：把 IP 地址的数字原样嵌进去的反向解析名，是 ISP（互联网接入运营商）给用户线路分配时的典型模式。
- **ASN 的种类是 ISP**：AS4713（NTT DOCOMO BUSINESS, Inc.）在 ASN 数据库上也登记为种类「isp」，是包含 OCN 等在内的大型 NTT 系网络。

从这三点，判定 Environment 2 的出口是家庭宽带系的分配。不过，出口背后是提供方的合约线路还是别的形态，这种内部构成无法通过外部测量确认。这一点不做断定。

## 作为规格应当掌握的点

- **环境以作业（窗口）为单位决定**：开始新的浏览器作业时选 Environment 1 或 Environment 2，该作业就在选定的环境里进行。
- **换环境时按状态不会继承来理解**：中途切换环境，已打开的标签页、输入到一半的内容、登录状态都不保证会原样带过去。实质上等于重新打开。
- **不同作业可以并行**：按站点分别作为不同作业启动，就能分用 Environment 1 与 Environment 2 并行进行。
- **出口 IP 没有固定保证**：本次的值是实测时点的值。把 IP 地址登记进白名单（允许列表）这类用法不适合这个浏览器。
- **未能确认官方的出口 IP 一览**：在笔者的确认范围内，没有找到官方把 Muse 云端浏览器的出口 IP 或各环境的线路种类列成一览的资料。正因如此，有必要时自己实测确认才有意义。

## 注意点——可能发生什么

- **数据中心系容易被拦**：像 Environment 1 这样的云基础设施 IP，在 bot 对策严格的站点上，CAPTCHA（选图等人类认证）会变多，或访问本身受到限制。这是因为该 IP 段作为自动访问的来源而为人所知。
- **来回换环境会看起来像异常登录**：用同一账号在短时间内往返于 Environment 1（显示仙台、Cloudflare）与 Environment 2（显示弘前、ぷらら），在服务侧看来就是「来自另一条线路的可疑登录」，可能成为追加确认或临时锁定的起因。
- **位置显示不能照字面接受**：与 IP 地址绑定的地名是推定值，Environment 1 的「仙台」不过是 Cloudflare 网在登记与推定上的位置，与用户的当前位置无关。
- **是共用出口**：共用基础设施的出口 IP 有可能与其他用户共享。共享 IP 的评价（信誉度）不由你一个人的行为决定，这一点在数据中心系上尤其需要意识到。

## 对策方法——靠运营固定下来

比起改技术设置，靠使用规则来对策更现实。

- **按站点／账号固定环境**：涉及登录的站点先定好用哪个环境，作业中途不切换。
- **重要账号不在云端浏览器里处理**：银行、支付、核心账号用用户本人设备上的浏览器。这样能直接使用本人的线路与登录状态，不会因 IP 不同而被拦（弹回）。
- **只在被拦时换环境，并从头重来**：只有在按数据中心判定进行不下去时，才在另一个环境重新打开，登录也在那个环境重新做。不要在两个环境同时打开同一账号。
- **把实测值当作「当时的値」**：不要以过去测到的 IP 为前提做判断。出问题时，先重新测出口 IP，再想对策。
- **用对 Muse 的请求来指定**：应用界面上并没有环境切换开关，但在聊天里说「这个站点用 Environment 2 打开」，它就会按该指定进行作业。

## 也可以在自己的环境里确认

同样的确认，在你自己的 Muse 上也能复现。

1. 请 Muse「在云端浏览器的 Environment 1 打开 https://ipinfo.io/json，报告 IP 地址、hostname、国家、org」。
2. 在 Environment 2 也做同样的请求。
3. 比较两个结果，从 org / ASN 和 hostname 读出线路的种类。

结果与本文不同，也不一定说明本文错了。出口会随时期与状况变化，你自己的实测才是当时你那个环境下的正确答案。

## 小结

- **两环境的实测**：Muse 的云端浏览器有 Environment 1 与 Environment 2，在 2026 年 11 月 28 日的实测中，前者是 Cloudflare 的数据中心系，后者是ぷらら的家庭宽带系。
- **差异会作用到实务上**：被拦的容易程度、被判定为异常登录的容易程度都因环境而变。
- **对策在运营**：按站点固定环境、重要账号用本人设备处理、数值重新实测。这三点能避开大部分麻烦。

## 出处

- **实测**：在 Muse 云端浏览器的 Environment 1 / Environment 2 打开 ipinfo.io（<https://ipinfo.io/json>）取得（2026 年 11 月 28 日）
- **Cloudflare IP Ranges（官方）**：<https://www.cloudflare.com/en-gb/ips/>
- **plala（ドコモ光・NTT DOCOMO 官方）**：<https://www.docomo.ne.jp/hikari/provider_list/plala/>
- **ASN 的种类信息**：AS4713 登记为种类 isp（在 IP to ASN Database 等确认）
