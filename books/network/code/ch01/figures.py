# -*- coding: utf-8 -*-
"""第一章插图：两台机器直连、以太网帧字段、集线器与交换机。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def two_nodes():
    fig, ax = setup(5.3, 2.7)

    box(ax, 4.0, 32.0, 24.0, 16.0, fc=PALE_2, ec=LINE, lw=0.9)
    label(ax, 16.0, 40.0, "电脑 A", fs=9.0, color=INK)
    label(ax, 16.0, 35.0, "内存里的字节", fs=6.6, color=GREY)

    box(ax, 72.0, 32.0, 24.0, 16.0, fc=PALE_2, ec=LINE, lw=0.9)
    label(ax, 84.0, 40.0, "电脑 B", fs=9.0, color=INK)
    label(ax, 84.0, 35.0, "内存里的字节", fs=6.6, color=GREY)

    box(ax, 29.0, 33.0, 12.0, 13.0, fc=PALE_BLUE, ec=ACCENT_2, lw=1.0)
    label(ax, 35.0, 39.5, "网卡", fs=8.2, color=INK)
    box(ax, 59.0, 33.0, 12.0, 13.0, fc=PALE_BLUE, ec=ACCENT_2, lw=1.0)
    label(ax, 65.0, 39.5, "网卡", fs=8.2, color=INK)

    ax.plot([41.0, 59.0], [44.5, 44.5], color=INK, lw=1.0, zorder=2)
    ax.plot([41.0, 59.0], [40.5, 40.5], color=INK, lw=1.0, zorder=2)
    arrow(ax, (43.0, 44.5), (57.0, 44.5), color=ACCENT, lw=1.0, ms=7)
    arrow(ax, (57.0, 40.5), (43.0, 40.5), color=ACCENT_2, lw=1.0, ms=7)

    label(ax, 50.0, 47.4, "双绞线", fs=7.2, color=INK)
    label(ax, 50.0, 37.4, "一对发，一对收", fs=6.8, color=GREY)
    label(ax, 50.0, 29.8, "线上跑的是电平，不是字节", fs=6.8, color=SOFT)

    label(ax, 35.0, 26.0, "字节换成比特", fs=6.8, color=SOFT)
    label(ax, 65.0, 26.0, "比特还原成字节", fs=6.8, color=SOFT)

    label(ax, 50.0, 18.6, "发之前加一串前导码，让对方先把时钟对上",
          fs=6.8, color=GREY)
    label(ax, 50.0, 12.6, "校验不过的帧被整帧丢掉，上层收不到任何提示",
          fs=6.8, color=GREY)
    return save(fig, "01", "two-nodes.png")


def frame():
    fig, ax = setup(5.3, 2.4)

    fields = [
        (3.0, 15.0, "目的地址", "6 字节", PALE_BLUE),
        (18.0, 15.0, "源地址", "6 字节", PALE_BLUE),
        (33.0, 10.0, "类型", "2 字节", PALE_WARN),
        (43.0, 40.0, "数据", "46–1500 字节", PALE),
        (83.0, 14.0, "校验", "4 字节", PALE_WARN),
    ]
    for x, w, name, size, fc in fields:
        box(ax, x, 20.0, w - 0.8, 9.0, fc=fc, ec=LINE, radius=0.4)
        label(ax, x + (w - 0.8) / 2, 24.5, name, fs=7.6, color=INK)
        label(ax, x + (w - 0.8) / 2, 15.6, size, fs=6.6, color=GREY)

    label(ax, 27.5, 33.2, "帧头，标明给谁、从谁来、装的是什么", fs=6.8, color=SOFT)
    label(ax, 63.0, 33.2, "上层交下来的数据", fs=6.8, color=SOFT)
    label(ax, 90.0, 33.2, "帧尾", fs=6.8, color=SOFT)

    label(ax, 6.0, 6.5, "最短 64 字节，不足的补零", fs=6.8, color=GREY, ha="left")
    label(ax, 99.0, 6.5, "最长 1518 字节", fs=6.8, color=GREY, ha="right")
    return save(fig, "01", "frame.png")


def hub_switch():
    fig, ax = setup(5.3, 3.4)

    # 左：集线器
    label(ax, 24.0, 60.0, "集线器", fs=9.0, color=INK, weight="bold")
    box(ax, 13.0, 46.0, 22.0, 9.0, fc=PALE_WARN, ec=ACCENT, lw=1.0)
    label(ax, 24.0, 50.5, "所有端口连通", fs=7.0, color=INK)

    pcs = [(2.0, "A"), (18.0, "B"), (34.0, "C")]
    for x, name in pcs:
        box(ax, x, 10.0, 12.0, 8.0, fc=PALE_2, ec=LINE)
        label(ax, x + 6.0, 14.0, name, fs=8.2, color=INK)
    for x, name in pcs:
        arrow(ax, (24.0, 46.0), (x + 6.0, 18.0), color=ACCENT, lw=0.9, ms=6, rad=0.0)
    label(ax, 24.0, 4.0, "收到就转发给所有端口", fs=6.8, color=SOFT)
    label(ax, 24.0, 0.6, "同一时刻只有一台能发", fs=6.6, color=GREY)

    ax.plot([49.5, 49.5], [6.0, 62.0], color=LINE, lw=0.7, ls=(0, (3, 3)))

    # 右：交换机
    label(ax, 75.0, 60.0, "交换机", fs=9.0, color=INK, weight="bold")
    box(ax, 64.0, 46.0, 22.0, 9.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 75.0, 50.5, "记住地址与端口", fs=7.0, color=INK)

    pcs2 = [(53.0, "A"), (69.0, "B"), (85.0, "C")]
    for x, name in pcs2:
        box(ax, x, 10.0, 12.0, 8.0, fc=PALE_2, ec=LINE)
        label(ax, x + 6.0, 14.0, name, fs=8.2, color=INK)
    arrow(ax, (75.0, 46.0), (75.0, 18.0), color=ACCENT, lw=1.0, ms=7)
    for x, name in pcs2:
        if name == "B":
            continue
        ax.plot([75.0, x + 6.0], [46.0, 18.0], color=LINE, lw=0.7, ls=(0, (3, 2)))
    label(ax, 75.0, 4.0, "只把帧送给目的端口", fs=6.8, color=SOFT)
    label(ax, 75.0, 0.6, "每个端口独享带宽", fs=6.6, color=GREY)
    return save(fig, "01", "hub-switch.png")


if __name__ == "__main__":
    two_nodes()
    frame()
    hub_switch()
