# -*- coding: utf-8 -*-
"""第二章插图：语言的三层、编译与解释、类型检查的时刻。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def layers():
    fig, ax = setup(5.3, 3.3)

    rows = [
        ("高级语言", "if、for、函数、对象", PALE_WARN, "编译器"),
        ("汇编语言", "mov、add、jmp", PALE, "汇编器"),
        ("机器码", "B8 01 00 00 00", PALE_BLUE, "取指与译码"),
        ("处理器", "电压高低与时序", "#e4e8ea", None),
    ]
    x0, w, h, pitch = 3.0, 88.0, 8.6, 13.4
    ys = [50.4 - i * pitch for i in range(4)]
    for i, (name, note, fc, tool) in enumerate(rows):
        y = ys[i]
        box(ax, x0, y, w, h, fc=fc, ec=LINE, radius=0.7)
        label(ax, x0 + 3.4, y + h / 2, name, fs=8.8, color=INK,
              ha="left", weight="bold")
        label(ax, x0 + w - 3.4, y + h / 2, note, fs=7.2, color=GREY,
              ha="right")
        if tool:
            arrow(ax, (12.0, y), (12.0, y - pitch + h), color=ACCENT_2, lw=0.9, ms=7)
            label(ax, 16.0, y - (pitch - h) / 2, tool, fs=6.6, color=ACCENT,
                  ha="left")

    label(ax, 3.0, 1.6, "越往上一行，人写得越省力；越往下一行，机器离得越近",
          fs=6.6, color=GREY, ha="left")
    return save(fig, "02", "layers.png")


def translate():
    fig, ax = setup(5.3, 3.2)

    ax.plot([50.0, 50.0], [4.0, 56.0], color=LINE, lw=0.8, ls=(0, (3, 3)))
    label(ax, 25.0, 58.4, "编译", fs=9.4, color=INK, weight="bold")
    label(ax, 75.0, 58.4, "解释", fs=9.4, color=INK, weight="bold")

    left = [
        ("hello.c", PALE_2),
        ("编译器整篇翻译", PALE_BLUE),
        ("hello.exe　机器码", PALE),
        ("直接运行，不再翻译", PALE),
    ]
    right = [
        ("hello.py", PALE_2),
        ("解释器读一行执行一行", PALE_BLUE),
        ("顺手输出结果", PALE),
        ("下次运行再读一遍", PALE),
    ]
    h, pitch, w = 8.4, 13.2, 40.0
    for col, items, cx in ((0, left, 5.0), (1, right, 55.0)):
        ys = [48.0 - i * pitch for i in range(4)]
        for i, (txt, fc) in enumerate(items):
            box(ax, cx, ys[i], w, h, fc=fc, ec=LINE, radius=0.7)
            label(ax, cx + w / 2, ys[i] + h / 2, txt, fs=7.6, color=INK)
            if i < 3:
                arrow(ax, (cx + w / 2, ys[i]), (cx + w / 2, ys[i] - (pitch - h)),
                      color=ACCENT_2, lw=0.9, ms=7)

    label(ax, 25.0, 1.4, "翻译成本一次性付清，只对一种平台有效",
          fs=6.5, color=GREY, ha="center")
    label(ax, 75.0, 1.4, "改完就能跑，代价是每次运行都重做一遍",
          fs=6.5, color=GREY, ha="center")
    return save(fig, "02", "translate.png")


def typecheck():
    fig, ax = setup(5.3, 3.0)

    label(ax, 25.0, 52.0, "静态类型", fs=9.4, color=INK, weight="bold")
    label(ax, 75.0, 52.0, "动态类型", fs=9.4, color=INK, weight="bold")

    left = [
        ("类型写错的代码", PALE_2, LINE, INK),
        ("编译阶段检查", PALE_WARN, WARN, WARN),
        ("程序没能生成", PALE, LINE, INK),
    ]
    right = [
        ("类型写错的代码", PALE_2, LINE, INK),
        ("编译或打包顺利通过", PALE, LINE, INK),
        ("运行到那一行才报错", PALE_WARN, WARN, WARN),
    ]
    h, pitch, w = 8.6, 13.4, 38.0
    for items, cx in ((left, 6.0), (right, 56.0)):
        ys = [38.0 - i * pitch for i in range(3)]
        for i, (txt, fc, ec, color) in enumerate(items):
            box(ax, cx, ys[i], w, h, fc=fc, ec=ec, radius=0.7)
            label(ax, cx + w / 2, ys[i] + h / 2, txt, fs=7.6, color=color)
            if i < 2:
                arrow(ax, (cx + w / 2, ys[i]), (cx + w / 2, ys[i] - (pitch - h)),
                      color=ACCENT_2, lw=0.9, ms=7)

    label(ax, 25.0, 1.2, "错误停在写代码的人手里", fs=6.6, color=GREY)
    label(ax, 75.0, 1.2, "错误可能落到用户手里", fs=6.6, color=WARN)
    return save(fig, "02", "typecheck.png")


if __name__ == "__main__":
    layers()
    translate()
    typecheck()
