# -*- coding: utf-8 -*-
"""第八章插图：共享总线与点对点链路、PCIe 拓扑、三种数据搬运方式。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def bus():
    fig, ax = setup(5.3, 3.4)
    # 左：共享总线
    label(ax, 25.0, 57.5, "共享总线", fs=7.6, color=INK, weight="bold")
    box(ax, 5.0, 35.0, 41.0, 3.4, fc=PALE_BLUE, ec=ACCENT_2, lw=1.0)
    xs = [5.0, 15.6, 26.2, 36.8]
    for x in xs:
        cx = x + 4.5
        for y in (45.0, 21.0):
            box(ax, x, y, 9.0, 7.0, text="设备", fc=PALE_2, ec=LINE, lw=0.8, fs=6.6)
            ax.plot([cx, cx], [y, 38.4] if y > 30 else [y + 7.0, 35.0],
                    color=SOFT, lw=0.8, zorder=1)
    label(ax, 25.0, 15.4, "所有设备共用一组线", fs=6.5, color=SOFT)
    label(ax, 25.0, 11.2, "同一时刻只能有一对说话", fs=6.5, color=SOFT)

    ax.plot([50.5, 50.5], [8.0, 55.0], color=LINE, lw=0.7, ls=(0, (4, 3)))

    # 右：点对点
    label(ax, 75.0, 57.5, "点对点链路", fs=7.6, color=INK, weight="bold")
    box(ax, 68.0, 43.0, 20.0, 8.0, text="交换芯片", fc=PALE_BLUE, ec=ACCENT_2,
        lw=1.0, fs=6.8)
    dxs = [53.0, 64.6, 76.2, 87.8]
    for x in dxs:
        cx = x + 4.8
        box(ax, x, 21.0, 9.6, 7.0, text="设备", fc=PALE_2, ec=LINE, lw=0.8, fs=6.6)
        ax.plot([78.0, 78.0], [43.0, 37.0], color=SOFT, lw=0.8, zorder=1)
        ax.plot([min(78.0, cx), max(78.0, cx)], [37.0, 37.0], color=SOFT, lw=0.8, zorder=1)
        arrow(ax, (cx, 37.0), (cx, 28.4), color=SOFT, lw=0.8, ms=6)
    label(ax, 75.0, 15.4, "每条链路只连两个端点", fs=6.5, color=SOFT)
    label(ax, 75.0, 11.2, "不用抢，也不用仲裁", fs=6.5, color=SOFT)
    return save(fig, "08", "bus.png")


def pcie():
    fig, ax = setup(5.3, 3.4)
    box(ax, 28.0, 46.0, 44.0, 11.0, fc=PALE_BLUE, ec=ACCENT_2, lw=1.1)
    label(ax, 50.0, 53.4, "处理器", fs=8.0, color=INK, weight="bold")
    label(ax, 50.0, 49.2, "根复合体", fs=6.5, color=ACCENT)

    ax.plot([50.0, 50.0], [46.0, 41.0], color=SOFT, lw=0.9, zorder=1)
    ax.plot([24.0, 76.0], [41.0, 41.0], color=SOFT, lw=0.9, zorder=1)
    ax.plot([24.0, 24.0], [41.0, 34.6], color=SOFT, lw=0.9, zorder=1)
    ax.plot([76.0, 76.0], [41.0, 34.6], color=SOFT, lw=0.9, zorder=1)

    box(ax, 8.0, 24.0, 32.0, 10.4, fc=PALE_WARN, ec=WARN, lw=0.9)
    label(ax, 24.0, 31.0, "显卡", fs=7.0, color=INK, weight="bold")
    label(ax, 24.0, 27.2, "16 条车道", fs=6.5, color=SOFT)

    box(ax, 58.0, 24.0, 32.0, 10.4, text="PCIe 交换芯片", fc=PALE_BLUE,
        ec=ACCENT_2, lw=0.9, fs=6.8)

    for bx, bw, name, lanes in [(50.0, 22.0, "网卡", "1 条车道"),
                                (77.0, 21.0, "固态硬盘", "4 条车道")]:
        cx = bx + bw / 2
        arrow(ax, (cx, 24.0), (cx, 18.8), color=SOFT, lw=0.9, ms=7)
        box(ax, bx, 8.0, bw, 10.4, fc=PALE, ec=LINE, lw=0.9)
        label(ax, cx, 14.8, name, fs=6.8, color=INK, weight="bold")
        label(ax, cx, 11.3, lanes, fs=6.5, color=SOFT)
    return save(fig, "08", "pcie.png")


def dma():
    fig, ax = setup(5.3, 3.5)
    panels = [("轮询", 46.0), ("中断", 26.0), ("DMA", 6.0)]
    x0, x1 = 15.0, 97.0
    for name, y in panels:
        label(ax, x0, y + 12.8, name, fs=7.2, color=INK, weight="bold", ha="left")
        rect(ax, x0, y, x1 - x0, 5.0, fc="#f2f2ef", zorder=1)
        rect(ax, x0, y + 5.6, x1 - x0, 5.0, fc="#f2f2ef", zorder=1)

    label(ax, 10.6, 54.1, "处理器", fs=6.5, color=GREY)
    label(ax, 10.6, 48.5, "设备", fs=6.5, color=GREY)

    # 轮询：处理器反复查问并搬运，设备一直等着被问
    n = 8
    w = (x1 - x0) / n
    for i in range(n):
        x = x0 + i * w
        rect(ax, x, 51.6, w * 0.42, 5.0, fc=ACCENT_2, zorder=2)
        rect(ax, x + w * 0.45, 51.6, w * 0.42, 5.0, fc=ACCENT, zorder=2)

    # 中断：设备先准备好，处理器被叫一次再搬
    rect(ax, x0, 26.0, 15.0, 5.0, fc=PALE_WARN, zorder=2)
    rect(ax, 40.0, 31.6, 6.0, 5.0, fc=ACCENT_2, zorder=2)
    rect(ax, 46.0, 31.6, 22.0, 5.0, fc=ACCENT, zorder=2)
    arrow(ax, (31.0, 31.4), (39.2, 33.6), color=WARN, lw=1.0, ms=7, rad=-0.2)

    # DMA：配置一次，搬运由引擎完成，结束时报告
    rect(ax, x0, 11.6, 5.0, 5.0, fc=ACCENT_2, zorder=2)
    rect(ax, x0 + 6.0, 6.0, 66.0, 5.0, fc=ACCENT, zorder=2)
    rect(ax, 88.0, 11.6, 5.0, 5.0, fc=ACCENT_2, zorder=2)

    legend = [(ACCENT_2, "处理器介入"), (ACCENT, "搬运数据"), (PALE_WARN, "设备准备")]
    for x, (fc, txt) in zip((6.0, 34.0, 62.0), legend):
        rect(ax, x, 1.0, 3.0, 2.6, fc=fc, ec=GREY, lw=0.6, zorder=2)
        label(ax, x + 4.4, 2.3, txt, fs=6.5, color=SOFT, ha="left")
    return save(fig, "08", "dma.png")


if __name__ == "__main__":
    bus()
    pcie()
    dma()
