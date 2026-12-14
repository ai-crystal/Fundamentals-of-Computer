# -*- coding: utf-8 -*-
"""第二章插图：冯·诺依曼机的五大部件、指令周期、两种结构对比。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def structure():
    fig, ax = setup(5.3, 3.2)          # y: 0–60.4
    # 总线
    rect(ax, 6.0, 26.5, 88.0, 4.4, fc="#e4e8ea", zorder=1)
    label(ax, 50.0, 28.7, "总线", fs=7.4, color=GREY)

    box(ax, 4.0, 37.0, 20.0, 13.0, fc=PALE_2, ec=LINE)
    label(ax, 14.0, 45.6, "输入", fs=8.8, color=INK)
    label(ax, 14.0, 40.4, "键盘、纸带", fs=6.4, color=GREY)

    box(ax, 30.0, 37.0, 22.0, 13.0, fc=PALE_BLUE, ec=ACCENT_2)
    label(ax, 41.0, 45.6, "控制器", fs=9.0, color=INK, weight="bold")
    label(ax, 41.0, 40.4, "取指、译码、发信号", fs=6.4, color=GREY)

    box(ax, 58.0, 37.0, 22.0, 13.0, fc=PALE_BLUE, ec=ACCENT_2)
    label(ax, 69.0, 45.6, "运算器", fs=9.0, color=INK, weight="bold")
    label(ax, 69.0, 40.4, "算术与逻辑", fs=6.4, color=GREY)

    box(ax, 30.0, 9.0, 50.0, 13.0, fc=PALE_WARN, ec="#c9a08c")
    label(ax, 55.0, 17.6, "存储器", fs=9.0, color=INK, weight="bold")
    label(ax, 55.0, 12.4, "指令和数据共用一片空间", fs=6.4, color=GREY)

    box(ax, 82.0, 9.0, 15.0, 11.0, fc=PALE_2, ec=LINE)
    label(ax, 89.5, 15.6, "输出", fs=8.4, color=INK)
    label(ax, 89.5, 11.4, "屏幕", fs=6.2, color=GREY)

    for x in (14.0, 41.0, 69.0):
        arrow(ax, (x, 37.0), (x, 31.1), color=ACCENT_2, lw=1.0, ms=7,
              style="<|-|>")
    arrow(ax, (55.0, 22.2), (55.0, 26.3), color=ACCENT_2, lw=1.0, ms=7,
          style="<|-|>")
    ax.plot([89.5, 89.5], [26.5, 20.2], color="#9aa7b4", lw=0.9, ls=(0, (3, 2)))
    arrow(ax, (89.5, 21.6), (89.5, 19.9), color="#9aa7b4", lw=0.9, ms=7,
          ls=(0, (3, 2)))

    label(ax, 4.0, 3.2, "指令与数据走同一组导线", fs=7.0, color=ACCENT, ha="left")
    return save(fig, "02", "structure.png")


def cycle():
    fig, ax = setup(5.3, 2.9)          # y: 0–54.7
    stages = [
        ("取指", "按 PC 读数", PALE_BLUE),
        ("译码", "拆出操作码", PALE),
        ("执行", "运算或访存", PALE_WARN),
        ("写回", "写结果、改 PC", PALE_2),
    ]
    w, h = 20.0, 15.0
    x, y = 2.5, 34.0
    for i, (name, note, fc) in enumerate(stages):
        box(ax, x, y, w, h, fc=fc, ec=LINE)
        label(ax, x + w / 2, y + 9.8, name, fs=9.6, color=INK, weight="bold")
        label(ax, x + w / 2, y + 4.2, note, fs=6.6, color=GREY)
        if i:
            arrow(ax, (x - 2.4, y + h / 2), (x - 0.3, y + h / 2),
                  color=ACCENT_2, lw=1.1, ms=7)
        x += w + 2.7

    # 回到开头
    right = 2.5 + 4 * w + 3 * 2.7
    ax.plot([right, right], [y, 26.0], color=ACCENT, lw=1.0)
    ax.plot([right, 12.5], [26.0, 26.0], color=ACCENT, lw=1.0)
    arrow(ax, (12.5, 26.0), (12.5, 33.4), color=ACCENT, lw=1.0, ms=8)
    label(ax, 52.0, 29.6, "下一条指令", fs=6.6, color=ACCENT)

    box(ax, 2.5, 6.0, 44.0, 13.0, fc="white", ec=LINE)
    label(ax, 24.5, 14.6, "程序计数器 PC", fs=8.2, color=INK)
    label(ax, 24.5, 9.6, "只记住一件事：下一条指令在哪", fs=6.3, color=GREY)

    box(ax, 50.0, 6.0, 46.0, 13.0, fc="white", ec=LINE)
    label(ax, 73.0, 14.6, "跳转指令", fs=8.2, color=INK)
    label(ax, 73.0, 9.6, "改写 PC，程序因此有分支和循环", fs=6.3, color=GREY)

    arrow(ax, (46.8, 12.5), (49.6, 12.5), color=WARN, lw=1.0, ms=7)
    return save(fig, "02", "cycle.png")


def harvard():
    fig, ax = setup(5.3, 3.0)          # y: 0–56.6

    label(ax, 24.0, 51.0, "冯·诺依曼结构", fs=8.6, color=INK, weight="bold")
    box(ax, 4.0, 27.0, 16.0, 12.0, fc=PALE_BLUE, ec=ACCENT_2)
    label(ax, 12.0, 33.0, "处理器", fs=8.4, color=INK)
    box(ax, 26.0, 18.0, 18.0, 28.0, fc=PALE_WARN, ec="#c9a08c")
    label(ax, 35.0, 40.0, "存储器", fs=8.4, color=INK)
    label(ax, 35.0, 31.0, "指令与", fs=6.6, color=GREY)
    label(ax, 35.0, 26.6, "数据同址", fs=6.6, color=GREY)
    arrow(ax, (20.4, 32.4), (25.6, 33.6), color=ACCENT, lw=1.2, ms=8,
          style="<|-|>")

    label(ax, 76.0, 51.0, "哈佛结构", fs=8.6, color=INK, weight="bold")
    box(ax, 52.0, 27.0, 16.0, 12.0, fc=PALE_BLUE, ec=ACCENT_2)
    label(ax, 60.0, 33.0, "处理器", fs=8.4, color=INK)
    box(ax, 78.0, 39.0, 18.0, 11.0, fc=PALE_BLUE, ec="#9ab4c9")
    label(ax, 87.0, 46.6, "指令存储器", fs=6.6, color=INK)
    label(ax, 87.0, 42.2, "只读为主", fs=6.0, color=GREY)
    box(ax, 78.0, 14.0, 18.0, 11.0, fc=PALE_WARN, ec="#c9a08c")
    label(ax, 87.0, 21.6, "数据存储器", fs=6.6, color=INK)
    label(ax, 87.0, 17.2, "可读写", fs=6.0, color=GREY)
    arrow(ax, (68.4, 36.0), (77.6, 42.6), color=ACCENT_2, lw=1.2, ms=8,
          style="<|-|>")
    arrow(ax, (68.4, 29.6), (77.6, 20.4), color=WARN, lw=1.2, ms=8,
          style="<|-|>")

    ax.plot([48.0, 48.0], [7.0, 50.0], color=LINE, lw=0.8, ls=(0, (4, 3)))
    label(ax, 3.0, 2.2, "今天的一级缓存也把指令与数据分开，再往下才合并。",
          fs=6.6, color=SOFT, ha="left")
    return save(fig, "02", "harvard.png")


if __name__ == "__main__":
    structure()
    cycle()
    harvard()
