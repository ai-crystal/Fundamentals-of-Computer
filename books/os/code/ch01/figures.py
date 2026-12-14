# -*- coding: utf-8 -*-
"""第一章插图：操作系统站在中间、四代系统的演变、打开一个文件经过的层次。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def middle_layer():
    fig, ax = setup(5.3, 3.25)
    box(ax, 5.0, 52.0, 42.0, 6.4, "分配有限的硬件", fc=PALE_BLUE, ec=ACCENT_2,
        lw=0.8, fs=7.6, color=ACCENT)
    box(ax, 53.0, 52.0, 42.0, 6.4, "把硬件抽象成接口", fc=PALE_BLUE, ec=ACCENT_2,
        lw=0.8, fs=7.6, color=ACCENT)

    box(ax, 6.0, 42.0, 88.0, 7.4, "应用程序　浏览器、编辑器、游戏", fs=8.2)
    arrow(ax, (42.0, 42.0), (42.0, 39.4), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (48.0, 39.4), (48.0, 42.0), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 62.0, 40.7, "系统调用", fs=6.8, color=ACCENT_2, ha="left")

    box(ax, 6.0, 21.0, 88.0, 18.0, fc="none", ec=LINE, lw=0.8)
    cells = ["进程管理", "内存管理", "文件系统", "设备驱动"]
    x = 7.6
    for name in cells:
        box(ax, x, 24.0, 20.2, 11.6, name, fc=PALE, ec=LINE, fs=7.4)
        x += 21.4
    label(ax, 50.0, 22.5, "内核", fs=6.8, color=GREY)

    box(ax, 6.0, 8.0, 88.0, 8.0, "处理器　内存　硬盘　网卡　屏幕", fs=8.2, fc=PALE_2)
    arrow(ax, (50.0, 21.0), (50.0, 16.0), color=ACCENT, lw=1.0, ms=7)
    label(ax, 52.5, 18.5, "驱动与中断", fs=6.6, color=GREY, ha="left")

    label(ax, 50.0, 3.2, "硬件只有一份，每个程序看到的却像是各自拥有一整套",
          fs=7.0, color=GREY)
    return save(fig, "01", "middle-layer.png")


def generations():
    fig, ax = setup(5.3, 3.15)
    rows = [
        (47.0, "1950 年代", "批处理", "作业成批送进去，机器少等人"),
        (35.5, "1960 年代", "分时", "多个终端轮流用一台机器"),
        (24.0, "1980 年代", "个人系统", "一人一机，图形界面，即开即用"),
        (12.5, "2000 年代后期", "移动系统", "电池、触摸、权限与后台限制"),
    ]
    ax.plot([10.0, 10.0], [7.0, 51.5], color=LINE, lw=1.0, zorder=1)
    for y, year, name, note in rows:
        ax.plot([10.0], [y], marker="o", markersize=4.6, color=ACCENT,
                zorder=4, clip_on=False)
        label(ax, 8.4, y, year, fs=6.6, color=GREY, ha="right")
        label(ax, 13.5, y + 2.6, name, fs=8.4, color=INK, ha="left",
              weight="bold")
        label(ax, 13.5, y - 2.2, note, fs=7.0, color=SOFT, ha="left")
    label(ax, 10.0, 3.4, "每一代都在回答同一个问题，机器的时间该分给谁",
          fs=7.0, color=GREY)
    return save(fig, "01", "generations.png")


def file_path():
    fig, ax = setup(5.3, 3.0)
    rect(ax, 2.0, 44.0, 37.0, 6.2, fc=PALE_BLUE, zorder=1)
    rect(ax, 40.6, 44.0, 55.4, 6.2, fc=PALE_WARN, zorder=1)
    label(ax, 20.5, 47.1, "用户态", fs=7.0, color=ACCENT)
    label(ax, 68.0, 47.1, "内核态", fs=7.0, color=WARN)
    ax.plot([39.3, 39.3], [43.0, 50.6], color=LINE, lw=0.9, ls=(0, (3, 2)))

    boxes = [
        ("你下的命令", "cat 文件名\n或双击图标", 2.0),
        ("外壳", "命令行或桌面", 21.2),
        ("系统调用", "open、read", 40.4),
        ("文件系统", "查目录定位置", 59.6),
        ("驱动与磁盘", "读扇区", 78.8),
    ]
    for name, note, x in boxes:
        box(ax, x, 24.0, 17.0, 16.0, fc=PALE, ec=LINE)
        label(ax, x + 8.5, 35.6, name, fs=7.2, color=INK, weight="bold")
        ax.plot([x + 3.0, x + 14.0], [32.2, 32.2], color=LINE, lw=0.7)
        label(ax, x + 8.5, 28.2, note, fs=6.4, color=SOFT)
    for x in (19.0, 38.2, 57.4, 76.6):
        arrow(ax, (x, 32.0), (x + 2.2, 32.0), color=ACCENT_2, lw=1.0, ms=7)

    arrow(ax, (87.3, 24.0), (87.3, 15.0), color=GREY, lw=0.9, ms=7)
    ax.plot([87.3, 10.5], [15.0, 15.0], color=GREY, lw=0.9, zorder=3)
    arrow(ax, (10.5, 15.0), (10.5, 24.0), color=GREY, lw=0.9, ms=7)
    label(ax, 48.0, 11.6, "读到的数据沿原路交回程序", fs=6.8, color=GREY)
    label(ax, 50.0, 5.4, "换一个外壳，同一条路仍然走得通", fs=7.0, color=GREY)
    return save(fig, "01", "file-path.png")


if __name__ == "__main__":
    middle_layer()
    generations()
    file_path()
