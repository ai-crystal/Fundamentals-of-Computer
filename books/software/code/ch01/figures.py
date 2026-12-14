# -*- coding: utf-8 -*-
"""第一章插图：一句吩咐的展开、变量与赋值、三种控制结构。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def decompose():
    fig, ax = setup(5.3, 3.6)

    box(ax, 17.0, 52.0, 66.0, 9.0, fc=PALE_WARN, ec="#d8c3b6")
    label(ax, 50.0, 56.5, "把这些文件的名字改成统一的格式", fs=9.2, color=INK)
    arrow(ax, (50.0, 52.0), (50.0, 48.6), color=ACCENT_2, lw=1.0, ms=8)

    steps = [
        ("打开 reports 文件夹", False),
        ("取出一个文件名", False),
        ("名字以 .csv 结尾", True),
        ("去掉日期里的短横", False),
        ("与已有名字冲突", True),
        ("改名，取下一个文件", False),
    ]
    x0, w, h, pitch = 20.0, 72.0, 5.8, 7.4
    top = 43.0
    ys = [top - i * pitch for i in range(len(steps))]
    for i, (text, is_cond) in enumerate(steps):
        y = ys[i]
        fc = PALE_BLUE if is_cond else PALE
        box(ax, x0, y, w, h, fc=fc, ec=LINE, radius=0.6)
        label(ax, x0 - 5.6, y + h / 2, str(i + 1), fs=7.2, color=GREY)
        label(ax, x0 + 2.6, y + h / 2, text, fs=7.6,
              color=INK if not is_cond else ACCENT, ha="left")
        if is_cond:
            label(ax, x0 + w - 2.6, y + h / 2, "不成立就跳过",
                  fs=6.4, color=WARN, ha="right")
        if i < len(steps) - 1:
            arrow(ax, (x0 + w / 2, y), (x0 + w / 2, y - pitch + h),
                  color=ACCENT_2, lw=0.9, ms=7)

    y_last = ys[-1] + h / 2
    y_second = ys[1] + h / 2
    y_out = ys[-1] + 1.4
    ax.plot([x0, 9.6], [y_out, y_out], color=ACCENT, lw=0.9)
    ax.plot([9.6, 9.6], [y_out, y_second], color=ACCENT, lw=0.9)
    arrow(ax, (9.6, y_second), (x0 - 0.2, y_second), color=ACCENT, lw=0.9, ms=7)
    label(ax, 6.6, (y_out + y_second) / 2, "回到第 2 步",
          fs=6.4, color=ACCENT, rotation=90)
    label(ax, x0, 0.8, "蓝色两格是判断，左边那条回路是重复",
          fs=6.5, color=GREY, ha="left")
    return save(fig, "01", "decompose.png")


def assign():
    fig, ax = setup(5.3, 2.9)

    box(ax, 8.0, 26.0, 22.0, 16.0, fc=PALE_BLUE, ec=ACCENT_2, radius=1.0)
    label(ax, 19.0, 34.0, "3", fs=13, color=INK, weight="bold")
    label(ax, 19.0, 45.2, "名字 x", fs=7.4, color=GREY)
    box(ax, 8.0, 6.0, 22.0, 11.0, fc=PALE_2, ec=LINE, radius=0.6)
    label(ax, 19.0, 11.5, "x = 3", fs=10, color=INK)
    label(ax, 19.0, 1.8, "执行前", fs=7.0, color=GREY)

    box(ax, 62.0, 26.0, 22.0, 16.0, fc=PALE_BLUE, ec=ACCENT_2, radius=1.0)
    label(ax, 73.0, 34.0, "4", fs=13, color=INK, weight="bold")
    label(ax, 73.0, 45.2, "还是同一个盒子", fs=7.4, color=GREY)
    box(ax, 62.0, 6.0, 22.0, 11.0, fc=PALE_2, ec=LINE, radius=0.6)
    label(ax, 73.0, 11.5, "x = x + 1", fs=10, color=INK)
    label(ax, 73.0, 1.8, "执行后", fs=7.0, color=GREY)

    arrow(ax, (30.6, 34.0), (61.4, 34.0), color=ACCENT, lw=1.1, ms=9)
    label(ax, 46.0, 38.4, "取出 3，加 1 得 4", fs=7.2, color=ACCENT)
    label(ax, 46.0, 28.6, "再放回左边", fs=7.2, color=ACCENT)

    label(ax, 73.0, 22.4, "旧的 3 被覆盖，找不回来", fs=6.6, color=WARN)
    return save(fig, "01", "assign.png")


def control():
    fig, ax = setup(5.3, 3.3)

    for x in (34.0, 67.0):
        ax.plot([x, x], [13.0, 57.0], color=LINE, lw=0.8, ls=(0, (3, 3)))
    for cx, name in ((17.5, "顺序"), (50.5, "选择"), (83.5, "重复")):
        label(ax, cx, 61.0, name, fs=9.4, color=INK, weight="bold")

    # 顺序
    for i, txt in enumerate(["步骤一", "步骤二", "步骤三"]):
        y = 48.0 - i * 13.0
        box(ax, 6.0, y, 23.0, 8.0, fc=PALE, ec=LINE, radius=0.7)
        label(ax, 17.5, y + 4.0, txt, fs=7.8, color=INK)
        if i < 2:
            arrow(ax, (17.5, y), (17.5, y - 5.0), color=ACCENT_2, lw=0.9, ms=7)

    # 选择
    box(ax, 37.0, 48.0, 27.0, 8.0, fc=PALE_BLUE, ec=ACCENT_2, radius=0.7)
    label(ax, 50.5, 52.0, "条件", fs=7.8, color=ACCENT)
    box(ax, 36.0, 33.0, 13.0, 7.0, fc=PALE, ec=LINE, radius=0.6)
    label(ax, 42.5, 36.5, "成立", fs=7.2, color=INK)
    box(ax, 52.0, 33.0, 13.0, 7.0, fc=PALE, ec=LINE, radius=0.6)
    label(ax, 58.5, 36.5, "不成立", fs=7.2, color=INK)
    box(ax, 39.0, 18.0, 23.0, 7.0, fc=PALE_2, ec=LINE, radius=0.6)
    label(ax, 50.5, 21.5, "继续往下", fs=7.2, color=INK)
    arrow(ax, (44.0, 48.0), (42.6, 40.3), color=ACCENT_2, lw=0.9, ms=7)
    arrow(ax, (57.0, 48.0), (58.4, 40.3), color=ACCENT_2, lw=0.9, ms=7)
    arrow(ax, (42.5, 33.0), (45.0, 25.3), color=ACCENT_2, lw=0.9, ms=7)
    arrow(ax, (58.5, 33.0), (56.0, 25.3), color=ACCENT_2, lw=0.9, ms=7)

    # 重复
    box(ax, 70.0, 48.0, 27.0, 8.0, fc=PALE_BLUE, ec=ACCENT_2, radius=0.7)
    label(ax, 83.5, 52.0, "条件", fs=7.8, color=ACCENT)
    box(ax, 70.0, 31.0, 27.0, 8.0, fc=PALE, ec=LINE, radius=0.7)
    label(ax, 83.5, 35.0, "循环体", fs=7.8, color=INK)
    arrow(ax, (77.0, 48.0), (77.0, 39.4), color=ACCENT_2, lw=0.9, ms=7)
    arrow(ax, (90.0, 39.4), (90.0, 48.0), color=ACCENT, lw=0.9, ms=7)
    label(ax, 83.5, 43.6, "再来一遍", fs=6.2, color=ACCENT)
    arrow(ax, (83.5, 31.0), (83.5, 26.2), color=ACCENT_2, lw=0.9, ms=7)
    label(ax, 83.5, 22.6, "条件不成立，退出", fs=6.6, color=GREY)

    for cx, cap in ((17.5, "一句接一句，不回头"),
                    (50.5, "问一次，走两条路中的一条"),
                    (83.5, "条件还成立就绕回去")):
        label(ax, cx, 9.6, cap, fs=6.5, color=GREY)
    return save(fig, "01", "control.png")


if __name__ == "__main__":
    decompose()
    assign()
    control()
