# -*- coding: utf-8 -*-
"""第三章插图：四道工序、库的两种接法、可执行文件的段。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def pipeline():
    fig, ax = setup(5.3, 2.5)

    cols = [
        ("源文件", "人手写", "hello.c", "五行代码", PALE_2, LINE),
        ("预处理", "预处理器", "hello.i", "只剩纯 C", PALE, LINE),
        ("编译", "编译器", "hello.s", "汇编指令", PALE_BLUE, ACCENT_2),
        ("汇编", "汇编器", "hello.o", "机器码与符号", PALE_BLUE, ACCENT_2),
        ("链接", "链接器", "hello.exe", "能双击运行", PALE_WARN, "#d8c3b6"),
    ]
    w, h, gap = 17.2, 10.0, 2.8
    for i, (stage, tool, prod, note, fc, ec) in enumerate(cols):
        x = 1.5 + i * (w + gap)
        label(ax, x + w / 2, 44.0, stage, fs=7.8, color=INK, weight="bold")
        label(ax, x + w / 2, 39.4, tool, fs=6.3, color=GREY)
        box(ax, x, 25.0, w, h, fc=fc, ec=ec, radius=0.6)
        label(ax, x + w / 2, 30.0, prod, fs=7.6,
              color=INK if i < 3 else ACCENT)
        label(ax, x + w / 2, 20.4, note, fs=6.3, color=GREY)
        if i < len(cols) - 1:
            arrow(ax, (x + w + 0.2, 30.0), (x + w + gap - 0.2, 30.0),
                  color=ACCENT_2, lw=1.0, ms=7)

    label(ax, 1.5, 6.4, "改一行代码，前三步要重走；几百个源文件各自走一遍，最后一次性链接",
          fs=6.5, color=GREY, ha="left")
    return save(fig, "03", "pipeline.png")


def link():
    fig, ax = setup(5.3, 3.1)

    ax.plot([49.0, 49.0], [4.0, 57.0], color=LINE, lw=0.8, ls=(0, (3, 3)))
    label(ax, 24.5, 58.0, "静态链接", fs=9.2, color=INK, weight="bold")
    label(ax, 74.0, 58.0, "动态链接", fs=9.2, color=INK, weight="bold")

    # 静态
    box(ax, 3.5, 47.0, 19.5, 7.5, fc=PALE_2, ec=LINE, radius=0.6)
    label(ax, 13.25, 50.75, "main.o", fs=7.4, color=INK)
    box(ax, 26.0, 47.0, 19.5, 7.5, fc=PALE_2, ec=LINE, radius=0.6)
    label(ax, 35.75, 50.75, "lib.a", fs=7.4, color=INK)
    arrow(ax, (24.5, 47.0), (24.5, 42.4), color=ACCENT_2, lw=1.0, ms=7)
    box(ax, 3.5, 27.0, 42.0, 15.4, fc=PALE, ec=LINE, radius=0.6)
    box(ax, 5.6, 29.6, 18.4, 10.2, fc=PALE_BLUE, ec=ACCENT_2, radius=0.5)
    label(ax, 14.8, 34.7, "主程序", fs=7.2, color=INK)
    box(ax, 25.0, 29.6, 18.4, 10.2, fc=PALE_BLUE, ec=ACCENT_2, radius=0.5)
    label(ax, 34.2, 34.7, "库的副本", fs=7.2, color=INK)
    label(ax, 24.5, 24.4, "程序.exe", fs=7.4, color=SOFT)
    label(ax, 24.5, 16.0, "每份程序里都存一份", fs=6.5, color=GREY)
    label(ax, 24.5, 10.6, "文件大，拿到哪儿都能跑", fs=6.5, color=GREY)

    # 动态
    box(ax, 53.0, 47.0, 19.5, 7.5, fc=PALE_2, ec=LINE, radius=0.6)
    label(ax, 62.75, 50.75, "main.o", fs=7.4, color=INK)
    box(ax, 75.5, 47.0, 19.5, 7.5, fc=PALE_2, ec=LINE, radius=0.6)
    label(ax, 85.25, 50.75, "lib.dll", fs=7.4, color=INK)
    arrow(ax, (73.5, 47.0), (73.5, 42.4), color=ACCENT_2, lw=1.0, ms=7)
    box(ax, 53.0, 27.0, 42.0, 15.4, fc=PALE, ec=LINE, radius=0.6)
    box(ax, 55.1, 29.6, 17.4, 10.2, fc=PALE_BLUE, ec=ACCENT_2, radius=0.5)
    label(ax, 63.8, 34.7, "主程序", fs=7.2, color=INK)
    box(ax, 74.5, 29.6, 18.4, 10.2, fc="white", ec=ACCENT_2, lw=0.9,
        radius=0.5, text="", style=None)
    label(ax, 83.7, 34.7, "记一个名字", fs=7.0, color=ACCENT)
    label(ax, 74.0, 24.4, "程序.exe", fs=7.4, color=SOFT)
    label(ax, 74.0, 16.0, "库里那份只有一份", fs=6.5, color=GREY)
    label(ax, 74.0, 10.6, "启动时找不到就报错", fs=6.5, color=WARN)
    return save(fig, "03", "link.png")


def layout():
    fig, ax = setup(5.3, 3.2)

    segs = [
        ("文件头", 6.0, "格式、架构、入口地址", PALE_2, LINE, "-"),
        ("代码段", 10.0, "机器指令，只读可执行", PALE_BLUE, ACCENT_2, "-"),
        ("只读数据段", 7.0, "字符串常量，搜得到", PALE, LINE, "-"),
        ("已初始化数据段", 6.0, "有初值的全局变量", PALE, LINE, "-"),
        ("未初始化数据段", 5.0, "只记大小，启动时清零", PALE, LINE, "--"),
        ("调试信息", 5.0, "行号与变量名，可删", PALE_2, LINE, "--"),
    ]
    y = 55.0
    for i, (name, h, note, fc, ec, ls) in enumerate(segs):
        y -= h
        box(ax, 6.0, y, 42.0, h, fc=fc, ec=ec, radius=0.3, lw=0.9)
        label(ax, 8.4, y + h / 2, name, fs=7.2, color=INK, ha="left")
        label(ax, 52.4, y + h / 2, note, fs=6.5, color=GREY, ha="left")
        if i < len(segs) - 1:
            y -= 0.8

    box(ax, 6.0, 1.5, 19.0, 7.0, fc="white", ec=LINE, radius=0.5, style=None)
    label(ax, 15.5, 5.0, "堆", fs=7.4, color=SOFT)
    box(ax, 29.0, 1.5, 19.0, 7.0, fc="white", ec=LINE, radius=0.5, style=None)
    label(ax, 38.5, 5.0, "栈", fs=7.4, color=SOFT)
    label(ax, 52.4, 5.0, "运行时才建立，不在文件里", fs=6.5, color=WARN, ha="left")
    return save(fig, "03", "layout.png")


if __name__ == "__main__":
    pipeline()
    link()
    layout()
