# -*- coding: utf-8 -*-
"""第四章插图：一个字节的位权、字符到字节的编码层次、三种校验手段。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def byte_fig():
    fig, ax = setup(5.3, 2.7)          # y: 0–50.9
    weights = [128, 64, 32, 16, 8, 4, 2, 1]
    bits = [1, 0, 1, 1, 0, 1, 1, 0]
    w, gap = 9.4, 1.4
    x = 5.0
    y, h = 22.0, 13.0

    label(ax, 5.0, 42.6, "每一位的权", fs=6.8, color=GREY, ha="left")

    for i, (wt, b) in enumerate(zip(weights, bits)):
        fc = PALE_BLUE if b else PALE_2
        ec = ACCENT_2 if b else LINE
        box(ax, x, y, w, h, fc=fc, ec=ec, radius=0.6)
        label(ax, x + w / 2, y + h / 2, str(b), fs=11.5,
              color=ACCENT if b else GREY, weight="bold")
        label(ax, x + w / 2, 38.6, str(wt), fs=6.8,
              color=ACCENT if b else GREY)
        x += w + gap

    # 位序标注
    for i in range(8):
        xx = 5.0 + i * (w + gap) + w / 2
        label(ax, xx, 18.0, f"{7 - i}", fs=6.0, color=GREY)
    label(ax, 5.0, 14.2, "位序", fs=6.4, color=GREY, ha="left")

    # 求和说明
    label(ax, 5.0, 8.2, "128 + 32 + 16 + 4 + 2 = 182", fs=8.0, color=INK, ha="left")
    label(ax, 5.0, 3.6, "置 1 的位把权加起来，就是这个字节的数值；八位一共 256 种组合",
          fs=6.6, color=SOFT, ha="left")

    # 右侧括注
    ax.plot([95.0, 95.0], [22.0, 35.0], color=LINE, lw=0.8)
    ax.plot([93.6, 95.0], [22.0, 22.0], color=LINE, lw=0.8)
    ax.plot([93.6, 95.0], [35.0, 35.0], color=LINE, lw=0.8)
    label(ax, 97.4, 28.5, "8 位", fs=6.4, color=GREY, rotation=-90)
    return save(fig, "04", "byte.png")


def encoding():
    fig, ax = setup(5.3, 2.8)          # y: 0–52.8
    stages = [
        ("字符", "你好", PALE_2),
        ("码位", "U+4F60", PALE_BLUE),
        ("字节", "E4 BD A0", PALE),
        ("字形", "你", PALE_WARN),
    ]
    w, gap = 19.0, 6.0
    x, y, h = 3.0, 26.0, 14.0
    for i, (title, value, fc) in enumerate(stages):
        box(ax, x, y, w, h, fc=fc, ec=LINE)
        label(ax, x + w / 2, y + h - 3.6, title, fs=6.6, color=GREY)
        label(ax, x + w / 2, y + 4.6, value, fs=9.6, color=INK, weight="bold")
        if i:
            arrow(ax, (x - gap + 0.8, y + h / 2), (x - 0.4, y + h / 2),
                  color=ACCENT_2, lw=1.0, ms=7)
        x += w + gap

    label(ax, 3.0, 45.6, "一个汉字要走三步", fs=7.2, color=SOFT, ha="left")

    # 第二例：英文
    ax.plot([3.0, 96.0], [20.0, 20.0], color="#eceae6", lw=0.8)
    ex = [("A", 3.0), ("U+0041", 28.0), ("41", 53.0), ("A", 78.0)]
    for i, ((txt, xx), fc) in enumerate(zip(ex, [PALE_2, PALE_BLUE, PALE, PALE_WARN])):
        box(ax, xx, 6.0, 19.0, 10.0, fc=fc, ec=LINE)
        label(ax, xx + 9.5, 11.0, txt, fs=8.6, color=INK)
        if i:
            arrow(ax, (xx - 5.2, 11.0), (xx - 0.4, 11.0),
                  color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 3.0, 2.2, "英文字母只占一个字节，UTF-8 因此与旧的 ASCII 文件完全兼容",
          fs=6.6, color=SOFT, ha="left")
    return save(fig, "04", "encoding.png")


def check():
    fig, ax = setup(5.3, 2.9)          # y: 0–54.7
    cols = [
        ("奇偶校验", ["加一个附加位", "让 1 的个数为奇数"], "能发现奇数个位出错", "1 位", PALE_2),
        ("CRC", ["整段数据做多项式除法", "把余数附在末尾"], "能发现成片的突发错误", "16—32 位", PALE_BLUE),
        ("哈希", ["把任意长度压成定长", "改动一处即面目全非"], "能确认内容没被改动", "128—256 位", PALE_WARN),
    ]
    w, gap = 28.6, 3.6
    x, y, h = 3.0, 12.0, 32.0
    for i, (name, how, what, size, fc) in enumerate(cols):
        box(ax, x, y, w, h, fc=fc, ec=LINE)
        label(ax, x + w / 2, y + h - 4.4, name, fs=8.6, color=INK, weight="bold")
        label(ax, x + w / 2, y + h - 10.4, how[0], fs=6.2, color=SOFT)
        label(ax, x + w / 2, y + h - 14.4, how[1], fs=6.2, color=SOFT)
        ax.plot([x + 3.0, x + w - 3.0], [y + 13.6, y + 13.6], color=LINE, lw=0.7)
        label(ax, x + w / 2, y + 9.4, what, fs=6.2, color=INK)
        label(ax, x + w / 2, y + 4.0, size, fs=6.8, color=ACCENT, weight="bold")
        x += w + gap

    label(ax, 3.0, 6.0, "越往右，附带的位数越多，能查出的问题也越多；三者都不能还原被改坏的内容",
          fs=6.6, color=SOFT, ha="left")
    return save(fig, "04", "check.png")


if __name__ == "__main__":
    byte_fig()
    encoding()
    check()
