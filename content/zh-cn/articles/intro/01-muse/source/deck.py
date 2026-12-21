"""01 Meta Muse 演讲版：全部页面，讲稿写在备注里。

运行（在仓库根目录）：
  python3 content/zh-cn/articles/intro/01-muse/source/deck.py <输出目录>
生成 muse-talk.pptx。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pages import *  # noqa: E402,F403

out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
prs = new_deck()
for n, (kind, part, title, fn, _fig, note) in enumerate(PAGES, start=1):
    s = blank(prs)
    if kind == "cover":
        cover_page(s, title, "个人智能体介绍系列 · 产品篇 01", "资料截至 2026 年 12 月 14 日")
    elif kind == "section":
        section_page(s, part, title, fn if isinstance(fn, str) else None)
    elif kind == "statement":
        talk_frame(s, part, "", n)
        statement_page(s, title)
    else:
        talk_frame(s, part, title, n)
        fn(s)
    notes(s, note)
out.mkdir(parents=True, exist_ok=True)
prs.save(out / "muse-talk.pptx")
print(len(PAGES), "pages")
