# -*- coding: utf-8 -*-
"""第九章插图：三种云服务的责任分界、区域与可用区、负载均衡与弹性伸缩。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def service_models():
    fig, ax = setup(5.3, 3.25)         # ymax = 61.3
    cols = [
        (5.0, "IaaS", "租机器", [1, 1, 0, 0, 0]),
        (38.0, "PaaS", "租运行环境", [1, 1, 1, 1, 0]),
        (71.0, "SaaS", "租软件", [1, 1, 1, 1, 1]),
    ]
    names = ["硬件与机房", "虚拟化层", "操作系统", "运行时与中间件", "应用与数据"]
    for x, title, sub, owner in cols:
        label(ax, x + 13.0, 57.0, title, fs=10.0, color=INK, weight="bold")
        label(ax, x + 13.0, 52.8, sub, fs=6.8, color=GREY)
        for i, (name, own) in enumerate(zip(names, owner)):
            y = 6.2 + i * 9.0
            fc = PALE_BLUE if own else PALE_WARN
            ec = ACCENT_2 if own else WARN
            box(ax, x, y, 26.0, 7.6, fc=fc, ec=ec, lw=0.8)
            label(ax, x + 13.0, y + 3.8, name, fs=6.6,
                  color=BLUE if own else WARN)

    rect(ax, 5.0, 1.0, 3.6, 2.4, fc=PALE_BLUE, ec=ACCENT_2, lw=0.8, zorder=4)
    label(ax, 9.8, 2.2, "厂商负责", fs=6.4, color=SOFT, ha="left")
    rect(ax, 24.0, 1.0, 3.6, 2.4, fc=PALE_WARN, ec=WARN, lw=0.8, zorder=4)
    label(ax, 28.8, 2.2, "你负责", fs=6.4, color=SOFT, ha="left")
    return save(fig, "09", "service-models.png")


def regions():
    fig, ax = setup(5.3, 2.95)         # ymax = 55.7
    for x, name in ((3.0, "区域 A　华东"), (51.0, "区域 B　华南")):
        rect(ax, x, 4.4, 46.0, 42.6, fc="none", ec=LINE, lw=0.9, zorder=1)
        label(ax, x + 23.0, 43.6, name, fs=7.8, color=INK, weight="bold")
        for i in range(3):
            y = 7.4 + (2 - i) * 12.0
            box(ax, x + 3.0, y, 40.0, 10.0, "可用区 %s\n独立供电、独立网络" % "abc"[i],
                fc=PALE_BLUE if i == 0 else PALE, fs=6.5, color=SOFT)

    ax.plot([3.0, 97.0], [50.2, 50.2], color=ACCENT_2, lw=0.9, ls=(0, (5, 3)))
    label(ax, 50.0, 52.6, "区域之间走骨干网", fs=6.6, color=ACCENT)
    label(ax, 50.0, 1.4, "同一区域内的可用区两两相距十几公里，区域之间通常隔着上千公里",
          fs=6.6, color=GREY)
    return save(fig, "09", "regions.png")


def autoscale():
    fig, ax = setup(5.3, 3.0)          # ymax = 56.6
    label(ax, 13.0, 43.2, "请求", fs=6.6, color=GREY)
    arrow(ax, (3.0, 40.0), (23.4, 40.0), color=ACCENT, lw=1.1, ms=8)
    box(ax, 25.0, 35.4, 50.0, 8.6, "负载均衡", fc=PALE_BLUE, fs=7.6, color=BLUE)

    xs = [7.0, 29.0, 51.0, 73.0]
    for i, x in enumerate(xs):
        new = i == 3
        box(ax, x, 20.4, 18.0, 8.0, "实例 %d" % (i + 1), fc="white" if not new else PALE_WARN,
            ec=LINE if not new else WARN, lw=0.9 if not new else 1.2, fs=6.8,
            color=INK if not new else WARN)
        if not new:
            arrow(ax, (x + 9.0, 35.0), (x + 9.0, 28.8), color=ACCENT, lw=1.0, ms=7)
        else:
            arrow(ax, (x + 9.0, 35.0), (x + 9.0, 28.8), color=WARN, lw=1.0, ms=7,
                  ls=(0, (3, 2)))

    box(ax, 32.0, 5.4, 46.0, 7.0, "监控指标与伸缩规则", fc=PALE_2, fs=7.0)
    arrow(ax, (52.0, 19.8), (52.0, 12.8), color=SOFT, lw=0.9, ms=7, ls=(0, (3, 2)))
    label(ax, 55.0, 16.4, "采集", fs=6.2, color=GREY, ha="left")
    arrow(ax, (78.2, 9.0), (84.0, 19.8), color=WARN, lw=0.9, ms=7, rad=-0.15,
          ls=(0, (3, 2)))
    label(ax, 87.0, 13.6, "扩容", fs=6.2, color=WARN, ha="left")

    label(ax, 25.0, 1.2, "第 4 个实例是按规则加的，没有人工参与", fs=6.6, color=GREY)
    return save(fig, "09", "autoscale.png")


if __name__ == "__main__":
    service_models()
    regions()
    autoscale()
