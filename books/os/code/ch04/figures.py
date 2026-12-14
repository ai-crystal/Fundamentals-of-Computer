# -*- coding: utf-8 -*-
"""第四章插图：进程的组成、线程共享与独占、上下文切换的时间线。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def process_anatomy():
    fig, ax = setup(5.3, 3.1)
    box(ax, 2.0, 22.0, 36.0, 27.0, fc=PALE_2, ec=LINE)
    label(ax, 20.0, 46.4, "进程控制块", fs=7.6, color=INK, weight="bold")
    rows = ["进程号与父进程", "状态：运行、就绪、等待", "寄存器现场", "页表的位置", "优先级与记账"]
    y = 41.4
    for r in rows:
        label(ax, 4.6, y, r, fs=6.4, color=SOFT, ha="left")
        y -= 4.4

    label(ax, 78.0, 51.0, "地址空间", fs=7.6, color=INK, weight="bold")
    segs = [("栈", "局部变量，向下长", PALE_BLUE),
            ("堆", "程序自己申请，向上长", PALE),
            ("数据段", "全局变量与常量", PALE_2),
            ("代码段", "指令，只读", "#e4e8ea")]
    y = 41.6
    for name, note, fc in segs:
        box(ax, 58.0, y, 40.0, 6.2, fc=fc, ec=LINE)
        label(ax, 60.0, y + 3.1, name, fs=6.8, color=INK, ha="left", weight="bold")
        label(ax, 96.0, y + 3.1, note, fs=6.0, color=GREY, ha="right")
        y -= 7.2

    arrow(ax, (38.4, 35.0), (57.4, 35.0), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 48.0, 37.2, "指向", fs=6.2, color=ACCENT_2)

    box(ax, 2.0, 9.0, 96.0, 9.0, fc="white", ec=LINE)
    label(ax, 4.4, 16.4, "打开的文件", fs=6.6, color=INK, ha="left", weight="bold")
    cells = ["0 键盘", "1 屏幕", "2 屏幕", "3 日志文件"]
    x = 22.0
    for c in cells:
        box(ax, x, 10.4, 17.4, 5.4, c, fc=PALE, ec=LINE, fs=6.0)
        x += 18.6
    label(ax, 50.0, 3.4, "这堆东西合起来，才是任务管理器里的那一行",
          fs=7.0, color=GREY)
    return save(fig, "04", "process-anatomy.png")


def threads():
    fig, ax = setup(5.3, 3.05)
    box(ax, 3.0, 5.0, 94.0, 48.0, fc="white", ec=LINE, lw=0.9)
    label(ax, 6.0, 50.5, "一个进程", fs=7.8, color=INK, ha="left", weight="bold")

    shared = [("代码段", 6.0), ("数据与堆", 36.0), ("打开的文件", 66.0)]
    for name, x in shared:
        box(ax, x, 38.0, 27.0, 7.6, name, fc=PALE_2, ec=LINE, fs=6.8)
    label(ax, 50.0, 34.4, "三样东西所有线程共用", fs=6.4, color=GREY)

    for i in range(3):
        x = 6.0 + i * 30.0
        box(ax, x, 14.0, 27.0, 16.0, fc=PALE, ec=LINE)
        label(ax, x + 13.5, 27.2, f"线程 {i + 1}", fs=6.8, color=INK, weight="bold")
        box(ax, x + 1.8, 19.4, 23.4, 5.4, "自己的栈", fc="white", ec=LINE, fs=6.0)
        box(ax, x + 1.8, 15.2, 23.4, 4.0, "寄存器现场", fc="white", ec=LINE, fs=6.0)
        if i != 1:
            arrow(ax, (x + 13.5, 30.0), (x + 13.5, 38.0), color=ACCENT_2,
                  lw=0.9, ms=6, ls=(0, (2, 2)))
    label(ax, 50.0, 8.4, "线程之间没有边界，一个线程写坏内存，整个进程一起倒下",
          fs=6.8, color=GREY)
    label(ax, 50.0, 1.8, "换线程不换地址空间，所以比换进程便宜",
          fs=7.0, color=GREY)
    return save(fig, "04", "threads.png")


def context_switch():
    fig, ax = setup(5.3, 2.75)
    box(ax, 2.0, 26.0, 32.0, 9.0, "进程 A 运行", fc=PALE, ec=LINE, fs=7.2)
    box(ax, 35.5, 26.0, 8.0, 9.0, fc=PALE_WARN, ec=WARN, lw=0.8)
    box(ax, 45.0, 26.0, 32.0, 9.0, "进程 B 运行", fc=PALE, ec=LINE, fs=7.2)
    box(ax, 78.5, 26.0, 8.0, 9.0, fc=PALE_WARN, ec=WARN, lw=0.8)
    box(ax, 88.0, 26.0, 10.0, 9.0, "A", fc=PALE, ec=LINE, fs=7.2)

    label(ax, 39.5, 38.6, "切换", fs=6.4, color=WARN)
    label(ax, 82.5, 38.6, "切换", fs=6.4, color=WARN)

    ax.annotate("", xy=(2.0, 45.0), xytext=(35.5, 45.0),
                arrowprops=dict(arrowstyle="|-|", color=GREY, lw=0.8))
    label(ax, 18.7, 47.6, "一个时间片", fs=6.4, color=GREY)

    ax.plot([2.0, 97.0], [22.0, 22.0], color="#9aa7b4", lw=1.0)
    for x in (2.0, 43.5, 97.0):
        ax.plot([x, x], [21.2, 22.8], color="#9aa7b4", lw=0.9)
    label(ax, 97.0, 17.6, "时间", fs=6.4, color=GREY, ha="right")
    label(ax, 2.0, 18.2, "切换时保存寄存器、换页表", fs=6.4, color=SOFT, ha="left")
    label(ax, 2.0, 14.0, "缓存里的内容也对不上号", fs=6.4, color=SOFT, ha="left")
    label(ax, 50.0, 6.4, "切得越勤，花在切换上的时间越多；切得太懒，交互就发涩",
          fs=7.0, color=GREY)
    return save(fig, "04", "context-switch.png")


if __name__ == "__main__":
    process_anatomy()
    threads()
    context_switch()
