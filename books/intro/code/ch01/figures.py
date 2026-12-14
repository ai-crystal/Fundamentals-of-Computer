# -*- coding: utf-8 -*-
"""第一章插图：计算工具的四个阶段、从应用到晶体管的抽象层次。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def eras():
    fig, ax = setup(5.3, 3.05)
    items = [
        ("手工", "公元前 3000 年起", ["算筹、算盘", "计算尺"], PALE_2),
        ("机械", "1642—1930 年代", ["帕斯卡加法器", "差分机与分析机"], PALE),
        ("电子管", "1946—1956", ["ENIAC、EDVAC", "第一代电子计算机"], PALE_BLUE),
        ("集成电路", "1971 至今", ["微处理器、个人电脑", "手机与云计算"], PALE_WARN),
    ]
    x = 2.0
    w, h = 21.5, 30.0
    for i, (name, span, notes, fc) in enumerate(items):
        box(ax, x, 26.0, w, h, fc=fc, ec=LINE)
        label(ax, x + w / 2, 50.2, name, fs=10.5, color=INK, weight="bold")
        label(ax, x + w / 2, 43.0, span, fs=6.6, color=GREY)
        ax.plot([x + 3.2, x + w - 3.2], [38.6, 38.6], color=LINE, lw=0.7)
        label(ax, x + w / 2, 33.4, notes[0], fs=6.5, color=SOFT)
        label(ax, x + w / 2, 29.6, notes[1], fs=6.5, color=SOFT)
        if i:
            arrow(ax, (x - 3.0, 41.0), (x - 0.4, 41.0), color=ACCENT_2, lw=1.0, ms=7)
        x += w + 3.2

    ax.plot([2.0, 97.6], [18.0, 18.0], color="#9aa7b4", lw=1.0)
    marks = [(2.0, "古代"), (24.7, "17 世纪"), (47.4, "1946"), (70.1, "1971"), (97.6, "今天")]
    for px, txt in marks:
        ax.plot([px, px], [17.2, 18.8], color="#9aa7b4", lw=0.9)
        label(ax, px, 12.6, txt, fs=6.6, color=GREY)

    label(ax, 2.0, 3.0, "每一次跃迁，都把单位时间能完成的运算量提高了一个数量级以上",
          fs=7.0, color=GREY, ha="left")
    return save(fig, "01", "eras.png")


def layers():
    fig, ax = setup(5.3, 3.35)
    rows = [
        ("应用软件", "浏览器、游戏、办公软件", PALE_WARN),
        ("编程语言与运行时", "Python、C、Java 及解释器", PALE_2),
        ("操作系统", "进程、内存、文件、设备", PALE),
        ("机器指令", "处理器能直接执行的操作", PALE_BLUE),
        ("逻辑门与电路", "与、或、非、触发器", PALE),
        ("晶体管", "受电压控制的开关", "#e4e8ea"),
    ]
    h, gap = 9.0, 1.8
    y = 1.2
    for name, note, fc in reversed(rows):
        box(ax, 1.5, y, 86.0, h, fc=fc, ec=LINE)
        label(ax, 4.2, y + h / 2, name, fs=8.6, color=INK, ha="left", weight="bold")
        label(ax, 85.0, y + h / 2, note, fs=7.2, color=GREY, ha="right")
        y += h + gap
    arrow(ax, (92.5, 64.0), (92.5, 2.4), color=ACCENT, lw=1.0, ms=9)
    label(ax, 94.4, 44.0, "越往上越好写", fs=6.4, color=ACCENT, rotation=-90)
    label(ax, 94.4, 16.0, "越往下越快", fs=6.4, color=ACCENT, rotation=-90)
    label(ax, 43.0, 69.2, "人写的代码", fs=7.2, color=SOFT)
    return save(fig, "01", "layers.png")


if __name__ == "__main__":
    eras()
    layers()
