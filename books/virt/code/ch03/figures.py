# -*- coding: utf-8 -*-
"""第三章插图：二进制翻译、VT-x 的两种模式、vCPU 与物理核的对应。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def translation():
    fig, ax = setup(5.3, 3.0)
    ax.set_ylim(1, 50)
    steps = [
        (2.0, "取一块代码", "通常是一个基本块", PALE_2),
        (36.0, "逐条扫描", "找出敏感指令", PALE),
        (70.0, "替换后存起来", "按原地址索引", PALE_BLUE),
    ]
    for x, name, note, fc in steps:
        box(ax, x, 33.0, 28.0, 9.0, fc=fc, ec=LINE)
        label(ax, x + 14.0, 37.5, name, fs=7.6, color=INK)
        label(ax, x + 14.0, 29.4, note, fs=6.6, color=GREY)

    for x in (30.0, 64.0):
        arrow(ax, (x + 0.4, 37.5), (x + 5.6, 37.5), color=ACCENT_2, lw=1.1, ms=8)

    box(ax, 2.0, 13.0, 96.0, 9.0, fc="white", ec=ACCENT_2, lw=1.0)
    label(ax, 50.0, 19.0, "翻译缓存", fs=7.4, color=ACCENT)
    label(ax, 50.0, 15.6, "命中就直接跳到译好的版本，未命中才回到前面重新扫描",
          fs=6.6, color=SOFT)

    arrow(ax, (94.0, 32.6), (94.0, 22.6), color=ACCENT, lw=1.1, ms=8)
    arrow(ax, (6.0, 22.6), (6.0, 32.6), color=ACCENT_2, lw=1.0, ms=8,
          ls=(0, (4, 2)))

    label(ax, 2.0, 5.0, "只有敏感指令被换成调用，其余指令原样保留，直接交给处理器执行",
          fs=6.8, color=GREY, ha="left")
    return save(fig, "03", "translation.png")


def vt():
    fig, ax = setup(5.3, 3.05)
    ax.set_ylim(0.5, 50)
    box(ax, 4.0, 22.0, 92.0, 24.0, fc="white", ec=ACCENT_2, lw=1.0)
    label(ax, 50.0, 43.4, "非根模式", fs=7.6, color=ACCENT)
    box(ax, 8.0, 31.0, 84.0, 9.0, fc=PALE_BLUE, ec=LINE)
    label(ax, 50.0, 35.5, "客户机内核，运行在它自己的 0 环", fs=7.2, color=ACCENT)
    box(ax, 8.0, 24.0, 84.0, 5.6, fc=PALE_2, ec=LINE)
    label(ax, 50.0, 26.8, "客户机里的应用", fs=7.0, color=SOFT)

    box(ax, 4.0, 8.0, 92.0, 9.4, fc=PALE_WARN, ec=LINE)
    label(ax, 50.0, 12.7, "根模式，Hypervisor 在这里", fs=7.4, color=WARN)

    arrow(ax, (34.0, 21.6), (34.0, 17.8), color=WARN, lw=1.2, ms=8)
    label(ax, 32.6, 19.7, "VM exit", fs=7.0, color=WARN, ha="right")
    arrow(ax, (66.0, 17.8), (66.0, 21.6), color=ACCENT, lw=1.2, ms=8)
    label(ax, 67.4, 19.7, "VM entry", fs=7.0, color=ACCENT, ha="left")

    box(ax, 4.0, 1.6, 92.0, 4.6, fc="#e4e8ea", ec=LINE)
    label(ax, 50.0, 3.9, "物理硬件", fs=7.0, color=SOFT)
    return save(fig, "03", "vt.png")


def vcpu():
    fig, ax = setup(5.3, 2.95)
    ax.set_ylim(0, 42)
    x0, x1 = 14.0, 86.0
    rows = [(33.0, "核 0", [("虚 1", PALE_BLUE), ("虚 3", PALE_2), ("虚 1", PALE_BLUE),
                            ("虚 5", PALE), ("虚 1", PALE_BLUE)]),
            (23.5, "核 1", [("虚 2", PALE_2), ("虚 1", PALE_BLUE), ("虚 4", PALE),
                            ("虚 2", PALE_2), ("虚 6", PALE_WARN)]),
            (14.0, "核 2", [("虚 4", PALE), ("虚 2", PALE_2), ("虚 6", PALE_WARN),
                            ("虚 3", PALE_2), ("虚 5", PALE)]),
            (4.5, "核 3", [("虚 5", PALE), ("虚 6", PALE_WARN), ("虚 3", PALE_2),
                           ("虚 4", PALE), ("虚 2", PALE_2)])]
    seg = (x1 - x0) / 5.0
    for y, name, cells in rows:
        label(ax, 11.0, y + 3.2, name, fs=7.0, color=GREY, ha="right")
        for i, (vc, fc) in enumerate(cells):
            box(ax, x0 + i * seg, y, seg - 0.8, 6.4, fc=fc, ec=LINE, lw=0.8, radius=0.5)
            label(ax, x0 + i * seg + (seg - 0.8) / 2, y + 3.2, vc, fs=6.6, color=SOFT)

    ax.plot([x0, x1], [2.6, 2.6], color="#9aa7b4", lw=0.9)
    for i in range(6):
        px = x0 + i * seg
        ax.plot([px, px], [2.0, 2.6], color="#9aa7b4", lw=0.8)
        label(ax, px, 0.6, f"{i * 2}", fs=6.2, color=GREY)
    label(ax, x1 + 6.0, 0.6, "毫秒", fs=6.2, color=GREY, ha="left")
    return save(fig, "03", "vcpu.png")


if __name__ == "__main__":
    translation()
    vt()
    vcpu()
