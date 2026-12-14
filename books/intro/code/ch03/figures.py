# -*- coding: utf-8 -*-
"""第三章插图：晶体管数量的长期趋势、主频与核心数、三个加速阶段。"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def moore():
    fig, ax = setup(5.3, 3.1)          # y: 0–58.5
    x0, x1 = 8.0, 92.0
    y0, y1 = 10.0, 52.0
    ymin, ymax = 3.0, 11.0             # log10 指数范围

    def px(year):
        return x0 + (year - 1971) / (2024 - 1971) * (x1 - x0)

    def py(count):
        return y0 + (math.log10(count) - ymin) / (ymax - ymin) * (y1 - y0)

    # 网格与纵轴刻度
    ticks = [(3, "1 千"), (5, "10 万"), (7, "1 千万"), (9, "10 亿"), (11, "千亿")]
    for e, txt in ticks:
        yy = y0 + (e - ymin) / (ymax - ymin) * (y1 - y0)
        ax.plot([x0, x1], [yy, yy], color="#eceae6", lw=0.8, zorder=0)
        label(ax, x0 - 1.6, yy, txt, fs=6.4, color=GREY, ha="right")

    # 轴
    ax.plot([x0, x1], [y0, y0], color="#9aa7b4", lw=0.9)
    ax.plot([x0, x0], [y0, y1 + 1.0], color="#c6c9c6", lw=0.8)
    for yr in (1971, 1980, 1990, 2000, 2010, 2020):
        ax.plot([px(yr), px(yr)], [y0, y0 - 1.0], color="#9aa7b4", lw=0.9)
        label(ax, px(yr), y0 - 3.4, str(yr), fs=6.4, color=GREY)

    pts = [
        (1971, 2300, "4004", "above"),
        (1978, 29000, "8086", "below"),
        (1989, 1_200_000, "486", "above"),
        (2000, 42_000_000, "奔腾 4", "below"),
        (2021, 5.0e10, "旗舰芯片", "above"),
    ]
    xs = [px(p[0]) for p in pts]
    ys = [py(p[1]) for p in pts]
    ax.plot(xs, ys, color=ACCENT, lw=1.4, zorder=3)
    for (yr, cnt, name, side), xx, yy in zip(pts, xs, ys):
        ax.plot([xx], [yy], "o", color=ACCENT, ms=3.6, zorder=4)
        dy = 3.2 if side == "above" else -3.4
        label(ax, xx, yy + dy, name, fs=6.6, color=INK)

    label(ax, 62.0, 21.0, "每约两年翻一倍", fs=7.2, color=ACCENT, rotation=27)
    label(ax, 8.0, 2.6, "纵轴为对数刻度，每格十倍；数据取自各代代表性产品的公开资料",
          fs=6.2, color=GREY, ha="left")
    return save(fig, "03", "moore.png")


def freq():
    fig, ax = setup(5.3, 2.75)          # y: 0–51.9

    def lx(year):
        return 8.0 + (year - 1985) / (2021 - 1985) * 36.0

    def ly(value, top):
        return 10.0 + value / top * 24.0

    # 左：主频
    label(ax, 26.0, 41.6, "主频", fs=8.4, color=INK, weight="bold")
    ax.plot([8.0, 46.0], [10.0, 10.0], color="#9aa7b4", lw=0.9)
    ax.plot([8.0, 8.0], [10.0, 38.0], color="#9aa7b4", lw=0.9)
    for yr in (1985, 1995, 2005, 2015):
        ax.plot([lx(yr), lx(yr)], [10.0, 9.2], color="#9aa7b4", lw=0.8)
        label(ax, lx(yr), 7.0, str(yr), fs=6.2, color=GREY)
    ys = []
    for yr in range(1985, 2022):
        f = 0.15 * math.exp((yr - 1985) / 8.4)
        ys.append(min(f, 3.8))
    ax.plot([lx(y) for y in range(1985, 2022)], [ly(v, 4.4) for v in ys],
            color=ACCENT, lw=1.5, zorder=3)
    label(ax, 34.0, 35.4, "约 4 吉赫兹", fs=6.4, color=ACCENT, ha="left")
    ax.plot([lx(2005), lx(2005)], [10.0, 33.2], color=WARN, lw=0.8,
            ls=(0, (3, 2)))
    label(ax, lx(2005) + 1.4, 4.4, "2005 年后走平", fs=6.2, color=WARN, ha="left")
    label(ax, 8.0, 3.0, "主频（每格 1 吉赫兹）", fs=6.2, color=GREY, ha="left")

    # 右：核心数
    label(ax, 74.0, 41.6, "核心数", fs=8.4, color=INK, weight="bold")
    ax.plot([56.0, 94.0], [10.0, 10.0], color="#9aa7b4", lw=0.9)
    ax.plot([56.0, 56.0], [10.0, 38.0], color="#9aa7b4", lw=0.9)
    for yr in (1985, 1995, 2005, 2015):
        x = 56.0 + (yr - 1985) / 36.0 * 34.0
        ax.plot([x, x], [10.0, 9.2], color="#9aa7b4", lw=0.8)
        label(ax, x, 7.0, str(yr), fs=6.2, color=GREY)

    steps = [(1985, 1), (2005, 2), (2008, 4), (2017, 8), (2021, 16)]
    for i, (yr, cores) in enumerate(steps):
        x = 56.0 + (yr - 1985) / 36.0 * 34.0
        y = ly(math.log2(cores), 4.0)
        xend = 94.0 if i == len(steps) - 1 else 56.0 + (
            steps[i + 1][0] - 1985) / 36.0 * 34.0
        ax.plot([x, xend], [y, y], color=ACCENT_2, lw=1.5, zorder=3)
        if i:
            ax.plot([x, x], [ly(math.log2(steps[i - 1][1]), 4.0), y],
                    color=ACCENT_2, lw=1.5, zorder=3)
        label(ax, x + 0.8, y + 1.9, f"{cores}", fs=6.2, color=ACCENT_2, ha="left")
    label(ax, 56.0, 3.0, "核心数（纵轴按对数排布）", fs=6.2, color=GREY, ha="left")
    return save(fig, "03", "freq.png")


def eras():
    fig, ax = setup(5.3, 2.6)          # y: 0–49.1
    items = [
        ("1986—2005", "把频率抬高", ["工艺缩小，电压同降", "设计不改也变快"], PALE_BLUE),
        ("2005—2015", "把核数变多", ["同时推进多个任务", "受限于程序的并行度"], PALE),
        ("2015 至今", "交给专用电路", ["显卡、编解码、推理单元", "通用性换效率"], PALE_WARN),
    ]
    w = 29.0
    x = 3.0
    for i, (span, title, notes, fc) in enumerate(items):
        box(ax, x, 14.0, w, 27.0, fc=fc, ec=LINE)
        label(ax, x + w / 2, 35.4, span, fs=6.6, color=GREY)
        label(ax, x + w / 2, 29.6, title, fs=8.4, color=INK, weight="bold")
        ax.plot([x + 4.0, x + w - 4.0], [24.6, 24.6], color=LINE, lw=0.7)
        label(ax, x + w / 2, 20.0, notes[0], fs=6.4, color=SOFT)
        label(ax, x + w / 2, 16.4, notes[1], fs=6.4, color=SOFT)
        if i:
            arrow(ax, (x - 2.8, 27.5), (x - 0.4, 27.5), color=ACCENT_2, lw=1.0, ms=7)
        x += w + 3.0

    ax.plot([3.0, 97.0], [9.0, 9.0], color="#9aa7b4", lw=0.9)
    label(ax, 3.0, 3.6, "每一段的红利都有终点，性能的增量就交给下一种办法",
          fs=6.8, color=GREY, ha="left")
    return save(fig, "03", "eras.png")


if __name__ == "__main__":
    moore()
    freq()
    eras()
