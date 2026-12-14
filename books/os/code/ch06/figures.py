# -*- coding: utf-8 -*-
"""第六章插图：地址翻译、两级页表、缺页处理流程。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def translate():
    fig, ax = setup(5.3, 3.0)
    y, h = 34.0, 12.0
    box(ax, 2.0, y, 15.0, h, "处理器", fc=PALE_2, ec=LINE, fs=7.2)
    box(ax, 20.0, y, 19.0, h, "虚拟地址\n页号 + 偏移", fc="white", ec=LINE, fs=6.4)
    box(ax, 42.0, y, 19.0, h, "地址翻译\n先查 TLB", fc=PALE_BLUE, ec=ACCENT_2,
        lw=0.9, fs=6.4)
    box(ax, 64.0, y, 19.0, h, "物理地址\n帧号 + 偏移", fc="white", ec=LINE, fs=6.4)
    box(ax, 86.0, y, 12.0, h, "内存", fc=PALE_2, ec=LINE, fs=7.2)

    for x in (17.4, 39.4, 61.4, 83.4):
        arrow(ax, (x, y + h / 2), (x + 2.2, y + h / 2), color=ACCENT_2, lw=1.0, ms=7)

    box(ax, 36.0, 16.0, 42.0, 10.0, "页表　每个进程一份", fc="white", ec=LINE,
        fs=7.0)
    label(ax, 57.0, 12.6, "页号换成帧号，顺带记着能不能读、能不能写",
          fs=6.2, color=GREY)
    arrow(ax, (51.5, 26.2), (51.5, 33.4), color=ACCENT, lw=1.0, ms=7, ls=(0, (3, 2)))

    label(ax, 2.0, 4.6, "翻译由硬件完成，页表的内容由内核一张张写",
          fs=6.8, color=GREY, ha="left")
    return save(fig, "06", "translate.png")


def two_level():
    fig, ax = setup(5.3, 2.95)
    label(ax, 4.0, 50.0, "虚拟地址", fs=6.6, color=INK, ha="left", weight="bold")
    segs = [("目录索引", 10, "#e4e8ea"), ("表索引", 10, PALE),
            ("页内偏移", 12, PALE_2)]
    x = 4.0
    for name, bits, fc in segs:
        w = bits * 2.8
        box(ax, x, 42.0, w, 6.4, name, fc=fc, ec=LINE, fs=6.4)
        label(ax, x + w / 2, 39.2, f"{bits} 位", fs=5.8, color=GREY)
        x += w

    box(ax, 4.0, 25.0, 28.0, 9.0, "一级页表\n目录项指向下一级", fc=PALE_BLUE,
        ec=ACCENT_2, lw=0.9, fs=6.4)
    box(ax, 42.0, 25.0, 28.0, 9.0, "二级页表\n表项指向物理页", fc=PALE, ec=LINE,
        fs=6.4)
    box(ax, 76.0, 25.0, 18.0, 9.0, "物理页", fc=PALE_2, ec=LINE, fs=6.6)
    arrow(ax, (32.4, 29.5), (41.6, 29.5), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (70.4, 29.5), (75.6, 29.5), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (11.6, 42.0), (11.6, 34.4), color=ACCENT, lw=1.0, ms=7)

    label(ax, 60.0, 18.2, "用不到的二级页表可以不建", fs=6.4, color=SOFT)
    label(ax, 50.0, 9.6, "不建的那部分，省下来的是实实在在的内存", fs=7.0,
          color=GREY)
    return save(fig, "06", "two-level.png")


def page_fault():
    fig, ax = setup(5.3, 3.2)
    steps = [
        (4.0, 44.0, "程序访问一个地址", PALE),
        (4.0, 28.0, "页表项标着无效\n或没有写权限", PALE_WARN),
        (4.0, 12.0, "处理器停在这条指令上\n转进内核", PALE_BLUE),
        (54.0, 12.0, "找一页空闲内存\n没有就换出一页", PALE),
        (54.0, 28.0, "从磁盘读进来\n改写页表项", PALE),
        (54.0, 44.0, "回到那条指令\n从头再执行一次", PALE_BLUE),
    ]
    for x, y, text, fc in steps:
        box(ax, x, y, 42.0, 11.0, text, fc=fc, ec=LINE, fs=6.6)
    arrow(ax, (25.0, 44.0), (25.0, 39.4), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (25.0, 28.0), (25.0, 23.4), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (46.4, 17.5), (53.6, 17.5), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (75.0, 23.4), (75.0, 28.0), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (75.0, 39.4), (75.0, 44.0), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 50.0, 6.6, "这一趟可能要读磁盘，所以第一次碰到某块内存总是慢的",
          fs=6.6, color=SOFT)
    label(ax, 50.0, 1.6, "后面再用到，页表里已经有记录，就不再走这条路",
          fs=7.0, color=GREY)
    return save(fig, "06", "page-fault.png")


if __name__ == "__main__":
    translate()
    two_level()
    page_fault()
