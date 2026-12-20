"""01 Meta Muse 配图版：每页一张文章配图。

运行（在仓库根目录）：
  python3 content/zh-cn/articles/intro/01-muse/source/figures.py <输出目录>
生成 muse-figures.pptx；再用 soffice 转 PDF、pdftoppm 转 PNG（见 series.md「PPT」）。
数据全部取自文章正文，截至 2026 年 12 月 14 日。
"""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[6] / "skills/write-blog/scripts"))
from slides import *  # noqa: E402,F403

out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
prs = new_deck()


# ---------- 1 时间线 ----------
def fig_timeline():
    s = blank(prs)
    figure_frame(s, "三个月从一个市场到 30 多个国家和地区，12 月开放明显加快",
                 "资料：Meta 各地上线稿、财报电话会与媒体报道，截至 2026 年 12 月 14 日")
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


def edge(cx, cy, hw, hh, tx, ty, pad=0.08):
    """从矩形中心 (cx, cy) 指向 (tx, ty) 的射线与矩形边的交点，外扩 pad。"""
    dx, dy = tx - cx, ty - cy
    k = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
    n = (dx * dx + dy * dy) ** 0.5
    return cx + dx * k + dx / n * pad, cy + dy * k + dy / n * pad


# ---------- 2 方向总图 ----------
def fig_direction():
    s = blank(prs)
    figure_frame(s, "免费换规模、向交易收费：五个方向，四类约束",
                 "依据文章第一部分「我要去哪里」，截至 2026 年 12 月 14 日")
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
def fig_constraints():
    s = blank(prs)
    figure_frame(s, "四类约束都指向同一个问题：规模能不能转化成交易",
                 "资料：摩根士丹利（经 36 氪）、Sensor Tower（经 Adweek）、Meta PSIVal、Merkle、路透社、监管机构公告")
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
def fig_runtime():
    s = blank(prs)
    figure_frame(s, "一人一台云端虚拟机：智能体在容器里，凭证和出站检查在容器外",
                 "资料：Meta 安全文章、NebuSec 等第三方拆解、用户实测")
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
def fig_connectors():
    s = blank(prs)
    figure_frame(s, "四条接入路径，越往下 Meta 管得越少",
                 "资料：Meta 帮助中心与开发者指南、新加坡网络安全局等联合提示")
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
def fig_security():
    s = blank(prs)
    figure_frame(s, "模型只提议，放行由模型之外的组件决定",
                 "资料：Meta「我们如何将安全构建进 Muse」，NebuSec 逆向分析")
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
def fig_psival():
    s = blank(prs)
    figure_frame(s, "PSIVal：最强的模型也只是勉强四次通过一次，5 次全过几乎为零",
                 "资料：Meta Superintelligence Labs「PSIVal」，2026-12-11；v0.2.5，每个模型 5 次运行，研究环境，不代表产品成功率")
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
def fig_rankings():
    s = blank(prs)
    figure_frame(s, "排名取决于任务：日常使用排前两名，运营和结构化基准排中游或末位",
                 "资料：各测试方公开结果，2026 年 9 月至 12 月；各测试的输入、套餐、日期不同，只看大致倾向")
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
def fig_cvm():
    s = blank(prs)
    figure_frame(s, "Confidential VM：Meta 看不到内容，代价是放弃语音、电话等功能",
                 "资料：Meta 帮助中心「了解 Muse 的 Confidential VM」，2026-12-03")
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
def fig_cost():
    s = blank(prs)
    figure_frame(s, "第三方估算的单用户月成本，多数高于 20 美元的订阅价",
                 "资料：摩根士丹利（9 月研报）、中金、Evercore、从业者估计（社群转述）；年、日数字按 12 个月、30 天换算")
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
            text(s, X0 + lo * scale, y + 0.42, 6, 0.35, lab, size=12, color=TEXT)
        else:
            text(s, X0 + hi * scale + 0.2, y + 0.05, 4.5, 0.4, lab, size=12, color=TEXT)
    text(s, 0.6, 6.5, 12.1, 0.4, "对照：摩根士丹利称基准情景下单用户年成本约 445 美元，高于 Meta 全球每用户年收入约 70 美元",
         size=12, color=TEXT)


FIGS = [("timeline", fig_timeline), ("direction", fig_direction), ("constraints", fig_constraints),
        ("runtime", fig_runtime), ("connectors", fig_connectors), ("security", fig_security),
        ("psival", fig_psival), ("rankings", fig_rankings), ("confidential-vm", fig_cvm), ("cost", fig_cost)]

if __name__ == "__main__":
    for _, f in FIGS:
        f()
    out.mkdir(parents=True, exist_ok=True)
    prs.save(out / "muse-figures.pptx")
    print("\n".join(f"{i + 1:02d}-{n}" for i, (n, _) in enumerate(FIGS)))
