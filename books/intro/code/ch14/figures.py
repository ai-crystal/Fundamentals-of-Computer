# -*- coding: utf-8 -*-
"""第十四章插图：两种做法、神经网络分层、端与云的取舍。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def two_ways():
    fig, ax = setup(5.3, 3.1)
    label(ax, 24.0, 52.0, "传统程序", fs=7.8, color=INK, weight="bold")
    label(ax, 74.0, 52.0, "机器学习", fs=7.8, color=INK, weight="bold")
    ax.plot([49.5, 49.5], [6.0, 50.0], color=LINE, lw=0.8)

    box(ax, 3.0, 38.0, 18.0, 8.0, fc=PALE, ec=LINE, text="数据", fs=6.6,
        color=SOFT)
    box(ax, 26.0, 38.0, 18.0, 8.0, fc=PALE_BLUE, ec=LINE, text="规则", fs=6.6,
        color=BLUE)
    box(ax, 9.0, 22.0, 28.0, 9.0, fc="white", ec=ACCENT_2, lw=0.9,
        text="照规则一步步算", fs=6.2, color=BLUE)
    box(ax, 14.0, 7.0, 18.0, 8.0, fc=PALE_WARN, ec=LINE, text="答案", fs=6.6,
        color=WARN)
    arrow(ax, (12.0, 37.6), (16.0, 31.4), color=ACCENT_2, lw=0.9, ms=6)
    arrow(ax, (35.0, 37.6), (31.0, 31.4), color=ACCENT_2, lw=0.9, ms=6)
    arrow(ax, (23.0, 21.6), (23.0, 15.4), color=ACCENT_2, lw=0.9, ms=6)

    box(ax, 52.0, 38.0, 18.0, 8.0, fc=PALE, ec=LINE, text="数据", fs=6.6,
        color=SOFT)
    box(ax, 75.0, 38.0, 18.0, 8.0, fc=PALE_WARN, ec=LINE, text="答案", fs=6.6,
        color=WARN)
    box(ax, 58.0, 22.0, 28.0, 9.0, fc="white", ec=WARN, lw=0.9,
        text="调参数，反复试算", fs=6.2, color=WARN)
    box(ax, 63.0, 7.0, 18.0, 8.0, fc=PALE_BLUE, ec=LINE, text="规则", fs=6.6,
        color=BLUE)
    arrow(ax, (61.0, 37.6), (65.0, 31.4), color=WARN, lw=0.9, ms=6)
    arrow(ax, (84.0, 37.6), (80.0, 31.4), color=WARN, lw=0.9, ms=6)
    arrow(ax, (72.0, 21.6), (72.0, 15.4), color=WARN, lw=0.9, ms=6)

    label(ax, 23.0, 2.4, "规则是人写的，改一次要改代码", fs=6.4, color=GREY)
    label(ax, 73.0, 2.4, "规则从例子里长出来，是一堆数字", fs=6.4, color=GREY)
    return save(fig, "14", "two_ways.png")


def network():
    fig, ax = setup(5.3, 3.2)
    layers = [(14.0, 4), (38.0, 5), (62.0, 5), (86.0, 3)]
    ys = {}
    for x, n in layers:
        span = 40.0
        step = span / (n - 1)
        ys[x] = [10.0 + i * step for i in range(n)]
        for y in ys[x]:
            rect(ax, x - 1.5, y - 1.5, 3.0, 3.0, fc="white",
                 ec=ACCENT_2, lw=0.8, zorder=4)

    order = [x for x, _ in layers]
    for a, b in zip(order, order[1:]):
        for ya in ys[a]:
            for yb in ys[b]:
                ax.plot([a + 1.5, b - 1.5], [ya, yb], color="#c8d2dc",
                        lw=0.5, zorder=2)

    names = ["输入", "第一层", "第二层", "输出"]
    for (x, _), name in zip(layers, names):
        label(ax, x, 54.6, name, fs=6.6, color=GREY)
    label(ax, 50.0, 4.0, "每条连线的强弱就是一个权重，训练调的就是它们", fs=6.6,
          color=GREY)
    return save(fig, "14", "network.png")


def edge_cloud():
    fig, ax = setup(5.3, 3.0)
    box(ax, 3.0, 20.0, 20.0, 12.0, fc=PALE_BLUE, ec=LINE, text="一个请求",
        fs=6.8, color=BLUE)
    box(ax, 30.0, 24.0, 16.0, 8.0, fc="white", ec=ACCENT_2, lw=0.9,
        text="本地够不够", fs=6.0, color=BLUE)
    arrow(ax, (23.4, 26.0), (29.6, 28.0), color=ACCENT_2, lw=0.9, ms=6)

    box(ax, 30.0, 42.0, 26.0, 9.0, fc=PALE, ec=LINE, text="本地小模型", fs=6.6,
        color=SOFT)
    box(ax, 30.0, 8.0, 26.0, 9.0, fc=PALE_WARN, ec=WARN, lw=0.9,
        text="云端大模型", fs=6.6, color=WARN)
    arrow(ax, (38.0, 32.0), (42.0, 41.6), color=ACCENT_2, lw=0.9, ms=6)
    arrow(ax, (38.0, 24.0), (42.0, 17.4), color=WARN, lw=0.9, ms=6)
    label(ax, 41.4, 36.0, "够用", fs=6.0, color=ACCENT_2, ha="left")
    label(ax, 41.4, 20.0, "不够", fs=6.0, color=WARN, ha="left")

    label(ax, 66.0, 46.6, "隐私好　响应快　离线可用", fs=6.4, color=SOFT, ha="left")
    label(ax, 66.0, 12.6, "模型大　要联网　按量计费", fs=6.4, color=SOFT, ha="left")
    label(ax, 66.0, 30.0, "分工的位置", fs=6.2, color=GREY, ha="left")
    label(ax, 66.0, 25.6, "由延迟和隐私决定", fs=6.2, color=GREY, ha="left")
    return save(fig, "14", "edge_cloud.png")


if __name__ == "__main__":
    two_ways()
    network()
    edge_cloud()
