# -*- coding: utf-8 -*-
"""第九章插图：中断路程、DMA 与处理器代搬、缓冲区水位。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def irq():
    fig, ax = setup(5.3, 2.95)
    steps = [("设备完成\n拉高信号线", PALE_2, 2.2),
             ("中断控制器\n汇总排队", PALE_2, 22.0),
             ("处理器\n保存现场", PALE_BLUE, 41.8),
             ("中断处理\n上半部", PALE, 61.6),
             ("恢复现场\n继续执行", PALE_BLUE, 81.4)]

    for text, fc, x in steps:
        box(ax, x, 33.0, 16.5, 13.0, text, fc=fc, ec=LINE, fs=6.8, color=SOFT)
    for i in range(4):
        x0 = steps[i][2] + 16.5
        arrow(ax, (x0 + 0.4, 39.5), (x0 + 2.9, 39.5), color=ACCENT, lw=1.1,
              ms=7)

    box(ax, 61.6, 11.0, 16.5, 11.0, "下半部\n解析与唤醒", fc=PALE_WARN,
        ec=LINE, fs=6.6, color=SOFT)
    arrow(ax, (69.85, 32.6), (69.85, 22.6), color=WARN, lw=1.0, ms=7, ls="--")
    label(ax, 71.3, 27.5, "推迟", fs=6.2, color=WARN, ha="left")

    label(ax, 50.0, 4.0, "上半部只做最紧急的事，耗时的活推迟到下半部，免得长时间挡住其他中断",
          fs=6.4, color=GREY)
    return save(fig, "09", "irq.png")


def dma():
    fig, ax = setup(5.3, 3.3)

    label(ax, 50.0, 57.5, "处理器代搬：每一块数据都要过一遍处理器", fs=7.0, color=INK)
    for text, x, fc in [("内存", 3.0, PALE), ("处理器", 40.0, PALE_BLUE),
                        ("设备", 77.0, PALE_2)]:
        box(ax, x, 40.0, 20.0, 12.0, text, fc=fc, ec=LINE, fs=7.6, color=INK)
    arrow(ax, (76.5, 46.0), (60.5, 46.0), color=ACCENT, lw=1.1, ms=7)
    arrow(ax, (39.5, 46.0), (23.5, 46.0), color=ACCENT, lw=1.1, ms=7)

    label(ax, 50.0, 31.0, "DMA：控制器在内存与设备之间直接搬，处理器只下命令", fs=7.0,
          color=INK)
    for text, x, fc in [("内存", 3.0, PALE), ("处理器", 40.0, PALE_BLUE),
                        ("设备", 77.0, PALE_2)]:
        box(ax, x, 14.0, 20.0, 12.0, text, fc=fc, ec=LINE, fs=7.6, color=INK)

    arrow(ax, (60.5, 20.0), (76.5, 20.0), color=ACCENT_2, lw=1.0, ms=7, ls="--")
    label(ax, 68.75, 23.2, "命令", fs=6.2, color=ACCENT_2)

    arrow(ax, (76.5, 15.5), (23.5, 15.5), color=ACCENT, lw=1.6, ms=9, rad=-0.30)
    label(ax, 50.0, 3.2, "数据不经过处理器，传完只发一次中断", fs=6.4, color=ACCENT)
    return save(fig, "09", "dma.png")


def buffer():
    fig, ax = setup(5.3, 2.9)

    tanks = [(7.0, 29.1, "生产快于消费", "涨满即溢出", WARN),
             (41.0, 18.0, "两边大致相当", "抖动被吸收", ACCENT),
             (75.0, 3.0, "消费快于生产", "抽空即断流", WARN)]

    for x, level, top_text, note, color in tanks:
        rect(ax, x, 12.0, 18.0, 32.0, fc="#fbfbf8", ec=LINE, lw=0.9, zorder=1)
        rect(ax, x + 0.9, 12.9, 16.2, level, fc=PALE_BLUE, ec="none", zorder=2)
        ax.plot([x, x + 18.0], [41.0, 41.0], color=LINE, lw=0.8, ls="--")
        label(ax, x + 9.0, 47.5, top_text, fs=6.4, color=SOFT)
        label(ax, x + 9.0, 8.2, note, fs=6.4, color=color)

    arrow(ax, (2.0, 30.0), (7.0, 30.0), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 4.4, 34.0, "入", fs=6.2, color=ACCENT_2)
    arrow(ax, (93.0, 30.0), (98.0, 30.0), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 95.5, 26.0, "出", fs=6.2, color=ACCENT_2)

    label(ax, 2.0, 2.2, "虚线是容量上限。水位顶到上限还在写，多出来的数据只能丢掉",
          fs=6.3, color=GREY, ha="left")
    return save(fig, "09", "buffer.png")


if __name__ == "__main__":
    irq()
    dma()
    buffer()
