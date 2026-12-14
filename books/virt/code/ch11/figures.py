# -*- coding: utf-8 -*-
"""第十一章插图：隔离强度与启动开销的取舍、组合使用的分层架构。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def tradeoff():
    fig, ax = setup(5.3, 3.05)         # ymax = 57.5
    ax.plot([12.0, 94.0], [8.0, 8.0], color=LINE, lw=1.0)
    arrow(ax, (94.0, 8.0), (97.0, 8.0), color=LINE, lw=1.0, ms=8)
    ax.plot([12.0, 12.0], [8.0, 50.0], color=LINE, lw=1.0)
    arrow(ax, (12.0, 50.0), (12.0, 52.6), color=LINE, lw=1.0, ms=8)
    label(ax, 62.0, 3.6, "隔离强度", fs=7.0, color=SOFT)
    label(ax, 7.6, 31.0, "启动速度", fs=7.0, color=SOFT, rotation=90)

    ax.plot([20.0, 36.0, 58.0, 70.0, 88.0], [33.0, 43.5, 36.0, 25.0, 14.0],
            color=ACCENT_2, lw=0.9, ls=(0, (4, 3)), zorder=1)

    marks = [
        (88.0, 14.0, 90.0, 20.2, "物理机", 90.0, 17.4, "独占硬件"),
        (70.0, 25.0, 79.0, 30.6, "虚拟机", 79.0, 27.8, "硬件辅助，几十秒"),
        (58.0, 36.0, 62.0, 42.2, "微虚拟机", 62.0, 39.2, "百毫秒级"),
        (36.0, 43.5, 33.0, 50.0, "容器", 33.0, 47.0, "一秒以内"),
        (20.0, 33.0, 19.0, 26.2, "沙箱", 19.0, 23.2, "毫秒级"),
    ]
    for x, y, nx, ny, name, tx, ty, note in marks:
        ax.plot([x], [y], marker="o", ms=5.2, color=ACCENT, zorder=5)
        label(ax, nx, ny, name, fs=8.0, color=INK, weight="bold")
        label(ax, tx, ty, note, fs=6.2, color=GREY)

    label(ax, 40.0, 12.4, "沿这条线往右，隔离更强，启动更慢", fs=6.2, color=ACCENT_2,
          ha="left")
    return save(fig, "11", "tradeoff.png")


def combined():
    fig, ax = setup(5.3, 3.45)         # ymax = 65.1
    box(ax, 34.0, 57.0, 32.0, 6.4, "用户与客户端", fc=PALE_2, fs=6.8)
    box(ax, 22.0, 47.6, 56.0, 6.4, "负载均衡与证书", fc=PALE_BLUE, fs=6.8, color=BLUE)
    arrow(ax, (50.0, 56.6), (50.0, 54.4), color=SOFT, lw=1.0, ms=7)

    rect(ax, 3.0, 25.0, 74.0, 18.6, fc="none", ec=LINE, lw=0.9, zorder=1)
    label(ax, 5.0, 41.2, "几台虚拟机，每台上跑着若干容器", fs=6.4, color=GREY, ha="left")
    for i, x in enumerate((5.0, 27.0, 49.0)):
        box(ax, x, 27.0, 20.0, 12.4, fc="white", ec=LINE, lw=0.9, zorder=2)
        label(ax, x + 10.0, 37.2, "虚拟机 %d" % (i + 1), fs=6.2, color=GREY)
        for j, dx in enumerate((2.0, 10.0)):
            box(ax, x + dx, 29.0, 7.0, 5.4, "容器", fc=PALE_WARN, ec=WARN, lw=0.7,
                fs=5.6, color=WARN, radius=0.3, zorder=3)
    arrow(ax, (50.0, 47.2), (50.0, 44.2), color=SOFT, lw=1.0, ms=7)

    box(ax, 78.0, 30.0, 20.0, 12.0, "无服务器\n突发与定时任务", fc=PALE, fs=6.2)
    arrow(ax, (78.0, 50.8), (88.0, 42.6), color=SOFT, lw=0.9, ms=7, ls=(0, (3, 2)))

    box(ax, 4.0, 9.0, 34.0, 8.0, "托管数据库", fc=PALE_2, fs=6.8)
    box(ax, 42.0, 9.0, 34.0, 8.0, "对象存储与消息队列", fc=PALE_2, fs=6.8)
    arrow(ax, (21.0, 24.6), (21.0, 17.4), color=SOFT, lw=0.9, ms=7)
    arrow(ax, (59.0, 24.6), (59.0, 17.4), color=SOFT, lw=0.9, ms=7)

    label(ax, 50.0, 3.6, "计算换得快的部分用容器，需要隔离的部分留在虚拟机里",
          fs=6.4, color=GREY)
    return save(fig, "11", "combined.png")


if __name__ == "__main__":
    tradeoff()
    combined()
