# -*- coding: utf-8 -*-
"""第三章插图：保护环、一次系统调用的往返、宏内核与微内核的布局。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from matplotlib.patches import Circle, Wedge

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def rings():
    fig, ax = setup(5.3, 2.95)
    cx, cy = 27.0, 27.0
    for r, fc in ((21.5, "#dfe8f0"), (17.0, "#e9eff4"), (12.0, "#f2f5f7")):
        ax.add_patch(Circle((cx, cy), r, facecolor=fc, edgecolor=LINE,
                            lw=0.9, zorder=1))
    ax.add_patch(Circle((cx, cy), 6.5, facecolor=PALE_WARN, edgecolor=WARN,
                        lw=1.0, zorder=2))
    label(ax, cx, cy + 1.2, "内核", fs=7.6, color=WARN, weight="bold")
    label(ax, cx, cy - 2.2, "ring 0", fs=5.8, color=WARN)

    label(ax, cx, cy + 19.4, "ring 3　应用", fs=6.0, color=ACCENT)
    label(ax, cx, cy + 14.6, "ring 2　子系统", fs=6.0, color=SOFT)
    label(ax, cx, cy + 9.2, "ring 1　驱动", fs=6.0, color=SOFT)

    x = 56.0
    rows = [("ring 0　内核", "能执行全部指令，能碰任何设备", WARN),
            ("ring 1、2", "驱动与子系统，多数系统空着不用", SOFT),
            ("ring 3　普通程序", "指令受限制，只能看自己的内存", ACCENT)]
    y = 44.0
    for name, note, color in rows:
        label(ax, x, y, name, fs=7.2, color=color, ha="left", weight="bold")
        label(ax, x, y - 3.6, note, fs=6.2, color=SOFT, ha="left")
        y -= 11.0
    ax.plot([x, x + 41.0], [y + 1.0, y + 1.0], color=LINE, lw=0.7)
    label(ax, x, y - 4.2, "越靠里权限越高，代码越少", fs=6.4, color=GREY, ha="left")
    label(ax, 1.6, 1.6, "今天多数系统只用到最内和最外两层，中间两层空着",
          fs=7.0, color=GREY, ha="left")
    return save(fig, "03", "rings.png")


def syscall_path():
    fig, ax = setup(5.3, 3.2)
    rect(ax, 1.5, 5.0, 41.0, 50.0, fc=PALE_BLUE, zorder=0)
    rect(ax, 47.0, 5.0, 51.5, 50.0, fc=PALE_WARN, zorder=0)
    label(ax, 6.0, 52.4, "用户态", fs=7.6, color=ACCENT, ha="left", weight="bold")
    label(ax, 52.0, 52.4, "内核态", fs=7.6, color=WARN, ha="left", weight="bold")

    box(ax, 5.0, 40.0, 33.0, 8.2, "程序调用 read()", fc="white", ec=LINE, fs=7.6)
    box(ax, 5.0, 26.0, 33.0, 9.6, "库函数把编号放进\n寄存器，执行陷入指令",
        fc="white", ec=LINE, fs=6.6)
    box(ax, 5.0, 9.0, 33.0, 9.6, "拿到返回值，\n或一个错误编号", fc="white",
        ec=LINE, fs=6.6)

    box(ax, 51.0, 40.0, 45.0, 8.2, "按编号查表，进入处理函数", fc="white",
        ec=LINE, fs=6.6)
    box(ax, 51.0, 26.0, 45.0, 9.6, "检查参数，复制用户数据\n确认地址属于这个进程",
        fc="white", ec=LINE, fs=6.6)
    box(ax, 51.0, 9.0, 45.0, 9.6, "让驱动去读，进程先睡下\n读完被唤醒", fc="white",
        ec=LINE, fs=6.6)

    arrow(ax, (21.5, 40.0), (21.5, 35.6), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (38.4, 30.0), (50.4, 41.0), color=WARN, lw=1.1, ms=8)
    label(ax, 43.0, 37.6, "陷入", fs=6.6, color=WARN)
    arrow(ax, (73.5, 40.0), (73.5, 35.6), color=WARN, lw=1.0, ms=7)
    arrow(ax, (73.5, 26.0), (73.5, 18.6), color=WARN, lw=1.0, ms=7)
    arrow(ax, (51.0, 13.8), (38.0, 13.8), color=ACCENT_2, lw=1.1, ms=8)
    label(ax, 44.0, 15.6, "返回", fs=6.6, color=ACCENT_2)
    label(ax, 44.0, 2.0, "一次调用要跨过这条边界两趟，代价比函数调用高得多",
          fs=7.0, color=GREY)
    return save(fig, "03", "syscall.png")


def kernel_shapes():
    fig, ax = setup(5.3, 3.25)
    label(ax, 24.0, 51.0, "宏内核", fs=8.4, color=INK, weight="bold")
    label(ax, 72.0, 51.0, "微内核", fs=8.4, color=INK, weight="bold")

    box(ax, 2.0, 42.0, 44.0, 6.6, "应用程序", fc="white", ec=LINE, fs=7.0)
    box(ax, 2.0, 30.0, 44.0, 9.0, "内核\n进程　内存　文件　驱动　网络", fc=PALE_WARN,
        ec=WARN, lw=0.9, fs=6.8, color=WARN)
    box(ax, 2.0, 20.0, 44.0, 6.6, "硬件", fc=PALE_2, ec=LINE, fs=7.0)
    arrow(ax, (24.0, 42.0), (24.0, 39.0), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (24.0, 30.0), (24.0, 26.6), color=ACCENT, lw=1.0, ms=7)
    label(ax, 24.0, 15.0, "所有服务挤在一个地址空间里\n互相之间直接调用", fs=6.4,
          color=GREY)

    box(ax, 50.0, 42.0, 48.0, 6.6, "应用程序", fc="white", ec=LINE, fs=7.0)
    box(ax, 50.0, 34.0, 48.0, 6.4, "文件服务　驱动服务　网络服务", fc=PALE, ec=LINE,
        fs=6.4)
    box(ax, 50.0, 24.5, 48.0, 7.4, "微内核\n调度　地址空间　消息传递", fc=PALE_WARN,
        ec=WARN, lw=0.9, fs=6.6, color=WARN)
    box(ax, 50.0, 16.0, 48.0, 6.6, "硬件", fc=PALE_2, ec=LINE, fs=7.0)
    arrow(ax, (74.0, 42.0), (74.0, 40.4), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (74.0, 34.0), (74.0, 31.9), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (74.0, 24.5), (74.0, 22.6), color=ACCENT, lw=1.0, ms=7)
    label(ax, 74.0, 11.0, "服务各自是独立进程\n靠发消息互相请求", fs=6.4, color=GREY)

    ax.plot([48.5, 48.5], [7.0, 47.0], color=LINE, lw=0.8, ls=(0, (3, 3)))
    label(ax, 48.0, 3.0, "前者少一次消息往返，后者一处出错不至于拖垮整机",
          fs=6.8, color=GREY)
    return save(fig, "03", "kernel-shapes.png")


if __name__ == "__main__":
    rings()
    syscall_path()
    kernel_shapes()
