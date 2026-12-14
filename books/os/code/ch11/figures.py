# -*- coding: utf-8 -*-
"""第十一章插图：五个系统的内核结构、三种兼容层。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def kernels():
    fig, ax = setup(5.3, 3.3)

    columns = [
        ("Linux", "桌面与应用", "系统库与 shell", "单内核\n驱动在核内"),
        ("Windows", "桌面与应用", "子系统 DLL", "混合\n执行体 + 驱动"),
        ("macOS", "桌面与应用", "系统框架", "混合\nMach + BSD"),
        ("Android", "应用", "运行时与系统服务", "Linux 内核\n+ HAL"),
        ("iOS", "应用", "框架与沙箱", "XNU\n同一内核"),
    ]

    w, step = 17.6, 19.7
    for i, (name, top, mid, core) in enumerate(columns):
        x = 1.4 + i * step
        label(ax, x + w / 2, 56.5, name, fs=7.2, color=INK, weight="bold")
        box(ax, x, 43.0, w, 9.0, top, fc=PALE_2, ec=LINE, fs=6.2, color=SOFT)
        box(ax, x, 31.0, w, 9.0, mid, fc=PALE_2, ec=LINE, fs=6.0, color=SOFT)
        box(ax, x, 17.0, w, 11.0, core, fc=PALE_BLUE, ec=LINE, fs=6.0,
            color=SOFT)
        box(ax, x, 6.0, w, 8.0, "硬件", fc="#eeeeea", ec=LINE, fs=6.2,
            color=SOFT)

    label(ax, 50.0, 2.0, "蓝色一层是内核。macOS 与 iOS 共用 XNU，Android 用的是 Linux，Windows 是 NT",
          fs=6.3, color=GREY)
    return save(fig, "11", "kernels.png")


def compat():
    fig, ax = setup(5.3, 3.2)

    panels = [
        ("WSL 第一版", "Linux 程序", "系统调用翻译", "Windows 内核"),
        ("Wine", "Windows 程序", "重写的库（接口替代）", "Linux 内核"),
        ("Rosetta 2", "x86 程序", "指令翻译 + 缓存", "新指令集的机器"),
    ]
    w = 28.0
    xs = [3.0, 36.0, 69.0]
    for (title, app, layer, base), x in zip(panels, xs):
        label(ax, x + w / 2, 55.0, title, fs=7.2, color=INK, weight="bold")
        box(ax, x, 42.0, w, 9.0, app, fc=PALE_2, ec=LINE, fs=6.6, color=INK)
        box(ax, x, 29.0, w, 10.0, layer, fc=PALE_WARN, ec=LINE, fs=6.4,
            color=SOFT)
        box(ax, x, 16.0, w, 9.0, base, fc=PALE_BLUE, ec=LINE, fs=6.4,
            color=SOFT)
        arrow(ax, (x + w / 2, 41.6), (x + w / 2, 39.4), color=ACCENT, lw=1.0,
              ms=7)
        arrow(ax, (x + w / 2, 28.6), (x + w / 2, 25.4), color=ACCENT, lw=1.0,
              ms=7)

    label(ax, 50.0, 8.0, "程序照旧发出请求，中间那一层负责把请求换成下家听得懂的形式",
          fs=6.4, color=GREY)
    return save(fig, "11", "compat.png")


if __name__ == "__main__":
    kernels()
    compat()
