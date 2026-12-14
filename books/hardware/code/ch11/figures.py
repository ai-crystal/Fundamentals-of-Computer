# -*- coding: utf-8 -*-
"""第十一章插图：良率对比、先进封装剖面、计算与存储的位置。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def yield_compare():
    fig, ax = setup(5.3, 2.8)
    label(ax, 25.0, 46.0, "一颗大芯片", fs=6.8, color=INK, weight="bold")
    box(ax, 5.0, 14.0, 40.0, 28.0, fc=PALE_WARN, ec=WARN, lw=1.1)
    for px, py in [(18.0, 33.0), (33.0, 22.0)]:
        ax.plot([px], [py], marker="x", color=WARN, ms=6, mew=1.6, zorder=5)
    label(ax, 25.0, 8.0, "一处缺陷，整块报废", fs=6.5, color=WARN)

    label(ax, 76.0, 46.0, "四颗小芯片", fs=6.8, color=INK, weight="bold")
    boxes = [(56.0, 30.0, False), (77.0, 30.0, True), (56.0, 15.0, False), (77.0, 15.0, False)]
    for x, y, bad in boxes:
        fc = PALE_WARN if bad else PALE_BLUE
        ec = WARN if bad else ACCENT_2
        box(ax, x, y, 19.0, 13.0, fc=fc, ec=ec, lw=0.9)
        if bad:
            ax.plot([x + 9.5], [y + 6.5], marker="x", color=WARN, ms=6, mew=1.6, zorder=5)
    label(ax, 76.0, 8.0, "三块合格，一块报废", fs=6.5, color=ACCENT)
    return save(fig, "11", "yield.png")


def package():
    fig, ax = setup(5.3, 2.5)
    rect(ax, 4.0, 8.0, 92.0, 8.6, fc="#e9e9e3", ec=LINE, lw=0.9, zorder=1)
    label(ax, 50.0, 12.3, "封装基板", fs=6.5, color=SOFT, zorder=3)
    rect(ax, 10.0, 16.6, 80.0, 5.0, fc=PALE_BLUE, ec=ACCENT_2, lw=0.9, zorder=2)
    label(ax, 50.0, 19.1, "中介层（硅转接板）", fs=6.5, color=ACCENT, zorder=3)

    dies = [(14.0, 21.6, 26.0, 17.0, "计算芯片", PALE),
            (43.0, 21.6, 20.0, 12.0, "输入输出", PALE_2),
            (66.0, 21.6, 20.0, 15.0, "计算芯片", PALE)]
    for x, y, w, h, name, fc in dies:
        box(ax, x, y, w, h, fc=fc, ec=LINE, lw=0.9, zorder=4)
        label(ax, x + w / 2, y + h / 2, name, fs=6.5, color=INK, zorder=5)
        for k in range(4):
            bx = x + 2.4 + k * (w - 4.8) / 3.0
            rect(ax, bx - 0.8, y - 0.9, 1.6, 1.0, fc=GREY, ec="none", zorder=5)

    label(ax, 50.0, 41.6, "几块芯片贴在同一层上，连线走中介层内部", fs=6.5, color=SOFT)
    return save(fig, "11", "package.png")


def nearmem():
    fig, ax = setup(5.3, 2.35)

    def array(x, y, w=16.0, h=24.0, cells=False):
        box(ax, x, y, w, h, fc=PALE, ec=LINE, lw=0.9, zorder=2)
        for r in range(3):
            for c in range(4):
                cx = x + 0.8 + c * (w - 1.6) / 4.0
                cy = y + 0.9 + r * (h - 1.8) / 3.0
                cw = (w - 1.6) / 4.0 - 0.6
                ch = (h - 1.8) / 3.0 - 0.6
                rect(ax, cx, cy, cw, ch, fc="white", ec=LINE, lw=0.5, zorder=3)
                if cells:
                    rect(ax, cx + cw / 2 - 1.0, cy + ch / 2 - 1.0, 2.0, 2.0,
                         fc=ACCENT, ec="none", zorder=4)

    # 分开
    box(ax, 1.0, 22.0, 6.0, 6.0, fc=ACCENT, ec="none", zorder=3)
    label(ax, 4.0, 19.4, "计算", fs=6.5, color=ACCENT)
    array(14.0, 16.0)
    arrow(ax, (7.8, 25.0), (13.4, 25.0), color=WARN, lw=1.0, ms=7, style="<|-|>")
    label(ax, 15.0, 5.0, "分开", fs=6.8, color=INK, weight="bold")

    # 近存
    array(45.0, 16.0)
    box(ax, 45.0, 10.4, 16.0, 4.6, fc=ACCENT, ec="none", zorder=3)
    label(ax, 53.0, 12.7, "逻辑", fs=6.0, color="white", zorder=4)
    label(ax, 53.0, 5.0, "近存", fs=6.8, color=INK, weight="bold")

    # 存内
    array(78.0, 16.0, cells=True)
    label(ax, 86.0, 5.0, "存内", fs=6.8, color=INK, weight="bold")

    label(ax, 86.0, 42.0, "每格都带计算", fs=6.5, color=GREY)
    return save(fig, "11", "nearmem.png")


if __name__ == "__main__":
    yield_compare()
    package()
    nearmem()
