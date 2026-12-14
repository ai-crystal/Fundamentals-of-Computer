# -*- coding: utf-8 -*-
"""第二章插图：OSI 与 TCP/IP 对照、逐层封装。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def stack():
    fig, ax = setup(5.3, 3.4)

    osi = ["物理层", "数据链路层", "网络层", "传输层", "会话层", "表示层", "应用层"]
    y0, h, gap = 4.0, 7.0, 1.2
    for i, name in enumerate(osi):
        y = y0 + i * (h + gap)
        fc = PALE_BLUE if i < 4 else PALE
        box(ax, 6.0, y, 46.0, h, fc=fc, ec=LINE, radius=0.5)
        label(ax, 29.0, y + h / 2, name, fs=8.2, color=INK)

    def span(i_from, i_to, name):
        y = y0 + i_from * (h + gap)
        top = y0 + i_to * (h + gap) + h
        box(ax, 60.0, y, 34.0, top - y, fc=PALE_2, ec=ACCENT_2, lw=1.0, radius=0.6)
        label(ax, 77.0, (y + top) / 2, name, fs=8.4, color=INK)

    span(0, 1, "网络接口层")
    span(2, 2, "网际层")
    span(3, 3, "传输层")
    span(4, 6, "应用层")

    label(ax, 29.0, 62.4, "OSI 七层", fs=8.2, color=SOFT)
    label(ax, 77.0, 62.4, "TCP/IP 四层", fs=8.2, color=SOFT)

    label(ax, 6.0, 1.2, "会话层与表示层没有独立的位置，工作分散在应用层内部",
          fs=6.6, color=GREY, ha="left")
    return save(fig, "02", "stack.png")


def encap():
    fig, ax = setup(5.3, 3.2)

    rows = [
        (46.0, "应用层", [(18.0, 40.0, "数据", PALE)]),
        (34.0, "传输层", [(18.0, 10.0, "TCP 头", PALE_WARN),
                          (28.0, 40.0, "数据", PALE)]),
        (22.0, "网际层", [(18.0, 10.0, "IP 头", PALE_WARN),
                          (28.0, 10.0, "TCP 头", PALE_WARN),
                          (38.0, 40.0, "数据", PALE)]),
        (10.0, "链路层", [(18.0, 10.0, "帧头", PALE_WARN),
                          (28.0, 10.0, "IP 头", PALE_WARN),
                          (38.0, 10.0, "TCP 头", PALE_WARN),
                          (48.0, 38.0, "数据", PALE),
                          (86.0, 8.0, "校验", PALE_WARN)]),
    ]
    for y, name, parts in rows:
        label(ax, 15.0, y + 3.5, name, fs=7.8, color=INK, ha="right")
        for x, w, txt, fc in parts:
            box(ax, x, y, w, 7.0, fc=fc, ec=LINE, radius=0.4)
            label(ax, x + w / 2, y + 3.5, txt, fs=6.6, color=INK)

    arrow(ax, (97.0, 51.0), (97.0, 14.0), color=GREY, lw=1.0, ms=7)
    label(ax, 97.0, 54.2, "往下走", fs=6.6, color=GREY)

    label(ax, 18.0, 57.6, "每下一层，就在前面多加一个头", fs=6.8, color=SOFT, ha="left")
    label(ax, 18.0, 3.0, "两个头各占 20 字节，1500 字节的 MTU 只剩 1460 给数据，链路层另有 18 字节头尾",
          fs=6.6, color=GREY, ha="left")
    return save(fig, "02", "encap.png")


if __name__ == "__main__":
    stack()
    encap()
