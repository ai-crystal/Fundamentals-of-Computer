# -*- coding: utf-8 -*-
"""第十章插图：逐层封装、一次请求的路径、带宽与延迟。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def encapsulate():
    fig, ax = setup(5.3, 3.1)
    bh = 8.0
    rows = [
        (44.0, [("数据", 62.0, 28.0, PALE_BLUE, BLUE)]),
        (34.0, [("TCP 首部", 46.0, 16.0, PALE_WARN, WARN),
                ("数据", 62.0, 28.0, PALE_BLUE, BLUE)]),
        (24.0, [("IP 首部", 30.0, 16.0, PALE_WARN, WARN),
                ("TCP 首部", 46.0, 16.0, PALE_WARN, WARN),
                ("数据", 62.0, 28.0, PALE_BLUE, BLUE)]),
        (14.0, [("帧首部", 14.0, 16.0, PALE, SOFT),
                ("IP 首部", 30.0, 16.0, PALE_WARN, WARN),
                ("TCP 首部", 46.0, 16.0, PALE_WARN, WARN),
                ("数据", 62.0, 28.0, PALE_BLUE, BLUE),
                ("帧尾", 90.0, 6.0, PALE, SOFT)]),
    ]
    for y, cells in rows:
        for txt, x, w, fc, tc in cells:
            box(ax, x, y, w, bh, fc=fc, ec=LINE, lw=0.8, text=txt,
                fs=6.6 if w > 10 else 6.0, color=tc)

    names = ["应用层", "传输层", "网络层", "链路层"]
    ys = [48.0, 38.0, 28.0, 18.0]
    for name, y in zip(names, ys):
        label(ax, 2.0, y, name, fs=7.0, color=GREY, ha="left")

    arrow(ax, (98.4, 51.0), (98.4, 24.0), color=ACCENT_2, lw=0.9, ms=7)
    label(ax, 96.2, 37.5, "逐层加首部", fs=6.2, color=ACCENT_2, rotation=90)
    label(ax, 52.0, 6.0, "接收端反过来一层层剥开，每层只读自己那一段",
          fs=6.8, color=GREY)
    return save(fig, "10", "encapsulate.png")


def path():
    fig, ax = setup(5.3, 2.9)
    box(ax, 2.0, 18.0, 20.0, 13.0, fc=PALE_BLUE, ec=LINE, text="你的电脑",
        fs=7.4, color=BLUE)
    box(ax, 27.0, 18.0, 20.0, 13.0, fc=PALE, ec=LINE, text="家用路由器",
        fs=7.4, color=SOFT)
    box(ax, 52.0, 18.0, 20.0, 13.0, fc=PALE, ec=LINE, text="运营商网络",
        fs=7.4, color=SOFT)
    box(ax, 77.0, 18.0, 20.0, 13.0, fc=PALE_BLUE, ec=LINE, text="网站服务器",
        fs=7.4, color=BLUE)

    for x in (22.4, 47.4, 72.4):
        arrow(ax, (x, 24.5), (x + 4.2, 24.5), color=ACCENT, lw=1.0, ms=7)

    box(ax, 24.0, 37.0, 30.0, 8.6, fc="white", ec=ACCENT_2, lw=0.9,
        text="域名服务", fs=7.0, color=BLUE)
    arrow(ax, (11.0, 31.4), (27.0, 36.4), color=ACCENT_2, lw=0.9, ms=7,
          style="<|-|>", ls=(0, (3, 2)), rad=-0.12)
    label(ax, 13.5, 39.8, "先问名字", fs=6.2, color=ACCENT_2, ha="left")

    label(ax, 50.0, 11.6, "每一跳只决定把包交给谁，不管后面还有多远", fs=6.8,
          color=GREY)
    label(ax, 50.0, 4.6, "同一段数据被切成许多个包，各自上路", fs=6.8,
          color=GREY)
    return save(fig, "10", "path.png")


def bandwidth_latency():
    fig, ax = setup(5.3, 3.1)
    label(ax, 23.0, 54.0, "带宽", fs=8.0, color=INK, weight="bold")
    rect(ax, 6.0, 35.0, 34.0, 9.0, fc=PALE_BLUE, ec=ACCENT_2, lw=0.9)
    rect(ax, 6.0, 24.0, 34.0, 3.4, fc=PALE_BLUE, ec=ACCENT_2, lw=0.9)
    for i in range(6):
        rect(ax, 8.0 + i * 5.4, 37.0, 3.4, 5.0, fc=ACCENT_2)
    for i in range(2):
        rect(ax, 8.0 + i * 5.4, 25.0, 3.4, 1.4, fc=ACCENT_2)
    label(ax, 41.2, 39.5, "粗", fs=6.4, color=ACCENT_2, ha="left")
    label(ax, 41.2, 25.7, "细", fs=6.4, color=ACCENT_2, ha="left")
    label(ax, 23.0, 16.0, "一秒内能过去多少", fs=6.8, color=GREY)

    ax.plot([50.0, 50.0], [10.0, 56.0], color=LINE, lw=0.8)

    label(ax, 74.0, 54.0, "延迟", fs=8.0, color=INK, weight="bold")
    label(ax, 57.0, 44.0, "同一座城市", fs=6.4, color=SOFT, ha="left")
    rect(ax, 57.0, 36.0, 16.0, 5.4, fc=PALE_WARN, ec=WARN, lw=0.8)
    label(ax, 57.0, 32.4, "跨洋", fs=6.4, color=SOFT, ha="left")
    rect(ax, 57.0, 24.4, 37.0, 5.4, fc=PALE_WARN, ec=WARN, lw=0.8)

    arrow(ax, (56.0, 16.0), (96.0, 16.0), color=GREY, lw=0.6, ms=5)
    label(ax, 95.0, 12.4, "一个来回要多久", fs=6.8, color=GREY, ha="right")
    label(ax, 56.0, 12.4, "时间", fs=6.2, color=GREY, ha="left")
    return save(fig, "10", "bandwidth_latency.png")


if __name__ == "__main__":
    encapsulate()
    path()
    bandwidth_latency()
