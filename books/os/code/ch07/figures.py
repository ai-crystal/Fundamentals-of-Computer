# -*- coding: utf-8 -*-
"""第七章插图：交错执行、有界缓冲区、环形等待。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def interleave():
    fig, ax = setup(5.3, 3.2)
    cols = [10 + i * 14.5 for i in range(6)]
    w, h = 13.0, 11.0
    lane_a = {0: "读 stock\n得 1", 2: "寄存器\n减 1", 4: "写回 0"}
    lane_b = {1: "读 stock\n得 1", 3: "寄存器\n减 1", 5: "写回 0"}

    label(ax, 5.0, 45.5, "线程 A", fs=6.8, color=INK)
    label(ax, 5.0, 29.5, "线程 B", fs=6.8, color=INK)

    for i, x in enumerate(cols):
        if i in lane_a:
            box(ax, x, 40.0, w, h, fc=PALE_BLUE, ec=LINE)
            label(ax, x + w / 2, 45.5, lane_a[i], fs=6.5, color=SOFT)
        if i in lane_b:
            box(ax, x, 24.0, w, h, fc=PALE, ec=LINE)
            label(ax, x + w / 2, 29.5, lane_b[i], fs=6.5, color=SOFT)

    label(ax, 5.0, 55.0, "时间", fs=6.6, color=GREY, ha="center")
    arrow(ax, (9.0, 55.0), (96.5, 55.0), color=LINE, lw=1.0, ms=6)

    box(ax, 10.0, 6.0, 87.0, 9.0, fc="#fbfbf8", ec=LINE)
    values = ["1", "1", "1", "1", "0", "0"]
    for i, x in enumerate(cols):
        if i:
            ax.plot([x - 0.75, x - 0.75], [6.0, 15.0], color=LINE, lw=0.8)
        col = WARN if values[i] == "0" else SOFT
        label(ax, x + w / 2, 10.5, values[i], fs=7.4, color=col,
              weight="bold")

    label(ax, 10.0, 17.2, "内存里的 stock", fs=6.6, color=GREY, ha="left")
    label(ax, 53.5, 2.2, "两次写回都是 0，后写的一次覆盖了先写的一次",
          fs=6.5, color=GREY)
    return save(fig, "07", "interleave.png")


def bounded():
    fig, ax = setup(5.3, 2.85)
    box(ax, 2.0, 26.0, 16.0, 12.0, "生产者", fc=PALE_WARN, ec=LINE, fs=8.0,
        color=INK)
    box(ax, 82.0, 26.0, 16.0, 12.0, "消费者", fc=PALE_WARN, ec=LINE, fs=8.0,
        color=INK)

    slots = [25.0 + i * 10.6 for i in range(5)]
    for i, x in enumerate(slots):
        if i < 3:
            box(ax, x, 26.0, 9.4, 12.0, fc=PALE_BLUE, ec=LINE)
            label(ax, x + 4.7, 32.0, f"数据 {i + 1}", fs=6.4, color=SOFT)
        else:
            box(ax, x, 26.0, 9.4, 12.0, fc=PALE_2, ec=LINE)
            label(ax, x + 4.7, 32.0, "空", fs=6.6, color=GREY)

    arrow(ax, (18.0, 32.0), (24.4, 32.0), color=ACCENT, lw=1.1, ms=7)
    arrow(ax, (77.9, 32.0), (81.4, 32.0), color=ACCENT, lw=1.1, ms=7)

    label(ax, 53.0, 47.0, "empty 信号量 = 2（还能放几个）", fs=6.8, color=ACCENT,
          weight="bold")
    for x in slots[3:]:
        arrow(ax, (x + 4.7, 44.0), (x + 4.7, 38.6), color=ACCENT_2, lw=0.9,
              ms=6)

    label(ax, 53.0, 10.0, "full 信号量 = 3（已经放了几个）", fs=6.8, color=ACCENT,
          weight="bold")
    for x in slots[:3]:
        arrow(ax, (x + 4.7, 13.0), (x + 4.7, 25.4), color=ACCENT_2, lw=0.9,
              ms=6)

    label(ax, 53.0, 2.6, "队列满了生产者就睡在 empty 上，空了消费者就睡在 full 上",
          fs=6.5, color=GREY)
    return save(fig, "07", "bounded.png")


def deadlock():
    fig, ax = setup(5.3, 3.0)
    box(ax, 12.0, 40.0, 24.0, 11.0, "线程 A", fc=PALE_BLUE, ec=LINE, fs=8.2,
        color=INK)
    box(ax, 64.0, 40.0, 24.0, 11.0, "账户甲", fc=PALE_2, ec=LINE, fs=8.2,
        color=INK)
    box(ax, 64.0, 14.0, 24.0, 11.0, "线程 B", fc=PALE_BLUE, ec=LINE, fs=8.2,
        color=INK)
    box(ax, 12.0, 14.0, 24.0, 11.0, "账户乙", fc=PALE_2, ec=LINE, fs=8.2,
        color=INK)

    arrow(ax, (36.0, 45.5), (64.0, 45.5), color=WARN, lw=1.2, ms=8, ls="--")
    label(ax, 50.0, 49.0, "申请甲", fs=6.8, color=WARN)

    arrow(ax, (76.0, 40.0), (76.0, 25.0), color=ACCENT, lw=1.2, ms=8)
    label(ax, 78.0, 32.5, "甲已分给 B", fs=6.6, color=ACCENT, ha="left")

    arrow(ax, (64.0, 19.5), (36.0, 19.5), color=WARN, lw=1.2, ms=8, ls="--")
    label(ax, 50.0, 16.0, "申请乙", fs=6.8, color=WARN)

    arrow(ax, (24.0, 25.0), (24.0, 40.0), color=ACCENT, lw=1.2, ms=8)
    label(ax, 22.0, 32.5, "乙已分给 A", fs=6.6, color=ACCENT, ha="right")

    label(ax, 50.0, 32.5, "环形等待", fs=7.2, color=WARN, weight="bold")

    ax.plot([16.0, 24.0], [5.0, 5.0], color=ACCENT, lw=1.2)
    label(ax, 25.5, 5.0, "已分配", fs=6.6, color=SOFT, ha="left")
    ax.plot([48.0, 56.0], [5.0, 5.0], color=WARN, lw=1.2, ls="--")
    label(ax, 57.5, 5.0, "正在申请", fs=6.6, color=SOFT, ha="left")
    return save(fig, "07", "deadlock.png")


if __name__ == "__main__":
    interleave()
    bounded()
    deadlock()
