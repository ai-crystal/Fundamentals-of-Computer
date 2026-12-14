# -*- coding: utf-8 -*-
"""第一章插图：服务器利用率、同机部署的冲突、一台切成三台。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def utilization():
    fig, ax = setup(5.3, 2.95)
    x0, x1 = 9.0, 94.0
    y0, y1 = 12.0, 42.0
    ax.set_ylim(6.0, 49.0)

    def mx(hour):
        return x0 + hour / 24.0 * (x1 - x0)

    def my(pct):
        return y0 + pct / 100.0 * (y1 - y0)

    for pct, txt in ((25, "25%"), (50, "50%"), (75, "75%")):
        ax.plot([x0, x1], [my(pct), my(pct)], color="#e2e2dd", lw=0.7, zorder=1)
        label(ax, x0 - 1.4, my(pct), txt, fs=6.2, color=GREY, ha="right")

    data = [(0, 8), (2, 6), (4, 5), (6, 8), (7, 14), (8, 23), (9, 34),
            (10, 43), (11, 48), (12, 44), (13, 37), (14, 45), (15, 57),
            (16, 66), (17, 61), (18, 47), (19, 35), (20, 27), (21, 21),
            (22, 15), (23, 11), (24, 8)]
    xs = [mx(h) for h, _ in data]
    ys = [my(p) for _, p in data]
    ax.fill_between(xs, [y0] * len(xs), ys, color=PALE_BLUE, zorder=1)
    ax.plot(xs, ys, color=ACCENT, lw=1.5, zorder=4)

    ax.plot([x0, x1], [y1, y1], color=WARN, lw=1.2, ls=(0, (4, 2)), zorder=3)
    label(ax, x1 - 0.5, y1 + 2.6, "买来的容量", fs=7.0, color=WARN, ha="right")

    ax.plot([x0, x1], [y0, y0], color="#9aa7b4", lw=1.0, zorder=3)
    ax.plot([x0, x0], [y0, y1 + 4.2], color="#9aa7b4", lw=1.0, zorder=3)

    for hour, txt in ((0, "0:00"), (6, "6:00"), (12, "12:00"), (18, "18:00"), (24, "24:00")):
        ax.plot([mx(hour), mx(hour)], [y0 - 0.9, y0], color="#9aa7b4", lw=0.9)
        label(ax, mx(hour), y0 - 3.8, txt, fs=6.4, color=GREY)

    label(ax, mx(16), my(74), "白天的高峰", fs=7.2, color=ACCENT)
    label(ax, mx(5.2), my(17), "夜里几乎空转", fs=7.2, color=GREY)
    return save(fig, "01", "utilization.png")


def conflicts():
    fig, ax = setup(5.3, 3.05)
    cols = [(2.0, 12.0), (15.5, 25.0), (41.5, 25.0), (66.5, 29.5)]
    heads = ["", "应用 A", "应用 B", "冲突在哪"]
    rows = [
        ("运行时", "Python 2.7", "Python 3.11", "要装两套解释器", False),
        ("依赖库", "旧版 numpy", "新版 numpy", "同名库冲突", True),
        ("监听端口", "8080", "8080", "抢同一端口", True),
        ("配置文件", "/etc/svc/a.conf", "/etc/svc/a.conf", "写同一文件", True),
        ("系统库", "旧版 openssl", "新版 openssl", "版本换不了", True),
    ]

    top = 50.0
    row_h = 7.2
    for (cx, cw), htxt in zip(cols, heads):
        if htxt:
            label(ax, cx + cw / 2, top + row_h / 2 - 0.4, htxt, fs=7.6, color=INK,
                  weight="bold")
    ax.plot([2.0, 96.0], [top, top], color=LINE, lw=1.0)

    y = top - row_h
    for name, a, b, note, bad in rows:
        if bad:
            rect(ax, 1.2, y - 0.4, 95.0, row_h - 0.9, fc=PALE_WARN, zorder=0)
        label(ax, cols[0][0] + 1.4, y + row_h / 2, name, fs=7.2, color=INK, ha="left")
        label(ax, cols[1][0] + 1.2, y + row_h / 2, a, fs=6.8, color=SOFT, ha="left")
        label(ax, cols[2][0] + 1.2, y + row_h / 2, b, fs=6.8, color=SOFT, ha="left")
        label(ax, cols[3][0] + 1.2, y + row_h / 2, note, fs=6.6,
              color=WARN if bad else GREY, ha="left")
        ax.plot([2.0, 96.0], [y, y], color="#e6e6e1", lw=0.7)
        y -= row_h

    ax.plot([2.0, 96.0], [y, y], color=LINE, lw=1.0)
    label(ax, 2.0, y - 4.2, "两个程序要的东西互相排斥，装在一起只能靠人记住这些规矩",
          fs=6.8, color=GREY, ha="left")
    return save(fig, "01", "conflicts.png")


def split():
    fig, ax = setup(5.3, 3.0)
    ax.set_ylim(0, 47.0)
    # 左：一台机器一个系统
    box(ax, 4.0, 20.0, 38.0, 9.0, fc=PALE_2, ec=LINE)
    label(ax, 23.0, 24.5, "应用 A　应用 B　应用 C", fs=7.4, color=SOFT)
    box(ax, 4.0, 9.0, 38.0, 9.0, fc=PALE, ec=LINE)
    label(ax, 23.0, 13.5, "一个操作系统", fs=7.6, color=INK)
    box(ax, 4.0, 1.5, 38.0, 5.4, fc="#e4e8ea", ec=LINE)
    label(ax, 23.0, 4.2, "CPU　内存　磁盘　网卡", fs=7.0, color=SOFT)
    label(ax, 23.0, 34.0, "一台机器", fs=7.6, color=GREY)

    arrow(ax, (44.5, 17.0), (55.0, 17.0), color=ACCENT_2, lw=1.2, ms=9)
    label(ax, 49.7, 21.5, "切开", fs=7.0, color=ACCENT_2)

    # 右：三层结构
    box(ax, 56.0, 1.5, 42.0, 5.4, fc="#e4e8ea", ec=LINE)
    label(ax, 77.0, 4.2, "同一批物理资源", fs=7.0, color=SOFT)
    box(ax, 56.0, 8.4, 42.0, 6.2, fc=PALE_WARN, ec=LINE)
    label(ax, 77.0, 11.5, "Hypervisor", fs=7.6, color=WARN)

    vms = [(56.0, "A"), (68.4, "B"), (80.8, "C")]
    for x, tag in vms:
        box(ax, x, 17.2, 11.4, 20.0, fc="white", ec=ACCENT_2, lw=1.0)
        box(ax, x + 1.2, 27.0, 9.0, 6.4, fc=PALE_BLUE, ec="none")
        label(ax, x + 5.7, 30.2, "系统 " + tag, fs=6.6, color=ACCENT)
        box(ax, x + 1.2, 19.4, 9.0, 5.8, fc=PALE_2, ec="none")
        label(ax, x + 5.7, 22.3, "应用 " + tag, fs=6.4, color=SOFT)
    return save(fig, "01", "split.png")


if __name__ == "__main__":
    utilization()
    conflicts()
    split()
