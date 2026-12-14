# -*- coding: utf-8 -*-
"""第十章插图：运行时间的三个因子、频率与功耗、散热路径。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def factors():
    fig, ax = setup(5.3, 2.6)
    items = [
        ("指令数", "多少条指令", "编译器优化"),
        ("每条指令周期", "平均几个周期", "流水线与缓存"),
        ("时钟周期", "一个周期多长", "工艺与频率"),
    ]
    xs = [3.0, 28.0, 53.0]
    for (name, note, way), x in zip(items, xs):
        box(ax, x, 34.0, 19.0, 12.0, fc=PALE_BLUE, ec=ACCENT_2, lw=1.0)
        label(ax, x + 9.5, 41.4, name, fs=7.0, color=INK, weight="bold")
        label(ax, x + 9.5, 37.0, note, fs=6.5, color=SOFT)
        arrow(ax, (x + 9.5, 33.6), (x + 9.5, 30.0), color=ACCENT_2, lw=0.9, ms=6)
        box(ax, x, 19.6, 19.0, 9.6, fc=PALE_2, ec=LINE, lw=0.8)
        label(ax, x + 9.5, 24.4, way, fs=6.5, color=SOFT)

    for x in (25.0, 50.0):
        label(ax, x, 40.0, "×", fs=11.0, color=GREY)

    box(ax, 76.0, 34.0, 21.0, 12.0, fc=PALE_WARN, ec=WARN, lw=1.0)
    label(ax, 86.5, 40.0, "运行时间", fs=7.2, color=INK, weight="bold")
    label(ax, 74.0, 40.0, "=", fs=11.0, color=GREY)

    label(ax, 3.0, 11.0, "三个因子互相牵制，压下一个往往抬高另一个",
          fs=6.5, color=SOFT, ha="left")
    return save(fig, "10", "factors.png")


def power():
    fig, ax = setup(5.3, 2.55)
    x0, x1, y0, y1 = 18.0, 94.0, 9.0, 43.0

    def px(f):
        return x0 + (f - 1.0) * (x1 - x0)

    def py(p):
        return y0 + (p / 7.0) * (y1 - y0)

    ax.plot([x0, x1], [y0, y0], color=GREY, lw=1.0)
    ax.plot([x0, x0], [y0, y1], color=GREY, lw=1.0)
    for g in (2.0, 4.0, 6.0):
        ax.plot([x0, x1], [py(g), py(g)], color=LINE, lw=0.6, ls=(0, (3, 3)))

    fs = [1.0 + i * 0.05 for i in range(21)]
    ax.plot([px(f) for f in fs], [py(f) for f in fs], color=GREY, lw=1.3,
            ls=(0, (5, 3)))
    ax.plot([px(f) for f in fs], [py(f ** 2.8) for f in fs], color=ACCENT, lw=1.8)

    label(ax, px(1.56), 12.4, "电压不变时的功耗", fs=6.5, color=GREY, ha="left")
    ax.plot([px(1.62), px(1.62)], [13.8, py(1.62) - 1.2], color=GREY, lw=0.7)
    label(ax, px(1.06), py(4.8), "电压随之提高后的功耗", fs=6.5, color=ACCENT, ha="left")
    label(ax, (x0 + x1) / 2, 4.4, "主频（相对值）", fs=6.5, color=SOFT)
    label(ax, 13.0, (y0 + y1) / 2, "功耗", fs=6.5, color=SOFT, rotation=90)
    return save(fig, "10", "power.png")


def cooling():
    fig, ax = setup(5.3, 3.15)
    stages = [("芯片", "热源"), ("顶盖", "扩散"), ("底座", "吸热"),
              ("鳍片", "散热"), ("空气", "终点")]
    xs = [2.0, 21.5, 41.0, 60.5, 80.0]
    for (name, note), x in zip(stages, xs):
        fc = PALE_WARN if name == "芯片" else PALE
        box(ax, x, 38.0, 16.0, 11.0, fc=fc, ec=LINE, lw=0.9)
        label(ax, x + 8.0, 45.0, name, fs=6.8, color=INK, weight="bold")
        label(ax, x + 8.0, 41.0, note, fs=6.5, color=GREY)
        if x > 2.0:
            arrow(ax, (x - 3.2, 43.5), (x - 0.4, 43.5), color=WARN, lw=1.0, ms=6)

    ax.plot([10.0, 10.0], [8.0, 27.0], color=GREY, lw=0.9)
    ax.plot([10.0, 93.0], [8.0, 8.0], color=GREY, lw=0.9)
    ax.plot([10.0, 88.0], [26.0, 26.0], color=LINE, lw=0.7, ls=(0, (4, 3)))
    ax.plot([10.0, 88.0], [9.4, 9.4], color=LINE, lw=0.7, ls=(0, (4, 3)))
    label(ax, 89.4, 26.0, "结温上限", fs=6.5, color=GREY, ha="left")
    label(ax, 89.4, 9.4, "环境温度", fs=6.5, color=GREY, ha="left")
    label(ax, 5.6, 17.0, "温度", fs=6.5, color=GREY, rotation=90)

    temps = [10.0, 29.5, 49.0, 68.5, 88.0]
    vals = [24.4, 21.4, 17.4, 13.2, 10.2]
    for x, v in zip(temps, vals):
        ax.plot([x, x], [8.0, 36.4], color=LINE, lw=0.7, ls=(0, (2, 3)), zorder=1)
    ax.plot(temps, vals, color=WARN, lw=1.7, zorder=3)
    for x, v in zip(temps, vals):
        ax.plot([x - 0.8, x + 0.8], [v, v], color=WARN, lw=0.9, zorder=4)
    label(ax, 50.0, 3.4, "每一段热阻都要占用一部分温差，最后一环把热交给空气",
          fs=6.5, color=SOFT)
    return save(fig, "10", "cooling.png")


if __name__ == "__main__":
    factors()
    power()
    cooling()
