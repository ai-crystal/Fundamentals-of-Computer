# -*- coding: utf-8 -*-
"""第三章插图：双绞线抵消干扰、三种调制方式、衰减随频率上升。"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def twist():
    fig, ax = setup(5.3, 2.5)

    t = np.linspace(0.0, 1.0, 800)
    x = 6.0 + t * 84.0
    y1 = 26.0 + 6.0 * np.sin(2 * np.pi * 4.5 * t)
    y2 = 26.0 - 6.0 * np.sin(2 * np.pi * 4.5 * t)
    ax.plot(x, y1, color=ACCENT, lw=1.3, zorder=3)
    ax.plot(x, y2, color=ACCENT_2, lw=1.3, zorder=3)

    for xx in (26.0, 50.0, 74.0):
        arrow(ax, (xx, 42.0), (xx, 33.0), color=GREY, lw=0.9, ms=6, ls=(0, (2, 2)))

    label(ax, 6.0, 43.0, "外界干扰", fs=7.2, color=GREY, ha="left")
    label(ax, 90.0, 40.0, "两根线同时受影响", fs=6.8, color=GREY, ha="right")
    label(ax, 50.0, 8.5, "干扰在两根线上几乎相同，接收端取差值时被抵消", fs=6.8, color=SOFT)
    return save(fig, "03", "twist.png")


def modulation():
    fig, ax = setup(5.3, 3.3)

    x = np.linspace(0.0, 84.0, 2400)
    rows = 50.0, 30.0, 10.0
    amp = 6.0

    for y in rows:
        ax.plot([8.0, 92.0], [y, y], color=LINE, lw=0.7, zorder=1)

    # 调幅：按 1、1、0、1 的序列开关
    bits = [1, 1, 0, 1]
    env = np.zeros_like(x)
    for i, b in enumerate(bits):
        env[(x >= 8 + i * 21) & (x < 8 + (i + 1) * 21)] = b
    y1 = rows[0] + amp * env * np.sin(2 * np.pi * x / 8.4)
    ax.plot(8.0 + x, y1, color=ACCENT, lw=1.2)

    # 调频：前半段慢，后半段快
    freq = np.where(x < 42.0, 1.0 / 21.0, 1.0 / 9.0)
    phase = 2 * np.pi * np.cumsum(freq) * (x[1] - x[0])
    y2 = rows[1] + amp * np.sin(phase)
    ax.plot(8.0 + x, y2, color=ACCENT, lw=1.2)

    # 调相：中段相位翻转
    y3 = np.where(x < 42.0,
                  rows[2] + amp * np.sin(2 * np.pi * x / 33.6),
                  rows[2] - amp * np.sin(2 * np.pi * x / 33.6))
    ax.plot(8.0 + x, y3, color=ACCENT, lw=1.2)

    label(ax, 8.0, 58.6, "调幅，用有没有波形区分 0 和 1", fs=7.0, color=SOFT, ha="left")
    label(ax, 8.0, 40.2, "调频，用两个频率区分", fs=7.0, color=SOFT, ha="left")
    label(ax, 8.0, 20.2, "调相，用相位的翻转区分", fs=7.0, color=SOFT, ha="left")
    return save(fig, "03", "modulation.png")


def attenuation():
    fig, ax = setup(5.3, 2.8)

    ax.plot([12.0, 12.0], [8.0, 45.0], color=INK, lw=0.9)
    ax.plot([12.0, 94.0], [8.0, 8.0], color=INK, lw=0.9)

    x = np.linspace(12.0, 94.0, 400)
    k = (x - 12.0) / 82.0
    y5 = 8.0 + 37.0 * k ** 0.72
    y6 = 8.0 + 28.0 * k ** 0.72
    ax.plot(x, y5, color=ACCENT, lw=1.3)
    ax.plot(x, y6, color=ACCENT_2, lw=1.3)

    label(ax, 86.0, 45.6, "五类", fs=7.2, color=ACCENT)
    label(ax, 86.0, 37.0, "六类", fs=7.2, color=ACCENT_2)
    label(ax, 55.0, 4.4, "频率", fs=7.4, color=INK)
    label(ax, 9.0, 27.0, "衰减", fs=7.4, color=INK, rotation=90)
    label(ax, 14.0, 1.2, "频率越高衰减越快，等级低的线先到极限", fs=6.8, color=GREY, ha="left")
    return save(fig, "03", "attenuation.png")


if __name__ == "__main__":
    twist()
    modulation()
    attenuation()
