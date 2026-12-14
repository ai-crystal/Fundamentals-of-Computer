# -*- coding: utf-8 -*-
"""第十章插图：家庭网络分段、2.4 GHz 信道重叠、空口时间分配。"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def topology():
    fig, ax = setup(5.3, 3.4)

    box(ax, 2.0, 30.0, 15.0, 12.0, fc=PALE_2, ec=LINE)
    label(ax, 9.5, 36.0, "互联网", fs=8.4, color=INK)

    box(ax, 20.0, 30.0, 15.0, 12.0, fc=PALE_2, ec=LINE)
    label(ax, 27.5, 37.6, "光猫", fs=8.4, color=INK)
    label(ax, 27.5, 33.4, "光电转换", fs=6.2, color=SOFT)

    box(ax, 38.0, 24.0, 20.0, 28.0, fc=PALE_BLUE, ec=ACCENT, lw=1.1)
    label(ax, 48.0, 47.6, "路由器", fs=8.8, color=INK, weight="bold")
    ax.plot([41.5, 54.5], [43.4, 43.4], color=LINE, lw=0.7)
    for i, txt in enumerate(["地址转换", "分配地址", "基本防火墙"]):
        label(ax, 48.0, 38.0 - i * 5.4, txt, fs=6.3, color=SOFT)

    box(ax, 62.0, 32.0, 14.0, 12.0, fc=PALE, ec=LINE)
    label(ax, 69.0, 39.4, "无线接入点", fs=6.8, color=INK)
    label(ax, 69.0, 35.6, "AP", fs=6.4, color=GREY)

    box(ax, 80.0, 36.0, 17.0, 8.0, fc=PALE_2, ec=LINE)
    label(ax, 88.5, 40.0, "手机", fs=7.6, color=INK)
    box(ax, 80.0, 24.0, 17.0, 8.0, fc=PALE_2, ec=LINE)
    label(ax, 88.5, 28.0, "笔记本", fs=7.6, color=INK)
    box(ax, 80.0, 12.0, 17.0, 8.0, fc=PALE_2, ec=LINE)
    label(ax, 88.5, 16.0, "电视", fs=7.6, color=INK)

    arrow(ax, (17.0, 36.0), (20.0, 36.0), color=ACCENT, lw=1.1, ms=6)
    arrow(ax, (35.0, 38.0), (38.0, 38.0), color=ACCENT, lw=1.1, ms=6)
    arrow(ax, (58.0, 38.0), (62.0, 38.0), color=ACCENT, lw=1.1, ms=6)
    arrow(ax, (76.0, 40.5), (80.0, 40.0), color=ACCENT_2, lw=1.0, ms=6)
    arrow(ax, (76.0, 37.0), (80.0, 28.0), color=ACCENT_2, lw=1.0, ms=6)
    arrow(ax, (76.0, 34.0), (80.0, 16.0), color=ACCENT_2, lw=1.0, ms=6)

    ax.plot([60.0, 60.0], [8.0, 55.0], color=WARN, lw=0.9, ls=(0, (4, 3)))
    label(ax, 57.5, 57.0, "公网地址侧", fs=6.4, color=GREY, ha="right")
    label(ax, 62.5, 57.0, "私有地址侧", fs=6.4, color=WARN, ha="left")

    label(ax, 2.0, 2.6, "越往右，地址越私有，外面越难直接连进来",
          fs=6.8, color=GREY, ha="left")
    return save(fig, "10", "topology.png")


def channel():
    fig, ax = setup(5.3, 3.0)

    base, amp = 14.0, 26.0
    step = 6.3
    centers = [18.0 + i * step for i in range(13)]
    keep = {1, 6, 11}

    xs = [2.0 + i * 0.25 for i in range(385)]
    for idx, c in enumerate(centers, start=1):
        ys = [base + amp * math.exp(-((x - c) / 7.6) ** 2) for x in xs]
        if idx in keep:
            ax.fill_between(xs, [base] * len(xs), ys, color=PALE_BLUE, zorder=1)
            ax.plot(xs, ys, color=ACCENT, lw=1.1, zorder=3)
            label(ax, c, 44.0, f"信道 {idx}", fs=6.6, color=ACCENT, weight="bold")
        else:
            ax.plot(xs, ys, color=LINE, lw=0.8, ls=(0, (4, 2)), zorder=2)

    ax.plot([2.0, 98.0], [base, base], color=GREY, lw=0.9)
    for idx, c in enumerate(centers, start=1):
        ax.plot([c, c], [base - 1.2, base + 1.2], color=GREY, lw=0.8)
        label(ax, c, 10.6, str(idx), fs=6.6, color=GREY)

    label(ax, 2.0, 5.2, "相邻信道中心频率相隔 5 MHz，单个信道宽 20 MHz，覆盖范围必然重叠",
          fs=6.6, color=SOFT, ha="left")
    return save(fig, "10", "channel.png")


def airtime():
    fig, ax = setup(5.3, 2.6)

    label(ax, 2.0, 37.0, "两个新设备", fs=7.4, color=INK, ha="left")
    row_a = [(30.0, "A", PALE_BLUE), (34.0, "B", PALE), (38.0, "A", PALE_BLUE),
             (42.0, "B", PALE), (46.0, "A", PALE_BLUE), (50.0, "B", PALE)]
    for x, txt, fc in row_a:
        box(ax, x, 32.0, 3.6, 8.0, fc=fc, ec=LINE, radius=0.5)
        label(ax, x + 1.8, 36.0, txt, fs=7.2, color=INK)

    label(ax, 2.0, 19.0, "再加一台老设备", fs=7.4, color=INK, ha="left")
    row_b = [(30.0, 3.6, "A", PALE_BLUE), (34.0, 13.6, "旧", PALE_WARN),
             (48.0, 3.6, "B", PALE), (52.0, 13.6, "旧", PALE_WARN),
             (66.0, 3.6, "A", PALE_BLUE), (70.0, 3.6, "B", PALE)]
    for x, w, txt, fc in row_b:
        box(ax, x, 14.0, w, 8.0, fc=fc, ec=LINE, radius=0.5)
        label(ax, x + w / 2, 18.0, txt, fs=7.2,
              color=INK if txt != "旧" else WARN)

    for x in (53.6, 73.6):
        ax.plot([x, x], [11.0, 43.0], color=WARN, lw=0.7, ls=(0, (3, 3)), zorder=1)
    label(ax, 52.0, 45.0, "先完成", fs=6.4, color=GREY, ha="right")
    label(ax, 76.0, 45.0, "同样的数据量，更晚完成", fs=6.4, color=WARN, ha="left")

    arrow(ax, (28.0, 5.0), (94.0, 5.0), color=GREY, lw=0.9, ms=6)
    label(ax, 96.0, 5.0, "时间", fs=6.4, color=GREY, ha="left")
    return save(fig, "10", "airtime.png")


if __name__ == "__main__":
    topology()
    channel()
    airtime()
