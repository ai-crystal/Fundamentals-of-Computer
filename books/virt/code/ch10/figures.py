# -*- coding: utf-8 -*-
"""第十章插图：解释与动态翻译、三种兼容层、浏览器沙箱的边界。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def translation():
    fig, ax = setup(5.3, 3.2)          # ymax = 60.4
    label(ax, 3.0, 58.4, "逐条解释", fs=8.4, color=INK, weight="bold", ha="left")
    box(ax, 3.0, 43.0, 20.0, 8.0, "客户机指令", fc=PALE, fs=6.8)
    box(ax, 28.0, 43.0, 30.0, 8.0, "取指、译码、执行", fc=PALE_BLUE, fs=6.8, color=BLUE)
    box(ax, 63.0, 43.0, 20.0, 8.0, "宿主机操作", fc=PALE, fs=6.8)
    arrow(ax, (23.4, 47.0), (27.6, 47.0), color=ACCENT, lw=1.1, ms=8)
    arrow(ax, (58.4, 47.0), (62.6, 47.0), color=ACCENT, lw=1.1, ms=8)
    ax.plot([48.0, 48.0, 38.0], [51.4, 54.6, 54.6], color=WARN, lw=1.0, ls=(0, (3, 2)))
    arrow(ax, (38.0, 54.6), (38.0, 51.4), color=WARN, lw=1.0, ms=7, ls=(0, (3, 2)))
    label(ax, 50.0, 55.2, "每条都走一遍", fs=6.2, color=WARN, ha="left")
    label(ax, 3.0, 38.6, "执行的指令数和判断次数一样多", fs=6.6, color=GREY, ha="left")

    label(ax, 3.0, 31.0, "先译成块再执行", fs=8.4, color=INK, weight="bold", ha="left")
    box(ax, 3.0, 17.0, 20.0, 8.0, "一段指令", fc=PALE, fs=6.8)
    box(ax, 28.0, 17.0, 30.0, 8.0, "译成宿主机代码", fc=PALE_BLUE, fs=6.8, color=BLUE)
    box(ax, 63.0, 17.0, 20.0, 8.0, "块缓存", fc=PALE_2, fs=6.8)
    arrow(ax, (23.4, 21.0), (27.6, 21.0), color=ACCENT, lw=1.1, ms=8)
    arrow(ax, (58.4, 21.0), (62.6, 21.0), color=ACCENT, lw=1.1, ms=8)
    ax.plot([13.0, 13.0, 70.0], [16.6, 11.4, 11.4], color=ACCENT_2, lw=1.0,
            ls=(0, (4, 2)))
    arrow(ax, (70.0, 11.4), (70.0, 16.6), color=ACCENT_2, lw=1.0, ms=8, ls=(0, (4, 2)))
    label(ax, 41.5, 7.8, "第二次经过这里，直接跳进缓存好的块", fs=6.2, color=ACCENT)

    label(ax, 3.0, 2.2, "模拟器慢，大半慢在第一行这种重复劳动上", fs=6.8, color=GREY,
          ha="left")
    return save(fig, "10", "translation.png")


def compat_layers():
    fig, ax = setup(5.3, 3.4)          # ymax = 64.2
    cols = [
        (3.0, "Rosetta 2", "改指令", ["x86-64 程序", "指令翻译", "macOS（arm64）", "Apple 芯片"]),
        (36.0, "WSL 1", "改系统调用", ["Linux 程序", "系统调用翻译", "Windows 内核", "x86 硬件"]),
        (69.0, "WSL 2", "整套搬进来", ["Linux 程序", "真 Linux 内核", "轻量虚拟机", "Windows + Hyper-V"]),
    ]
    for x, name, sub, rows in cols:
        label(ax, x + 14.5, 62.0, name, fs=9.0, color=INK, weight="bold")
        label(ax, x + 14.5, 58.2, sub, fs=6.6, color=GREY)
        for i, txt in enumerate(rows):
            y = 47.0 - i * 12.0
            fc = PALE_WARN if i == 1 else (PALE_BLUE if i == 2 else PALE)
            ec = WARN if i == 1 else LINE
            box(ax, x, y, 29.0, 8.0, txt, fc=fc, ec=ec, lw=0.9, fs=6.5,
                color=WARN if i == 1 else INK)
            if i:
                arrow(ax, (x + 14.5, y + 11.6), (x + 14.5, y + 8.4), color=SOFT, lw=0.9,
                      ms=7)

    label(ax, 3.0, 4.6, "三条路的分歧在于把哪一层换掉，越往下换，隔离越彻底，开销也越大",
          fs=6.6, color=GREY, ha="left")
    return save(fig, "10", "compat.png")


def sandbox():
    fig, ax = setup(5.3, 3.2)          # ymax = 60.4
    rect(ax, 2.0, 3.0, 96.0, 50.0, fc="none", ec=LINE, lw=0.9, zorder=1)
    label(ax, 5.4, 55.8, "浏览器", fs=8.0, color=INK, weight="bold", ha="left")

    box(ax, 18.0, 42.0, 64.0, 7.6, "主进程　窗口、网络、文件、下载", fc=PALE_BLUE,
        fs=6.8, color=BLUE)

    for i, x in enumerate((4.0, 35.0, 66.0)):
        rect(ax, x, 17.0, 30.0, 16.0, fc=PALE_2, ec=ACCENT_2, lw=0.9, zorder=1)
        box(ax, x + 2.5, 20.0, 25.0, 8.0, "渲染进程 %d" % (i + 1), fc="white", fs=6.6,
            ec=LINE)
        arrow(ax, (x + 15.0, 33.4), (30.0 + i * 14.0, 41.6), color=ACCENT, lw=1.0, ms=7)

    label(ax, 50.0, 37.2, "只留一条受控的消息通道", fs=6.4, color=ACCENT)
    label(ax, 50.0, 10.6, "每个蓝框是一道沙箱", fs=6.2, color=ACCENT_2)
    label(ax, 50.0, 6.4, "页面里的代码没有文件系统，也没有任意系统调用", fs=6.6, color=GREY)
    return save(fig, "10", "sandbox.png")


if __name__ == "__main__":
    translation()
    compat_layers()
    sandbox()
