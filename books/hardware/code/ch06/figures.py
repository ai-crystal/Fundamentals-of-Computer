# -*- coding: utf-8 -*-
"""第六章插图：五级流水时空图、数据冒险与停顿、乱序执行的三种顺序。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)

DASH = (0, (2.6, 2.2))
STAGE_FC = {
    "IF": PALE_2,
    "ID": PALE_2,
    "EX": PALE_BLUE,
    "MEM": PALE_WARN,
    "WB": PALE,
}


def _cell(ax, x, y, w, h, text, fc, dashed=False, color=INK, fs=5.2):
    rect(ax, x, y, w, h, fc=fc, ec=LINE, lw=0.8)
    if dashed:
        rect(ax, x, y, w, h, fc="none", ec=GREY, lw=0.8)
    label(ax, x + w / 2, y + h / 2, text, fs=fs, color=color)


def pipeline():
    fig, ax = setup(5.3, 2.95)

    x0, cw, ch = 24.0, 7.8, 6.4
    stages = ["IF", "ID", "EX", "MEM", "WB"]

    for c in range(1, 10):
        label(ax, x0 + (c - 1) * cw + cw / 2, 52.6, str(c), fs=6.0, color=GREY)
    label(ax, x0 + 4.5 * cw, 56.0, "时钟周期", fs=6.2, color=GREY)

    rows = [(45.0, 0, "I1　加法"), (37.5, 1, "I2　加法"), (30.0, 2, "I3　加法"),
            (22.5, 3, "I4　加法"), (15.0, 4, "I5　加法")]
    for y, i, name in rows:
        label(ax, x0 - 1.6, y + ch / 2, name, fs=5.8, color=SOFT, ha="right")
        for k, s in enumerate(stages):
            c = i + k + 1
            _cell(ax, x0 + (c - 1) * cw, y, cw - 0.6, ch, s, STAGE_FC[s])

    arrow(ax, (x0 + 4.2 * cw, 9.0), (x0 + 8.6 * cw, 9.0), color=ACCENT, lw=1.0)
    label(ax, x0 + 6.4 * cw, 6.2, "每拍一条完成", fs=5.8, color=ACCENT)
    return save(fig, "06", "pipeline.png")


def hazard():
    fig, ax = setup(5.3, 2.95)

    x0, cw, ch = 26.0, 7.6, 6.4
    rows = [
        (45.0, ["IF", "ID", "EX", "MEM", "WB"], 0, "I1　加法 r1"),
        (37.5, ["IF", "ID", "EX", "MEM", "WB"], 1, "I2　加法 r4"),
        (30.0, ["IF", "ID", "EX", "MEM", "WB"], 2, "I3　读内存"),
        (22.5, ["IF", "ID", None, "EX", "MEM", "WB"], 3, "I4　加法 r7"),
    ]
    for y, cells, i, name in rows:
        label(ax, x0 - 1.8, y + ch / 2, name, fs=5.8, color=SOFT, ha="right")
        for k, s in enumerate(cells):
            c = i + k + 1
            x = x0 + (c - 1) * cw
            if s is None:
                _cell(ax, x, y, cw - 0.6, ch, "停", "#eeeeea", dashed=True,
                      color=GREY)
            else:
                _cell(ax, x, y, cw - 0.6, ch, s, STAGE_FC[s])

    # 转发：I1 的 EX 结果直接给 I2 的 EX
    arrow(ax, (x0 + 3 * cw - 0.9, 46.6), (x0 + 3 * cw + 0.2, 41.6),
          color=ACCENT, lw=1.0, rad=-0.35, ms=7)
    label(ax, x0 + 2.35 * cw, 53.4, "转发", fs=5.8, color=ACCENT, ha="left")

    label(ax, 4.0, 6.4,
          "读内存之后立刻使用结果，只能停一拍；其余情况靠转发接上", fs=6.0,
          color=GREY, ha="left")
    return save(fig, "06", "hazard.png")


def ooo():
    fig, ax = setup(5.3, 3.0)

    cols = [
        (2.0, "取指顺序", ["I1 读内存", "I2 加法", "I3 除法", "I4 加法",
                       "I5 写内存", "I6 加法"], PALE),
        (35.0, "完成顺序", ["I1 读内存", "I3 除法", "I2 加法", "I5 写内存",
                       "I4 加法", "I6 加法"], PALE_BLUE),
        (68.0, "提交顺序", ["I1 读内存", "I2 加法", "I3 除法", "I4 加法",
                       "I5 写内存", "I6 加法"], PALE),
    ]
    for x, title, items, fc in cols:
        label(ax, x + 15.0, 53.0, title, fs=6.8, color=GREY)
        for k, it in enumerate(items):
            y = 44.5 - k * 7.2
            rect(ax, x, y, 30.0, 5.6, fc=fc, ec=LINE, lw=0.9)
            label(ax, x + 15.0, y + 2.8, it, fs=6.2, color=INK)

    label(ax, 2.0, 4.0, "中间一列的先后由数据是否就绪决定，两头必须保持程序顺序", fs=6.0,
          color=GREY, ha="left")
    return save(fig, "06", "ooo.png")


if __name__ == "__main__":
    pipeline()
    hazard()
    ooo()
