# -*- coding: utf-8 -*-
"""第八章插图：系统层次、进程与线程、虚拟内存映射。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def os_layers():
    fig, ax = setup(5.3, 3.2)
    box(ax, 5, 45, 90, 11, fc=PALE_2, ec=LINE)
    label(ax, 50, 52.4, "应用程序", fs=8.8, color=INK, weight="bold")
    label(ax, 50, 48.0, "浏览器　文字处理　游戏　开发工具", fs=7.0, color=GREY)

    arrow(ax, (50, 44.6), (50, 42.8), color=ACCENT_2, lw=1.0, ms=7)
    box(ax, 5, 36.8, 90, 6.0, fc=PALE_BLUE, ec=ACCENT_2, lw=0.9,
        text="系统调用接口　程序向内核提要求的唯一入口", fs=7.4, color=BLUE)

    arrow(ax, (50, 36.4), (50, 34.6), color=ACCENT_2, lw=1.0, ms=7)
    box(ax, 5, 12.0, 90, 22.4, fc=PALE, ec=LINE)
    label(ax, 8.6, 31.2, "内核", fs=8.8, color=INK, weight="bold", ha="left")
    label(ax, 92.4, 31.2, "常驻内存，运行在特权级", fs=6.6, color=GREY, ha="right")
    cells = ["进程调度", "内存管理", "文件系统", "设备驱动"]
    x = 8.0
    for name in cells:
        box(ax, x, 15.5, 19.4, 11.0, fc="white", ec=LINE)
        label(ax, x + 9.7, 21.0, name, fs=7.6, color=SOFT)
        x += 22.0

    arrow(ax, (50, 11.6), (50, 9.8), color=ACCENT_2, lw=1.0, ms=7)
    box(ax, 5, 2.4, 90, 7.2, fc="#e4e8ea", ec=LINE,
        text="处理器　内存　硬盘　网卡　显示器", fs=7.2, color=SOFT)
    return save(fig, "08", "os_layers.png")


def threads():
    fig, ax = setup(5.3, 3.2)
    for ox, tag in ((2.0, "进程 A"), (52.0, "进程 B")):
        box(ax, ox, 6.0, 46.0, 45.0, fc="white", ec=LINE)
        label(ax, ox + 23.0, 48.6, tag, fs=8.6, color=INK, weight="bold")
        box(ax, ox + 3.5, 38.6, 39.0, 6.8, fc=PALE_BLUE, ec=LINE,
            text="代码段（只读）", fs=7.2, color=BLUE)
        box(ax, ox + 3.5, 30.0, 39.0, 6.8, fc=PALE, ec=LINE,
            text="数据与堆（各进程独有）", fs=7.2, color=SOFT)
        box(ax, ox + 3.5, 19.4, 39.0, 8.4, fc=PALE_2, ec=LINE,
            text="线程 1\n栈与寄存器", fs=7.2, color=SOFT)
        box(ax, ox + 3.5, 9.4, 39.0, 8.4, fc=PALE_2, ec=LINE,
            text="线程 2\n栈与寄存器", fs=7.2, color=SOFT)

    arrow(ax, (48.4, 23.6), (51.6, 23.6), color=WARN, lw=1.1, ms=8)
    label(ax, 50.0, 2.0, "跨进程的内存互相不可见，传数据要经过内核复制",
          fs=6.8, color=GREY)
    return save(fig, "08", "threads.png")


def vmem():
    fig, ax = setup(5.3, 3.5)
    label(ax, 16.0, 62.0, "进程 A 的地址", fs=7.6, color=INK, weight="bold")
    rows_a = [("0x0000　程序代码", 52.0, PALE_BLUE),
              ("0x1000　全局数据", 43.0, PALE),
              ("0x2000　堆", 34.0, PALE),
              ("0x3000　栈", 25.0, PALE)]
    for txt, y, fc in rows_a:
        box(ax, 2.0, y, 28.0, 7.0, fc=fc, ec=LINE, text=txt, fs=6.8,
            color=SOFT)

    label(ax, 16.0, 19.4, "进程 B 的地址", fs=7.6, color=INK, weight="bold")
    box(ax, 2.0, 9.0, 28.0, 7.0, fc=PALE_BLUE, ec=LINE,
        text="0x0000　程序代码", fs=6.8, color=SOFT)

    label(ax, 82.0, 62.0, "物理内存", fs=7.6, color=INK, weight="bold")
    pages = ["页 0", "页 1", "页 2", "页 3", "页 4", "页 5"]
    y = 52.0
    for i, name in enumerate(pages):
        box(ax, 64.0, y, 30.0, 7.0, fc=PALE_2, ec=LINE, text=name, fs=6.8,
            color=GREY)
        y -= 9.0

    arrow(ax, (30.4, 55.5), (63.6, 38.6), color=ACCENT, lw=1.0, ms=7, rad=-0.12)
    arrow(ax, (30.4, 46.5), (63.6, 19.5), color=ACCENT, lw=1.0, ms=7, rad=-0.12)
    arrow(ax, (30.4, 28.5), (63.6, 55.5), color=ACCENT, lw=1.0, ms=7, rad=0.12)
    arrow(ax, (30.4, 12.5), (63.6, 36.4), color=WARN, lw=1.0, ms=7, rad=0.06,
          ls=(0, (3, 2)))

    label(ax, 47.0, 2.8, "两块地址里的同一页可以指向同一块物理内存，页表记着每一页的去向",
          fs=6.6, color=GREY)
    return save(fig, "08", "vmem.png")


if __name__ == "__main__":
    os_layers()
    threads()
    vmem()
