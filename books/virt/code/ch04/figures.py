# -*- coding: utf-8 -*-
"""第四章插图：多出来的一层地址、影子页表与 EPT、气球与超分。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def addresses():
    fig, ax = setup(5.3, 3.35)
    ax.set_ylim(4, 62)
    boxes = [
        (48.0, "客户机虚拟地址", "程序以为自己直接访问内存", PALE_BLUE),
        (35.0, "客户机页表", "翻成客户机物理地址，客户机当成真地址", PALE),
        (22.0, "第二级映射", "Hypervisor 维护，再翻成机器物理地址", PALE_WARN),
        (9.0, "内存", "数据真正待着的地方", "#e4e8ea"),
    ]
    for y, name, desc, fc in boxes:
        box(ax, 2.0, y, 96.0, 9.0, fc=fc, ec=LINE)
        label(ax, 5.0, y + 5.6, name, fs=7.6, color=INK, ha="left")
        label(ax, 5.0, y + 2.6, desc, fs=6.5, color=GREY, ha="left")

    for y in (47.6, 34.6, 21.6):
        arrow(ax, (16.0, y), (16.0, y - 3.6), color=ACCENT_2, lw=1.1, ms=8)
    label(ax, 18.0, 45.4, "第一级", fs=6.6, color=ACCENT_2, ha="left")
    label(ax, 18.0, 32.4, "第二级", fs=6.6, color=ACCENT_2, ha="left")
    label(ax, 18.0, 19.4, "落在内存条上", fs=6.6, color=ACCENT_2, ha="left")
    return save(fig, "04", "addresses.png")


def shadow_ept():
    fig, ax = setup(5.3, 3.1)
    ax.set_ylim(0, 52)

    rows = [
        (32.0, "影子页表", "客户机一改页表就被拦下，Hypervisor 跟着改一份影子表", PALE_WARN),
        (10.0, "EPT 与 NPT", "客户机改页表不用管，翻译时由硬件多查一张表", PALE_BLUE),
    ]
    for y, name, note, fc in rows:
        box(ax, 2.0, y, 24.0, 10.0, fc=PALE_2, ec=LINE)
        label(ax, 14.0, y + 6.4, "客户机页表", fs=7.2, color=SOFT)
        label(ax, 14.0, y + 3.0, "客户机自己维护", fs=6.2, color=GREY)

        box(ax, 38.0, y, 24.0, 10.0, fc=fc, ec=LINE)
        label(ax, 50.0, y + 6.4, "影子页表" if y > 20 else "EPT 表", fs=7.2,
              color=WARN if y > 20 else ACCENT)
        label(ax, 50.0, y + 3.0, "直接指向机器内存" if y > 20 else "客户机物理到机器物理",
              fs=6.2, color=GREY)

        box(ax, 74.0, y, 24.0, 10.0, fc="#e4e8ea", ec=LINE)
        label(ax, 86.0, y + 5.0, "机器内存", fs=7.2, color=SOFT)

        arrow(ax, (26.4, y + 5.0), (37.6, y + 5.0), color=ACCENT_2, lw=1.0, ms=7)
        arrow(ax, (62.4, y + 5.0), (73.6, y + 5.0), color=ACCENT, lw=1.0, ms=7)
        label(ax, 32.0, y + 7.2, "同步" if y > 20 else "第一级", fs=6.4, color=ACCENT_2)
        label(ax, 68.0, y + 7.2, "一次到位" if y > 20 else "第二级", fs=6.4, color=ACCENT)

    label(ax, 2.0, 45.0, "客户机页表不直接生效，由影子页表代替", fs=6.8, color=GREY, ha="left")
    label(ax, 2.0, 23.0, "两张页表同时生效，各管一段地址", fs=6.8, color=GREY, ha="left")
    label(ax, 2.0, 2.4, "两条路都能把地址翻对，区别在于谁改表、改表时要不要停下客户机",
          fs=6.6, color=GREY, ha="left")
    return save(fig, "04", "shadow_ept.png")


def balloon():
    fig, ax = setup(5.3, 2.85)
    ax.set_ylim(0, 45)
    vms = [(2.0, "虚拟机 A", "声明 16 GB"), (35.0, "虚拟机 B", "声明 16 GB"),
           (68.0, "虚拟机 C", "声明 16 GB")]
    for x, name, note in vms:
        box(ax, x, 30.0, 30.0, 9.0, fc=PALE_BLUE, ec=LINE)
        label(ax, x + 15.0, 36.2, name, fs=7.2, color=ACCENT)
        label(ax, x + 15.0, 32.8, note, fs=6.4, color=GREY)
    label(ax, 98.0, 26.0, "三台加起来 48 GB", fs=6.8, color=GREY, ha="right")

    ax.plot([2.0, 98.0], [21.0, 21.0], color="#9aa7b4", lw=1.0)
    label(ax, 46.0, 18.0, "物理内存 32 GB，实际只有这么多", fs=6.8, color=INK, ha="left")

    segs = [(2.0, 24.0, "A 在用", "8 GB", PALE_BLUE),
            (26.0, 24.0, "气球腾出", "8 GB", PALE_WARN),
            (50.0, 36.0, "B 在用", "12 GB", PALE),
            (86.0, 12.0, "C 在用", "4 GB", PALE_2)]
    for x, w, name, size, fc in segs:
        rect(ax, x, 7.0, w, 9.0, fc=fc, ec="white", lw=1.0, zorder=2)
        label(ax, x + w / 2, 12.4, name, fs=6.8, color=INK)
        label(ax, x + w / 2, 9.4, size, fs=6.4, color=GREY)

    arrow(ax, (14.0, 29.6), (14.0, 16.4), color=WARN, lw=1.0, ms=7, ls=(0, (3, 2)))
    label(ax, 16.0, 24.0, "气球把这块还给了宿主", fs=6.5, color=WARN, ha="left")
    label(ax, 2.0, 3.0, "宿主先按声明记账，真给的时候按实际访问分配，多出来的靠回收和交换兜住",
          fs=6.6, color=GREY, ha="left")
    return save(fig, "04", "balloon.png")


if __name__ == "__main__":
    addresses()
    shadow_ept()
    balloon()
