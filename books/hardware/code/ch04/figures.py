# -*- coding: utf-8 -*-
"""第四章插图：单周期数据通路、控制信号来源、单周期与多周期的时间分配。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)

DASH = (0, (3.0, 2.4))


def datapath():
    fig, ax = setup(5.3, 3.35)

    box(ax, 4.0, 50.0, 10.0, 8.0, "PC", fc=PALE_2, ec=LINE, fs=8.4)
    box(ax, 20.0, 49.5, 16.0, 9.0, "指令\n存储器", fc=PALE, ec=LINE, fs=7.0)
    box(ax, 46.0, 48.0, 18.0, 8.0, "控制单元", fc=PALE_WARN, ec=WARN, fs=7.4)
    box(ax, 40.0, 32.0, 18.0, 14.0, fc=PALE_BLUE, ec=ACCENT_2, lw=1.1)
    label(ax, 49.0, 42.4, "寄存器堆", fs=8.0, color=INK, weight="bold")
    label(ax, 49.0, 37.6, "两个读口\n一个写口", fs=5.6, color=SOFT)
    box(ax, 66.0, 32.0, 14.0, 14.0, "ALU", fc=PALE_BLUE, ec=ACCENT_2, lw=1.1,
        fs=9.0)
    box(ax, 64.0, 12.0, 16.0, 10.0, "数据\n存储器", fc=PALE, ec=LINE, fs=7.0)

    # 取指
    arrow(ax, (14.2, 54.0), (19.8, 54.0), color=ACCENT, lw=1.1)
    label(ax, 17.0, 56.2, "地址", fs=5.6, color=GREY)

    # 操作码进控制单元
    arrow(ax, (36.2, 53.0), (45.8, 53.0), color=ACCENT, lw=1.1)
    label(ax, 41.0, 55.4, "操作码", fs=5.4, color=GREY)

    # 指令字段到寄存器编号
    ax.plot([36.0, 43.5, 43.5], [50.6, 50.6, 46.4], color=ACCENT, lw=1.0)
    arrow(ax, (43.5, 46.6), (43.5, 46.0), color=ACCENT, lw=1.0, ms=6)

    # 控制信号（虚线）
    arrow(ax, (48.5, 47.8), (48.5, 46.2), color=WARN, lw=1.0, ls=DASH, ms=7)
    ax.plot([64.0, 64.0, 73.0], [52.0, 48.8, 48.8], color=WARN, lw=1.0,
            ls=DASH)
    arrow(ax, (73.0, 48.8), (73.0, 46.2), color=WARN, lw=1.0, ls=DASH, ms=7)
    ax.plot([64.0, 88.0, 88.0], [52.0, 52.0, 17.0], color=WARN, lw=1.0,
            ls=DASH)
    arrow(ax, (88.0, 17.0), (80.2, 17.0), color=WARN, lw=1.0, ls=DASH, ms=7)
    label(ax, 74.0, 54.4, "控制信号", fs=5.8, color=WARN, ha="left")

    # 寄存器堆到 ALU
    arrow(ax, (58.2, 42.0), (65.8, 42.0), color=ACCENT, lw=1.1)
    arrow(ax, (58.2, 36.0), (65.8, 36.0), color=ACCENT, lw=1.1)
    label(ax, 62.0, 44.2, "操作数", fs=5.6, color=GREY)

    # ALU 到数据存储器
    arrow(ax, (73.0, 31.8), (73.0, 22.2), color=ACCENT, lw=1.1)
    label(ax, 74.4, 27.0, "地址或数据", fs=5.6, color=GREY, ha="left")

    # 写回
    ax.plot([73.0, 73.0, 49.0], [12.0, 6.0, 6.0], color=ACCENT, lw=1.1)
    arrow(ax, (49.0, 6.0), (49.0, 31.8), color=ACCENT, lw=1.1)
    label(ax, 60.0, 3.2, "写回", fs=6.0, color=ACCENT)

    label(ax, 4.0, 64.6, "取指与译码", fs=6.6, color=GREY, ha="left")
    label(ax, 66.0, 64.6, "执行与访存", fs=6.6, color=GREY, ha="left")
    label(ax, 4.0, 60.8, "实线是数据通路，虚线是控制信号", fs=6.0, color=GREY,
          ha="left")
    return save(fig, "04", "datapath.png")


def control():
    fig, ax = setup(5.3, 2.75)

    rows = [
        (36.0, "硬布线", "操作码", "门电路", "控制信号", PALE_2,
         "指令集一改，电路要重做"),
        (11.0, "微程序", "操作码", "控制存储器", "控制信号", PALE_BLUE,
         "指令集一改，只改表里的内容"),
    ]
    for y, tag, a, b, c, fc, note in rows:
        label(ax, 3.0, y + 6.0, tag, fs=8.2, color=INK, weight="bold", ha="left")
        box(ax, 18.0, y, 14.0, 11.0, a, fc=PALE, ec=LINE, fs=6.8)
        box(ax, 38.0, y, 20.0, 11.0, b, fc=fc, ec=ACCENT_2, fs=6.8)
        box(ax, 64.0, y, 16.0, 11.0, c, fc=PALE, ec=LINE, fs=6.8)
        arrow(ax, (32.2, y + 5.5), (37.8, y + 5.5), color=ACCENT, lw=1.0)
        arrow(ax, (58.2, y + 5.5), (63.8, y + 5.5), color=ACCENT, lw=1.0)
        label(ax, 3.0, y - 4.4, note, fs=6.0, color=GREY, ha="left")

    label(ax, 84.0, 41.5, "快，\n但不灵活", fs=6.2, color=GREY, ha="left")
    label(ax, 84.0, 16.5, "慢一拍，\n但好改", fs=6.2, color=GREY, ha="left")
    return save(fig, "04", "control.png")


def cycle():
    fig, ax = setup(5.3, 3.2)

    x0, unit = 26.0, 4.5
    h = 5.0

    label(ax, 3.0, 50.5, "单周期", fs=7.8, color=INK, weight="bold", ha="left")
    single = [("加法", 5), ("访存", 5), ("跳转", 5)]
    t = 0
    for i, (name, n) in enumerate(single):
        y = 48.0 - i * 7.5
        rect(ax, x0 + t * unit, y, n * unit, h, fc=PALE_WARN, ec=LINE, lw=0.9)
        label(ax, 24.0, y + h / 2, name, fs=6.4, color=SOFT, ha="right")
        label(ax, x0 + (t + n / 2) * unit, y + h / 2, "等满整条路", fs=5.6,
              color=GREY)
        t += n

    label(ax, 3.0, 25.5, "多周期", fs=7.8, color=INK, weight="bold", ha="left")
    multi = [("加法", 3), ("访存", 4), ("跳转", 2)]
    t = 0
    for i, (name, n) in enumerate(multi):
        y = 23.0 - i * 7.5
        rect(ax, x0 + t * unit, y, n * unit, h, fc=PALE_BLUE, ec=ACCENT_2,
             lw=0.9)
        label(ax, 24.0, y + h / 2, name, fs=6.4, color=SOFT, ha="right")
        t += n

    ax.plot([x0, x0 + 15 * unit], [4.0, 4.0], color="#9aa7b4", lw=0.9)
    for k in range(0, 16, 3):
        px = x0 + k * unit
        ax.plot([px, px], [3.2, 4.8], color="#9aa7b4", lw=0.9)
        label(ax, px, 1.2, str(k), fs=5.8, color=GREY)

    label(ax, 3.0, 4.2, "横轴以一步的延迟为单位", fs=6.0, color=GREY, ha="left")
    return save(fig, "04", "cycle.png")


if __name__ == "__main__":
    datapath()
    control()
    cycle()
