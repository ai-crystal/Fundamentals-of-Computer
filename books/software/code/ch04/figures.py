# -*- coding: utf-8 -*-
"""第四章插图：数组与链表、哈希表、复杂度增长。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

import math

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def arraylist():
    fig, ax = setup(5.3, 3.1)

    label(ax, 4.0, 55.0, "数组", fs=9.0, color=INK, ha="left", weight="bold")
    w, h = 12.0, 9.0
    for i in range(6):
        x = 6.0 + i * (w + 0.6)
        fc = PALE_WARN if i == 3 else PALE
        box(ax, x, 42.0, w, h, fc=fc, ec=LINE, radius=0.4)
        label(ax, x + w / 2, 46.5, str(i * 7 + 3), fs=7.4, color=INK)
        label(ax, x + w / 2, 39.4, str(i), fs=6.4, color=GREY)
    label(ax, 4.0, 34.0, "下标 3 的地址 = 起始地址 + 3 × 每个元素的大小，一步算到",
          fs=6.6, color=SOFT, ha="left")

    label(ax, 4.0, 27.5, "链表", fs=9.0, color=INK, ha="left", weight="bold")
    pos = [(6.0, 15.0), (24.0, 10.0), (42.0, 16.0), (60.0, 11.0), (78.0, 15.0)]
    for i, (x, y) in enumerate(pos):
        box(ax, x, y, 14.0, 7.0, fc=PALE, ec=LINE, radius=0.4)
        label(ax, x + 4.6, y + 3.5, str(i + 1), fs=7.0, color=INK)
        ax.plot([x + 9.4, x + 11.4], [y + 3.5, y + 3.5], color=GREY, lw=0.8)
        label(ax, x + 12.0, y + 3.5, "•", fs=7.0, color=GREY)
        if i < len(pos) - 1:
            nx, ny = pos[i + 1]
            arrow(ax, (x + 14.0, y + 4.2), (nx, ny + 3.6), color=ACCENT,
                  lw=1.0, ms=7, rad=0.12)
    label(ax, 4.0, 3.0, "找第 5 个要顺着指针走 4 次，节点还散在不同位置",
          fs=6.6, color=SOFT, ha="left")
    return save(fig, "04", "arraylist.png")


def hash():
    fig, ax = setup(5.3, 3.2)

    label(ax, 4.0, 57.0, "键", fs=8.4, color=INK, ha="left", weight="bold")
    keys = ["u1001", "u1002", "u1003", "u1004"]
    for i, k in enumerate(keys):
        x = 4.0 + i * 18.0
        box(ax, x, 48.0, 15.0, 6.5, fc=PALE_2, ec=LINE, radius=0.5)
        label(ax, x + 7.5, 51.2, k, fs=7.0, color=INK)
        arrow(ax, (x + 7.5, 48.0), (x + 7.5 + (37.5 - (x + 7.5)) * 0.12, 42.6),
              color=GREY, lw=0.8, ms=6)

    box(ax, 4.0, 32.0, 69.0, 10.0, fc=PALE_BLUE, ec=ACCENT_2, radius=0.6)
    label(ax, 38.5, 37.0, "哈希函数：把键算成一个格子编号", fs=7.6, color=ACCENT)
    arrow(ax, (55.0, 32.0), (55.0, 24.2), color=ACCENT, lw=1.1, ms=8)

    cw, gap = 10.8, 0.6
    idx_used = {1: "u1001", 2: "u1002", 5: "u1003"}
    for i in range(8):
        x = 4.0 + i * (cw + gap)
        fc = PALE_WARN if i == 2 else PALE
        box(ax, x, 14.0, cw, 7.0, fc=fc, ec=LINE, radius=0.4)
        txt = idx_used.get(i, "—")
        label(ax, x + cw / 2, 17.5, txt, fs=6.4,
              color=INK if i in idx_used else LINE)
        label(ax, x + cw / 2, 11.4, str(i), fs=6.2, color=GREY)

    x2 = 4.0 + 2 * (cw + gap)
    arrow(ax, (x2 + cw * 0.78, 14.0), (x2 + cw * 0.78, 11.0), color=WARN,
          lw=0.9, ms=6)
    box(ax, x2, 4.0, cw, 6.6, fc=PALE_WARN, ec=WARN, radius=0.4)
    label(ax, x2 + cw / 2, 7.3, "u1004", fs=6.4, color=WARN)
    label(ax, x2 + cw + 2.4, 8.6, "两个键算出同一格，挂成一条短链",
          fs=6.4, color=WARN, ha="left")
    return save(fig, "04", "hash.png")


def growth():
    fig, ax = setup(5.3, 3.4)

    x0, x1 = 11.0, 90.0
    y0, y1 = 8.0, 54.0

    def px(n):
        return x0 + (math.log10(n) - 1.0) / 5.0 * (x1 - x0)

    def py(t):
        return y0 + max(min(math.log10(t), 12.0), 0.0) / 12.0 * (y1 - y0)

    ax.plot([x0, x1 + 1.0], [y0, y0], color=GREY, lw=0.9)
    ax.plot([x0, x0], [y0, y1 + 2.0], color=GREY, lw=0.9)

    for e, txt in ((1, "10"), (2, "100"), (3, "1 千"), (4, "1 万"),
                   (5, "10 万"), (6, "100 万")):
        x = px(10 ** e)
        ax.plot([x, x], [y0, y0 - 0.9], color=GREY, lw=0.8)
        label(ax, x, 5.4, txt, fs=5.8, color=GREY)
    label(ax, (x0 + x1) / 2, 1.6, "输入规模", fs=6.8, color=SOFT)

    for e, txt in ((0, "1"), (3, "1 千"), (6, "100 万"), (9, "10 亿"), (12, "1 万亿")):
        y = py(10 ** e)
        ax.plot([x0, x0 - 0.9], [y, y], color=GREY, lw=0.8)
        label(ax, x0 - 1.5, y, txt, fs=5.8, color=GREY, ha="right")

    ns = [10 ** (1 + i * 5.0 / 120) for i in range(121)]
    curves = [
        ("n²", [n * n for n in ns], WARN),
        ("n log n", [n * math.log2(n) for n in ns], ACCENT_2),
        ("n", list(ns), ACCENT),
        ("log n", [math.log2(n) for n in ns], GREY),
    ]
    for name, ts, color in curves:
        ax.plot([px(n) for n in ns], [py(t) for t in ts], color=color, lw=1.2)
        label(ax, x1 + 1.6, py(ts[-1]), name, fs=6.6, color=color, ha="left")

    label(ax, x0, y1 + 6.2, "纵轴是运算次数，两轴都按数量级压缩", fs=6.3, color=GREY,
          ha="left")
    return save(fig, "04", "growth.png")


if __name__ == "__main__":
    arraylist()
    hash()
    growth()
