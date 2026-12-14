# -*- coding: utf-8 -*-
"""第十二章插图：像素结构、渲染流程、帧间预测。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def pixel():
    fig, ax = setup(5.3, 2.8)
    label(ax, 18.0, 44.0, "一个像素", fs=6.8, color=GREY)
    label(ax, 57.0, 44.0, "屏幕上的颜色", fs=6.8, color=GREY)

    box(ax, 6.0, 14.0, 24.0, 26.0, fc="white", ec=LINE)
    bars = [("#c0392b", 1.0), ("#27ae60", 0.58), ("#2f6fb0", 0.26)]
    x = 7.6
    for color, alpha in bars:
        rect(ax, x, 15.0, 6.4, 24.0, fc=color, alpha=alpha, zorder=2)
        x += 7.6
    label(ax, 18.0, 10.4, "R 255　G 148　B 66", fs=6.2, color=SOFT)

    arrow(ax, (31.4, 27.0), (42.6, 27.0), color=ACCENT_2, lw=0.9, ms=7)
    box(ax, 44.0, 16.0, 26.0, 22.0, fc="#ff9442", ec=LINE)
    label(ax, 57.0, 11.0, "#FF9442", fs=6.0, color=SOFT)
    label(ax, 57.0, 6.0, "三组八位数合成一个颜色", fs=6.2, color=GREY)
    return save(fig, "12", "pixel.png")


def pipeline():
    fig, ax = setup(5.3, 2.4)
    stages = [("几何输入", "模型与顶点"), ("顶点变换", "摆位、投影"),
              ("光栅化", "覆盖哪些像素"), ("逐像素着色", "光照与纹理"),
              ("帧缓冲", "等屏幕读取")]
    x = 1.5
    for name, note in stages:
        box(ax, x, 17.0, 16.0, 17.0, fc=PALE, ec=LINE)
        label(ax, x + 8.0, 29.4, name, fs=6.8, color=INK, weight="bold")
        label(ax, x + 8.0, 22.4, note, fs=5.9, color=GREY)
        x += 20.5

    for i in range(4):
        x1 = 1.5 + i * 20.5 + 16.2
        arrow(ax, (x1, 25.5), (x1 + 3.4, 25.5), color=ACCENT_2, lw=0.9, ms=6)

    label(ax, 50.0, 7.0, "每一步都作用在成千上万个数据上，可以拆给许多核心同时算",
          fs=6.6, color=GREY)
    return save(fig, "12", "pipeline.png")


def frames():
    fig, ax = setup(5.3, 3.0)
    pairs = [(4.0, 10.0, "第 N 帧", "完整记录"), (34.0, 44.0, "第 N+1 帧", "只记变化")]
    for x, sq, tag, note in pairs:
        box(ax, x, 40.0, 22.0, 16.0, fc="white", ec=LINE)
        rect(ax, sq, 45.0, 6.0, 6.0, fc=INK, zorder=3)
        label(ax, x + 11.0, 37.0, tag, fs=6.4, color=GREY)
        label(ax, x + 11.0, 33.4, note, fs=6.2, color=SOFT)

    arrow(ax, (26.4, 48.0), (33.6, 48.0), color=ACCENT, lw=1.0, ms=7)
    label(ax, 30.0, 51.4, "差分", fs=6.2, color=ACCENT)

    label(ax, 62.0, 48.0, "两帧的体积相差", fs=6.4, color=SOFT, ha="left")
    label(ax, 62.0, 43.6, "几十倍，几百帧连起来", fs=6.4, color=SOFT, ha="left")
    label(ax, 62.0, 39.2, "就是几十分钟的视频", fs=6.4, color=SOFT, ha="left")

    kinds = ["I", "P", "P", "P", "I", "P", "P", "P"]
    x = 4.0
    for k in kinds:
        if k == "I":
            box(ax, x, 10.0, 10.4, 8.0, fc=ACCENT, ec=ACCENT)
            label(ax, x + 5.2, 14.0, k, fs=6.6, color="white")
        else:
            box(ax, x, 10.0, 10.4, 8.0, fc=PALE_BLUE, ec=ACCENT_2, lw=0.8)
            label(ax, x + 5.2, 14.0, k, fs=6.6, color=BLUE)
        x += 11.7

    label(ax, 50.0, 3.4, "完整帧定期插入，中间的帧参考它，拖动进度条时从最近的完整帧开始解",
          fs=6.4, color=GREY)
    return save(fig, "12", "frames.png")


if __name__ == "__main__":
    pixel()
    pipeline()
    frames()
