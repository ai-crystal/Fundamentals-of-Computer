# -*- coding: utf-8 -*-
"""第六章插图：三次握手、四次挥手、拥塞窗口的变化。"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def handshake():
    fig, ax = setup(5.3, 3.3)

    box(ax, 10.0, 54.0, 28.0, 7.0, fc=PALE_2, ec=LINE)
    label(ax, 24.0, 57.5, "客户端", fs=8.2, color=INK)
    box(ax, 62.0, 54.0, 28.0, 7.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 76.0, 57.5, "服务器", fs=8.2, color=INK)

    for x in (24.0, 76.0):
        ax.plot([x, x], [54.0, 11.0], color=LINE, lw=0.8, ls=(0, (3, 3)), zorder=1)

    arrow(ax, (24.0, 48.0), (76.0, 48.0), color=ACCENT, lw=1.2)
    arrow(ax, (76.0, 36.0), (24.0, 36.0), color=ACCENT_2, lw=1.2)
    arrow(ax, (24.0, 24.0), (76.0, 24.0), color=ACCENT, lw=1.2)

    label(ax, 50.0, 51.4, "SYN　seq = x", fs=7.0, color=ACCENT)
    label(ax, 50.0, 39.4, "SYN-ACK　seq = y，ack = x+1", fs=7.0, color=ACCENT_2)
    label(ax, 50.0, 27.4, "ACK　ack = y+1", fs=7.0, color=ACCENT)

    label(ax, 26.0, 13.0, "已确认对方能收能发", fs=6.4, color=GREY, ha="left")
    label(ax, 74.0, 13.0, "已确认对方能收能发", fs=6.4, color=GREY, ha="right")
    label(ax, 50.0, 4.8, "序号各自随机，避免被猜到和伪造", fs=6.6, color=SOFT)
    return save(fig, "06", "handshake.png")


def teardown():
    fig, ax = setup(5.3, 3.4)

    box(ax, 8.0, 56.0, 30.0, 7.0, fc=PALE_2, ec=LINE)
    label(ax, 23.0, 59.5, "主动关闭方", fs=7.8, color=INK)
    box(ax, 62.0, 56.0, 30.0, 7.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 77.0, 59.5, "被动关闭方", fs=7.8, color=INK)

    for x in (23.0, 77.0):
        ax.plot([x, x], [56.0, 8.0], color=LINE, lw=0.8, ls=(0, (3, 3)), zorder=1)

    arrow(ax, (23.0, 49.0), (77.0, 49.0), color=ACCENT, lw=1.2)
    arrow(ax, (77.0, 41.0), (23.0, 41.0), color=ACCENT_2, lw=1.1)
    arrow(ax, (77.0, 33.0), (23.0, 33.0), color=ACCENT_2, lw=1.2)
    arrow(ax, (23.0, 25.0), (77.0, 25.0), color=ACCENT, lw=1.1)

    label(ax, 50.0, 52.0, "FIN　没有数据要发了", fs=6.8, color=ACCENT)
    label(ax, 50.0, 44.0, "ACK　确认收到", fs=6.8, color=ACCENT_2)
    label(ax, 50.0, 36.0, "FIN　这边也发完了", fs=6.8, color=ACCENT_2)
    label(ax, 50.0, 28.0, "ACK　确认收到", fs=6.8, color=ACCENT)

    ax.plot([23.0, 23.0], [25.0, 15.0], color=WARN, lw=1.6, zorder=4)
    label(ax, 27.0, 18.5, "TIME_WAIT", fs=6.8, color=WARN, ha="left")
    label(ax, 27.0, 15.0, "等两个最大报文段寿命", fs=6.2, color=GREY, ha="left")
    label(ax, 50.0, 4.0, "两个方向各关一次，所以需要四个报文", fs=6.6, color=SOFT)
    return save(fig, "06", "teardown.png")


def cwnd():
    fig, ax = setup(5.3, 3.0)

    ax.plot([14.0, 14.0], [8.0, 46.0], color=INK, lw=0.9)
    ax.plot([14.0, 94.0], [8.0, 8.0], color=INK, lw=0.9)

    x1 = np.linspace(14.0, 30.0, 200)
    y1 = 9.0 * np.exp(0.0687 * (x1 - 14.0))
    ax.plot(x1, y1, color=ACCENT, lw=1.4)
    ax.plot([30.0, 60.0], [27.0, 36.0], color=ACCENT, lw=1.4)
    ax.plot([60.0, 60.0], [36.0, 21.0], color=ACCENT, lw=1.2, ls=(0, (2, 1.6)))
    ax.plot([60.0, 76.0], [21.0, 27.0], color=ACCENT, lw=1.4)
    ax.plot([76.0, 76.0], [27.0, 16.0], color=ACCENT, lw=1.2, ls=(0, (2, 1.6)))
    ax.plot([76.0, 94.0], [16.0, 22.0], color=ACCENT, lw=1.4)

    ax.plot([14.0, 60.0], [27.0, 27.0], color=LINE, lw=0.8, ls=(0, (4, 3)))
    label(ax, 58.0, 25.4, "阈值", fs=6.4, color=GREY, ha="right")

    label(ax, 25.0, 43.0, "慢启动，每轮翻倍", fs=6.6, color=SOFT)
    label(ax, 47.0, 39.6, "拥塞避免，每轮加一点", fs=6.6, color=SOFT)
    label(ax, 62.0, 32.6, "丢包减半", fs=6.4, color=WARN, ha="left")

    label(ax, 54.0, 3.6, "时间", fs=7.0, color=INK)
    label(ax, 10.4, 27.0, "拥塞窗口", fs=7.0, color=INK, rotation=90)
    return save(fig, "06", "cwnd.png")


if __name__ == "__main__":
    handshake()
    teardown()
    cwnd()
