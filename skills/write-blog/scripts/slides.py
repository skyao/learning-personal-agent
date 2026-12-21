"""介绍篇 PPT 的共用版式（用户 2026-12-20 决定：自己设计一套简洁版式，不用下载的模板）。

全系列的演讲版和配图版都从这里取颜色、字体和基本图形，改一处全系列跟着变。
用法见 skills/write-blog/references/series.md「PPT」一节。
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

# ---- 颜色 ----
NAVY = RGBColor(0x1F, 0x3A, 0x5F)     # 主色：标题、重点
ORANGE = RGBColor(0xE0, 0x7B, 0x39)   # 强调色：每页最多一处
TEXT = RGBColor(0x33, 0x33, 0x33)     # 正文
GRAY = RGBColor(0x6B, 0x72, 0x80)     # 辅助文字
LIGHT = RGBColor(0xB8, 0xC0, 0xCC)    # 辅助线
PANEL = RGBColor(0xF2, 0xF4, 0xF7)    # 浅底色块
PALE_NAVY = RGBColor(0xE3, 0xEA, 0xF3)
PALE_ORANGE = RGBColor(0xFB, 0xEB, 0xDF)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
# 四组产品的低饱和色（跨篇对照时用）
GROUP = {
    "海外大厂": RGBColor(0x4A, 0x6F, 0xA5),
    "模型公司": RGBColor(0x5E, 0x8C, 0x7A),
    "海外创业公司": RGBColor(0x8A, 0x6F, 0xA8),
    "国内": RGBColor(0xB0, 0x6A, 0x5E),
}

FONT = "Microsoft YaHei"
FONT_EA = "微软雅黑"
W, H = Inches(13.333), Inches(7.5)


def new_deck():
    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H
    return prs


def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def _font(run, size, bold=False, color=TEXT):
    f = run.font
    f.name = FONT
    f.size = Pt(size)
    f.bold = bold
    f.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", FONT_EA)


def text(slide, x, y, w, h, content, size=16, bold=False, color=TEXT,
         align="l", anchor="t", spacing=1.15):
    """content 可以是字符串（\n 分段），或段落列表；段落可以是 [(文字, {size,bold,color}), ...]。"""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.04)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
    paras = content.split("\n") if isinstance(content, str) else content
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
        para.line_spacing = spacing
        runs = [(p, {})] if isinstance(p, str) else p
        for t, opt in runs:
            r = para.add_run()
            r.text = t
            _font(r, opt.get("size", size), opt.get("bold", bold), opt.get("color", color))
    return tb


def box(slide, x, y, w, h, fill=PANEL, line=None, radius=True, dash=False, lw=1.0):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h))
    if radius:
        shp.adjustments[0] = min(0.12, 0.08 * 2 / max(min(w, h), 0.3))
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(lw)
        if dash:
            shp.line.dash_style = 4  # dash
    shp.shadow.inherit = False
    shp.text_frame.text = ""
    return shp


def label_box(slide, x, y, w, h, content, fill=PANEL, color=TEXT, size=15, bold=False,
              line=None, align="c", dash=False):
    box(slide, x, y, w, h, fill=fill, line=line, dash=dash)
    return text(slide, x + 0.08, y, w - 0.16, h, content, size=size, bold=bold,
                color=color, align=align, anchor="m")


def line(slide, x1, y1, x2, y2, color=LIGHT, width=1.5, arrow=False, dash=False):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                   Inches(x2), Inches(y2))
    c.line.color.rgb = color
    c.line.width = Pt(width)
    if dash:
        c.line.dash_style = 4
    if arrow:
        ln = c.line._get_or_add_ln()
        tail = etree.SubElement(ln, qn("a:tailEnd"))
        tail.set("type", "triangle")
        tail.set("w", "med")
        tail.set("len", "med")
    return c


def dot(slide, cx, cy, d=0.16, fill=NAVY):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - d / 2), Inches(cy - d / 2),
                               Inches(d), Inches(d))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.fill.background()
    s.shadow.inherit = False
    return s


def figure_frame(slide, title):
    """配图版的页面：左上一句标题（结论）；不放资料出处（用户 2026-12-20 决定：影响视觉，出处由正文和参考资料交代）、面包屑和页码。"""
    text(slide, 0.6, 0.35, 12.1, 0.7, title, size=26, bold=True, color=NAVY)


def talk_frame(slide, part, title, page, series="Personal Agent 介绍"):
    """演讲版的页面：面包屑、结论式标题、页脚（系列名、页码）。内容区约 y=1.25 到 6.85。
    截止日期只在封面交代一次，页脚不重复（用户 2026-12-21 决定：每页都写太醒目）。"""
    text(slide, 0.6, 0.18, 8, 0.32, part, size=12, color=GRAY)
    text(slide, 0.6, 0.45, 12.1, 0.7, title, size=24, bold=True, color=NAVY)
    text(slide, 0.6, 7.05, 8, 0.3, series, size=10, color=GRAY)
    text(slide, 11.7, 7.05, 1.0, 0.3, str(page), size=10, color=GRAY, align="r")


def notes(slide, content):
    """讲稿写在备注里。"""
    slide.notes_slide.notes_text_frame.text = content


def cover_page(slide, title, subtitle, meta):
    box(slide, 0, 0, 13.333, 7.5, fill=WHITE, radius=False)
    box(slide, 0.6, 2.3, 0.12, 2.2, fill=ORANGE, radius=False)
    text(slide, 0.95, 2.2, 11.5, 1.1, title, size=44, bold=True, color=NAVY)
    text(slide, 0.95, 3.35, 11.5, 0.7, subtitle, size=22, color=TEXT)
    text(slide, 0.95, 4.2, 11.5, 0.5, meta, size=14, color=GRAY)


def section_page(slide, part, title, sub=None):
    """章节页：Part 编号和一个短句（或问题）。"""
    box(slide, 0, 0, 13.333, 7.5, fill=NAVY, radius=False)
    text(slide, 0.9, 2.4, 11.5, 0.6, part, size=20, color=PALE_ORANGE)
    text(slide, 0.9, 3.0, 11.5, 1.2, title, size=44, bold=True, color=WHITE)
    if sub:
        text(slide, 0.9, 4.3, 11.5, 0.8, sub, size=18, color=PALE_NAVY)


def statement_page(slide, content, sub=None):
    """收拢页或设问页：页面上只有一句放大的话。content 可用富文本段落。"""
    text(slide, 1.2, 2.2, 10.9, 2.6, content, size=32, bold=True, color=NAVY, align="c", anchor="m", spacing=1.3)
    if sub:
        text(slide, 1.2, 5.0, 10.9, 0.8, sub, size=16, color=GRAY, align="c")


def table(slide, x, y, widths, rows, size=13, header=True, row_h=None, hl_col0=True):
    """简单表格：第一行是表头（深蓝底白字），其余行交替浅底。widths 单位为英寸。"""
    rh = row_h or 0.5
    for i, r in enumerate(rows):
        yy = y + i * rh
        if header and i == 0:
            box(slide, x, yy, sum(widths), rh, fill=NAVY, radius=False)
        elif i % 2 == 0:
            box(slide, x, yy, sum(widths), rh, fill=PANEL, radius=False)
        xx = x
        for j, (w, c) in enumerate(zip(widths, r)):
            if header and i == 0:
                text(slide, xx + 0.1, yy, w - 0.2, rh, c, size=size, bold=True, color=WHITE, anchor="m")
            else:
                text(slide, xx + 0.1, yy, w - 0.2, rh, c, size=size,
                     bold=(j == 0 and hl_col0), color=NAVY if (j == 0 and hl_col0) else TEXT, anchor="m")
            xx += w


def bullets(slide, x, y, w, h, items, size=16, spacing=1.45, color=TEXT):
    return text(slide, x, y, w, h, [[("· " + t, {})] if isinstance(t, str) else t for t in items],
                size=size, color=color, spacing=spacing)


def big_number(slide, x, y, w, num, desc, color=NAVY, num_size=40, desc_size=14):
    text(slide, x, y, w, 0.85, num, size=num_size, bold=True, color=color)
    text(slide, x, y + 0.85, w, 1.0, desc, size=desc_size, color=TEXT)
