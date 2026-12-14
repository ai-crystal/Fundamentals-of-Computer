# -*- coding: utf-8 -*-
"""第三章插图：MOSFET 结构与开关、CMOS 反相器、DRAM 与 NAND 单元。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def mosfet():
    fig, ax = setup(5.3, 3.0)

    for i, (x0, vg, on, note) in enumerate((
            (5.0, "0 V", False, "栅压为零：沟道不出现，源漏断开"),
            (55.0, "3 V", True, "栅压高于阈值：沟道形成，源漏导通"))):
        rect(ax, x0, 16.0, 40.0, 18.0, fc=PALE, ec=LINE, lw=1.0)
        label(ax, x0 + 20.0, 19.0, "P 型硅衬底", fs=6.4, color=GREY)

        rect(ax, x0 + 3.0, 28.0, 10.0, 6.0, fc="#dfe7ec", ec=LINE, lw=0.9)
        rect(ax, x0 + 27.0, 28.0, 10.0, 6.0, fc="#dfe7ec", ec=LINE, lw=0.9)
        label(ax, x0 + 8.0, 31.0, "源 N+", fs=6.2, color=INK)
        label(ax, x0 + 32.0, 31.0, "漏 N+", fs=6.2, color=INK)

        rect(ax, x0 + 13.0, 34.0, 14.0, 2.2, fc="#cfd8de", ec=LINE, lw=0.8)
        box(ax, x0 + 13.0, 36.2, 14.0, 5.0, "栅", fc=PALE_BLUE, ec=ACCENT_2,
            fs=7.0, radius=0.4)

        if on:
            ax.plot([x0 + 13.0, x0 + 27.0], [33.6, 33.6], color=ACCENT, lw=2.6,
                    zorder=4, solid_capstyle="butt")
            label(ax, x0 + 20.0, 30.6, "沟道", fs=6.2, color=ACCENT)
        else:
            label(ax, x0 + 20.0, 30.6, "无沟道", fs=6.2, color=GREY)

        ax.plot([x0 + 20.0, x0 + 20.0], [41.2, 45.4], color=INK, lw=0.9)
        label(ax, x0 + 20.0, 47.2, "栅极", fs=6.4, color=SOFT)
        label(ax, x0 + 20.0, 51.0, vg, fs=7.6, color=ACCENT if on else SOFT,
              weight="bold")

        ax.plot([x0 + 8.0, x0 + 8.0], [34.0, 43.0], color=INK, lw=0.9)
        ax.plot([x0 + 32.0, x0 + 32.0], [34.0, 43.0], color=INK, lw=0.9)
        label(ax, x0 + 6.0, 44.8, "源", fs=6.4, color=SOFT, ha="right")
        label(ax, x0 + 34.0, 44.8, "漏", fs=6.4, color=SOFT, ha="left")

        label(ax, x0 + 20.0, 9.6, note, fs=6.2, color=SOFT)

    return save(fig, "03", "mosfet.png")


def cmos():
    fig, ax = setup(5.3, 3.2)

    ax.plot([8.0, 92.0], [54.0, 54.0], color=INK, lw=1.2)
    label(ax, 8.0, 56.6, "VDD", fs=7.4, color=SOFT, ha="left")
    ax.plot([8.0, 92.0], [6.0, 6.0], color=INK, lw=1.2)
    label(ax, 8.0, 3.2, "GND", fs=7.4, color=SOFT, ha="left")

    box(ax, 36.0, 38.0, 28.0, 10.0, fc=PALE_WARN, ec=LINE)
    label(ax, 50.0, 45.0, "P 型管", fs=7.6, color=INK, weight="bold")
    label(ax, 50.0, 41.2, "A = 0 时通，输出接 VDD", fs=5.6, color=SOFT)

    box(ax, 36.0, 16.0, 28.0, 10.0, fc=PALE_BLUE, ec=LINE)
    label(ax, 50.0, 23.0, "N 型管", fs=7.6, color=INK, weight="bold")
    label(ax, 50.0, 19.2, "A = 1 时通，输出接地", fs=5.6, color=SOFT)

    ax.plot([50.0, 50.0], [54.0, 48.0], color=INK, lw=1.0)
    ax.plot([50.0, 50.0], [38.0, 26.0], color=ACCENT, lw=1.4)
    ax.plot([50.0, 50.0], [16.0, 6.0], color=INK, lw=1.0)
    ax.plot([50.0, 72.0], [32.0, 32.0], color=ACCENT, lw=1.4)
    arrow(ax, (72.0, 32.0), (76.0, 32.0), color=ACCENT, lw=1.4)
    label(ax, 78.0, 32.0, "输出 Y", fs=7.4, color=SOFT, ha="left")

    ax.plot([26.0, 26.0], [43.0, 21.0], color=INK, lw=1.0)
    ax.plot([26.0, 36.0], [43.0, 43.0], color=INK, lw=1.0)
    ax.plot([26.0, 36.0], [21.0, 21.0], color=INK, lw=1.0)
    ax.plot([6.0, 26.0], [32.0, 32.0], color=INK, lw=1.0)
    label(ax, 6.0, 34.4, "输入 A", fs=7.4, color=SOFT, ha="left")

    label(ax, 5.0, 10.0, "两管总有一个截止，电源到地没有直流通路",
          fs=6.3, color=GREY, ha="left")
    return save(fig, "03", "cmos.png")


def cells():
    fig, ax = setup(5.3, 3.45)

    # DRAM
    label(ax, 4.0, 63.0, "内存单元", fs=7.6, color=INK, weight="bold", ha="left")
    ax.plot([30.0, 30.0], [53.0, 58.5], color=INK, lw=1.0)
    label(ax, 30.0, 60.6, "位线", fs=6.4, color=SOFT)
    ax.plot([6.0, 24.0], [48.0, 48.0], color=INK, lw=1.0)
    label(ax, 5.0, 50.4, "字线", fs=6.4, color=SOFT, ha="left")
    box(ax, 24.0, 43.0, 12.0, 10.0, "晶体管", fc=PALE, ec=LINE, fs=5.8,
        radius=0.4)
    ax.plot([36.0, 44.0], [48.0, 48.0], color=INK, lw=1.0)
    ax.plot([44.0, 44.0], [48.0, 38.0], color=INK, lw=1.0)
    ax.plot([37.0, 51.0], [38.0, 38.0], color=ACCENT, lw=2.2,
            solid_capstyle="butt")
    ax.plot([37.0, 51.0], [34.6, 34.6], color=ACCENT, lw=2.2,
            solid_capstyle="butt")
    ax.plot([44.0, 44.0], [34.6, 27.0], color=INK, lw=1.0)
    ax.plot([38.0, 50.0], [27.0, 27.0], color=INK, lw=1.2)
    ax.plot([40.5, 47.5], [24.6, 24.6], color=INK, lw=1.0)
    ax.plot([43.0, 45.0], [22.6, 22.6], color=INK, lw=0.8)
    label(ax, 47.0, 40.6, "电容", fs=6.2, color=SOFT, ha="left")
    label(ax, 6.0, 26.0, "1T1C，一个管子加一个电容", fs=6.2, color=GREY,
          ha="left")

    # NAND
    label(ax, 56.0, 63.0, "闪存单元串", fs=7.6, color=INK, weight="bold",
          ha="left")
    ax.plot([84.0, 84.0], [53.0, 57.5], color=INK, lw=1.0)
    label(ax, 84.0, 59.6, "位线", fs=6.4, color=SOFT)
    box(ax, 78.0, 47.0, 12.0, 6.0, "选择管", fc=PALE_2, ec=LINE, fs=5.6,
        radius=0.2)
    ys = [40.5, 34.0, 27.5, 21.0]
    for i, y in enumerate(ys):
        box(ax, 78.0, y, 12.0, 6.5, "单元", fc=PALE_BLUE, ec=ACCENT_2, fs=5.6,
            radius=0.2)
        ax.plot([64.0, 78.0], [y + 3.25, y + 3.25], color=INK, lw=0.9)
        label(ax, 62.5, y + 3.25, f"WL{i}", fs=5.8, color=GREY, ha="right")
    ax.plot([71.0, 78.0], [50.0, 50.0], color=INK, lw=0.8)
    label(ax, 69.5, 50.0, "SSL", fs=5.6, color=GREY, ha="right")

    box(ax, 78.0, 14.5, 12.0, 6.5, "选择管", fc=PALE_2, ec=LINE, fs=5.6,
        radius=0.2)
    ax.plot([71.0, 78.0], [17.75, 17.75], color=INK, lw=0.8)
    label(ax, 69.5, 17.75, "GSL", fs=5.6, color=GREY, ha="right")
    ax.plot([84.0, 84.0], [14.5, 9.0], color=INK, lw=1.0)
    label(ax, 84.0, 7.0, "源线", fs=6.4, color=SOFT)

    label(ax, 4.0, 2.4, "左边靠电容存电荷、需要刷新；右边整串串联，按页读、按块擦",
          fs=6.2, color=GREY, ha="left")
    return save(fig, "03", "cells.png")


if __name__ == "__main__":
    mosfet()
    cmos()
    cells()
