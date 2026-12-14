# -*- coding: utf-8 -*-
"""第十一章插图：虚拟机监控器的位置、三种堆叠方式、弹性扩容。"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def hypervisor():
    fig, ax = setup(5.3, 3.2)
    vms = [("客户系统 A", 4.0), ("客户系统 B", 36.0), ("客户系统 C", 68.0)]
    for name, x in vms:
        box(ax, x, 26.0, 28.0, 26.0, fc="white", ec=LINE)
        label(ax, x + 14.0, 47.6, name, fs=7.6, color=INK, weight="bold")
        box(ax, x + 3.0, 38.0, 22.0, 6.6, fc=PALE_BLUE, ec=LINE,
            text="应用", fs=6.6, color=BLUE)
        box(ax, x + 3.0, 29.6, 22.0, 6.6, fc=PALE, ec=LINE,
            text="内核与驱动", fs=6.6, color=SOFT)

    box(ax, 4.0, 15.0, 92.0, 8.0, fc=PALE_WARN, ec=WARN, lw=0.9,
        text="虚拟机监控器　伪造硬件　分配资源　隔离故障", fs=7.2, color=WARN)
    box(ax, 4.0, 3.0, 92.0, 8.0, fc="#e4e8ea", ec=LINE,
        text="处理器　内存　硬盘　网卡", fs=7.2, color=SOFT)

    for x in (18.0, 50.0, 82.0):
        arrow(ax, (x, 26.0), (x, 23.4), color=ACCENT_2, lw=0.9, ms=7)
    arrow(ax, (50.0, 14.6), (50.0, 11.4), color=ACCENT_2, lw=0.9, ms=7,
          style="<|-|>")
    label(ax, 51.6, 12.6, "真实硬件只被它碰", fs=6.0, color=ACCENT_2, ha="left")
    return save(fig, "11", "hypervisor.png")


def vm_container():
    fig, ax = setup(5.3, 3.3)
    label(ax, 16.0, 57.0, "物理机", fs=8.0, color=INK, weight="bold")
    label(ax, 49.0, 57.0, "虚拟机", fs=8.0, color=INK, weight="bold")
    label(ax, 82.0, 57.0, "容器", fs=8.0, color=INK, weight="bold")

    box(ax, 2.0, 4.0, 28.0, 8.0, fc="#e4e8ea", ec=LINE, text="硬件", fs=6.8,
        color=SOFT)
    box(ax, 2.0, 14.0, 28.0, 8.0, fc=PALE, ec=LINE, text="系统内核", fs=6.8,
        color=SOFT)
    box(ax, 2.0, 24.0, 28.0, 18.0, fc=PALE_BLUE, ec=LINE, text="应用", fs=6.8,
        color=BLUE)

    box(ax, 35.0, 4.0, 28.0, 8.0, fc="#e4e8ea", ec=LINE, text="硬件", fs=6.8,
        color=SOFT)
    box(ax, 35.0, 14.0, 28.0, 8.0, fc=PALE, ec=LINE, text="宿主系统", fs=6.8,
        color=SOFT)
    box(ax, 35.0, 24.0, 28.0, 7.0, fc=PALE_WARN, ec=WARN, lw=0.9,
        text="虚拟机监控器", fs=6.4, color=WARN)
    for x in (36.0, 49.5):
        box(ax, x, 38.2, 12.5, 4.4, fc=PALE_BLUE, ec=LINE, text="应用", fs=6.0,
            color=BLUE)
        box(ax, x, 33.0, 12.5, 4.4, fc="white", ec=LINE, text="内核", fs=6.0,
            color=SOFT)

    box(ax, 68.0, 4.0, 28.0, 8.0, fc="#e4e8ea", ec=LINE, text="硬件", fs=6.8,
        color=SOFT)
    box(ax, 68.0, 14.0, 28.0, 8.0, fc=PALE, ec=LINE, text="宿主内核", fs=6.8,
        color=SOFT)
    for i in range(3):
        box(ax, 69.0 + i * 8.8, 24.0, 8.0, 16.0, fc=PALE_BLUE, ec=LINE,
            text="应用", fs=5.8, color=BLUE)

    label(ax, 49.0, 50.0, "每台各带一个内核", fs=6.2, color=GREY)
    label(ax, 82.0, 43.0, "共用一个内核", fs=6.2, color=GREY)
    label(ax, 50.0, 1.0, "启动时间、镜像体积、隔离强度三者的取舍", fs=6.4,
          color=GREY)
    return save(fig, "11", "vm_container.png")


def elastic():
    fig, ax = setup(5.3, 3.3)
    w = 78.0
    x0 = 14.0
    label(ax, 7.0, 44.0, "访问量", fs=6.8, color=GREY, rotation=90)
    label(ax, 7.0, 22.0, "实例数", fs=6.8, color=GREY, rotation=90)

    base, amp = 33.0, 17.0
    load = []
    n = 160
    for i in range(n):
        t = i / (n - 1)
        v = 0.30 + 0.52 * math.exp(-((t - 0.40) ** 2) / 0.012)             + 0.62 * math.exp(-((t - 0.62) ** 2) / 0.004)             + 0.20 * math.exp(-((t - 0.85) ** 2) / 0.010)
        v = min(v, 1.0)
        load.append((x0 + t * w, base + v * amp))

    ax.plot([p[0] for p in load], [p[1] for p in load], color=ACCENT, lw=1.3)
    ax.plot([x0, x0 + w], [base, base], color=LINE, lw=0.7)

    steps = [(0.0, 1), (0.22, 2), (0.36, 3), (0.56, 4), (0.62, 4), (0.70, 3),
             (0.80, 2), (0.92, 1)]

    def px(t):
        return x0 + t * w

    def py(k):
        return 14.0 + (k - 1) * 6.0

    for k in (1, 2, 3, 4):
        label(ax, 11.4, py(k), str(k), fs=6.0, color=GREY, ha="right")

    for i, (t, k) in enumerate(steps):
        t2 = steps[i + 1][0] if i + 1 < len(steps) else 1.0
        if i:
            ax.plot([px(t), px(t)], [py(steps[i - 1][1]), py(k)], color=WARN,
                    lw=1.2)
        ax.plot([px(t), px(t2)], [py(k), py(k)], color=WARN, lw=1.6)
    ax.plot([x0, x0 + w], [10.6, 10.6], color=LINE, lw=0.7)

    label(ax, px(0.62), 54.0, "峰值", fs=6.4, color=ACCENT)
    arrow(ax, (px(0.62), 52.4), (px(0.62), 49.6), color=ACCENT, lw=0.8, ms=6)
    label(ax, x0, 6.4, "时间", fs=6.2, color=GREY, ha="left")
    return save(fig, "11", "elastic.png")


if __name__ == "__main__":
    hypervisor()
    vm_container()
    elastic()
