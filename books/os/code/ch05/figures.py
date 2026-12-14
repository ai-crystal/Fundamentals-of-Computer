# -*- coding: utf-8 -*-
"""第五章插图：三种调度策略的时间线、多核与缓存亲和、处理器占用怎么算。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def strategies():
    fig, ax = setup(5.3, 3.05)
    rows = [
        (43.0, "先来先服务", "谁先到谁先上，一个跑完再下一个", PALE),
        (27.0, "时间片轮转", "每人一小片，轮着来", PALE_BLUE),
        (11.0, "优先级", "急的先跑，慢的往后排", PALE_WARN),
    ]
    data = [
        [("A", 0.0, 30.0, PALE), ("B", 30.0, 35.0, PALE_2), ("C", 65.0, 30.0, PALE)],
        [("A", 0.0, 12.0, PALE), ("B", 12.0, 12.0, PALE_2), ("C", 24.0, 12.0, PALE),
         ("A", 36.0, 12.0, PALE), ("B", 48.0, 12.0, PALE_2),
         ("C", 60.0, 12.0, PALE), ("A", 72.0, 12.0, PALE),
         ("B", 84.0, 12.0, PALE_2)],
        [("C", 0.0, 35.0, PALE), ("A", 35.0, 30.0, PALE), ("B", 65.0, 30.0, PALE_2)],
    ]
    for (y, name, note, _), segs in zip(rows, data):
        label(ax, 1.6, y + 1.4, name, fs=7.4, color=INK, ha="left", weight="bold")
        label(ax, 1.6, y - 2.4, note, fs=6.0, color=GREY, ha="left")
        for tag, start, dur, fc in segs:
            x = 34.0 + start * 0.64
            w = dur * 0.64
            box(ax, x, y - 4.0, w, 8.0, tag, fc=fc, ec=LINE, fs=6.6, lw=0.8)
    ax.plot([34.0, 34.0], [3.6, 50.0], color=LINE, lw=0.7)
    label(ax, 34.0, 1.6, "时间", fs=6.0, color=GREY, ha="left")
    label(ax, 98.0, 54.0, "同样三个程序，排在后头的那个等的时间差很多", fs=6.8,
          color=GREY, ha="right")
    return save(fig, "05", "strategies.png")


def multicore():
    fig, ax = setup(5.3, 2.95)
    box(ax, 14.0, 42.0, 72.0, 8.0, "就绪队列　等待上处理器的线程", fc=PALE_2,
        ec=LINE, fs=7.0)
    box(ax, 5.0, 20.0, 40.0, 14.0, fc="white", ec=ACCENT_2, lw=1.0)
    label(ax, 25.0, 30.6, "核 0", fs=7.6, color=ACCENT, weight="bold")
    label(ax, 25.0, 25.2, "线程 X 正在跑，缓存是热的", fs=6.2, color=SOFT)
    box(ax, 55.0, 20.0, 40.0, 14.0, fc="white", ec=ACCENT_2, lw=1.0)
    label(ax, 75.0, 30.6, "核 1", fs=7.6, color=ACCENT, weight="bold")
    label(ax, 75.0, 25.2, "线程 Y 正在跑，缓存是热的", fs=6.2, color=SOFT)

    arrow(ax, (34.0, 42.0), (25.0, 34.4), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (66.0, 42.0), (75.0, 34.4), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (45.0, 27.0), (55.0, 27.0), color=WARN, lw=1.0, ms=7, ls=(0, (3, 2)))
    label(ax, 50.0, 18.0, "把线程挪到另一个核", fs=6.2, color=WARN)

    label(ax, 50.0, 11.0, "挪动能把空闲的核算力用起来，代价是新核上什么都得重新装",
          fs=6.6, color=SOFT)
    label(ax, 50.0, 4.4, "核与核也不完全对等，有的核快，有的核省电", fs=7.0, color=GREY)
    return save(fig, "05", "multicore.png")


def cpu_percent():
    fig, ax = setup(5.3, 2.5)
    label(ax, 3.0, 44.0, "按核心显示", fs=7.2, color=INK, ha="left", weight="bold")
    label(ax, 52.0, 44.0, "按整机显示", fs=7.2, color=INK, ha="left", weight="bold")

    for i in range(8):
        cx = 3.0 + (i % 4) * 11.0
        cy = 32.0 - (i // 4) * 12.0
        busy = i == 3
        box(ax, cx, cy, 9.4, 8.6, "", fc=PALE_WARN if busy else PALE_2,
            ec=WARN if busy else LINE, lw=0.9)
        label(ax, cx + 4.7, cy + 6.0, f"核 {i}", fs=5.8, color=GREY)
        label(ax, cx + 4.7, cy + 2.8, "100%" if busy else "0%", fs=6.2,
              color=WARN if busy else GREY)

    box(ax, 52.0, 22.0, 44.0, 9.0, "", fc=PALE_2, ec=LINE, lw=0.9)
    rect(ax, 52.0, 22.0, 5.5, 9.0, fc=PALE_WARN, ec=WARN, lw=0.9, zorder=3)
    label(ax, 54.7, 33.4, "12.5%", fs=6.2, color=WARN, zorder=5)
    label(ax, 74.0, 15.0, "八个核里一个跑满，整机就是 12.5%", fs=6.4, color=SOFT)
    label(ax, 3.0, 8.0, "同一个状态，两种读法", fs=6.8, color=GREY, ha="left")
    label(ax, 3.0, 2.0, "数字按一个时间窗口平均，尖峰会被摊平", fs=6.8, color=GREY,
          ha="left")
    return save(fig, "05", "cpu-percent.png")


if __name__ == "__main__":
    strategies()
    multicore()
    cpu_percent()
