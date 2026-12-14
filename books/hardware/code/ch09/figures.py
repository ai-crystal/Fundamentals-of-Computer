# -*- coding: utf-8 -*-
"""第九章插图：图形管线、SIMT 执行、芯片面积分配。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def pipeline():
    fig, ax = setup(5.3, 3.4)
    stages = [
        ("顶点处理", "三维坐标变到屏幕", PALE_2),
        ("光栅化", "三角形摊成像素", PALE),
        ("逐像素着色", "采样纹理，算颜色", PALE_BLUE),
        ("输出合并", "深度测试，写缓冲", PALE_WARN),
    ]
    x = 2.0
    w = 21.0
    for name, note, fc in stages:
        box(ax, x, 42.0, w, 13.0, fc=fc, ec=LINE, lw=0.9)
        label(ax, x + w / 2, 50.0, name, fs=7.4, color=INK, weight="bold")
        label(ax, x + w / 2, 45.6, note, fs=6.5, color=SOFT)
        if x > 2.0:
            arrow(ax, (x - 1.9, 48.5), (x - 0.3, 48.5), color=ACCENT_2, lw=1.0, ms=7)
        x += w + 2.0

    # 时间上的重叠
    rows = [("顶", 6.0, 26.0, PALE_2), ("光", 15.4, 20.0, PALE),
            ("着", 24.8, 14.0, PALE_BLUE), ("出", 34.2, 8.0, PALE_WARN)]
    for name, x0, y, fc in rows:
        label(ax, x0 - 3.0, y + 2.5, name, fs=6.6, color=SOFT)
        for k in range(4):
            box(ax, x0 + k * 9.4, y, 8.4, 5.0, fc=fc, ec=LINE, lw=0.6)
            label(ax, x0 + k * 9.4 + 4.2, y + 2.5, str(k + 1), fs=6.5, color=SOFT)
    arrow(ax, (6.0, 33.6), (70.0, 33.6), color=GREY, lw=0.9, ms=7)
    label(ax, 72.0, 33.6, "时间", fs=6.5, color=GREY, ha="left")
    return save(fig, "09", "pipeline.png")


def simt():
    fig, ax = setup(5.3, 3.0)
    box(ax, 30.0, 44.0, 40.0, 9.0, text="取指与译码（只有一套）", fc=PALE_BLUE,
        ec=ACCENT_2, lw=1.0, fs=6.8)
    ax.plot([50.0, 50.0], [44.0, 40.0], color=SOFT, lw=0.9, zorder=1)
    ax.plot([9.0, 93.0], [40.0, 40.0], color=SOFT, lw=0.9, zorder=1)

    xs = [4.0 + i * 12.0 for i in range(8)]
    for i, x in enumerate(xs):
        ax.plot([x + 5.0, x + 5.0], [40.0, 35.0], color=SOFT, lw=0.7, zorder=1)
        box(ax, x, 28.0, 10.0, 7.0, text="乘加", fc=PALE, ec=LINE, lw=0.7, fs=6.5)
        box(ax, x, 18.0, 10.0, 7.0, text="寄存器", fc="white", ec=LINE, lw=0.7, fs=6.5)
        ax.plot([x + 5.0, x + 5.0], [28.0, 25.0], color=LINE, lw=0.7, zorder=1)
        label(ax, x + 5.0, 13.4, "线程 %d" % (i + 1), fs=6.5, color=GREY)

    label(ax, 50.0, 8.0, "同一条指令同时作用在 8 份数据上，实际通道数为 32",
          fs=6.5, color=SOFT)
    return save(fig, "09", "simt.png")


def area():
    fig, ax = setup(5.3, 2.45)
    bars = [
        ("处理器", 26.0, [("控制与调度", 12.0, 26.0, PALE, INK),
                          ("缓存", 38.0, 40.0, ACCENT_2, "white"),
                          ("执行单元", 78.0, 18.0, ACCENT, "white")]),
        ("显卡", 8.0, [("控制", 12.0, 9.0, PALE, INK),
                       ("缓存", 21.0, 14.0, ACCENT_2, "white"),
                       ("执行单元阵列", 35.0, 61.0, ACCENT, "white")]),
    ]
    for name, y, parts in bars:
        label(ax, 10.4, y + 5.5, name, fs=7.6, color=INK, ha="right", weight="bold")
        for txt, x, w, fc, tc in parts:
            rect(ax, x, y, w, 11.0, fc=fc, ec="white", lw=1.2, zorder=2)
            label(ax, x + w / 2, y + 5.5, txt, fs=6.6 if w > 12 else 6.0, color=tc,
                  zorder=3)
    label(ax, 96.0, 42.0, "同样大小的一块芯片面积", fs=6.5, color=GREY, ha="right")
    return save(fig, "09", "area.png")


if __name__ == "__main__":
    pipeline()
    simt()
    area()
