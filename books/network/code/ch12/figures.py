# -*- coding: utf-8 -*-
"""第十二章插图：排查顺序、反射放大、边界分区。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def flow():
    fig, ax = setup(5.3, 2.7)

    rows = [
        ("物理与无线", "灯不亮就先换线换口", PALE_2),
        ("地址与网关", "169.254 开头说明没拿到地址", PALE),
        ("域名解析", "用地址直接访问试一次", PALE_BLUE),
        ("端口与服务", "端口不通要分三种原因", PALE),
        ("应用与服务器", "前四层都正常才查到这里", PALE_WARN),
    ]
    y = 42.0
    for i, (name, note, fc) in enumerate(rows, start=1):
        box(ax, 6.0, y, 6.2, 6.0, fc=fc, ec=LINE, radius=0.6)
        label(ax, 9.1, y + 3.0, str(i), fs=7.6, color=INK, weight="bold")
        box(ax, 14.5, y, 30.0, 6.0, fc=fc, ec=LINE)
        label(ax, 29.5, y + 3.0, name, fs=7.4, color=INK)
        label(ax, 47.5, y + 3.0, note, fs=6.4, color=SOFT, ha="left")
        if i < len(rows):
            ax.plot([9.1, 9.1], [y, y - 3.5], color=LINE, lw=0.8, zorder=1)
        y -= 9.5
    return save(fig, "12", "flow.png")


def amplify():
    fig, ax = setup(5.3, 3.0)

    box(ax, 6.0, 38.0, 22.0, 10.0, fc=PALE_WARN, ec=WARN, lw=1.0)
    label(ax, 17.0, 43.0, "攻击者", fs=8.4, color=INK, weight="bold")

    box(ax, 60.0, 38.0, 34.0, 10.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 77.0, 44.4, "开放的服务器", fs=8.0, color=INK, weight="bold")
    label(ax, 77.0, 40.8, "解析、时间同步、内存缓存", fs=6.2, color=SOFT)

    box(ax, 32.0, 8.0, 34.0, 10.0, fc=PALE_2, ec=LINE)
    label(ax, 49.0, 14.4, "受害者", fs=8.4, color=INK, weight="bold")
    label(ax, 49.0, 10.8, "被涌进来的应答淹没", fs=6.2, color=SOFT)

    arrow(ax, (28.0, 43.0), (60.0, 43.0), color=WARN, lw=1.1)
    label(ax, 44.0, 46.0, "小请求，源地址填成受害者的", fs=6.2, color=WARN)

    arrow(ax, (82.0, 38.0), (62.0, 18.0), color=ACCENT, lw=1.1)
    label(ax, 72.0, 24.0, "放大几十倍的应答", fs=6.2, color=ACCENT, ha="left")

    label(ax, 17.0, 33.0, "自己几乎不出带宽", fs=6.2, color=GREY)
    return save(fig, "12", "amplify.png")


def zones():
    fig, ax = setup(5.3, 2.4)

    box(ax, 2.0, 22.0, 14.0, 12.0, fc=PALE_WARN, ec=WARN, lw=1.0)
    label(ax, 9.0, 28.0, "互联网", fs=8.2, color=INK)

    box(ax, 20.0, 14.0, 9.0, 26.0, fc=PALE_2, ec=ACCENT, lw=1.0)
    label(ax, 24.5, 27.0, "防火墙", fs=7.2, color=ACCENT, rotation=90)

    box(ax, 34.0, 30.0, 38.0, 10.0, fc=PALE_BLUE, ec=LINE)
    label(ax, 53.0, 36.4, "隔离区", fs=7.8, color=INK, weight="bold")
    label(ax, 53.0, 32.8, "对外服务的机器", fs=6.2, color=SOFT)

    box(ax, 34.0, 10.0, 38.0, 10.0, fc=PALE, ec=LINE)
    label(ax, 53.0, 16.4, "内网", fs=7.8, color=INK, weight="bold")
    label(ax, 53.0, 12.8, "数据库与办公电脑", fs=6.2, color=SOFT)

    arrow(ax, (16.0, 30.0), (20.0, 30.0), color=ACCENT, lw=1.0, ms=6)
    arrow(ax, (29.0, 35.0), (34.0, 35.0), color=ACCENT, lw=1.0, ms=6)
    arrow(ax, (34.0, 15.0), (29.0, 15.0), color=GREY, lw=1.0, ms=6,
          ls=(0, (3, 2)))

    label(ax, 31.5, 39.0, "放行", fs=6.0, color=ACCENT)
    label(ax, 31.5, 11.0, "只出不进", fs=6.0, color=GREY)
    return save(fig, "12", "zones.png")


if __name__ == "__main__":
    flow()
    amplify()
    zones()
