# -*- coding: utf-8 -*-
"""第五章插图：三种 I/O 路径、virtio 的环形队列、快照的写时复制链。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def paths():
    fig, ax = setup(5.3, 3.3)
    ax.set_ylim(0, 62)

    label(ax, 2.0, 57.0, "全模拟", fs=7.0, color=GREY, ha="left")
    for x, name, fc in ((2.0, "客户机驱动", PALE_2), (26.0, "设备模型", PALE_WARN),
                        (50.0, "宿主驱动", PALE), (74.0, "物理设备", "#e4e8ea")):
        box(ax, x, 44.0, 22.0, 9.0, fc=fc, ec=LINE)
        label(ax, x + 11.0, 48.5, name, fs=6.8, color=INK)
    for x in (24.0, 48.0, 72.0):
        arrow(ax, (x + 0.4, 48.5), (x + 1.6, 48.5), color=ACCENT_2, lw=0.9, ms=6)
    label(ax, 2.0, 40.6, "每一次寄存器读写都要陷入，由软件装成设备的样子",
          fs=6.4, color=GREY, ha="left")

    label(ax, 2.0, 35.6, "半虚拟化设备", fs=7.0, color=GREY, ha="left")
    for x, name, fc in ((2.0, "客户机驱动", PALE_2), (26.0, "virtio 后端", PALE_BLUE),
                        (50.0, "宿主驱动", PALE), (74.0, "物理设备", "#e4e8ea")):
        box(ax, x, 23.0, 22.0, 9.0, fc=fc, ec=LINE)
        label(ax, x + 11.0, 27.5, name, fs=6.8, color=INK)
    for x in (48.0, 72.0):
        arrow(ax, (x + 0.4, 27.5), (x + 1.6, 27.5), color=ACCENT_2, lw=0.9, ms=6)
    arrow(ax, (24.0, 27.5), (25.6, 27.5), color=ACCENT, lw=1.4, ms=7)
    label(ax, 2.0, 19.4, "两边共用一段内存，一次通知传一批请求，陷入次数少得多",
          fs=6.4, color=GREY, ha="left")

    label(ax, 2.0, 14.0, "设备直通", fs=7.0, color=GREY, ha="left")
    box(ax, 2.0, 2.4, 30.0, 8.0, fc=PALE_2, ec=LINE)
    label(ax, 17.0, 6.4, "客户机驱动", fs=6.8, color=INK)
    box(ax, 66.0, 2.4, 30.0, 8.0, fc="#e4e8ea", ec=LINE)
    label(ax, 81.0, 6.4, "物理设备", fs=6.8, color=INK)
    arrow(ax, (32.4, 6.4), (65.6, 6.4), color=WARN, lw=1.3, ms=8)
    label(ax, 49.0, 9.4, "IOMMU 放行", fs=6.3, color=WARN)
    return save(fig, "05", "paths.png")


def virtio():
    fig, ax = setup(5.3, 3.05)
    ax.set_ylim(8, 49)
    box(ax, 2.0, 20.0, 20.0, 20.0, fc=PALE_2, ec=LINE)
    label(ax, 12.0, 35.4, "客户机驱动", fs=7.2, color=INK)
    label(ax, 12.0, 29.6, "填好描述符", fs=6.3, color=GREY)
    label(ax, 12.0, 26.0, "把索引放进可用环", fs=6.3, color=GREY)
    label(ax, 12.0, 22.4, "敲一下门", fs=6.3, color=GREY)

    box(ax, 78.0, 20.0, 20.0, 20.0, fc=PALE_WARN, ec=LINE)
    label(ax, 88.0, 35.4, "后端", fs=7.2, color=WARN)
    label(ax, 88.0, 29.6, "按索引取描述符", fs=6.3, color=GREY)
    label(ax, 88.0, 26.0, "处理完放进已用环", fs=6.3, color=GREY)
    label(ax, 88.0, 22.4, "回一个中断", fs=6.3, color=GREY)

    box(ax, 28.0, 12.0, 44.0, 36.0, fc="white", ec=ACCENT_2, lw=1.0, radius=0.6)
    label(ax, 50.0, 45.4, "共享内存", fs=7.2, color=ACCENT)
    for y, name, note in ((33.0, "描述符表", "地址、长度、只读标记"),
                          (24.0, "可用环", "客户机写，后端读"),
                          (15.0, "已用环", "后端写，客户机读")):
        box(ax, 31.0, y, 38.0, 6.6, fc=PALE_BLUE if y == 24 else PALE, ec="none", lw=0)
        label(ax, 33.5, y + 4.4, name, fs=6.8, color=INK, ha="left")
        label(ax, 33.5, y + 1.8, note, fs=5.9, color=GREY, ha="left")

    arrow(ax, (22.4, 27.3), (30.6, 27.3), color=ACCENT, lw=1.1, ms=7)
    arrow(ax, (77.6, 18.3), (69.4, 18.3), color=ACCENT, lw=1.1, ms=7)
    arrow(ax, (77.6, 35.0), (69.4, 35.0), color=WARN, lw=1.0, ms=7, ls=(0, (3, 2)))
    return save(fig, "05", "virtio.png")


def snapshot():
    fig, ax = setup(5.3, 2.75)
    ax.set_ylim(2, 44)
    layers = [(2.0, "基础镜像", "出厂状态", PALE),
              (26.0, "快照 1", "只存改动", PALE_BLUE),
              (50.0, "快照 2", "只存改动", PALE_BLUE),
              (74.0, "活动层", "还在写", PALE_WARN)]
    for x, name, note, fc in layers:
        box(ax, x, 26.0, 22.0, 10.0, fc=fc, ec=LINE)
        label(ax, x + 11.0, 32.4, name, fs=7.2, color=INK)
        label(ax, x + 11.0, 28.6, note, fs=6.2, color=GREY)
    for x in (24.0, 48.0, 72.0):
        arrow(ax, (x + 0.4, 31.0), (x + 1.6, 31.0), color=ACCENT_2, lw=0.9, ms=6)

    arrow(ax, (94.0, 22.0), (4.0, 22.0), color=ACCENT, lw=1.0, ms=8)
    label(ax, 50.0, 18.6, "读取时从最新一层往回找，找到就停", fs=6.6, color=ACCENT)

    ax.plot([2.0, 96.0], [14.0, 14.0], color=LINE, lw=0.8)
    label(ax, 2.0, 10.6, "每一层只记相对上一层的差异，所以建快照几乎不占空间",
          fs=6.6, color=GREY, ha="left")
    label(ax, 2.0, 6.0, "链越长，读一次要翻的层越多，写时复制的次数也越多",
          fs=6.6, color=GREY, ha="left")
    return save(fig, "05", "snapshot.png")


if __name__ == "__main__":
    paths()
    virtio()
    snapshot()
