# -*- coding: utf-8 -*-
"""第七章插图：存储层次、组相联缓存、DRAM 行列结构。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from matplotlib.patches import Rectangle

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def hierarchy():
    fig, ax = setup(5.3, 3.35)
    rows = [
        ("寄存器", "几百字节", "不到 1 纳秒", PALE_WARN, 40.0),
        ("L1 缓存", "几十 KB", "1 纳秒上下", PALE_WARN, 44.0),
        ("L2 缓存", "每核几百 KB", "数纳秒", PALE_BLUE, 48.0),
        ("L3 缓存", "十几到几十 MB", "十几纳秒", PALE_BLUE, 52.0),
        ("内存", "十几到几百 GB", "几十到上百纳秒", PALE, 58.0),
        ("固态硬盘", "几百 GB 到几 TB", "几十微秒", PALE_2, 64.0),
        ("机械硬盘", "几 TB", "几毫秒", PALE_2, 70.0),
    ]
    h, gap = 6.2, 0.9
    y = 3.4
    for name, cap, lat, fc, w in reversed(rows):
        box(ax, 3.0, y, w, h, fc=fc, ec=LINE, lw=0.9)
        label(ax, 5.4, y + h / 2, name, fs=7.8, color=INK, ha="left", weight="bold")
        label(ax, 3.0 + w - 2.2, y + h / 2, cap, fs=6.5, color=GREY, ha="right")
        label(ax, 76.6, y + h / 2, lat, fs=6.6, color=ACCENT, ha="left")
        y += h + gap

    label(ax, 46.0, 58.4, "越靠近处理器，越快越贵越小", fs=6.5, color=SOFT)
    label(ax, 76.6, 58.4, "一次访问的延迟", fs=6.5, color=SOFT, ha="left")
    return save(fig, "07", "hierarchy.png")


def mapping():
    fig, ax = setup(5.3, 3.5)
    # 地址划分
    segs = [(6.0, 40.0, "标记", "与组内各路比较"),
            (46.0, 20.0, "组号", "选定一组"),
            (66.0, 10.0, "偏移", "行内第几个字节")]
    for x, w, name, _ in segs:
        box(ax, x, 52.0, w, 8.6, text=name, fc=PALE_BLUE, ec=ACCENT_2, lw=1.0, fs=8.0,
            color=INK, weight="bold")
    for x, w, _, note in segs:
        label(ax, x + w / 2, 48.6, note, fs=6.5, color=GREY)

    label(ax, 6.0, 63.2, "一个物理地址切成三段", fs=6.6, color=SOFT, ha="left")

    arrow(ax, (50.0, 51.4), (50.0, 44.6), color=ACCENT, lw=1.1, ms=8)

    # 一组四路
    label(ax, 22.0, 42.8, "有效", fs=6.5, color=GREY)
    label(ax, 33.0, 42.8, "标记", fs=6.5, color=GREY)
    label(ax, 57.0, 42.8, "数据（一条缓存行）", fs=6.5, color=GREY)

    box(ax, 18.0, 4.6, 58.0, 36.6, fc="white", ec=LINE, lw=1.0)
    tags = ["0x0F3C8", "0x7D201", "0x3B096", "0x1A2B4"]
    for i, tg in enumerate(tags):
        y = 6.2 + i * 8.6
        hit = i == 3
        box(ax, 19.6, y, 54.8, 7.4, fc=PALE_BLUE if hit else (PALE_2 if i % 2 else PALE),
            ec=ACCENT if hit else LINE, lw=1.1 if hit else 0.7)
        ax.plot([26.4, 26.4], [y, y + 7.4], color=LINE, lw=0.7, zorder=4)
        ax.plot([40.0, 40.0], [y, y + 7.4], color=LINE, lw=0.7, zorder=4)
        label(ax, 23.0, y + 3.7, "1", fs=6.5, color=SOFT)
        label(ax, 33.2, y + 3.7, tg, fs=6.5, color=INK if hit else SOFT)
        for k in range(6):
            ax.add_patch(Rectangle((41.8 + k * 5.4, y + 1.2), 4.6, 5.0, facecolor="white",
                                   edgecolor=LINE, linewidth=0.5, zorder=4))
        if hit:
            label(ax, 76.0, y + 3.7, "标记相符，命中", fs=6.5, color=ACCENT, ha="left")
    return save(fig, "07", "mapping.png")


def dram():
    fig, ax = setup(5.3, 3.35)
    cols, rows_n = 6, 5
    cw, ch = 9.0, 6.0
    x0, y0 = 19.0, 24.0
    # 阵列
    for r in range(rows_n):
        for c in range(cols):
            fc = PALE_WARN if r == 1 else PALE
            ec = WARN if r == 1 else LINE
            lw = 0.9 if r == 1 else 0.6
            rect(ax, x0 + c * cw, y0 + r * ch, cw - 0.6, ch - 0.6, fc=fc, ec=ec, lw=lw, zorder=2)
    # 行译码
    box(ax, 6.0, y0, 10.5, rows_n * ch - 0.6, text="行译码", fc=PALE_2, ec=LINE, fs=6.8)
    # 列译码
    box(ax, x0, 16.6, cols * cw - 0.6, 5.2, text="列译码", fc=PALE_2, ec=LINE, fs=6.8)
    # 灵敏放大器
    box(ax, x0, 56.0, cols * cw - 0.6, 5.6, text="灵敏放大器（整行暂存）",
        fc=PALE_BLUE, ec=ACCENT_2, fs=6.6)
    arrow(ax, (46.0, 53.6), (46.0, 55.8), color=ACCENT, lw=1.1, ms=8)
    arrow(ax, (46.0, 21.8), (46.0, 23.8), color=ACCENT_2, lw=1.0, ms=7, style="<|-")
    arrow(ax, (72.8, 33.0), (76.6, 33.0), color=ACCENT, lw=1.0, ms=8)
    label(ax, 77.4, 33.0, "被激活的一行", fs=6.5, color=ACCENT, ha="left")
    arrow(ax, (72.8, 58.8), (76.6, 58.8), color=ACCENT, lw=1.0, ms=8)
    label(ax, 77.4, 58.8, "读出的数据", fs=6.5, color=ACCENT, ha="left")
    label(ax, 50.0, 11.6, "一次行激活之后，同一行内的列读取不必再付激活的开销",
          fs=6.5, color=SOFT)
    return save(fig, "07", "dram.png")


if __name__ == "__main__":
    hierarchy()
    mapping()
    dram()
