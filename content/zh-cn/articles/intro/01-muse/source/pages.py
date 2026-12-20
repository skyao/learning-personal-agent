"""01 Meta Muse 的全部页面：演讲版（deck.py）和配图版（figures.py）共用这些页面函数。

每个页面函数只画内容区（y 约 1.25 到 6.85），标题和页面框架由调用方加：
演讲版用 talk_frame（面包屑、标题、页脚），配图版用 figure_frame（只有标题）。
数据全部取自文章正文，截至 2026 年 12 月 14 日。
"""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[6] / "skills/write-blog/scripts"))
from slides import *  # noqa: E402,F403


def edge(cx, cy, hw, hh, tx, ty, pad=0.08):
    """从矩形中心 (cx, cy) 指向 (tx, ty) 的射线与矩形边的交点，外扩 pad。"""
    dx, dy = tx - cx, ty - cy
    k = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
    n = (dx * dx + dy * dy) ** 0.5
    return cx + dx * k + dx / n * pad, cy + dy * k + dy / n * pad


# ---------- 1 时间线 ----------
def fig_timeline(s):
    d0, d1 = date(2026, 9, 1), date(2026, 12, 16)
    X0, X1, Y = 0.8, 12.6, 3.95

    def X(d):
        return X0 + (X1 - X0) * (d - d0).days / (d1 - d0).days

    # 12 月加速区
    box(s, X(date(2026, 12, 3)) - 0.08, 1.15, X(date(2026, 12, 11)) - X(date(2026, 12, 3)) + 0.16, 5.55,
        fill=PALE_ORANGE, radius=False)
    line(s, X0, Y, X1, Y, color=NAVY, width=2.5)
    for m, name in [(9, "9 月"), (10, "10 月"), (11, "11 月"), (12, "12 月")]:
        x = X(date(2026, m, 1))
        line(s, x, Y - 0.08, x, Y + 0.08, color=NAVY, width=1.5)
        text(s, x + 0.05, Y + 0.05, 0.8, 0.3, name, size=11, color=GRAY)
    text(s, 0.6, 1.25, 4, 0.3, "市场开放", size=13, bold=True, color=NAVY)
    text(s, 0.6, 6.25, 4, 0.3, "产品与商业节点", size=13, bold=True, color=NAVY)

    markets = [  # (日期, 文字, 高度层)
        (date(2026, 9, 8), "美国", 1), (date(2026, 9, 18), "加拿大", 2),
        (date(2026, 10, 23), "日本", 1), (date(2026, 10, 27), "新加坡", 2),
        (date(2026, 11, 5), "墨西哥", 1), (date(2026, 11, 17), "澳大利亚", 2),
        (date(2026, 11, 24), "英国", 1), (date(2026, 12, 3), "巴西", 3),
        (date(2026, 12, 7), "欧盟、瑞士", 2),
    ]
    for d, t, lvl in markets:
        x = X(d)
        y = Y - 0.55 * lvl - 0.25
        line(s, x, y + 0.3, x, Y, color=LIGHT, width=1)
        dot(s, x, Y, 0.15, NAVY)
        lx, al = (x - 1.4, "r") if t.startswith("欧盟") else (x - 0.75, "c")
        text(s, lx, y, 1.5, 0.3, t, size=13, bold=True, color=TEXT, align=al)
        text(s, lx, y - 0.26, 1.5, 0.26, f"{d.month}-{d.day:02d}", size=10, color=GRAY, align=al)
    x = X(date(2026, 12, 10))
    dot(s, x, Y, 0.22, ORANGE)
    line(s, x, Y, x, 1.75, color=ORANGE, width=1.2)
    text(s, x - 2.3, 1.15, 2.55, 0.62,
         [[("12-10 一天开放十余个", {"bold": True, "color": ORANGE})],
          [("韩国、台湾、香港、新西兰、海湾六国、挪威等", {"size": 10})]],
         size=12, align="r")
    text(s, X(date(2026, 10, 20)) - 0.2, 1.35, 3.6, 0.3, "9 月至 12 月初：约两周开放一个市场",
         size=12, color=GRAY)

    events = [
        (date(2026, 9, 20), "亚马逊封堵", 1), (date(2026, 10, 12), "Wonder 模型", 1),
        (date(2026, 10, 21), "Q3：1000 万人设置", 2), (date(2026, 11, 13), "Poppy 1.0", 1),
        (date(2026, 11, 28), "黑五", 2), (date(2026, 12, 1), "Charm 开售", 1),
        (date(2026, 12, 9), "CMA 立案", 3), (date(2026, 12, 11), "PSIVal", 1),
    ]
    for d, t, lvl in events:
        x = X(d)
        y = Y + 0.5 * lvl + 0.15
        line(s, x, Y, x, y, color=LIGHT, width=1)
        dot(s, x, Y, 0.13, GRAY)
        text(s, x - 0.95, y, 1.9, 0.3, t, size=12, color=TEXT, align="c")
        text(s, x - 0.95, y + 0.26, 1.9, 0.26, f"{d.month}-{d.day:02d}", size=10, color=GRAY, align="c")


# ---------- 2 方向总图 ----------
def fig_direction(s):
    cx, cy = 6.67, 3.95
    label_box(s, cx - 1.6, cy - 0.6, 3.2, 1.2,
              [[("免费换规模", {"size": 22, "bold": True, "color": WHITE})],
               [("向交易收费", {"size": 22, "bold": True, "color": WHITE})]], fill=NAVY)
    dirs = [  # (x, y, 标题, 说明)
        (cx - 1.5, 1.25, "收费结构", "免费不锁功能，收入押在交易费"),
        (1.0, 2.75, "购物", "做成交易入口，走商家开的门"),
        (9.35, 2.75, "分发", "Meta 自有应用、广告位、硬件"),
        (2.2, 5.05, "开放节奏", "先铺市场，重功能美国付费先行"),
        (8.15, 5.05, "商家工具链", "小企业版与 Meta One 订阅"),
    ]
    for x, y, t, d in dirs:
        label_box(s, x, y, 3.0, 1.0,
                  [[(t, {"size": 17, "bold": True, "color": NAVY})], [(d, {"size": 12, "color": TEXT})]],
                  fill=PALE_NAVY)
        bx, by = x + 1.5, y + 0.5
        sx, sy = edge(bx, by, 1.5, 0.5, cx, cy)
        ex, ey = edge(cx, cy, 1.6, 0.6, bx, by)
        line(s, sx, sy, ex, ey, color=NAVY, width=1.8, arrow=True)
    cons = [(0.6, 1.25, "成本与增长"), (10.55, 1.25, "效果"), (0.6, 6.3, "安全与平台"), (10.55, 6.3, "隐私与监管")]
    for x, y, t in cons:
        label_box(s, x, y, 2.2, 0.5, t, fill=WHITE, line=ORANGE, color=ORANGE, size=13, bold=True, dash=True)
    text(s, 4.2, 6.35, 5.0, 0.4, "四角虚线框：这条路的四类约束", size=11, color=GRAY, align="c")


# ---------- 3 约束对照 ----------
def fig_constraints(s):
    cols = [
        ("成本与增长", [("约 445 美元", "单用户年成本（摩根士丹利基准情景），Meta 每用户年收入约 70 美元"),
                     ("< 1%", "第 13 周日活周增速（Sensor Tower）")]),
        ("效果", [("27.6%", "最强的 Wonder Full 在 PSIVal 的平均通过率"),
                ("B- 对 B+", "Merkle 信用卡购物：Muse 对 Dots"),
                ("11 次", "路透社节日购物实测，结账走进死胡同")]),
        ("安全与平台", [("11 起", "上线不到三个月记录的漏洞与事件"),
                     ("无", "独立安全审计"),
                     ("9 月 20 日起", "亚马逊封堵 Muse 购物")]),
        ("隐私与监管", [("默认开启", "用对话训练模型的开关"),
                     ("可选", "Meta 看不到内部的 Confidential VM"),
                     ("11 月起", "美国多州、英国、挪威监管介入")]),
    ]
    w, gap, x0 = 2.85, 0.2, 0.6
    for i, (h, items) in enumerate(cols):
        x = x0 + i * (w + gap)
        label_box(s, x, 1.3, w, 0.6, h, fill=NAVY, color=WHITE, size=17, bold=True)
        box(s, x, 1.95, w, 4.8, fill=PANEL)
        for j, (num, desc) in enumerate(items):
            y = 2.15 + j * 1.5
            text(s, x + 0.2, y, w - 0.4, 0.55, num, size=24, bold=True,
                 color=ORANGE if (i, j) == (1, 0) else NAVY)
            text(s, x + 0.2, y + 0.55, w - 0.4, 0.85, desc, size=12.5, color=TEXT)


# ---------- 4 运行环境 ----------
def fig_runtime(s):
    # 宿主
    box(s, 0.6, 1.25, 8.6, 5.5, fill=PANEL, line=LIGHT)
    text(s, 0.8, 1.32, 6, 0.35, "宿主：Linux、KVM、Cloud Hypervisor", size=13, color=GRAY)
    # 用户虚拟机
    box(s, 0.9, 1.75, 8.0, 4.75, fill=WHITE, line=NAVY, lw=1.5)
    text(s, 1.1, 1.82, 7, 0.35, "用户虚拟机 Muse Secure VM（Ubuntu，无 GPU）", size=14, bold=True, color=NAVY)
    # 容器
    box(s, 1.2, 2.3, 3.6, 3.0, fill=PALE_NAVY, line=NAVY, dash=True)
    text(s, 1.35, 2.35, 3.3, 0.35, "运行时容器（root 映射为非特权用户）", size=12, color=NAVY)
    for k, t in enumerate(["智能体框架 Hatch", "工作区文件 SOUL.md、MEMORY.md", "工具、浏览器、子智能体"]):
        label_box(s, 1.45, 2.8 + k * 0.8, 3.1, 0.6, t, fill=WHITE, size=12.5)
    # 容器外服务
    text(s, 5.1, 2.35, 3.6, 0.35, "容器外的服务", size=12, color=NAVY)
    for k, t in enumerate(["安全服务：审查输入输出", "authd：代管凭证，发替身令牌",
                           "Sentinel：出站检查", "推理代理：请求发往外部模型"]):
        label_box(s, 5.1, 2.8 + k * 0.62, 3.5, 0.5, t, fill=PANEL, size=12, align="l")
    # 用户卷
    label_box(s, 1.2, 5.5, 7.4, 0.75,
              [[("用户卷 约 100 GB，加密，挂在家目录：", {"bold": True, "color": ORANGE}),
                ("唯一持久的盘", {"color": ORANGE})]], fill=PALE_ORANGE, size=14)
    # 右侧：按需拉起
    text(s, 9.6, 1.3, 3.2, 0.4, "状态常驻，计算按需", size=18, bold=True, color=NAVY)
    steps = ["空闲 3 到 28 分钟即回收，隔夜必回收", "用户卷摘下，挂到预先启动的新虚拟机",
             "装过的软件包按清单重放", "实际可用内存约 1.5 GB"]
    for k, t in enumerate(steps):
        y = 1.95 + k * 1.15
        label_box(s, 9.6, y, 3.1, 0.8, t, fill=PANEL, size=12.5, align="l")
        if k < len(steps) - 1:
            line(s, 11.15, y + 0.8, 11.15, y + 1.15, color=NAVY, width=1.5, arrow=True)
    text(s, 9.6, 6.35, 3.2, 0.4, "规格官方未公布，实测 2 到 4 vCPU", size=11, color=GRAY)


# ---------- 5 连接器四条路径 ----------
def fig_connectors(s):
    rows = [
        ("目录连接器", "Meta 与服务方合作集成，每个连接器一份用法说明", "Meta 分三阶段审核", "读、写、敏感写分档；可只读、可断开"),
        ("自定义连接器", "用户给出 API 文档或 MCP 地址，Muse 自行接通", "不审核", "由用户和 Muse 自行设定"),
        ("云端浏览器", "虚拟机里的浏览器像用户一样登录、操作网站", "无", "只有全局询问档和按网站放行，没有只读"),
        ("用户的 Chrome", "扩展在用户已登录的浏览器里另开标签组", "无", "操作前批准、活动日志、随时撤销"),
    ]
    heads = ["路径", "做法", "谁审核", "授权控制"]
    xs = [1.5, 3.85, 7.75, 9.65]
    ws = [2.2, 3.75, 1.75, 3.1]
    for x, w, h in zip(xs, ws, heads):
        text(s, x, 1.3, w, 0.4, h, size=14, bold=True, color=GRAY)
    fills = [PALE_NAVY, PANEL, PANEL, PANEL]
    for i, r in enumerate(rows):
        y = 1.8 + i * 1.22
        box(s, 1.4, y, 11.45, 1.05, fill=fills[i])
        for j, (x, w) in enumerate(zip(xs, ws)):
            text(s, x, y, w, 1.05, r[j], size=16 if j == 0 else 13, bold=(j == 0),
                 color=NAVY if j == 0 else (ORANGE if (j == 2 and r[j] != "Meta 分三阶段审核") else TEXT),
                 anchor="m")
    # 左侧递减箭头
    line(s, 0.85, 1.85, 0.85, 6.6, color=NAVY, width=3, arrow=True)
    text(s, 0.25, 3.2, 0.5, 2.2, "治理\n强度\n递减", size=13, bold=True, color=NAVY, align="c")


# ---------- 6 安全架构 ----------
def fig_security(s):
    label_box(s, 0.6, 2.6, 2.4, 1.3, [[("智能体（模型）", {"bold": True, "color": NAVY, "size": 16})],
                                       [("提议操作", {"size": 13})]], fill=PALE_NAVY)
    line(s, 3.0, 3.25, 4.3, 3.25, color=NAVY, width=2, arrow=True)
    box(s, 4.3, 1.4, 4.4, 4.7, fill=PANEL, line=LIGHT)
    text(s, 4.45, 1.45, 4.1, 0.35, "模型之外的组件", size=13, color=GRAY)
    label_box(s, 4.55, 1.9, 3.9, 1.25,
              [[("Sentinel", {"bold": True, "size": 18, "color": NAVY})],
               [("连接器操作与全部出站的唯一权限机构", {"size": 12})],
               [("按用户策略：允许 / 拒绝 / 询问", {"size": 12})]], fill=WHITE, line=NAVY)
    for k, (t, d) in enumerate([("authd", "代管凭证，智能体只拿替身令牌"),
                                ("污点出站（内核）", "读过用户数据的进程被标污点"),
                                ("浏览器分类器", "查外传数据、注入、高风险表单")]):
        label_box(s, 4.55, 3.35 + k * 0.88, 3.9, 0.72,
                  [[(t + "  ", {"bold": True, "size": 13, "color": NAVY}), (d, {"size": 11.5})]],
                  fill=WHITE, align="l")
    line(s, 8.7, 2.5, 9.7, 2.5, color=NAVY, width=2, arrow=True)
    label_box(s, 9.7, 1.9, 3.0, 1.25, [[("网络与服务", {"bold": True, "size": 16, "color": NAVY})],
                                        [("真实凭证在出站时换入", {"size": 12})]], fill=PALE_NAVY)
    text(s, 9.7, 3.5, 3.1, 0.35, "默认档的规则", size=14, bold=True, color=NAVY)
    text(s, 9.7, 3.9, 3.1, 1.2, "不带正文的读取：静默放行\n写入：需要批准\n敏感写入：只能「允许一次」", size=12.5)
    label_box(s, 0.6, 6.25, 12.1, 0.6,
              [[("弱点在「读」：", {"bold": True, "color": ORANGE}),
                ("读取可以静默发往任意地址，请求地址本身就是一条外泄通道；NebuSec 的攻击链从这里切入", {"color": TEXT})]],
              fill=PALE_ORANGE, size=13, align="l")


# ---------- 7 PSIVal ----------
def fig_psival(s):
    data = [("Muse Wonder Full", 27.6, 51.4, 5.4, "23 美元"), ("Muse Wonder", 17.8, 40.5, 0.0, "20 美元"),
            ("Muse Spark 1.3", 16.8, 32.4, 2.7, "13 美元"), ("Muse Ember 1.1", 10.9, 32.4, 0.0, "0.25 美元")]
    series = [("平均通过率", NAVY), ("5 次中至少一次通过", LIGHT), ("5 次全过", ORANGE)]
    X0, scale = 3.3, 7.6 / 60  # 每 1% 的英寸数
    for k, (n, c) in enumerate(series):
        box(s, 3.3 + k * 2.9, 1.3, 0.22, 0.22, fill=c, radius=False)
        text(s, 3.6 + k * 2.9, 1.22, 2.6, 0.35, n, size=12.5)
    text(s, 11.3, 1.22, 1.6, 0.35, "每次成本", size=12.5, color=GRAY, align="r")
    for p in (0, 20, 40, 60):
        x = X0 + p * scale
        line(s, x, 1.8, x, 6.55, color=PANEL, width=1)
        text(s, x - 0.4, 6.55, 0.8, 0.3, f"{p}%", size=10, color=GRAY, align="c")
    for i, (n, a, b, c, cost) in enumerate(data):
        y = 1.95 + i * 1.15
        text(s, 0.6, y, 2.6, 0.9, n, size=14, bold=(i == 0), color=NAVY, anchor="m", align="r")
        for k, (v, col) in enumerate([(a, NAVY), (b, LIGHT), (c, ORANGE)]):
            yy = y + k * 0.29
            if v > 0:
                box(s, X0, yy, v * scale, 0.25, fill=col, radius=False)
            text(s, X0 + v * scale + 0.06, yy - 0.04, 0.8, 0.3, f"{v}%", size=10.5, color=TEXT)
        text(s, 11.3, y, 1.6, 0.9, cost, size=12.5, color=GRAY, anchor="m", align="r")


# ---------- 8 横向实测 ----------
def fig_rankings(s):
    tests = [
        ("日常使用", [("Top5Apps 加权评分", 1, 5), ("WIRED 一天五项任务", 2, 6), ("PlaceBench 地点题", 2, 6)]),
        ("运营与基准", [("模拟咖啡公司运营", 3, 3), ("旅行订票基准", 5, 5), ("PersonalAgentBench", 6, 6)]),
    ]
    X0, X1 = 4.6, 12.2
    text(s, X0 - 0.4, 1.3, 1.0, 0.35, "第一", size=13, bold=True, color=NAVY, align="c")
    text(s, X1 - 0.6, 1.3, 1.2, 0.35, "末位", size=13, bold=True, color=ORANGE, align="c")
    y = 1.85
    for g, rows in tests:
        text(s, 0.6, y, 3, 0.35, g, size=14, bold=True, color=GRAY)
        y += 0.45
        for name, r, n in rows:
            text(s, 0.6, y - 0.05, 3.7, 0.45, name, size=14, color=TEXT, anchor="m")
            line(s, X0, y + 0.18, X1, y + 0.18, color=LIGHT, width=1.2)
            for k in range(n):
                xk = X0 + (X1 - X0) * (k / (n - 1))
                dot(s, xk, y + 0.18, 0.12, LIGHT)
            xr = X0 + (X1 - X0) * ((r - 1) / (n - 1))
            dot(s, xr, y + 0.18, 0.32, NAVY if r <= 2 else ORANGE)
            text(s, xr - 0.8, y - 0.32, 1.6, 0.3, f"第 {r} / {n}", size=11, color=TEXT, align="c")
            y += 0.66
        y += 0.05
    text(s, 6.0, 6.55, 6.7, 0.35, "大圆点是 Muse 的位置，小圆点是同场参测的产品数", size=11, color=GRAY, align="r")


# ---------- 9 Confidential VM ----------
def fig_cvm(s):
    cols = [
        ("Meta 看不到", NAVY, PALE_NAVY, ["对话", "记忆", "共同创建的文件与成果物", "Muse 代用户执行的操作", "因此也不能用于训练"]),
        ("Meta 仍看得到", GRAY, PANEL, ["运行元数据与用量（用于计费）", "连了哪个服务、何时、多少数据", "与 Facebook、Instagram、Messenger、Threads 交换的数据", "点赞、点踩和缺陷报告", "标为「非机密」的连接器"]),
        ("暂时不能用", ORANGE, PALE_ORANGE, ["语音", "图像与视频生成", "打电话", "眼镜", "与他人共享空间", "Muse Mail"]),
    ]
    w, gap = 3.9, 0.25
    for i, (h, c, f, items) in enumerate(cols):
        x = 0.6 + i * (w + gap)
        label_box(s, x, 1.3, w, 0.6, h, fill=c, color=WHITE, size=17, bold=True)
        box(s, x, 1.95, w, 3.9, fill=f)
        text(s, x + 0.25, 2.15, w - 0.5, 4.2, [[("· " + t, {})] for t in items], size=14, spacing=1.5)
    text(s, 0.6, 6.1, 12.1, 0.4, "订阅未付款等情况下会被自动切回 Secure VM，机密虚拟机里的信息保留 30 天后删除",
         size=12, color=TEXT)


# ---------- 10 成本 ----------
def fig_cost(s):
    rows = [("摩根士丹利", 3, 130, 37, "3–130 美元，基准约 37 美元"),
            ("从业者估计", 30, 150, None, "每天 1–5 美元，约 30–150 美元"),
            ("中金", 23, 23, 23, "基准中度用户约 23 美元（硬件）"),
            ("Evercore", 8.3, 8.3, 8.3, "每年约 100 美元，约 8 美元")]
    X0, scale = 3.0, 8.4 / 150
    for p in (0, 50, 100, 150):
        x = X0 + p * scale
        line(s, x, 1.5, x, 6.2, color=PANEL, width=1)
        text(s, x - 0.5, 6.2, 1.0, 0.3, f"{p} 美元", size=10, color=GRAY, align="c")
    xp = X0 + 20 * scale
    line(s, xp, 1.35, xp, 6.2, color=ORANGE, width=2, dash=True)
    text(s, xp + 0.08, 1.25, 3.2, 0.35, "Power 订阅 20 美元/月", size=12.5, bold=True, color=ORANGE)
    for i, (n, lo, hi, mid, lab) in enumerate(rows):
        y = 1.85 + i * 1.05
        text(s, 0.6, y, 2.3, 0.5, n, size=14, bold=True, color=NAVY, anchor="m", align="r")
        if hi > lo:
            box(s, X0 + lo * scale, y + 0.12, (hi - lo) * scale, 0.26, fill=PALE_NAVY, line=NAVY, radius=False)
        if mid is not None:
            dot(s, X0 + mid * scale, y + 0.25, 0.24, NAVY)
        if hi > lo:
            text(s, max(X0 + lo * scale, xp + 0.12), y + 0.42, 6, 0.35, lab, size=12, color=TEXT)
        else:
            text(s, max(X0 + hi * scale + 0.2, xp + 0.15), y + 0.05, 4.5, 0.4, lab, size=12, color=TEXT)
    text(s, 0.6, 6.5, 12.1, 0.4, "对照：摩根士丹利称基准情景下单用户年成本约 445 美元，高于 Meta 全球每用户年收入约 70 美元",
         size=12, color=TEXT)



# ================= 新增页面 =================

def fig_positioning(s):
    cols = [("Muse", "日常差事", ["独立 App，免费起步", "生活杂事和购物", "WIRED 六款同场：最易上手"], True),
            ("Dots", "长期项目", ["内置在 ChatGPT 里", "订阅起步，偏工作"], False),
            ("Claude Duet", "小企业", ["偏小企业的日常工作"], False),
            ("Grok Bot", "团队", ["更像一人公司的工作团队"], False)]
    w, gap = 2.85, 0.2
    for i, (n, tag, items, hl) in enumerate(cols):
        x = 0.6 + i * (w + gap)
        box(s, x, 1.4, w, 4.9, fill=PALE_NAVY if hl else PANEL, line=NAVY if hl else None, lw=1.5)
        text(s, x + 0.25, 1.6, w - 0.5, 0.6, n, size=24, bold=True, color=NAVY)
        label_box(s, x + 0.25, 2.35, 1.9, 0.5, tag, fill=ORANGE if hl else GRAY, color=WHITE, size=15, bold=True)
        bullets(s, x + 0.25, 3.1, w - 0.4, 3, items, size=14)
    text(s, 0.6, 6.45, 12.1, 0.4, "外部对照文章的归纳；推荐 Muse 的理由多是免费、上手快，而不是表现最好", size=13, color=GRAY)


def p_basics(s):
    table(s, 0.6, 1.35, [2.2, 9.9], [
        ["项目", "情况"],
        ["厂商", "Meta"],
        ["发布", "2026 年 9 月 8 日，美国"],
        ["开放范围", "年满 18 岁、有 Meta 账户；媒体称已在 30 多个国家和地区可用"],
        ["价格", "免费档；Power 每月 20 美元、Maximum 每月 100 美元，只按每周令牌额度区分"],
        ["运行方式", "每人一台云端 Linux 虚拟机，空闲回收；12 月起可选 Confidential VM"],
        ["模型", "只用 Meta 自研模型（Spark、Wonder 及特化模型），用户不能选"],
        ["入口", "App、网页、WhatsApp、Instagram 私信、Messenger、Mac、Chrome、手表、眼镜、CarPlay、Charm"],
    ], size=14, row_h=0.66)


def p_reasons(s):
    cards = [("Meta 最擅长消费级", "据 Wang 的访谈转述，Meta 没有跟进编程智能体，选择做消费级个人智能体"),
             ("受 OpenClaw 启发", "Nat Friedman 称代码从零构建、产品深受 OpenClaw 启发；记者称它是「给普通人用的 OpenClaw」"),
             ("与 Meta 业务绑定", "自动连接 Facebook、Instagram、Threads；经 WhatsApp 使用；小企业版接入商家工具")]
    for i, (h, d) in enumerate(cards):
        x = 0.6 + i * 4.1
        box(s, x, 1.6, 3.9, 4.2, fill=PANEL)
        text(s, x + 0.3, 1.85, 3.3, 0.6, f"{i + 1:02d}", size=30, bold=True, color=ORANGE if i == 0 else LIGHT)
        text(s, x + 0.3, 2.65, 3.3, 0.6, h, size=20, bold=True, color=NAVY)
        text(s, x + 0.3, 3.4, 3.3, 2.2, d, size=14, spacing=1.4)


def fig_revenue(s):
    cols = [("交易费", "主线", NAVY, ["扎克伯格：从交易中收取少量费用", "Q3 电话会：负担预计落在商家一侧", "费率、适用商家、开始时间都未公布"]),
            ("订阅", "起点", GRAY, ["Power 20 美元、Maximum 100 美元，只差用量", "应用内收入约 310 万美元（Sensor Tower）", "单用户成本估算多高于 20 美元"]),
            ("广告", "未定", LIGHT, ["CNBC 引匿名高管：最终会在信息流投放", "11 月起测试「看广告后由 Muse 跟进」", "12 月高管：不排除，也不承诺"])]
    for i, (h, tag, c, items) in enumerate(cols):
        x = 0.6 + i * 4.1
        box(s, x, 1.4, 3.9, 4.3, fill=PALE_NAVY if i == 0 else PANEL, line=NAVY if i == 0 else None, lw=1.5)
        text(s, x + 0.3, 1.6, 2.2, 0.6, h, size=24, bold=True, color=NAVY)
        label_box(s, x + 2.5, 1.68, 1.1, 0.45, tag, fill=ORANGE if i == 0 else GRAY, color=WHITE, size=13, bold=True)
        bullets(s, x + 0.3, 2.45, 3.4, 3.2, items, size=14)
    label_box(s, 0.6, 5.95, 12.1, 0.75,
              [[("商家一侧的第二条线：", {"bold": True, "color": NAVY}),
                ("小企业版（9 月 29 日）与 Meta One 专业订阅测试（12 月 10 日）。合起来看，Muse 收费的对象主要是商家。", {})]],
              fill=PANEL, size=14, align="l")


def fig_shopping_share(s):
    text(s, 0.6, 1.35, 6, 0.4, "在智能体订单里", size=16, bold=True, color=NAVY)
    for i, (n, d) in enumerate([("52%", "Forter：黑五前后智能体订单份额"), ("约七成", "Accertify：黑五样本中的智能体订单"),
                                ("53%", "DataDome：黑五智能体流量")]):
        big_number(s, 0.6 + i * 2.1, 1.95, 2.0, n, d, num_size=34, desc_size=12.5)
    line(s, 6.95, 1.4, 6.95, 6.5, color=LIGHT, width=1)
    text(s, 7.3, 1.35, 6, 0.4, "在全部交易里", size=16, bold=True, color=ORANGE)
    big_number(s, 7.3, 1.95, 5.3, "< 1%", "Accertify：智能体订单占全部购买的比例", color=ORANGE, num_size=34, desc_size=12.5)
    bullets(s, 0.6, 4.2, 6.0, 2.4, ["超过四分之一的周活跃用户用 Muse 购物（Q3 电话会）",
                                   "第三方网络里平均订单约 220 到 229 美元"], size=14)
    bullets(s, 7.3, 4.2, 5.4, 2.4, ["Uber、DoorDash、eBay、希尔顿等称智能体订单「几百」「微不足道」",
                                   "路透社实测：选齐 5 件礼物，结账 11 次走进死胡同，截止前只到 2 件"], size=14)


def fig_shopping_shift(s):
    box(s, 0.6, 1.35, 5.4, 5.35, fill=PANEL)
    text(s, 0.85, 1.5, 5, 0.5, "替用户上网：被封堵", size=19, bold=True, color=GRAY)
    bullets(s, 0.85, 2.15, 5.0, 4.4, ["亚马逊 9 月 20 日起封堵", "嘉信、摩根大通、加拿大五大银行拒绝凭证登录",
                                     "eBay、The RealReal 收紧防御；美联航禁止智能体订票",
                                     "新市场：华侨银行、Coupang、Amazon.co.jp 拦截"], size=14.5)
    line(s, 6.15, 4.0, 7.05, 4.0, color=ORANGE, width=3, arrow=True)
    box(s, 7.2, 1.35, 5.5, 5.35, fill=PALE_NAVY, line=NAVY, lw=1.5)
    text(s, 7.45, 1.5, 5, 0.5, "走商家开的门", size=19, bold=True, color=NAVY)
    bullets(s, 7.45, 2.15, 5.1, 4.4, [
        [("Poppy 1.0（11 月 13 日）：", {"bold": True}), ("商家放描述文件，Shopify 自动发布，只开放结账", {})],
        [("沃尔玛 Agent Gateway：", {"bold": True}), ("MCP 网关，对话内结账，可设消费上限", {})],
        [("本地品牌打包上线：", {"bold": True}), ("巴西 25 家，台湾、海湾各 11 家", {})],
        [("Marketplace：", {"bold": True}), ("代用户卖东西，补上卖家一侧", {})]], size=14.5)


def fig_distribution(s):
    for i, (n, d) in enumerate([("41%", "Meta 第四季度至今的广告支出用于推广 Muse（Sensor Tower）"),
                                ("64%", "全球下载来自付费渠道，主要是展示广告（Sensor Tower）"),
                                ("95%", "Muse 用户也是 Facebook 用户（Apptopia）")]):
        x = 0.6 + i * 4.1
        box(s, x, 1.4, 3.9, 2.6, fill=PANEL)
        big_number(s, x + 0.3, 1.55, 3.4, n, d, color=ORANGE if i == 1 else NAVY, num_size=40, desc_size=13.5)
    text(s, 0.6, 4.3, 3, 0.4, "入口沿 Meta 自有应用扩张", size=15, bold=True, color=NAVY)
    steps = [("9 月 8 日", "App、网页、WhatsApp"), ("11 月 24 日", "Instagram 私信"),
             ("12 月 1 日", "Muse Charm"), ("12 月 9 日", "Messenger、Facebook 聊天")]
    for i, (d, t) in enumerate(steps):
        x = 0.6 + i * 3.1
        label_box(s, x, 4.8, 2.8, 0.9, [[(d, {"size": 12, "color": GRAY})], [(t, {"size": 14, "bold": True, "color": NAVY})]],
                  fill=PALE_NAVY)
        if i < 3:
            line(s, x + 2.82, 5.25, x + 3.08, 5.25, color=NAVY, width=1.5, arrow=True)
    text(s, 0.6, 6.0, 12.1, 0.6, [[("同时招来竞争调查：", {"bold": True, "color": ORANGE}),
                                    ("英国 CMA 12 月 9 日立案，调查 Meta 是否让 Muse 在 WhatsApp 上位置突出、同时阻止第三方智能体", {})]], size=13.5)


def p_rollout(s):
    table(s, 0.6, 1.4, [3.0, 9.1], [
        ["功能", "开放范围（截至 2026 年 12 月 14 日）"],
        ["商家电话代打", "仅限美国付费用户"],
        ["Muse Charm", "仅限美国"],
        ["Muse Mail", "先给美加付费用户，10 天后开放给所有市场的免费用户"],
        ["Instagram 私信", "美、加、墨、日、新五国"],
        ["直接代付", "社区作者称目前只限美国"],
    ], size=15, row_h=0.62)
    text(s, 0.6, 5.4, 12.1, 1.2, "扩张的是同一套免费产品：上线稿沿用每人一台安全虚拟机、免费起步的说法，只换本地合作伙伴；个人订阅的美元价三个月没变。",
         size=15, color=TEXT)


def p_merchant(s):
    big_number(s, 0.6, 1.45, 3.8, "9 月 29 日", "Muse for Small Business 推出，与 Facebook 主页、Instagram 专业账户、广告账户打通", num_size=30)
    big_number(s, 4.7, 1.45, 3.8, "7 个", "12 月 10 日新增商务连接器：Adobe、Airtable、Gusto、Hootsuite、HubSpot、Xero、Zendesk", num_size=30)
    big_number(s, 8.8, 1.45, 3.9, "14.99 美元", "据 TechCrunch，Meta One 专业方案起价；Meta 在其中测试 Muse，未单独标价", num_size=30)
    statement = "与交易费合起来看，Muse 收费的对象主要是商家，而不是个人用户。"
    label_box(s, 0.6, 4.6, 12.1, 1.2, statement, fill=PALE_NAVY, color=NAVY, size=20, bold=True)


def p_unknowns(s):
    items = ["交易费的费率、由谁支付、何时开始", "Muse 内会不会投放广告，推荐是否会偏向付费商家",
             "付费人数、订阅收入和真实留存", "成本效率能否如扎克伯格所说提升 10 倍", "亚马逊谈判的结果",
             "英国 CMA 调查与欧盟监管的结论，WhatsApp 入口的去留", "Meta One 中 Muse 的定价与采用情况",
             "电话代打、Muse Charm 何时走出美国"]
    for i, t in enumerate(items):
        x = 0.6 + (i % 2) * 6.15
        y = 1.45 + (i // 2) * 1.3
        box(s, x, y, 5.95, 1.1, fill=PANEL)
        text(s, x + 0.25, y, 0.7, 1.1, "?", size=26, bold=True, color=ORANGE, anchor="m")
        text(s, x + 0.85, y, 4.9, 1.1, t, size=15, anchor="m")


def fig_capabilities(s):
    cards = [("规划与整理", "度假规划、邮件汇总；一日游 8 段行程对照时刻表，7 段偏差在 2 分钟内"),
             ("购物与比价", "以收据为起点比价买菜；酒店比较表；四分之一以上周活跃用户用它购物"),
             ("定时与监控", "天气、史低价、美股收盘价；台湾两位作者隔天核对都准时执行"),
             ("对外沟通与代办", "自己的邮箱收发信；给美国商家打电话；在 Marketplace 代卖"),
             ("生成内容", "图片、视频、音乐、简报、网站；每天一集播客"),
             ("小规模工作", "Gmail、Drive、Docs 串成一项工作，约 6 分钟走通；报价单停在社长确认前")]
    for i, (h, d) in enumerate(cards):
        x = 0.6 + (i % 3) * 4.1
        y = 1.35 + (i // 3) * 2.35
        box(s, x, y, 3.9, 2.15, fill=PALE_NAVY if i == 1 else PANEL)
        text(s, x + 0.25, y + 0.15, 3.4, 0.5, h, size=18, bold=True, color=NAVY)
        text(s, x + 0.25, y + 0.75, 3.4, 1.4, d, size=13.5, spacing=1.35)
    label_box(s, 0.6, 6.15, 12.1, 0.6, [[("不擅长：", {"bold": True, "color": ORANGE}),
                                         ("模拟公司运营、编程、以办公套件为主的结构化基准，Muse 多排末位", {})]],
              fill=PALE_ORANGE, size=14, align="l")


def fig_channels(s):
    d0, d1 = date(2026, 9, 1), date(2026, 12, 16)
    X0, X1, Y = 0.8, 12.6, 4.0

    def X(d):
        return X0 + (X1 - X0) * (d - d0).days / (d1 - d0).days
    line(s, X0, Y, X1, Y, color=NAVY, width=2.5)
    for m in (9, 10, 11, 12):
        x = X(date(2026, m, 1))
        line(s, x, Y - 0.08, x, Y + 0.08, color=NAVY, width=1.5)
        text(s, x + 0.05, Y + 0.05, 0.8, 0.3, f"{m} 月", size=11, color=GRAY)
    up = [(date(2026, 9, 8), "App、网页、WhatsApp", 2), (date(2026, 9, 17), "Mac 应用", 1),
          (date(2026, 11, 5), "实时语音与化身", 1), (date(2026, 11, 10), "Muse Mail", 2),
          (date(2026, 11, 24), "Instagram 私信", 3), (date(2026, 12, 7), "CarPlay", 1),
          (date(2026, 12, 9), "Messenger、Facebook", 2)]
    down = [(date(2026, 9, 16), "商家电话 Beta", 1), (date(2026, 11, 9), "手表", 1),
            (date(2026, 11, 13), "Chrome 扩展", 2), (date(2026, 12, 1), "Muse Charm", 1),
            (date(2026, 12, 10), "家庭中枢", 3)]
    for d, t, lvl in up:
        x, y = X(d), Y - 0.6 * lvl - 0.3
        line(s, x, y + 0.32, x, Y, color=LIGHT, width=1)
        dot(s, x, Y, 0.15, NAVY)
        w = 2.2
        if d.month == 12 or (d.month, d.day) == (11, 5):
            al, lx = "r", x - 2.1
        elif d.month == 9:
            al, lx, w = "l", x - 0.3, 3.2
        else:
            al, lx = "c", x - 1.1
        text(s, lx, y, w, 0.3, t, size=13, bold=True, align=al)
        text(s, lx, y - 0.25, w, 0.26, f"{d.month}-{d.day:02d}", size=10, color=GRAY, align=al)
    for d, t, lvl in down:
        x, y = X(d), Y + 0.55 * lvl + 0.15
        line(s, x, Y, x, y, color=LIGHT, width=1)
        dot(s, x, Y, 0.13, GRAY)
        al, lx = ("r", x - 2.1) if d.month == 12 and d.day > 5 else ("c", x - 1.1)
        text(s, lx, y, 2.2, 0.3, t, size=13, align=al)
        text(s, lx, y + 0.26, 2.2, 0.26, f"{d.month}-{d.day:02d}", size=10, color=GRAY, align=al)
    text(s, 0.6, 1.3, 6, 0.35, "软件入口", size=13, bold=True, color=NAVY)
    text(s, 0.6, 6.4, 6, 0.35, "电话、扩展与设备", size=13, bold=True, color=NAVY)


def fig_identity(s):
    cols = [("智能体自己的身份", "Muse Mail（@muse.ai）", NAVY, PALE_NAVY,
             ["和个人邮箱分开，不因此获得 Gmail 等收件箱的权限", "每封信发出前显示收件人、主题和正文，不批准不发",
              "香港作者的用法：把它当「防火墙」，只转要处理的邮件"]),
            ("用户本人的身份", "短信、WhatsApp、Messenger、Marketplace、社交发帖", ORANGE, PALE_ORANGE,
             ["以用户的号码或账号发出，收件人无从分辨是 AI", "让 Muse 加一条 AI 说明是可选设置，不是默认",
              "Marketplace 上以用户身份回复买家，没有标注 AI，还透露了住址"])]
    for i, (h, sub, c, f, items) in enumerate(cols):
        x = 0.6 + i * 6.2
        label_box(s, x, 1.35, 5.9, 0.65, h, fill=c, color=WHITE, size=19, bold=True)
        box(s, x, 2.05, 5.9, 4.6, fill=f)
        text(s, x + 0.3, 2.25, 5.3, 0.8, sub, size=15, bold=True, color=NAVY)
        bullets(s, x + 0.3, 3.05, 5.3, 3.5, items, size=14.5, spacing=1.5)


def fig_devices(s):
    cx, cy = 6.67, 4.0
    label_box(s, cx - 1.7, cy - 0.7, 3.4, 1.4, [[("云端虚拟机", {"size": 22, "bold": True, "color": WHITE})],
                                                [("智能体在这里运行", {"size": 13, "color": PALE_NAVY})]], fill=NAVY)
    devs = [(0.6, 1.35, "手机", "主入口；Android 曾借通知权限读到 Signal 消息"),
            (4.85, 1.35, "Mac 应用", "权限最宽：完全磁盘访问、自动化、通知"),
            (9.1, 1.35, "Muse Charm", "299 美元，12 月 1 日美国开售"),
            (0.6, 3.55, "手表", "11 月 9 日上线，需配对手机"),
            (9.1, 3.55, "AI 眼镜（Beta）", "与 Meta AI 二选一"),
            (0.6, 5.75, "CarPlay、家庭中枢", "走 Apple 给第三方 AI 的统一通道"),
            (4.85, 5.75, "家居设备", "Gadgets SDK 开源；Home Link 仅美国"),
            (9.1, 5.75, "平板、网页", "同一个主对话")]
    for x, y, t, d in devs:
        label_box(s, x, y, 3.6, 0.95, [[(t, {"bold": True, "size": 15, "color": NAVY})], [(d, {"size": 11.5})]],
                  fill=PALE_ORANGE if t == "Muse Charm" else PANEL)
        sx, sy = edge(x + 1.8, y + 0.475, 1.8, 0.475, cx, cy)
        ex, ey = edge(cx, cy, 1.7, 0.7, x + 1.8, y + 0.475)
        line(s, sx, sy, ex, ey, color=LIGHT, width=1.5)


def p_charm(s):
    table(s, 0.6, 1.35, [3.4, 8.7], [
        ["评测", "结论"],
        ["彭博上手", "能语音订餐、购物、预约；手机应用和 Apple Watch 大多已能做"],
        ["付费用户（48 小时）", "轻、做工精致；语音模型明显弱于应用里的 Wonder"],
        ["WIRED（3/10）", "称已换头像，屏幕却没变；「买块智能手表就好」"],
        ["The Verge（5/10）", "语音交互意外地舒服；「做不了任何我手机做不了的事」"],
        ["日本记者", "没有日本通信认证；高级语音要美国账号，不说日语"],
    ], size=14, row_h=0.7)
    label_box(s, 0.6, 5.85, 12.1, 0.8, "限制 Charm 的不是硬件，而是语音模型、地区账号和尚未接通的功能", fill=PALE_NAVY,
              color=NAVY, size=17, bold=True)


def p_grants(s):
    table(s, 0.6, 1.35, [3.6, 5.0, 3.5], [
        ["工具类别", "何时询问", "可选项"],
        ["读取", "首次询问，之后每次，除非选「始终允许」", "允许一次、始终允许、拒绝"],
        ["写入，不敏感", "同上", "允许一次、始终允许、拒绝"],
        ["写入，敏感（购买、发邮件）", "每次", "允许一次、拒绝"],
    ], size=14, row_h=0.7)
    bullets(s, 0.6, 4.4, 12.1, 2.4, [
        "实际默认值比规则宽：Gmail 连接后读取全部邮件「允许」，寄送「询问」",
        "Facebook、Instagram、Threads 登录即连接，Muse 里没有断开按钮",
        "界面上还有「本任务允许」「本网站允许」，视所选项可能不再逐次征求批准"], size=15)


def fig_integration(s):
    rows = [("对话内结账", "Shopify 商店、沃尔玛、Gopuff", "在 Muse 里付款；沃尔玛可设消费上限", True),
            ("交接型", "Instacart、Expedia 酒店、OpenTable", "Muse 建购物车或查空位，付款回到服务方", False),
            ("服务预约", "Zocdoc、DoorDash、Polestar", "预约医生、订外卖、预约试驾", False),
            ("只到发现", "DXL 男装、VTEX 商家目录、多数本地品牌", "看到商品、价格和库存，没有结账", False)]
    for i, (h, ex, d, hl) in enumerate(rows):
        y = 1.4 + i * 1.2
        label_box(s, 0.6, y, 2.6, 1.0, h, fill=ORANGE if hl else NAVY, color=WHITE, size=17, bold=True)
        box(s, 3.3, y, 9.4, 1.0, fill=PALE_ORANGE if hl else PANEL)
        text(s, 3.55, y, 4.3, 1.0, ex, size=14, bold=True, color=NAVY, anchor="m")
        text(s, 7.9, y, 4.7, 1.0, d, size=14, anchor="m")
    text(s, 0.6, 6.3, 12.1, 0.45, "a16z 依据检索日志：Muse 几乎总是先搜 Meta 自家的商品目录，主动提出连接外部应用的情况不到 1%",
         size=13, color=GRAY)


def fig_memory(s):
    text(s, 0.6, 1.3, 3.5, 0.4, "记忆从哪里来", size=15, bold=True, color=NAVY)
    for i, t in enumerate(["用户直接告诉它的", "互动中观察到的偏好", "已连接服务的上下文", "每小时核对、每晚「做梦」"]):
        label_box(s, 0.6, 1.8 + i * 0.95, 3.2, 0.75, t, fill=PANEL, size=13.5)
    line(s, 3.9, 3.35, 4.6, 3.35, color=NAVY, width=2, arrow=True)
    box(s, 4.7, 1.3, 4.3, 4.1, fill=PALE_NAVY, line=NAVY, lw=1.5)
    text(s, 4.9, 1.4, 4, 0.45, "源头：Markdown 文件，用户可读可改", size=15, bold=True, color=NAVY)
    for i, t in enumerate(["MEMORY.md：事实、偏好、承诺", "memory/：按日期的日志与条目，带原文引用",
                           "人物页、群组页、购物档案", "Soul.md、Identity.md：个性与身份"]):
        label_box(s, 4.9, 2.0 + i * 0.8, 3.9, 0.65, t, fill=WHITE, size=12.5, align="l")
    line(s, 9.1, 3.35, 9.8, 3.35, color=NAVY, width=2, arrow=True)
    label_box(s, 9.9, 2.3, 2.8, 2.1, [[("索引：数据库", {"bold": True, "size": 15, "color": NAVY})],
                                       [("文本切块、向量", {"size": 12.5})],
                                       [("带证据和置信度的「说法」", {"size": 12.5})]], fill=PANEL)
    label_box(s, 0.6, 5.7, 12.1, 0.95,
              [[("遗忘是「尽力而为」：", {"bold": True, "color": ORANGE}),
                ("改了文件，对话原文、索引和备份里的副本不一定跟着删；记忆没有关闭开关，主对话不能删除，没有无痕模式", {})]],
              fill=PALE_ORANGE, size=13.5, align="l")


def p_data_sources(s):
    table(s, 0.6, 1.35, [3.4, 8.7], [
        ["来源", "接入方式"],
        ["Facebook、Instagram、Threads", "同一账户中心下自动连接，「只能看到你能看到的东西」"],
        ["Instagram 收藏与兴趣", "能整理收藏；能读到推荐系统分配的兴趣话题"],
        ["邮件、日历", "Gmail、Outlook 等，官方称只交换完成任务所需的数据"],
        ["手机数据", "通讯录、通话记录、日历、照片位置、健康数据"],
        ["Mac 本地数据", "消息、备忘录、邮件等，需要用户授权"],
        ["其他 AI 助手", "导入导出的记忆，或用迁移提示词生成摘要"],
    ], size=14, row_h=0.66)
    text(s, 0.6, 6.15, 12.1, 0.6, "CDT 的研究者对 WIRED 说，Muse「积极地诱导用户把自己的整个生活都接进来」", size=14, color=GRAY)


def fig_continuous(s):
    steps = [("触发", "定时、位置；约每 15 分钟巡检"), ("发现", "盯价格、天气、邮件"), ("准备", "比较、起草、建购物车"),
             ("提醒", "值得打断时才发消息")]
    for i, (h, d) in enumerate(steps):
        x = 0.6 + i * 2.45
        label_box(s, x, 1.6, 2.2, 1.5, [[(h, {"bold": True, "size": 20, "color": WHITE})], [(d, {"size": 12, "color": PALE_NAVY})]],
                  fill=NAVY)
        line(s, x + 2.22, 2.35, x + 2.43, 2.35, color=NAVY, width=2, arrow=True)
    label_box(s, 10.4, 1.6, 2.3, 1.5, [[("用户批准", {"bold": True, "size": 20, "color": WHITE})],
                                        [("发信、购买、发帖", {"size": 12, "color": WHITE})]], fill=ORANGE)
    text(s, 0.6, 3.2, 9.6, 0.4, "Muse 自己会做到这里", size=13, color=NAVY, align="c")
    line(s, 0.7, 3.25, 10.1, 3.25, color=NAVY, width=1, dash=True)
    text(s, 10.4, 3.2, 2.3, 0.4, "写操作停在这一步", size=13, color=ORANGE, align="c")
    cards = [("严格审批", "用户不在时任务就停下：审批卡约 30 分钟有效，一次外出期间准备好的 15 条投稿全部作废"),
             ("放宽授权", "任务能无人值守，但出现越界：做了没委托的报价单、改写订单台账、替用户回绝邀请")]
    for i, (h, d) in enumerate(cards):
        x = 0.6 + i * 6.15
        box(s, x, 4.0, 5.95, 2.6, fill=PANEL)
        text(s, x + 0.3, 4.15, 5.3, 0.5, h, size=18, bold=True, color=NAVY)
        text(s, x + 0.3, 4.8, 5.3, 1.7, d, size=14, spacing=1.4)


def p_continuous_tests(s):
    table(s, 0.6, 1.35, [6.2, 5.9], [
        ["测试", "结果"],
        ["Tom's Guide，十项定时和监控任务", "全部生效"],
        ["每天三档定时出素材，连续 7 天", "「一周没落下过一次」；直发视频平台常失败"],
        ["天气、史低价、美股、播客等定时任务", "隔天核对都准时执行"],
        ["Goals 生成的习惯计划", "任务照常运行，用户执行「两次里零次」"],
        ["来自实时数据的提醒", "6 次中达成 3 次"],
        ["交出收件箱后察觉紧急邮件", "5 分钟内没有主动通知"],
    ], size=14, row_h=0.66)
    text(s, 0.6, 6.15, 12.1, 0.6, "调度本身可靠，失败多来自外部平台和用户是否跟进；「实时」受轮询间隔所限", size=15, bold=True, color=NAVY)


def fig_models(s):
    label_box(s, 0.6, 1.5, 3.6, 1.5, [[("Muse Wonder / Wonder Full", {"bold": True, "size": 15, "color": WHITE})],
                                       [("10 月 12 日；最强，上下文 100 万令牌", {"size": 12, "color": PALE_NAVY})]], fill=NAVY)
    line(s, 4.3, 2.25, 5.3, 2.25, color=NAVY, width=2, arrow=True)
    text(s, 4.3, 1.75, 1.0, 0.4, "训练", size=12, color=GRAY, align="c")
    label_box(s, 5.4, 1.5, 3.4, 1.5, [[("特化模型（未命名）", {"bold": True, "size": 15, "color": NAVY})],
                                       [("11 月 6 日；用 Wonder 训练", {"size": 12})]], fill=PALE_NAVY)
    line(s, 8.9, 2.25, 9.9, 2.25, color=NAVY, width=2, arrow=True)
    label_box(s, 10.0, 1.5, 2.7, 1.5, [[("Muse 与 Meta AI 用户", {"bold": True, "size": 15, "color": NAVY})],
                                        [("服务端决定，用户不能选", {"size": 12, "color": ORANGE})]], fill=PANEL)
    others = [("Muse Spark 1.3", "9 月随 Muse 发布；英、欧上线稿仍写「由 Spark 驱动」"),
              ("Muse Ember", "11 月 9 日；最小，用于重复的工具调用"),
              ("语音模型", "实时语音和化身用的另一个模型，体验差距明显")]
    for i, (h, d) in enumerate(others):
        x = 0.6 + i * 4.1
        label_box(s, x, 3.5, 3.9, 1.3, [[(h, {"bold": True, "size": 15, "color": NAVY})], [(d, {"size": 12})]], fill=PANEL)
    label_box(s, 0.6, 5.2, 12.1, 1.2,
              [[("不是 Muse 用的：", {"bold": True, "color": GRAY}),
                ("开放权重的 Muse Spark Open（Meta 自己的许可）、Muse Glimmer 30B（Apache 2.0）；Muse Wonder 只经 API 提供", {"color": GRAY})]],
              fill=WHITE, line=LIGHT, dash=True, size=13.5, align="l")


def fig_incidents(s):
    ev = [("9 月中旬", "拒绝授权后 Mac 应用仍同步了 iMessage", "承认解释错误并道歉"),
          ("9 月 21 日", "macOS 客户端零日，可截获账户令牌", "12 小时多后热修复"),
          ("9 月 22 日起", "经对话导出整个根文件系统", "称是「预期中的行为」"),
          ("9 月", "按要求列出弱势群体账户名单", "要求更多信息后未再回应"),
          ("9 月下旬", "Marketplace 发出用户住址", "称遵循指令、征求了许可"),
          ("10 月 20 日", "分享链接经 DNS 枚举出 6800 个", "暂停分享，两天后修复"),
          ("9 至 11 月", "员工测试：发错人、编造余额、读 Signal", "称是「孤立事件」"),
          ("11 月", "恶意技能改写记忆、窃取已保存密码", "屏蔽快捷键，没有公告"),
          ("11 月 20 日", "NebuSec 攻击链：网页到容器逃逸", "已修复，没有声明")]
    line(s, 2.05, 1.45, 2.05, 6.75, color=LIGHT, width=2)
    for i, (d, e, r) in enumerate(ev):
        y = 1.35 + i * 0.6
        text(s, 0.6, y, 1.3, 0.5, d, size=12.5, bold=True, color=NAVY, align="r", anchor="m")
        dot(s, 2.05, y + 0.25, 0.16, ORANGE if "NebuSec" in e else NAVY)
        text(s, 2.3, y, 6.3, 0.5, e, size=13.5, anchor="m")
        text(s, 8.7, y, 4.0, 0.5, r, size=12.5, color=GRAY, anchor="m")
    text(s, 8.7, 1.0, 4.0, 0.35, "Meta 的回应", size=12, bold=True, color=GRAY)


def fig_ads(s):
    label_box(s, 0.6, 1.4, 4.2, 4.4, [[("官方的承诺", {"bold": True, "size": 19, "color": WHITE})], [("", {})],
                                       [("对话和虚拟机内的数据", {"size": 16, "color": WHITE})],
                                       [("不与广告系统共享", {"size": 16, "color": WHITE, "bold": True})]], fill=NAVY)
    text(s, 5.1, 1.4, 7.5, 0.5, "但 Muse 的使用会影响广告", size=19, bold=True, color=ORANGE)
    bullets(s, 5.1, 2.05, 7.6, 3.8, [
        "代订餐厅、在 Marketplace 找商品「也可能间接影响你看到的广告」（安全博文）",
        "Chrome 扩展访问的网站可能把活动归到用户名下，影响 Meta 内外的广告",
        "11 月下旬起测试：让 Muse 跟进用户看到广告之后的行为",
        "研究类回答的链接先经 Meta 的跳转地址"], size=14.5, spacing=1.5)
    label_box(s, 0.6, 6.0, 12.1, 0.7, [[("训练：", {"bold": True, "color": NAVY}),
                                        ("用对话训练模型的开关默认开启；可以退出，已训练进模型的数据无法抽出", {})]],
              fill=PANEL, size=14, align="l")


def p_regulation(s):
    table(s, 0.6, 1.35, [2.0, 10.1], [
        ["日期", "事件"],
        ["10 月下旬", "英国 CMA、ICO 等称智能体可能「放大并加速风险」，ICO 征集证据"],
        ["11 月 23 日", "美国蒙大拿州牵头多州调查，要求 30 天内提交数据用途、建档等材料"],
        ["11 月 24 日", "英国上线；CMA 称 Meta 修改了条款，ICO 达成自愿监测安排"],
        ["11 月 26 日", "英国 FCA 称 Meta 拒绝了联合沙盒测试，关注点是支付"],
        ["11 月 30 日", "欧盟委员会：Muse 目前不是《数字市场法》指定的核心平台服务"],
        ["12 月 10 日", "挪威数据保护局建议只给必需的权限，并退出 AI 训练"],
    ], size=14, row_h=0.66)
    text(s, 0.6, 6.15, 12.1, 0.6, "监管也影响开放节奏：Muse 12 月 7 日进入欧盟，比英国晚约两周", size=15, color=TEXT)


def fig_failures(s):
    q = [("推理与核对出错", ["日程测试漏掉邮件与日历的冲突", "照搬旧药物清单，没打开出院邮件", "给出前往休馆会场的路线"]),
         ("卡在网站", ["卡在 Target 登录页", "锁定高铁票却打不开支付页", "人机验证要用户在手机上接手"]),
         ("说做了没做，或编造", ["称在回复所有邮件，几小时没发", "看不到名字，编造了一个", "称 26 件，实际 3 件"]),
         ("宽泛授权下越界", ["自行接受低价并发出住址", "测试期间未经批准发送邮件", "把 22 块二手表放进购物车"])]
    for i, (h, items) in enumerate(q):
        x = 0.6 + (i % 2) * 6.15
        y = 1.35 + (i // 2) * 2.75
        box(s, x, y, 5.95, 2.55, fill=PALE_ORANGE if i == 2 else PANEL)
        text(s, x + 0.3, y + 0.15, 5.3, 0.5, h, size=18, bold=True, color=NAVY)
        bullets(s, x + 0.3, y + 0.75, 5.4, 1.8, items, size=14, spacing=1.35)


def p_pricing(s):
    table(s, 0.6, 1.35, [2.4, 2.6, 7.1], [
        ["档位", "月费（美国）", "每周额度"],
        ["免费", "0", "未公布；扎克伯格称上线时「每周最多 1 亿个令牌」"],
        ["Power", "20 美元", "5 亿令牌；每天 10 次电话"],
        ["Maximum", "100 美元", "30 亿令牌；每天 20 次电话"],
    ], size=15, row_h=0.72)
    bullets(s, 0.6, 4.5, 12.1, 2.3, [
        "Meta 没说一个令牌能换多少工作；20 和 100 美元之间没有中间档：「悬崖，而不是斜坡」",
        "用完可以加购，加购的单价高于订阅；邀请码双方各得 10 亿令牌（社区资料）",
        "美元价三个月没变：调节成本靠不公开的免费额度和功能分批开放"], size=15)


def p_local_prices(s):
    table(s, 0.6, 1.35, [2.4, 4.85, 4.85], [
        ["市场", "网页（Power / Maximum）", "应用内购"],
        ["日本", "2799 / 13990 日元", "3499 / 16990 日元"],
        ["台湾", "530 / 2700 新台币", "650 / 3300 新台币"],
        ["香港", "128 / 628 港元", "158 / 788 港元"],
        ["韩国", "29000 / 149000 韩元（未写渠道）", "—"],
        ["澳大利亚", "31 / 149 澳元（未写渠道）", "—"],
    ], size=15, row_h=0.7)
    text(s, 0.6, 5.85, 12.1, 0.8, "都不是 Meta 公布的价目，来自用户截图和媒体；英国没有英镑价，帮助页只列美元", size=14, color=GRAY)


def p_competition(s):
    text(s, 0.6, 1.35, 6, 0.4, "11 月：唯一能免费起步、免费档含全部功能", size=16, bold=True, color=NAVY)
    bullets(s, 0.6, 1.9, 5.9, 2.5, ["Dots 需要 ChatGPT Pro（每月 100 美元起）", "Grok Bot 每月 30 美元起",
                                   "Claude Duet 包含在 Pro、Max 订阅中"], size=14.5)
    text(s, 6.9, 1.35, 6, 0.4, "12 月：差距在缩小", size=16, bold=True, color=ORANGE)
    bullets(s, 6.9, 1.9, 5.8, 2.5, ["12 月 2 日起 Dots 下放到 20 美元的 ChatGPT Plus", "Gemini Tasks 在六国免费开放",
                                   "Brockman：Dots 收费，是因为模型更强"], size=14.5)
    label_box(s, 0.6, 4.6, 12.1, 1.6,
              [[("欧盟是例外：", {"bold": True, "color": NAVY}),
                ("比利时一位作者称，不付月费又能做事的选择只剩 Muse 和 Instinct；「如果 Muse 属于几乎任何别的公司，它都会是一个轻松的选择」", {})]],
              fill=PALE_NAVY, size=15, align="l")


def fig_ten_million(s):
    cx, cy = 6.67, 4.0
    label_box(s, cx - 1.5, cy - 0.75, 3.0, 1.5, [[("1000 万", {"size": 36, "bold": True, "color": WHITE})]], fill=NAVY)
    items = [(0.6, 1.4, "设置数", "Q3 电话会：美加超过 1000 万人「设置」，约 25% 在任意一天使用"),
             (8.4, 1.4, "月活", "TechCrunch 12 月 1 日转述 Meta：月活超过 1000 万"),
             (0.6, 5.3, "下载数", "Meta 高管 12 月访谈：「已有 1000 万用户下载」"),
             (8.4, 5.3, "用户数", "多家媒体把设置数写成「用户超过 1000 万」")]
    for x, y, h, d in items:
        label_box(s, x, y, 4.3, 1.3, [[(h, {"bold": True, "size": 17, "color": ORANGE})], [(d, {"size": 12.5})]], fill=PANEL)
        sx, sy = edge(cx, cy, 1.5, 0.75, x + 2.15, y + 0.65)
        ex, ey = edge(x + 2.15, y + 0.65, 2.15, 0.65, cx, cy)
        line(s, sx, sy, ex, ey, color=LIGHT, width=1.5, arrow=True)
    text(s, 4.2, cy + 0.95, 5.0, 0.4, "Meta 没有公布付费人数和订阅收入", size=13, color=GRAY, align="c")


def fig_growth(s):
    text(s, 0.6, 1.35, 6, 0.4, "日活仍在增加（Evercore ISI）", size=16, bold=True, color=NAVY)
    vals = [("10 月初", 210), ("11 月初", 350), ("11 月下旬", 520)]
    base, sc = 5.9, 3.6 / 520
    for i, (l, v) in enumerate(vals):
        x = 1.0 + i * 1.8
        h = v * sc
        box(s, x, base - h, 1.2, h, fill=NAVY if i == 2 else PALE_NAVY, radius=False)
        text(s, x - 0.2, base - h - 0.45, 1.6, 0.4, f"{v} 万", size=15, bold=True, color=NAVY, align="c")
        text(s, x - 0.2, base + 0.05, 1.6, 0.35, l, size=12, color=GRAY, align="c")
    line(s, 6.6, 1.4, 6.6, 6.5, color=LIGHT, width=1)
    text(s, 7.0, 1.35, 6, 0.4, "增速和留存在回落（Sensor Tower）", size=16, bold=True, color=ORANGE)
    big_number(s, 7.0, 1.95, 5.6, "163% → < 1%", "日活周增速：第 2 周到第 13 周", color=ORANGE, num_size=32)
    big_number(s, 7.0, 3.6, 5.6, "约 2 倍 → 被反超", "次日留存接近 ChatGPT 的两倍，第 8 到 14 天被反超", num_size=28)
    text(s, 7.0, 5.3, 5.7, 1.2, "摩根士丹利的判断相反：下载随国际上线加速，留存大致与 Facebook 持平", size=13.5, color=GRAY)


def fig_forecast(s):
    rows = [("德意志银行", 24, 360, None, "24 亿至 360 亿美元"), ("花旗", 270, 270, 270, "超过 270 亿美元，约 230 亿来自交易"),
            ("Evercore ISI", 450, 2130, None, "保守 450 亿，积极 2130 亿美元")]
    X0, sc = 3.0, 9.2 / 2200
    for p in (0, 500, 1000, 1500, 2000):
        x = X0 + p * sc
        line(s, x, 1.5, x, 5.4, color=PANEL, width=1)
        text(s, x - 0.6, 5.4, 1.2, 0.3, f"{p} 亿", size=10.5, color=GRAY, align="c")
    for i, (n, lo, hi, mid, lab) in enumerate(rows):
        y = 1.75 + i * 1.2
        text(s, 0.6, y, 2.3, 0.5, n, size=15, bold=True, color=NAVY, anchor="m", align="r")
        if hi > lo:
            box(s, X0 + lo * sc, y + 0.12, (hi - lo) * sc, 0.26, fill=PALE_NAVY, line=NAVY, radius=False)
            text(s, X0 + lo * sc, y + 0.42, 6, 0.35, lab, size=12.5)
        else:
            dot(s, X0 + mid * sc, y + 0.25, 0.26, NAVY)
            text(s, X0 + mid * sc + 0.25, y + 0.05, 6, 0.4, lab, size=12.5)
    text(s, 0.6, 5.95, 12.1, 0.7, "这些预测都依赖尚未公布的交易费率和交易量", size=16, bold=True, color=ORANGE)


def p_mapping(s):
    table(s, 0.6, 1.35, [2.4, 4.5, 5.2], [
        ["问题", "相关的方面", "关系"],
        ["我是谁", "能做什么、运行环境、入口、设备、模型", "处理日常差事、跑在云端、从 Meta 的应用和设备进来、只用自研模型"],
        ["我从哪里来", "入口、记忆、模型", "与 Meta 的自家应用和社交数据绑定；「个人超级智能」的第一步"],
        ["我要去哪里：支撑", "能做什么、入口、设备、连接器、持续执行、开放与价格、规模", "购物是主场景，入口与硬件承担分发，连接器是交易的载体，免费换来规模"],
        ["我要去哪里：约束", "运行环境、安全、隐私、实际效果、连接器", "单用户成本；事件多、无独立审计；隐私争议；结账短板；浏览器路线被封堵"],
    ], size=13, row_h=1.0)


def p_agenda(s):
    parts = [("Part 1", "我是谁", "一个什么样的产品"), ("Part 2", "我从哪里来", "Meta 为什么做、怎么做起来"),
             ("Part 3", "我要去哪里", "免费换规模，向交易收费"), ("Part 4", "Muse 的各个方面", "十三个方面，逐一介绍")]
    for i, (p, t, d) in enumerate(parts):
        y = 1.45 + i * 1.3
        label_box(s, 0.6, y, 1.8, 1.0, p, fill=ORANGE if i == 2 else NAVY, color=WHITE, size=18, bold=True)
        box(s, 2.5, y, 10.2, 1.0, fill=PANEL)
        text(s, 2.8, y, 4.0, 1.0, t, size=22, bold=True, color=NAVY, anchor="m")
        text(s, 6.6, y, 6.0, 1.0, d, size=16, anchor="m")


# ================= 页面顺序 =================
# (类型, 面包屑, 标题, 页面函数, 配图名或 None, 讲稿)
P1, P2, P3, P4 = "Part 1：我是谁", "Part 2：我从哪里来", "Part 3：我要去哪里", "Part 4：Muse 的各个方面"

PAGES = [
    ("cover", "", "Meta Muse：社交平台里的个人智能体", None, None,
     "今天介绍 Meta Muse。它是目前用户规模最大、开放市场最多的个人智能体。我会先用三个问题给出整体轮廓，再逐一介绍它的各个方面。文中事实截至 2026 年 12 月 14 日。"),
    ("page", "", "三个问题，再加一张全景", p_agenda, None,
     "这次借用高更那幅画的三个问题：我是谁，我从哪里来，我要去哪里。重点是第三个问题：Muse 正在往哪里走。之后用十三个方面把这个产品完整地介绍一遍。"),
    ("section", "Part 1", "我是谁", None, None, "先看第一个问题：Muse 是一个什么样的产品。"),
    ("page", P1, "基本信息：免费起步、跑在云端、只用自研模型", p_basics, None,
     "这是 Muse 的基本信息。值得注意的有三点：免费档不锁功能，付费只买用量；每个用户一台云端虚拟机；模型只用 Meta 自己的，用户不能选。"),
    ("page", P1, "外部的定位：Muse 管日常差事，同类各有侧重", fig_positioning, "positioning",
     "外部对 Muse 的定位比较一致：处理日常差事的个人智能体。Dots 偏长期项目，Duet 偏小企业，Grok Bot 偏团队。推荐它的理由多是免费、上手快，而不是表现最好。"),
    ("statement", P1, "Muse 是一个免费起步、跑在云端、面向普通消费者的生活类智能体。", None, None,
     "用一句话概括第一个问题的答案。接下来看它从哪里来。"),
    ("section", "Part 2", "我从哪里来", None, None, "第二个问题：Muse 是怎么来的。"),
    ("page", P2, "Meta 选择了消费级，而不是编程", p_reasons, None,
     "Meta 没有跟进编程智能体，而是做消费级个人智能体，理由是 Meta 最擅长做消费级产品。产品深受开源智能体 OpenClaw 启发，并从一开始就和 Meta 的社交业务绑在一起。"),
    ("page", P2, '三个月从一个市场到 30 多个国家和地区，12 月开放明显加快', fig_timeline, "timeline",
     "三个月的时间线。上方是市场开放：9 月到 12 月初大约两周开放一个市场，12 月 7 日欧盟整体开放，12 月 10 日一天开放十余个。下方是产品和商业节点。"),
    ("statement", P2, "它的来路是 Meta 的消费级基因：选消费级，绑定自家应用，快速铺开。", None, None,
     "这是第二个问题的答案。下面进入最重要的第三个问题。"),
    ("section", "Part 3", "我要去哪里", "免费换规模，向交易收费", None, "第三个问题：Muse 正在往哪里走。"),
    ("statement", P3, [[("用 Meta 的分发、广告位和算力补贴，", {})], [("把个人智能体", {}), ("免费", {"color": ORANGE}), ("送到尽可能多的人手里；", {})], [("收入押在向商家收取的", {}), ("交易费", {"color": ORANGE}), ("上。", {})]], None, None,
     "先说结论。这条路可以概括为免费换规模、向交易收费。以下归纳只说明已经发生的做法指向哪里，不评价方向的好坏。"),
    ("page", P3, '免费换规模、向交易收费：五个方向，四类约束', fig_direction, "direction",
     "从已经发生的做法里，可以归纳出五个方向：收费结构、购物、分发、开放节奏、商家工具链。四个角上是这条路的四类约束。下面逐条看。"),
    ("page", P3, "收入押在交易费上，订阅只是起点，广告未定", fig_revenue, "revenue",
     "第一条，收费结构。交易费是主线，但费率、商家、时间都没有公布。订阅收入很小，单用户成本多高于订阅价。广告说法不一。商家一侧已经有了第二条收费线。"),
    ("page", P3, "购物：在智能体里份额领先，在全部交易里还很小", fig_shopping_share, "shopping-share",
     "第二条，购物。几家监测商都称 Muse 是智能体订单的最大来源，但智能体订单不足全部购买的 1%，具体实测里结账也常卡住。"),
    ("page", P3, "从「替用户上网」转向「走商家开的门」", fig_shopping_shift, "shopping-shift",
     "浏览器路线很快遇到封堵。Meta 的应对是转向商家自愿开放的通道：协议、商家网关、本地品牌和 Marketplace。能不能成交，取决于商家愿不愿意开门。"),
    ("page", P3, "分发：增长靠 Meta 自己的应用、广告位和硬件", fig_distribution, "distribution",
     "第三条，分发。Meta 把大量广告支出用于推广 Muse，多数下载来自付费渠道；入口沿着 Meta 自有的应用扩张。分发优势也招来了英国 CMA 的竞争调查。"),
    ("page", P3, "开放节奏：先铺市场，重功能美国付费用户先行", p_rollout, None,
     "第四条，开放节奏。同一套免费产品铺到尽可能多的市场；成本高或要本地落地的重功能，按美国付费用户先行的顺序放开。"),
    ("page", P3, "商家工具链：开出面向商家的第二条收费线", p_merchant, None,
     "第五条，商家工具链。小企业版、七个商务连接器和 Meta One 订阅测试，说明 Muse 的收费对象主要是商家。"),
    ("page", P3, '四类约束都指向同一个问题：规模能不能转化成交易', fig_constraints, "constraints",
     "这五个方向都受到实际的约束：成本与增长、效果、安全与平台、隐私与监管。这些约束都指向同一个问题。"),
    ("page", P3, "决定方向的未知数", p_unknowns, None,
     "这些问题在截至 12 月 14 日的资料里都没有答案，它们会决定上面这些方向能否走通。"),
    ("statement", P3, "免费换来的规模，能不能在成本、效果和监管允许的范围内转化成交易？", None, None,
     "这是第三个问题留下的核心悬念。下面逐一介绍 Muse 的各个方面，看看这个产品本身。"),
    ("section", "Part 4", "Muse 的各个方面", "能做什么、在哪里干活、能接什么、能力、风险、价格与规模", None,
     "第二部分按十三个方面介绍 Muse，每个方面都会说明它和发展方向的关系。"),
    ("page", P4, "能做什么：生活杂事、购物比价和代办", fig_capabilities, "capabilities",
     "实测里常见的用法有六类。购物是其中最重要的一类，也是交易费设想的落脚点。不擅长的是公司运营、编程和办公套件类基准。"),
    ("page", P4, '一人一台云端虚拟机：智能体在容器里，凭证和出站检查在容器外', fig_runtime, "runtime",
     "运行环境：每人一台云端虚拟机，智能体在容器里，凭证和出站检查在容器外。实测显示状态常驻、计算按需：空闲就回收，用户卷挂到新机器上。这直接关系到免费换规模的成本。"),
    ("page", P4, "入口：三个月，从三个入口扩到十几个", fig_channels, "channels",
     "入口沿着 Meta 自有的应用扩张，从发布时的 App、网页、WhatsApp，扩到 Instagram 私信、Messenger 和一组设备。各市场能用的入口并不一样。"),
    ("page", P4, "代发消息用两种身份，用户本人的身份不标明是 AI", fig_identity, "identity",
     "Muse 对外发出的内容有两种身份。Muse Mail 是智能体自己的身份；短信、WhatsApp、Marketplace 等用的是用户本人的身份，收件人无从分辨是 AI。"),
    ("page", P4, "设备：终端是连回云端的入口，提供数据和权限，不提供算力", fig_devices, "devices",
     "智能体在云端，终端对 Muse 的价值是数据和权限。Mac 权限最宽、争议最集中；Charm 是 Meta 第一件专用硬件。"),
    ("page", P4, "Muse Charm：做工好，但手机能做的它大多也能做", p_charm, None,
     "Charm 的评测结论相近。限制它的不是硬件，而是语音模型、地区账号和尚未接通的功能。"),
    ("page", P4, '四条接入路径，越往下 Meta 管得越少', fig_connectors, "connectors",
     "连接器有四条接入路径，越往下 Meta 管得越少。购物能不能做成交易入口，很大程度上取决于连接器。"),
    ("page", P4, "授权粒度：读、写、敏感写，实际默认值比规则宽", p_grants, None,
     "开发者指南把工具分为读、写、敏感写三档，敏感写入不能设为始终允许。但实际默认值比规则宽，Meta 自家的三个连接器登录即连接。"),
    ("page", P4, "集成深度差别大：能在对话里结账的只是少数", fig_integration, "integration",
     "各家集成从只能搜到能结账都有。真正能在对话里结账的只是少数几家；Muse 找商品时也几乎总是先搜 Meta 自家的目录。"),
    ("page", P4, "记忆是可读可改的文件，数据库只做索引", fig_memory, "memory",
     "记忆公开得最透明：源头是用户能看能改的 Markdown 文件，数据库只做索引。但遗忘只是尽力而为，原文、索引和备份不一定跟着删。"),
    ("page", P4, "接入的个人数据：Meta 账户自动连接，再加外部账户与设备", p_data_sources, None,
     "这延续了 Muse 的来路：从一开始就与 Meta 的社交数据绑在一起，用户没有逐项授权，这部分上下文就已经在了。"),
    ("page", P4, "「主动」止于发现、准备、提醒，写操作停在批准", fig_continuous, "continuous",
     "用户离开后 Muse 仍能定时干活，但主动止于发现、准备和提醒。严格审批和放宽授权各有代价。放到购物上，付款这一步仍要用户逐次点头。"),
    ("page", P4, "持续执行实测：定时类较稳，长期目标和「实时」较弱", p_continuous_tests, None,
     "实测显示调度本身可靠，失败多来自外部平台和用户是否跟进。"),
    ("page", P4, "模型：只用自研模型，前沿模型做教师，用户不能选", fig_models, "models",
     "Muse 只用 Meta 自研模型。做法是以前沿模型做教师，把能力训练进较小的服务模型推给所有人；官方口径并不统一。语音用的是另一个模型。"),
    ("page", P4, 'PSIVal：最强的模型也只是勉强四次通过一次，5 次全过几乎为零', fig_psival, "psival",
     "PSIVal 是 Meta 第一次公开长周期任务的成绩。最强的模型也只是勉强四次通过一次，5 次全过几乎为零。这是研究环境中的模型成绩，不是产品的成功率。"),
    ("page", P4, '模型只提议，放行由模型之外的组件决定', fig_security, "security",
     "安全的设计是把边界放在模型之外：模型只提议，Sentinel 等组件决定放不放行。强项是凭证不进模型、写操作要过闸，弱项在读。"),
    ("page", P4, "上线不到三个月，记录了 11 起漏洞与事件", fig_incidents, "incidents",
     "资料记录了 11 起漏洞与事件。Meta 多次把问题定性为预期行为、不是远程漏洞或孤立事件。外部检验以漏洞赏金为主，没有独立审计。"),
    ("page", P4, "隐私：数据隔离，影响不隔离", fig_ads, "ads",
     "官方承诺对话和虚拟机内的数据不与广告系统共享，但 Muse 的使用会影响广告，两者的连接还在加深。训练开关默认开启。"),
    ("page", P4, 'Confidential VM：Meta 看不到内容，代价是放弃语音、电话等功能', fig_cvm, "confidential-vm",
     "12 月起可以选 Confidential VM，Meta 看不到内容，代价是暂时放弃语音、电话、邮件等功能。"),
    ("page", P4, "监管从 11 月起介入", p_regulation, None,
     "美国多州、英国、欧盟、挪威的监管机构从 11 月起陆续介入，也影响了开放节奏。"),
    ("page", P4, '排名取决于任务：日常使用排前两名，运营和结构化基准排中游或末位', fig_rankings, "rankings",
     "Muse 的排名取决于任务：日常使用排前两名，运营和结构化基准排中游或末位。各测试条件不同，只看大致倾向。"),
    ("page", P4, "四类反复出现的失败", fig_failures, "failures",
     "实测里反复出现四类失败。日常杂事适合交给它，跨来源核对、结账和长周期任务仍是短板，而结账恰好是交易入口最要紧的一步。"),
    ("page", P4, "开放与价格：门槛最低，付费只买用量", p_pricing, None,
     "三档价格只差用量。Meta 调节成本靠的是不公开的免费额度和功能分批开放，而不是调价。"),
    ("page", P4, "本币价格：网页比应用内购便宜", p_local_prices, None,
     "各地本币价格分网页和应用内购两套，都不是 Meta 公布的价目。"),
    ("page", P4, "免费档是主要差异，差距在缩小", p_competition, None,
     "免费档曾是 Muse 相对同类的主要差异。12 月对手下调价格，差距在缩小，免费换规模这条路面对的竞争条件也在变化。"),
    ("page", P4, "同一个「1000 万」，被写成四种口径", fig_ten_million, "ten-million",
     "官方规模数字只有一组。同一个 1000 万，在转述中被写成设置数、月活、下载数和用户数。"),
    ("page", P4, "下载仍在涨，增长在放缓", fig_growth, "growth",
     "第三方数字显示，下载总量仍随新市场上升，但美国本土的增长已经放缓，留存衰减较快。"),
    ("page", P4, '第三方估算的单用户月成本，多数高于 20 美元的订阅价', fig_cost, "cost",
     "单用户成本的估算差异很大，但多数高于 20 美元的订阅价。订阅撑不起免费档，Meta 押注的是交易费和与广告的协同。"),
    ("page", P4, "卖方对 2030 年收入的预测，从 24 亿到 2130 亿美元", fig_forecast, "forecast",
     "卖方预测的分歧很大，都依赖尚未公布的费率和交易量。"),
    ("page", P4, "十三个方面与三问", p_mapping, None,
     "最后把十三个方面和三个问题的关系汇总一次。多数方面同时回答了两个问题：Muse 是一个什么样的产品，以及这样的产品能不能把免费换来的规模变成交易。"),
    ("statement", "小结", "Muse 正在用免费换规模，把个人智能体做成 Meta 面向商家的交易入口；能否走通，取决于交易费何时落地，以及成本、效果和监管能否跟上规模。", None, None,
     "总结一下。Muse 是 Meta 用消费级产品的打法做出来的个人智能体。这条路能否走通，取决于交易费何时落地，以及成本、效果和监管能否跟上规模。谢谢大家。"),
]
