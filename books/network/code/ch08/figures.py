# -*- coding: utf-8 -*-
"""第八章插图：串行与多路复用的时间线、CDN 的三种走向、首屏各阶段耗时。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def pipeline():
    fig, ax = setup(5.3, 3.4)

    # HTTP/1.1
    label(ax, 2.0, 55.0, "HTTP/1.1", fs=8.4, color=INK, ha="left", weight="bold")
    label(ax, 2.0, 49.0, "一条连接排队", fs=6.6, color=GREY, ha="left")
    blocks = [(26.0, 17.0, "请求 1", PALE_BLUE),
              (43.6, 17.0, "请求 2", PALE),
              (61.2, 30.6, "请求 3（慢）", PALE_WARN)]
    for x, w, txt, fc in blocks:
        box(ax, x, 44.0, w, 9.0, fc=fc, ec=LINE)
        label(ax, x + w / 2, 48.5, txt, fs=7.6, color=INK)
    label(ax, 26.0, 38.6, "后面的请求要等前面回来", fs=6.4, color=WARN, ha="left")

    # HTTP/2
    label(ax, 2.0, 32.4, "HTTP/2", fs=8.4, color=INK, ha="left", weight="bold")
    label(ax, 2.0, 26.8, "一条连接并行", fs=6.6, color=GREY, ha="left")
    lanes = [(18.6, "流 1", PALE_BLUE), (12.2, "流 2", PALE), (5.8, "流 3", PALE_WARN)]
    frames = [
        [(30.0, 6.0), (42.0, 6.0), (54.0, 6.0), (66.0, 6.0), (78.0, 6.0)],
        [(36.0, 6.0), (48.0, 6.0), (60.0, 6.0), (72.0, 6.0), (84.0, 6.0)],
        [(30.0, 4.0), (39.0, 6.0), (51.0, 6.0), (63.0, 6.0), (75.0, 6.0)],
    ]
    for (y, name, fc), row in zip(lanes, frames):
        label(ax, 2.0, y + 2.6, name, fs=6.8, color=GREY, ha="left")
        for x, w in row:
            box(ax, x, y, w, 5.2, fc=fc, ec=LINE, radius=0.5)

    # 时间轴
    arrow(ax, (26.0, 2.6), (92.0, 2.6), color=GREY, lw=0.9, ms=6)
    label(ax, 95.0, 2.6, "时间", fs=6.6, color=GREY, ha="left")
    return save(fig, "08", "pipeline.png")


def cdn():
    fig, ax = setup(5.3, 3.2)

    box(ax, 2.0, 30.0, 16.0, 12.0, fc=PALE_2, ec=LINE)
    label(ax, 10.0, 36.0, "用户", fs=8.6, color=INK)

    box(ax, 28.0, 26.0, 26.0, 22.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 41.0, 43.0, "CDN 边缘节点", fs=7.8, color=INK, weight="bold")
    ax.plot([32.0, 50.0], [38.6, 38.6], color=LINE, lw=0.7)
    label(ax, 41.0, 34.0, "缓存热门内容", fs=6.8, color=SOFT)
    label(ax, 41.0, 29.6, "离用户几十公里", fs=6.8, color=SOFT)

    box(ax, 72.0, 26.0, 26.0, 22.0, fc=PALE, ec=LINE)
    label(ax, 85.0, 43.0, "源站", fs=8.6, color=INK, weight="bold")
    ax.plot([76.0, 94.0], [38.6, 38.6], color=LINE, lw=0.7)
    label(ax, 85.0, 34.0, "数据库与程序", fs=6.8, color=SOFT)
    label(ax, 85.0, 29.6, "内容的唯一原件", fs=6.8, color=SOFT)

    arrow(ax, (18.0, 38.0), (28.0, 38.0), color=ACCENT, lw=1.2)
    label(ax, 23.0, 41.0, "①", fs=8.0, color=ACCENT, weight="bold")

    arrow(ax, (54.0, 42.0), (72.0, 42.0), color=ACCENT_2, lw=1.1)
    label(ax, 63.0, 45.0, "②", fs=8.0, color=ACCENT_2, weight="bold")
    arrow(ax, (72.0, 33.0), (54.0, 33.0), color=ACCENT_2, lw=0.9,
          ls=(0, (3, 2)), ms=6)
    label(ax, 63.0, 30.4, "取回并存下副本", fs=6.2, color=ACCENT_2)

    # 动态内容绕到源站
    ax.plot([10.0, 10.0], [30.0, 14.0], color=WARN, lw=1.0, ls=(0, (3, 2)))
    ax.plot([10.0, 85.0], [14.0, 14.0], color=WARN, lw=1.0, ls=(0, (3, 2)))
    arrow(ax, (85.0, 14.0), (85.0, 26.0), color=WARN, lw=1.0, ls=(0, (3, 2)))
    label(ax, 12.0, 17.0, "③", fs=8.0, color=WARN, ha="left", weight="bold")

    label(ax, 2.0, 6.0, "① 命中缓存，边缘直接返回", fs=6.8, color=SOFT, ha="left")
    label(ax, 2.0, 2.6, "② 未命中则回源　③ 动态内容每次都穿透", fs=6.8,
          color=SOFT, ha="left")
    return save(fig, "08", "cdn.png")


def waterfall():
    fig, ax = setup(5.3, 3.5)

    label(ax, 2.0, 60.5, "阶段", fs=7.0, color=GREY, ha="left")
    label(ax, 30.0, 60.5, "相对耗时", fs=7.0, color=GREY, ha="left")

    rows = [
        ("解析域名", 7.0, "几十毫秒", PALE_BLUE),
        ("建立连接", 6.0, "一个往返", PALE_BLUE),
        ("协商加密", 8.0, "一个往返", PALE_BLUE),
        ("等首字节", 20.0, "几十到几百毫秒", PALE_WARN),
        ("下载 HTML", 9.0, "随页面大小", PALE),
        ("取样式与脚本", 26.0, "最容易被第三方拖慢", PALE_WARN),
        ("布局与绘制", 10.0, "几十毫秒", PALE),
    ]
    y = 52.0
    for name, w, note, fc in rows:
        label(ax, 2.0, y + 2.4, name, fs=7.4, color=INK, ha="left")
        box(ax, 30.0, y, w, 4.8, fc=fc, ec=LINE, radius=0.4)
        label(ax, 30.0 + w + 2.0, y + 2.4, note, fs=6.3, color=SOFT, ha="left")
        y -= 7.2

    arrow(ax, (30.0, 3.2), (90.0, 3.2), color=GREY, lw=0.9, ms=6)
    label(ax, 93.0, 3.2, "时间", fs=6.6, color=GREY, ha="left")
    return save(fig, "08", "waterfall.png")


if __name__ == "__main__":
    pipeline()
    cdn()
    waterfall()
