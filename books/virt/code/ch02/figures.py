# -*- coding: utf-8 -*-
"""第二章插图：特权级的位置、陷入与模拟的过程、两类 Hypervisor 的层次。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def rings():
    fig, ax = setup(5.3, 3.15)
    ax.set_ylim(2, 56)
    rows = [(33.5, "0 环"), (21.5, "1 环"), (9.5, "3 环")]
    for y, tag in rows:
        label(ax, 9.0, y + 5.0, tag, fs=7.2, color=GREY, ha="right")

    # 没有虚拟化
    box(ax, 12.0, 33.5, 36.0, 10.0, fc=PALE_BLUE, ec=LINE)
    label(ax, 30.0, 38.5, "操作系统内核", fs=7.8, color=ACCENT)
    box(ax, 12.0, 21.5, 36.0, 10.0, fc="white", ec=LINE, lw=0.8)
    label(ax, 30.0, 26.5, "空着", fs=7.0, color="#a8a8a2", style="italic")
    box(ax, 12.0, 9.5, 36.0, 10.0, fc=PALE_2, ec=LINE)
    label(ax, 30.0, 14.5, "应用程序", fs=7.8, color=SOFT)
    label(ax, 30.0, 48.0, "没有虚拟化", fs=7.8, color=INK)

    # 有虚拟化
    box(ax, 56.0, 33.5, 40.0, 10.0, fc=PALE_WARN, ec=LINE)
    label(ax, 76.0, 38.5, "Hypervisor", fs=7.8, color=WARN)
    box(ax, 56.0, 21.5, 40.0, 10.0, fc=PALE_BLUE, ec=LINE)
    label(ax, 76.0, 26.5, "客户机内核", fs=7.8, color=ACCENT)
    label(ax, 80.0, 23.4, "被挪了下来", fs=6.2, color=GREY)
    box(ax, 56.0, 9.5, 40.0, 10.0, fc=PALE_2, ec=LINE)
    label(ax, 76.0, 14.5, "客户机里的应用", fs=7.8, color=SOFT)
    label(ax, 76.0, 48.0, "有了虚拟化", fs=7.8, color=INK)

    arrow(ax, (51.0, 38.5), (54.5, 38.5), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 27.0, 4.5, "数字越大，能直接操作的硬件越少", fs=6.8, color=GREY)
    return save(fig, "02", "rings.png")


def trap():
    fig, ax = setup(5.3, 3.05)
    ax.set_ylim(1.0, 50.0)
    lanes = [(20.0, "客户机内核"), (52.0, "Hypervisor"), (84.0, "物理硬件")]
    for x, name in lanes:
        label(ax, x, 46.0, name, fs=7.6, color=INK)
        ax.plot([x, x], [41.5, 12.0], color="#dcdcd6", lw=0.9, ls=(0, (3, 2)))

    arrow(ax, (20.4, 38.0), (51.6, 38.0), color=WARN, lw=1.2, ms=8)
    label(ax, 36.0, 40.4, "执行特权指令，陷入", fs=6.9, color=WARN)

    ax.plot([47.5, 56.5], [31.0, 31.0], color=SOFT, lw=1.0)
    ax.plot([52.0, 52.0], [31.0, 29.0], color=SOFT, lw=1.0)
    arrow(ax, (52.0, 29.0), (52.0, 26.0), color=SOFT, lw=1.0, ms=7)
    label(ax, 57.5, 30.4, "判断指令意图，检查参数", fs=6.8, color=SOFT, ha="left")

    arrow(ax, (52.4, 21.0), (83.6, 21.0), color=ACCENT, lw=1.2, ms=8)
    label(ax, 68.0, 23.2, "在真实硬件上执行", fs=6.9, color=ACCENT)

    arrow(ax, (83.6, 14.0), (52.4, 14.0), color=ACCENT_2, lw=1.0, ms=7, ls=(0, (4, 2)))
    label(ax, 68.0, 15.9, "结果写回", fs=6.9, color=ACCENT_2)
    ax.plot([52.0, 52.0], [14.0, 11.0], color=ACCENT_2, lw=1.0, ls=(0, (4, 2)))
    arrow(ax, (51.6, 11.0), (20.4, 11.0), color=ACCENT_2, lw=1.0, ms=7, ls=(0, (4, 2)))
    label(ax, 36.0, 8.4, "客户机继续跑", fs=6.9, color=ACCENT_2)

    label(ax, 2.0, 3.6, "普通指令不经过 Hypervisor，在客户机里直接执行",
          fs=6.8, color=GREY, ha="left")
    return save(fig, "02", "trap.png")


def types():
    fig, ax = setup(5.3, 3.1)
    ax.set_ylim(1, 53.5)

    # Type 1
    box(ax, 3.0, 4.0, 42.0, 6.0, fc="#e4e8ea", ec=LINE)
    label(ax, 24.0, 7.0, "物理硬件", fs=7.2, color=SOFT)
    box(ax, 3.0, 12.0, 42.0, 6.4, fc=PALE_WARN, ec=LINE)
    label(ax, 24.0, 15.2, "Hypervisor", fs=7.4, color=WARN)
    for x in (3.0, 23.9):
        box(ax, x, 20.4, 20.4, 6.0, fc=PALE_BLUE, ec=LINE)
        label(ax, x + 10.2, 23.4, "客户机系统", fs=6.8, color=ACCENT)
        box(ax, x, 28.4, 20.4, 6.0, fc=PALE_2, ec=LINE)
        label(ax, x + 10.2, 31.4, "应用", fs=6.8, color=SOFT)
    label(ax, 24.0, 47.4, "Type 1", fs=8.4, color=INK)

    # Type 2
    box(ax, 55.0, 4.0, 42.0, 6.0, fc="#e4e8ea", ec=LINE)
    label(ax, 76.0, 7.0, "物理硬件", fs=7.2, color=SOFT)
    box(ax, 55.0, 12.0, 42.0, 6.4, fc=PALE, ec=LINE)
    label(ax, 76.0, 15.2, "宿主操作系统", fs=7.2, color=INK)
    box(ax, 55.0, 20.4, 18.0, 6.4, fc=PALE_2, ec=LINE)
    label(ax, 64.0, 23.6, "宿主应用", fs=6.6, color=SOFT)
    box(ax, 75.0, 20.4, 22.0, 6.4, fc=PALE_WARN, ec=LINE)
    label(ax, 86.0, 23.6, "Hypervisor", fs=7.0, color=WARN)
    box(ax, 75.0, 28.6, 22.0, 6.0, fc=PALE_BLUE, ec=LINE)
    label(ax, 86.0, 31.6, "客户机系统", fs=6.8, color=ACCENT)
    box(ax, 75.0, 36.6, 22.0, 6.0, fc=PALE_2, ec=LINE)
    label(ax, 86.0, 39.6, "客户机应用", fs=6.6, color=SOFT)
    label(ax, 76.0, 47.4, "Type 2", fs=8.4, color=INK)
    return save(fig, "02", "types.png")


if __name__ == "__main__":
    rings()
    trap()
    types()
