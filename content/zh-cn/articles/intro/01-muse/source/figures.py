"""01 Meta Muse 配图版：从演讲版里挑出给文章配图的页面，每页一张图。

运行（在仓库根目录）：
  python3 content/zh-cn/articles/intro/01-muse/source/figures.py <输出目录>
生成 muse-figures.pptx，并打印每页对应的配图文件名（fig-NN-<名字>）。
再用 soffice 转 PDF、pdftoppm 转 PNG（见 skills/write-blog/references/series.md「PPT」）。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pages import *  # noqa: E402,F403

out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
prs = new_deck()
names = []
for kind, part, title, fn, fig, note in PAGES:
    if not fig:
        continue
    s = blank(prs)
    figure_frame(s, title)
    fn(s)
    names.append(f"fig-{len(names) + 1:02d}-{fig}")
out.mkdir(parents=True, exist_ok=True)
prs.save(out / "muse-figures.pptx")
print("\n".join(names))
