# -*- coding: utf-8 -*-
"""第九章插图：文件在磁盘上的组织、索引与全表扫描、同步与备份。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def file_layout():
    fig, ax = setup(5.3, 3.2)
    box(ax, 2.0, 22.0, 27.0, 28.0, fc=PALE_2, ec=LINE)
    label(ax, 15.5, 46.5, "目录项", fs=7.8, color=INK, weight="bold")
    label(ax, 5.0, 39.5, "名字", fs=6.8, color=GREY, ha="left")
    label(ax, 25.5, 39.5, "合同.pdf", fs=6.8, color=SOFT, ha="right")
    label(ax, 5.0, 32.5, "编号", fs=6.8, color=GREY, ha="left")
    label(ax, 25.5, 32.5, "4711", fs=6.8, color=SOFT, ha="right")

    box(ax, 34.0, 22.0, 29.0, 28.0, fc=PALE, ec=LINE)
    label(ax, 48.5, 46.5, "属性记录", fs=7.8, color=INK, weight="bold")
    rows = [("大小", "1.2 MB"), ("修改", "2023-05-06"), ("块号", "12 13 47 90")]
    y = 39.5
    for k, v in rows:
        label(ax, 36.5, y, k, fs=6.8, color=GREY, ha="left")
        label(ax, 60.5, y, v, fs=6.8, color=SOFT, ha="right")
        y -= 6.4

    arrow(ax, (29.4, 36.0), (33.6, 36.0), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (63.4, 36.0), (68.6, 36.0), color=ACCENT_2, lw=1.0, ms=7)

    cols, rws = 4, 5
    bw, bh, gap = 6.2, 5.6, 1.2
    x0, y0 = 69.0, 22.0
    used = {(0, 1), (1, 3), (3, 0), (4, 2)}
    for r in range(rws):
        for c in range(cols):
            x = x0 + c * (bw + gap)
            y = y0 + (rws - 1 - r) * (bh + gap)
            if (r, c) in used:
                box(ax, x, y, bw, bh, fc=PALE_WARN, ec=WARN, lw=0.9)
            else:
                box(ax, x, y, bw, bh, fc="white", ec=LINE, lw=0.7)

    label(ax, 84.0, 57.6, "磁盘上的块", fs=7.8, color=INK, weight="bold")
    label(ax, 84.0, 14.0, "同一份文件的内容分散在四个块里", fs=6.6, color=GREY)
    label(ax, 2.0, 10.0, "硬盘只认编号，名字和属性另存一处", fs=6.6, color=GREY,
          ha="left")
    return save(fig, "09", "file_layout.png")


def index_scan():
    fig, ax = setup(5.3, 3.3)
    n = 12
    bh, gap = 3.4, 0.7
    top = 8.0 + n * (bh + gap)

    label(ax, 21.0, top + 4.0, "没有索引", fs=8.0, color=INK, weight="bold")
    label(ax, 77.0, top + 4.0, "有索引", fs=8.0, color=INK, weight="bold")

    for i in range(n):
        y = 8.0 + i * (bh + gap)
        box(ax, 2.0, y, 38.0, bh, fc=PALE_WARN, ec="#d8c0b6", lw=0.6)
        box(ax, 58.0, y, 38.0, bh, fc="white", ec=LINE, lw=0.6)

    for i in (1, 5, 8):
        y = 8.0 + i * (bh + gap)
        box(ax, 58.0, y, 38.0, bh, fc=PALE_BLUE, ec=ACCENT_2, lw=0.9)

    label(ax, 21.0, 5.4, "逐行比较，运气不好要看完全部", fs=6.6, color=GREY)
    label(ax, 77.0, 5.4, "先排好序，每一轮排除一半", fs=6.6, color=GREY)

    arrow(ax, (40.6, 30.0), (57.4, 30.0), color=ACCENT, lw=1.0, ms=8)
    label(ax, 49.0, 24.0, "另建一份\n有序副本", fs=6.2, color=ACCENT)
    return save(fig, "09", "index_scan.png")


def backup_sync():
    fig, ax = setup(5.3, 3.2)
    label(ax, 3.0, 55.0, "同步", fs=8.0, color=INK, weight="bold", ha="left")
    box(ax, 8.0, 38.0, 20.0, 12.0, fc=PALE_BLUE, ec=LINE, text="手机", fs=7.4,
        color=BLUE)
    box(ax, 36.0, 38.0, 20.0, 12.0, fc=PALE_BLUE, ec=LINE, text="电脑", fs=7.4,
        color=BLUE)
    arrow(ax, (28.6, 46.4), (35.4, 46.4), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (35.4, 41.6), (28.6, 41.6), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 62.0, 46.0, "两边随时保持一致", fs=6.8, color=SOFT, ha="left")
    label(ax, 62.0, 40.4, "删掉的也会一起消失", fs=6.8, color=WARN, ha="left")

    ax.plot([3.0, 96.0], [32.0, 32.0], color=LINE, lw=0.8)
    label(ax, 3.0, 24.0, "备份", fs=8.0, color=INK, weight="bold", ha="left")

    ax.plot([10.0, 92.0], [16.0, 16.0], color="#9aa7b4", lw=1.0)
    for x, tag in ((24.0, "周一"), (50.0, "周三"), (76.0, "周五")):
        ax.plot([x, x], [14.6, 17.4], color="#9aa7b4", lw=1.0)
        box(ax, x - 7.0, 19.0, 14.0, 6.2, fc=PALE, ec=LINE)
        label(ax, x, 22.1, tag, fs=6.6, color=SOFT)

    arrow(ax, (50.0, 19.2), (50.0, 7.0), color=WARN, lw=1.0, ms=7, ls=(0, (3, 2)))
    label(ax, 52.6, 6.4, "出问题时从任意一个点重建", fs=6.6, color=WARN, ha="left")
    return save(fig, "09", "backup_sync.png")


if __name__ == "__main__":
    file_layout()
    index_scan()
    backup_sync()
