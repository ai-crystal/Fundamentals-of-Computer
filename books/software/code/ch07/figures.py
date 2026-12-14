# -*- coding: utf-8 -*-
"""第七章插图：测试金字塔、断点与调用栈、二分定位。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def pyramid():
    fig, ax = setup(5.3, 3.0)

    apex_y, base_y = 52.0, 8.0
    half = 40.0

    def hw(y):
        return half * (apex_y - y) / (apex_y - base_y)

    bands = [(8.0, 24.0, "单元测试　数百条", PALE_BLUE, ACCENT_2),
             (24.0, 38.0, "集成测试　几十条", PALE, LINE),
             (38.0, 52.0, "端到端　几条", PALE_2, LINE)]

    for y0, y1, txt, fc, ec in bands:
        pts = [(50 - hw(y0), y0), (50 + hw(y0), y0),
               (50 + hw(y1), y1), (50 - hw(y1), y1)]
        ax.add_patch(Polygon(pts, closed=True, facecolor=fc, edgecolor=ec,
                             linewidth=0.9, zorder=2))
        label(ax, 50.0, (y0 + y1) / 2, txt, fs=6.8, color=INK, zorder=3)

    label(ax, 50.0, 55.4, "越往上越慢，也越少", fs=6.8, color=SOFT)
    label(ax, 4.0, 3.0, "底层定位准、跑得快；顶层最接近真实使用，失败时却常常说不清原因",
          fs=6.4, color=GREY, ha="left")
    return save(fig, "07", "pyramid.png")


def debug():
    fig, ax = setup(5.3, 3.0)

    # 代码面板
    box(ax, 2.0, 6.0, 46.0, 46.0, fc="white", ec=LINE, lw=0.9, radius=0.5)
    label(ax, 4.0, 49.0, "shipping.py", fs=6.6, color=GREY, ha="left")

    code = ["def shipping_fee(d, w):",
            "    base = 8.0",
            "    if d > 1000:",
            "        base += 20.0",
            "    rate = w * 1.5",
            "    return round_money(base + rate)"]
    ys = [46.0, 40.2, 34.4, 28.6, 22.8, 17.0]
    for i, (ln, y) in enumerate(zip(code, ys)):
        if i == 5:
            rect(ax, 3.0, y - 2.6, 44.0, 5.4, fc=PALE_WARN, zorder=2)
        label(ax, 6.4, y, ln, fs=6.0, color=INK if i != 5 else WARN,
              ha="left", zorder=4)


    # 变量面板
    box(ax, 54.0, 26.0, 44.0, 26.0, fc=PALE_BLUE, ec=ACCENT_2, radius=0.5)
    label(ax, 56.0, 48.6, "变量", fs=6.6, color=ACCENT, ha="left")
    rows = [("d", "1200"), ("w", "2.0"), ("base", "28.0"), ("rate", "3.0")]
    for i, (k, v) in enumerate(rows):
        y = 43.8 - i * 4.4
        label(ax, 57.0, y, k, fs=6.3, color=SOFT, ha="left")
        label(ax, 68.0, y, v, fs=6.3, color=INK, ha="left")

    # 调用栈
    box(ax, 54.0, 4.0, 44.0, 20.0, fc=PALE_2, ec=LINE, radius=0.5)
    label(ax, 56.0, 20.8, "调用栈", fs=6.6, color=SOFT, ha="left")
    frames = ["shipping_fee", "calc_order", "handle_request"]
    for i, f in enumerate(frames):
        y = 16.6 - i * 4.4
        if i == 0:
            rect(ax, 55.0, y - 2.0, 42.0, 4.2, fc=PALE_WARN, zorder=3)
        label(ax, 57.0, y, f, fs=6.3,
              color=WARN if i == 0 else SOFT, ha="left", zorder=4)

    arrow(ax, (48.4, 22.0), (53.4, 33.0), color=ACCENT_2, lw=0.8, ms=6,
          ls=(0, (2, 2)))
    arrow(ax, (48.4, 18.0), (53.4, 13.0), color=ACCENT_2, lw=0.8, ms=6,
          ls=(0, (2, 2)))
    label(ax, 2.0, 2.0, "左边是你写的代码，右边是暂停这一刻机器的状态",
          fs=6.4, color=GREY, ha="left")
    return save(fig, "07", "debug.png")


def bisect():
    fig, ax = setup(5.3, 3.2)

    n = 16
    x0, x1 = 14.0, 92.0
    step = (x1 - x0) / (n - 1)

    def cx(i):
        return x0 + i * step

    rows = [
        (48.0, 0, 15, 7, "好", ACCENT_2),
        (36.0, 8, 15, 11, "坏", WARN),
        (24.0, 8, 11, 9, "好", ACCENT_2),
        (12.0, 10, 11, 10, "坏", WARN),
    ]
    for y, a, b, mid, res, col in rows:
        ax.plot([cx(a), cx(b)], [y, y], color=LINE, lw=1.2, zorder=1)
        for e in (a, b):
            ax.plot([cx(e), cx(e)], [y - 1.6, y + 1.6], color=LINE, lw=1.0,
                    zorder=1)
        ax.plot([cx(mid)], [y], marker="o", ms=5.4, color=col, zorder=4)
        label(ax, cx(mid), y + 4.4, f"试第 {mid + 1} 个：{res}", fs=6.4,
              color=col)

    label(ax, 2.0, 4.0, "从 16 个提交开始，每轮砍一半", fs=6.2,
          color=GREY, ha="left")
    label(ax, cx(10), 4.0, "第 11 个就是分界", fs=6.4, color=WARN)
    return save(fig, "07", "bisect.png")


if __name__ == "__main__":
    pyramid()
    debug()
    bisect()
