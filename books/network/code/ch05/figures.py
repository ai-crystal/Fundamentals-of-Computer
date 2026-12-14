# -*- coding: utf-8 -*-
"""第五章插图：地址的两段含义、NAT 改写、路由表与最长前缀匹配。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def address():
    fig, ax = setup(5.3, 2.6)

    x0, w, h, y = 9.0, 2.5, 7.0, 32.0
    for i in range(32):
        fc = PALE_BLUE if i < 24 else PALE_WARN
        rect(ax, x0 + i * w, y, w, h, fc=fc, ec="white", lw=0.5, zorder=2)
    ax.add_patch(__import__("matplotlib").patches.Rectangle(
        (x0, y), 80.0, h, facecolor="none", edgecolor=LINE, lw=0.9, zorder=3))

    label(ax, x0 + 12 * w, 43.5, "网络号 24 位", fs=7.6, color=ACCENT)
    label(ax, x0 + 28 * w, 43.5, "主机号 8 位", fs=7.6, color=WARN)

    octets = ["192", "168", "1", "23"]
    for i, txt in enumerate(octets):
        label(ax, x0 + (i * 8 + 4) * w, 27.0, txt, fs=9.2, color=INK)
    for i in range(3):
        label(ax, x0 + (i * 8 + 8) * w + 0.2, 26.0, ".", fs=9.2, color=GREY)

    label(ax, 49.0, 16.0, "前 24 位相同，就属于同一个网络", fs=6.8, color=SOFT)
    label(ax, 49.0, 9.0, "后 8 位的全 0 与全 1 不作主机，可用 254 个", fs=6.6, color=GREY)
    return save(fig, "05", "address.png")


def nat():
    fig, ax = setup(5.3, 3.2)

    box(ax, 34.0, 48.0, 32.0, 10.0, fc=PALE_2, ec=LINE)
    label(ax, 50.0, 54.6, "家庭电脑", fs=7.6, color=INK)
    label(ax, 50.0, 50.6, "192.168.1.23:5000", fs=6.4, color=SOFT)

    box(ax, 24.0, 26.0, 52.0, 16.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 50.0, 39.5, "NAT 路由器", fs=7.4, color=INK)
    label(ax, 28.0, 34.6, "内　192.168.1.23:5000", fs=6.4, color=SOFT, ha="left")
    label(ax, 28.0, 29.6, "外　203.0.113.7:61001", fs=6.4, color=SOFT, ha="left")

    box(ax, 34.0, 6.0, 32.0, 10.0, fc=PALE_2, ec=LINE)
    label(ax, 50.0, 12.6, "服务器", fs=7.6, color=INK)
    label(ax, 50.0, 8.6, "93.184.216.34:80", fs=6.4, color=SOFT)

    arrow(ax, (50.0, 48.0), (50.0, 42.0), color=ACCENT, lw=1.2, ms=7)
    arrow(ax, (50.0, 26.0), (50.0, 16.0), color=ACCENT, lw=1.2, ms=7)

    label(ax, 52.0, 45.0, "源地址与端口被改写", fs=6.6, color=SOFT, ha="left")
    label(ax, 52.0, 21.0, "外面只看得见公网地址", fs=6.6, color=SOFT, ha="left")
    return save(fig, "05", "nat.png")


def routing():
    fig, ax = setup(5.3, 3.2)

    box(ax, 2.0, 32.0, 20.0, 12.0, fc=PALE_2, ec=LINE)
    label(ax, 12.0, 40.6, "主机", fs=7.6, color=INK)
    label(ax, 12.0, 36.0, "10.20.3.50", fs=6.4, color=SOFT)

    box(ax, 34.0, 30.0, 18.0, 12.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 43.0, 38.6, "默认网关", fs=7.0, color=INK)
    label(ax, 43.0, 34.0, "10.20.3.1", fs=6.4, color=SOFT)

    dests = [(74.0, 46.0, "10.20.3.80", "同网段，直接发送"),
             (74.0, 30.0, "10.20.9.5", "经网关转发"),
             (74.0, 12.0, "93.184.216.34", "仍然经网关")]
    for x, y, addr, note in dests:
        box(ax, x, y, 24.0, 10.0, fc=PALE_2, ec=LINE)
        label(ax, x + 12.0, y + 5.0, addr, fs=6.6, color=INK)
        label(ax, x + 12.0, y - 3.0, note, fs=6.2, color=GREY)

    arrow(ax, (22.0, 43.0), (74.0, 51.0), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (22.0, 36.0), (34.0, 36.0), color=ACCENT, lw=1.2, ms=7)
    arrow(ax, (52.0, 36.0), (74.0, 35.0), color=ACCENT, lw=1.0, ms=7)
    arrow(ax, (52.0, 32.0), (74.0, 18.0), color=ACCENT, lw=1.0, ms=7)

    cols = [(2.0, "目的网络"), (26.0, "下一跳"), (44.0, "接口")]
    for x, txt in cols:
        label(ax, x, 24.0, txt, fs=6.4, color=SOFT, ha="left")
    rows = [("10.20.3.0/24", "直连", "eth0"),
            ("10.20.0.0/16", "10.20.3.1", "eth0"),
            ("0.0.0.0/0", "10.20.3.1", "eth0")]
    for i, (net, nh, itf) in enumerate(rows):
        y = 19.0 - i * 5.0
        label(ax, 2.0, y, net, fs=6.4, color=INK, ha="left")
        label(ax, 26.0, y, nh, fs=6.4, color=INK, ha="left")
        label(ax, 44.0, y, itf, fs=6.4, color=INK, ha="left")
    label(ax, 2.0, 3.4, "前两条都能匹配同一个目的地址时，取前缀更长的那条", fs=6.2, color=GREY, ha="left")
    return save(fig, "05", "routing.png")


if __name__ == "__main__":
    address()
    nat()
    routing()
