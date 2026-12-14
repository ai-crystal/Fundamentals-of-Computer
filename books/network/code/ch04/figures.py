# -*- coding: utf-8 -*-
"""第四章插图：交换机学习转发表、冲突域与广播域、ARP 请求与应答。"""

import sys
from pathlib import Path

from matplotlib.patches import Ellipse, FancyBboxPatch, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def learning():
    fig, ax = setup(5.3, 3.4)

    box(ax, 2.0, 44.0, 16.0, 8.0, fc=PALE_2, ec=LINE)
    label(ax, 10.0, 48.0, "A", fs=8.6, color=INK)
    box(ax, 2.0, 28.0, 16.0, 8.0, fc=PALE_2, ec=LINE)
    label(ax, 10.0, 32.0, "B", fs=8.6, color=INK)
    box(ax, 2.0, 12.0, 16.0, 8.0, fc=PALE_2, ec=LINE)
    label(ax, 10.0, 16.0, "C", fs=8.6, color=INK)

    box(ax, 30.0, 8.0, 24.0, 46.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 42.0, 43.5, "交换机", fs=8.6, color=INK)

    for y, num in ((48.0, "1"), (32.0, "2"), (16.0, "3")):
        label(ax, 33.0, y, num, fs=7.2, color=GREY)

    arrow(ax, (18.0, 48.0), (30.0, 48.0), color=ACCENT, lw=1.2, ms=7)
    arrow(ax, (30.0, 32.0), (18.0, 32.0), color=ACCENT_2, lw=1.0, ms=7, ls=(0, (3, 2)))
    arrow(ax, (30.0, 16.0), (18.0, 16.0), color=ACCENT_2, lw=1.0, ms=7, ls=(0, (3, 2)))

    label(ax, 24.0, 51.2, "源 A 进来", fs=6.6, color=ACCENT)
    label(ax, 24.0, 34.6, "泛洪", fs=6.6, color=ACCENT_2)
    label(ax, 24.0, 18.6, "泛洪", fs=6.6, color=ACCENT_2)

    # 右侧转发表
    label(ax, 78.0, 55.4, "转发表", fs=8.0, color=SOFT)
    rect(ax, 60.0, 44.0, 36.0, 7.0, fc=PALE, ec="none")
    ax.add_patch(Rectangle((60.0, 30.0), 36.0, 21.0, facecolor="none",
                           edgecolor=LINE, lw=0.9, zorder=2))
    ax.plot([60.0, 96.0], [44.0, 44.0], color=LINE, lw=0.9)
    ax.plot([60.0, 96.0], [37.0, 37.0], color=LINE, lw=0.9)
    ax.plot([72.0, 72.0], [30.0, 51.0], color=LINE, lw=0.9)
    ax.plot([86.0, 86.0], [30.0, 51.0], color=LINE, lw=0.9)

    label(ax, 66.0, 47.5, "地址", fs=7.0, color=SOFT)
    label(ax, 79.0, 47.5, "端口", fs=7.0, color=SOFT)
    label(ax, 91.0, 47.5, "老化", fs=7.0, color=SOFT)
    label(ax, 66.0, 40.5, "A", fs=7.4, color=INK)
    label(ax, 79.0, 40.5, "1", fs=7.4, color=INK)
    label(ax, 91.0, 40.5, "300 秒", fs=6.8, color=GREY)
    label(ax, 66.0, 33.5, "C", fs=7.4, color=INK)
    label(ax, 79.0, 33.5, "3", fs=7.4, color=INK)
    label(ax, 91.0, 33.5, "300 秒", fs=6.8, color=GREY)

    label(ax, 2.0, 3.5, "先记源地址与入端口，再查目的地址，查不到就向其他端口各发一份",
          fs=6.6, color=GREY, ha="left")
    return save(fig, "04", "learning.png")


def domains():
    fig, ax = setup(5.3, 3.2)

    def dash_box(x, y, w, h, color):
        ax.add_patch(FancyBboxPatch((x, y), w, h,
                                    boxstyle="round,pad=0,rounding_size=2.5",
                                    facecolor="none", edgecolor=color,
                                    linewidth=0.9, linestyle=(0, (4, 3)),
                                    zorder=2))

    rows = [(50.0, "集线器"), (32.0, "交换机"), (14.0, "路由器")]
    for y, name in rows:
        label(ax, 2.0, y, name, fs=8.2, color=INK, ha="left")

    for x in (24.0, 40.0, 56.0, 72.0):
        box(ax, x, 47.0, 9.0, 6.0, fc=PALE_2, ec=LINE)
    ax.plot([24.0, 81.0], [50.0, 50.0], color=LINE, lw=0.9, zorder=1)
    dash_box(22.0, 44.0, 70.0, 12.0, ACCENT)
    label(ax, 57.0, 41.0, "所有端口连成一段，一个冲突域，一个广播域", fs=6.6, color=SOFT)

    for x in (24.0, 40.0, 56.0, 72.0):
        box(ax, x, 29.0, 9.0, 6.0, fc=PALE_2, ec=LINE)
    ax.plot([24.0, 81.0], [32.0, 32.0], color=LINE, lw=0.9, zorder=1)
    for x in (36.5, 52.5, 68.5):
        ax.plot([x, x], [28.4, 35.6], color=GREY, lw=0.8, ls=(0, (1, 2)))
    dash_box(22.0, 26.0, 70.0, 12.0, ACCENT)
    label(ax, 57.0, 23.0, "每两个口之间各自成段，冲突不跨端口，广播仍然穿透", fs=6.6, color=SOFT)

    for x in (24.0, 40.0, 66.0, 82.0):
        box(ax, x, 11.0, 9.0, 6.0, fc=PALE_2, ec=LINE)
    ax.plot([24.0, 52.0], [14.0, 14.0], color=LINE, lw=0.9, zorder=1)
    ax.plot([62.0, 91.0], [14.0, 14.0], color=LINE, lw=0.9, zorder=1)
    box(ax, 52.0, 9.0, 10.0, 10.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 57.0, 14.0, "路由器", fs=6.6, color=INK)
    dash_box(22.0, 8.0, 28.0, 12.0, ACCENT_2)
    dash_box(64.0, 8.0, 28.0, 12.0, ACCENT_2)
    label(ax, 57.0, 4.6, "两侧各是一个广播域，广播帧不会转发过去", fs=6.6, color=SOFT)
    return save(fig, "04", "domains.png")


def arp():
    fig, ax = setup(5.3, 3.1)

    box(ax, 2.0, 22.0, 20.0, 12.0, fc=PALE_2, ec=LINE)

    label(ax, 12.0, 30.6, "A", fs=8.4, color=INK)
    label(ax, 12.0, 26.0, "192.168.1.10", fs=6.6, color=SOFT)

    box(ax, 36.0, 22.0, 20.0, 12.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 46.0, 28.0, "交换机", fs=7.8, color=INK)

    box(ax, 76.0, 42.0, 22.0, 12.0, fc=PALE_2, ec=LINE)
    label(ax, 87.0, 50.6, "B", fs=8.4, color=INK)
    label(ax, 87.0, 46.0, "192.168.1.20", fs=6.6, color=SOFT)

    box(ax, 76.0, 2.0, 22.0, 12.0, fc=PALE_2, ec=LINE)
    label(ax, 87.0, 10.6, "C", fs=8.4, color=INK)
    label(ax, 87.0, 6.0, "192.168.1.30", fs=6.6, color=SOFT)

    arrow(ax, (22.0, 28.0), (36.0, 28.0), color=ACCENT, lw=1.2, ms=7)
    arrow(ax, (56.0, 32.0), (76.0, 46.0), color=ACCENT, lw=1.1, ms=7)
    arrow(ax, (56.0, 24.0), (76.0, 10.0), color=ACCENT, lw=1.1, ms=7)
    arrow(ax, (76.0, 44.0), (56.0, 31.0), color=WARN, lw=1.1, ms=7, ls=(0, (3, 2)))

    label(ax, 29.0, 24.8, "① 广播请求", fs=6.6, color=ACCENT)
    label(ax, 78.0, 37.0, "② 单播应答", fs=6.6, color=WARN, ha="left")

    label(ax, 2.0, 15.0, "请求发给所有人，只有 IP 对得上的那一台会回话", fs=6.6, color=GREY, ha="left")
    return save(fig, "04", "arp.png")


if __name__ == "__main__":
    learning()
    domains()
    arp()
