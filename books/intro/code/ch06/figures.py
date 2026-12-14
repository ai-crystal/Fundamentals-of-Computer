# -*- coding: utf-8 -*-
"""第六章插图：存储层次的阶梯、DRAM 与闪存单元的差别。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def ladder():
    fig, ax = setup(5.3, 3.2)          # y: 0–60.4
    rows = [
        ("寄存器", "几十到几百字节", "一个周期", PALE_BLUE),
        ("一级缓存", "几十 KB", "几个周期", PALE_BLUE),
        ("内存", "几 GB 到几十 GB", "上百个周期", PALE),
        ("固态硬盘", "几百 GB 到几 TB", "几十微秒", PALE_WARN),
        ("机械硬盘", "几 TB 到几十 TB", "几毫秒", PALE_WARN),
    ]
    y, h, gap = 44.5, 8.0, 1.6
    for i, (name, cap, lat, fc) in enumerate(rows):
        left = 20.0 - i * 3.6
        w = 42.0 + i * 7.2
        box(ax, left, y, w, h, fc=fc, ec=LINE)
        label(ax, left + 4.0, y + h / 2, name, fs=7.4, color=INK,
              ha="left", weight="bold")
        label(ax, left + w - 4.0, y + h / 2, cap, fs=6.0, color=GREY,
              ha="right")
        label(ax, 80.0, y + h / 2, lat, fs=6.2, color=ACCENT_2, ha="left")
        y -= (h + gap)

    arrow(ax, (3.0, 50.0), (3.0, 4.0), color=ACCENT, lw=1.0, ms=9)
    label(ax, 0.6, 27.0, "越往下越慢", fs=6.2, color=ACCENT, rotation=-90)
    arrow(ax, (97.0, 50.0), (97.0, 4.0), color=ACCENT, lw=1.0, ms=9)
    label(ax, 98.6, 27.0, "越往下越便宜", fs=6.2, color=ACCENT, rotation=-90)

    label(ax, 20.0, 2.2, "容量与延迟同时变化，没有哪一层能被省掉", fs=6.6,
          color=SOFT, ha="left")
    return save(fig, "06", "ladder.png")


def cells():
    fig, ax = setup(5.3, 3.0)          # y: 0–56.6

    # 左：DRAM
    label(ax, 24.0, 51.6, "动态存储器：一位一个电容", fs=7.4, color=INK,
          weight="bold")
    label(ax, 2.0, 30.0, "字线", fs=6.4, color=GREY, ha="left")
    arrow(ax, (8.6, 30.0), (12.4, 30.0), color=GREY, lw=0.9, ms=6)
    box(ax, 13.0, 25.0, 15.0, 10.0, fc=PALE_BLUE, ec=ACCENT_2)
    label(ax, 20.5, 30.0, "晶体管", fs=6.6, color=INK)
    ax.plot([28.6, 33.0], [30.0, 30.0], color=INK, lw=1.1)
    ax.plot([33.0, 33.0], [25.5, 34.5], color=INK, lw=1.6)
    ax.plot([35.4, 35.4], [25.5, 34.5], color=INK, lw=1.6)
    ax.plot([35.4, 39.4], [30.0, 30.0], color=INK, lw=1.1)
    ax.plot([39.4, 39.4], [30.0, 25.0], color=INK, lw=1.1)
    for i, wdt in enumerate((7.0, 4.6, 2.2)):
        yy = 25.0 - i * 1.5
        ax.plot([39.4 - wdt / 2, 39.4 + wdt / 2], [yy, yy], color=INK, lw=1.1)
    label(ax, 34.2, 36.6, "电容", fs=6.4, color=INK)
    label(ax, 44.0, 23.4, "接地", fs=6.0, color=GREY, ha="left")

    label(ax, 24.0, 18.0, "一位 = 一个晶体管 + 一个电容", fs=6.6, color=SOFT)
    label(ax, 24.0, 13.2, "结构最简，所以每 GB 最便宜", fs=6.4, color=SOFT)
    label(ax, 24.0, 8.4, "电荷会漏，必须不停刷新才存得住", fs=6.4, color=SOFT)

    ax.plot([48.0, 48.0], [6.0, 52.0], color="#eceae6", lw=0.9)

    # 右：闪存
    label(ax, 74.0, 51.6, "闪存：把电荷关起来", fs=7.4, color=INK,
          weight="bold")
    box(ax, 62.0, 38.0, 26.0, 7.0, fc=PALE, ec=LINE)
    label(ax, 75.0, 41.5, "控制栅", fs=6.4, color=INK)
    box(ax, 62.0, 29.0, 26.0, 6.0, fc=PALE_WARN, ec="#c9a08c")
    label(ax, 75.0, 32.0, "浮栅（存电荷）", fs=6.2, color=INK)
    box(ax, 62.0, 20.0, 26.0, 6.0, fc=PALE_2, ec=LINE)
    label(ax, 75.0, 23.0, "隧道氧化层", fs=6.2, color=INK)
    box(ax, 62.0, 11.0, 26.0, 6.0, fc=PALE, ec=LINE)
    label(ax, 75.0, 14.0, "硅衬底（源、漏）", fs=6.2, color=INK)
    arrow(ax, (88.4, 41.5), (89.4, 33.6), color=ACCENT, lw=1.0, ms=7)
    label(ax, 91.4, 37.6, "加高压", fs=6.0, color=ACCENT, rotation=-90)
    label(ax, 74.0, 6.2, "电荷跑不出去，断电也留住", fs=6.4, color=SOFT)
    label(ax, 74.0, 2.2, "擦写要整块进行，次数有限", fs=6.4, color=SOFT)
    return save(fig, "06", "cells.png")


if __name__ == "__main__":
    ladder()
    cells()
