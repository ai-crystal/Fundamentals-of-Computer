# -*- coding: utf-8 -*-
"""第五章插图：指令格式、寻址方式、栈帧布局。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def format_():
    fig, ax = setup(5.3, 2.7)

    bits = 32.0
    x1 = 94.0
    scale = 78.0 / bits

    def seg(bit_start, width, text, y, h, fc, fs=6.0):
        x = x1 - (bit_start + width) * scale
        w = width * scale
        rect(ax, x, y, w, h, fc=fc, ec=LINE, lw=0.9)
        label(ax, x + w / 2, y + h / 2, text, fs=fs, color=INK)

    # R 型
    yR = 30.0
    label(ax, 2.0, yR + 4.0, "R 型", fs=7.4, color=INK, weight="bold", ha="left")
    seg(0, 7, "操作码", yR, 8.0, PALE_WARN, 5.8)
    seg(7, 5, "rd", yR, 8.0, PALE_BLUE, 6.6)
    seg(12, 3, "f3", yR, 8.0, PALE, 6.2)
    seg(15, 5, "rs1", yR, 8.0, PALE_BLUE, 6.2)
    seg(20, 5, "rs2", yR, 8.0, PALE_BLUE, 6.2)
    seg(25, 7, "funct7", yR, 8.0, PALE_2, 5.8)

    # I 型
    yI = 15.0
    label(ax, 2.0, yI + 4.0, "I 型", fs=7.4, color=INK, weight="bold", ha="left")
    seg(0, 7, "操作码", yI, 8.0, PALE_WARN, 5.8)
    seg(7, 5, "rd", yI, 8.0, PALE_BLUE, 6.6)
    seg(12, 3, "f3", yI, 8.0, PALE, 6.2)
    seg(15, 5, "rs1", yI, 8.0, PALE_BLUE, 6.2)
    seg(20, 12, "立即数 12 位", yI, 8.0, "#e8e4dc", 6.0)

    # 位号
    for b in (31, 23, 15, 7, 0):
        x = x1 - (b + 1) * scale
        ax.plot([x, x], [yR + 8.0, yR + 9.6], color="#9aa7b4", lw=0.8)
        label(ax, x, yR + 11.2, str(b), fs=5.6, color=GREY)

    label(ax, 4.0, 7.0, "两种格式只差高段：寄存器型放两个源寄存器，立即数型把它们换成常数",
          fs=6.0, color=GREY, ha="left")
    return save(fig, "05", "format.png")


def addressing():
    fig, ax = setup(5.3, 3.1)

    rows = [
        (52.0, "基址加偏移：访问数组和结构体", "寄存器 rbp", "偏移 −8", True,
         "地址"),
        (33.0, "相对当前指令：跳转与全局变量", "PC", "偏移 +24", True, "地址"),
        (14.0, "立即数：常数直接写在指令里", "指令里的常数", None, False,
         "操作数"),
    ]
    for y, name, a, b, plus, out in rows:
        label(ax, 3.0, y + 13.0, name, fs=6.6, color=GREY, ha="left")
        box(ax, 5.0, y, 24.0, 9.0, a, fc=PALE, ec=LINE, fs=6.4)
        if plus:
            label(ax, 32.5, y + 4.5, "＋", fs=9.0, color=INK)
            box(ax, 37.0, y, 22.0, 9.0, b, fc=PALE, ec=LINE, fs=6.4)
            arrow(ax, (60.5, y + 4.5), (66.0, y + 4.5), color=ACCENT, lw=1.0)
        else:
            arrow(ax, (30.0, y + 4.5), (65.5, y + 4.5), color=ACCENT, lw=1.0)
        label(ax, 68.0, y + 4.5, out, fs=6.6, color=SOFT, ha="left")

    label(ax, 3.0, 3.2, "每种寻址方式都是算地址的一条规则，立即数连地址都不用算", fs=6.0,
          color=GREY, ha="left")
    return save(fig, "05", "addressing.png")


def frame():
    fig, ax = setup(5.3, 3.2)

    segs = [
        (54.0, 8.0, "调用者的栈帧", PALE_2),
        (46.0, 7.0, "参数区", PALE),
        (39.0, 7.0, "返回地址", PALE_WARN),
        (32.0, 7.0, "旧的帧指针", PALE_WARN),
        (25.0, 7.0, "被调用者保存的寄存器", PALE_BLUE),
        (13.0, 12.0, "局部变量", PALE_BLUE),
    ]
    for y, h, name, fc in segs:
        rect(ax, 26.0, y, 34.0, h, fc=fc, ec=LINE, lw=0.9)
        label(ax, 62.0, y + h / 2, name, fs=6.4, color=SOFT, ha="left")

    rect(ax, 26.0, 6.0, 34.0, 7.0, fc="white", ec=LINE, lw=0.9)
    label(ax, 62.0, 9.5, "空闲（栈指针以下）", fs=6.2, color=GREY, ha="left")

    label(ax, 22.0, 57.5, "高地址", fs=6.4, color=GREY, ha="right")
    label(ax, 22.0, 3.0, "低地址", fs=6.4, color=GREY, ha="right")

    arrow(ax, (20.5, 53.0), (20.5, 8.0), color=GREY, lw=1.0, ms=7)
    label(ax, 18.0, 30.0, "栈增长方向", fs=5.8, color=GREY, rotation=90,
          ha="center")

    arrow(ax, (14.0, 35.5), (25.4, 35.5), color=WARN, lw=1.1)
    label(ax, 13.0, 35.5, "fp", fs=6.6, color=WARN, ha="right")
    arrow(ax, (14.0, 9.5), (25.4, 9.5), color=ACCENT, lw=1.1)
    label(ax, 13.0, 9.5, "sp", fs=6.6, color=ACCENT, ha="right")

    return save(fig, "05", "frame.png")


if __name__ == "__main__":
    format_()
    addressing()
    frame()
