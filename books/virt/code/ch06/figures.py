# -*- coding: utf-8 -*-
"""第六章插图：Xen 的结构、KVM 在 Linux 里的位置、产品的两条坐标。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def xen():
    fig, ax = setup(5.3, 3.0)
    ax.set_ylim(0, 49)
    box(ax, 2.0, 2.0, 96.0, 6.0, fc="#e4e8ea", ec=LINE)
    label(ax, 50.0, 5.0, "物理硬件", fs=7.0, color=SOFT)
    box(ax, 2.0, 10.0, 96.0, 6.4, fc=PALE_WARN, ec=LINE)
    label(ax, 50.0, 13.2, "Xen Hypervisor", fs=7.2, color=WARN)

    box(ax, 2.0, 19.0, 36.0, 16.0, fc=PALE_BLUE, ec=ACCENT_2, lw=1.0)
    label(ax, 20.0, 31.0, "Domain 0", fs=7.4, color=ACCENT)
    label(ax, 20.0, 26.4, "特权域，带真实驱动", fs=6.4, color=GREY)
    label(ax, 20.0, 22.8, "设备请求经它转发", fs=6.4, color=GREY)

    for x in (44.0, 62.0, 80.0):
        box(ax, x, 19.0, 16.0, 16.0, fc="white", ec=ACCENT_2, lw=1.0)
        label(ax, x + 8.0, 30.4, "客户机", fs=6.8, color=ACCENT)
        label(ax, x + 8.0, 26.0, "没有真实", fs=6.0, color=GREY)
        label(ax, x + 8.0, 23.4, "驱动", fs=6.0, color=GREY)

    arrow(ax, (38.4, 27.0), (43.6, 27.0), color=ACCENT_2, lw=1.0, ms=7,
          style="<|-|>")

    arrow(ax, (20.0, 18.6), (20.0, 16.6), color=WARN, lw=1.0, ms=7)
    arrow(ax, (70.0, 18.6), (70.0, 16.6), color=ACCENT, lw=1.0, ms=7)
    label(ax, 22.0, 44.6, "客户机通过 hypercall 请 Hypervisor 代劳", fs=6.4,
          color=GREY, ha="left")
    return save(fig, "06", "xen.png")


def kvm():
    fig, ax = setup(5.3, 3.0)
    ax.set_ylim(0, 49)
    box(ax, 2.0, 2.0, 96.0, 6.0, fc="#e4e8ea", ec=LINE)
    label(ax, 50.0, 5.0, "处理器与硬件虚拟化支持", fs=7.0, color=SOFT)

    box(ax, 2.0, 10.0, 96.0, 10.0, fc=PALE, ec=LINE)
    label(ax, 6.0, 16.4, "Linux 内核的调度、内存管理、驱动照旧干活", fs=6.8,
          color=INK, ha="left")
    box(ax, 62.0, 11.6, 34.0, 6.8, fc=PALE_WARN, ec=LINE, lw=1.0)
    label(ax, 79.0, 15.0, "KVM 模块", fs=7.0, color=WARN)

    box(ax, 2.0, 24.0, 40.0, 10.0, fc=PALE_2, ec=LINE)
    label(ax, 22.0, 30.6, "普通进程", fs=7.2, color=SOFT)
    label(ax, 22.0, 27.0, "和虚拟机并无不同", fs=6.2, color=GREY)
    box(ax, 56.0, 24.0, 42.0, 10.0, fc=PALE_BLUE, ec=ACCENT_2, lw=1.0)
    label(ax, 77.0, 30.6, "QEMU 进程", fs=7.2, color=ACCENT)
    label(ax, 77.0, 27.0, "设备模拟，每个 vCPU 一个线程", fs=6.2, color=GREY)

    arrow(ax, (77.0, 23.6), (77.0, 18.8), color=ACCENT, lw=1.1, ms=7)
    arrow(ax, (67.0, 18.8), (67.0, 23.6), color=ACCENT_2, lw=1.0, ms=7,
          ls=(0, (4, 2)))
    label(ax, 43.0, 39.0, "虚拟机就是一组普通进程，靠内核按时间片调度",
          fs=6.6, color=GREY, ha="left")
    return save(fig, "06", "kvm.png")


def market():
    fig, ax = setup(5.3, 3.1)
    ax.set_ylim(2, 54)
    ax.plot([50.0, 50.0], [8.0, 46.0], color="#c8c8c2", lw=1.0)
    ax.plot([8.0, 92.0], [27.0, 27.0], color="#c8c8c2", lw=1.0)
    label(ax, 6.0, 27.0, "免费", fs=6.8, color=GREY, ha="right")
    label(ax, 94.0, 27.0, "商业授权", fs=6.8, color=GREY, ha="left")
    label(ax, 50.0, 50.0, "直接装在硬件上", fs=7.0, color=GREY)
    label(ax, 50.0, 4.0, "寄生在宿主系统里", fs=7.0, color=GREY)

    pts = [(30.0, 33.0, "KVM", WARN, "right"),
           (24.0, 40.0, "Xen", WARN, "right"),
           (24.0, 14.0, "VirtualBox", ACCENT_2, "right"),
           (74.0, 14.0, "Workstation", ACCENT_2, "left"),
           (80.0, 40.0, "ESXi", WARN, "left"),
           (64.0, 31.0, "Hyper-V", SOFT, "left")]
    for x, y, name, color, ha in pts:
        ax.plot([x], [y], marker="o", markersize=4.5, color=color, zorder=5)
        dx = -1.8 if ha == "right" else 1.8
        label(ax, x + dx, y, name, fs=7.0, color=color, ha=ha)

    label(ax, 50.0, 46.0, "", fs=6.0)
    return save(fig, "06", "market.png")


if __name__ == "__main__":
    xen()
    kvm()
    market()
