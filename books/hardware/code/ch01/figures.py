# -*- coding: utf-8 -*-
"""第一章插图：主板上部件的连接、一次点击的路径。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def layout():
    fig, ax = setup(5.3, 3.55)

    rect(ax, 1.6, 19.0, 96.8, 44.5, fc=PALE_2, ec=LINE, lw=1.0)
    label(ax, 3.6, 61.0, "主板", fs=8.0, color=GREY, ha="left", weight="bold")

    # 电源
    box(ax, 37.5, 2.4, 25.0, 10.0, fc=PALE_WARN, ec=LINE)
    label(ax, 50.0, 9.0, "电源", fs=8.6, color=INK, weight="bold")
    label(ax, 50.0, 5.4, "交流变 12V / 5V / 3.3V", fs=6.2, color=SOFT)
    arrow(ax, (50.0, 12.4), (50.0, 19.0), color=ACCENT, lw=1.1)
    label(ax, 51.4, 15.6, "24 针与 8 针供电", fs=6.3, color=GREY, ha="left")

    # 处理器与散热器
    box(ax, 38.0, 37.5, 23.0, 13.0, fc=PALE_BLUE, ec=ACCENT_2, lw=1.1)
    label(ax, 49.5, 45.6, "处理器", fs=9.0, color=INK, weight="bold")
    label(ax, 49.5, 41.4, "取指、解码、运算", fs=6.4, color=SOFT)

    box(ax, 38.0, 52.2, 23.0, 8.4, fc="#e4e8ea", ec=LINE)
    label(ax, 49.5, 57.9, "散热器与风扇", fs=7.4, color=SOFT)
    label(ax, 49.5, 54.6, "把硅片的热带走", fs=6.2, color=GREY)

    # 内存
    box(ax, 4.5, 38.0, 21.0, 11.5, fc=PALE, ec=LINE)
    label(ax, 15.0, 46.2, "内存条", fs=8.4, color=INK, weight="bold")
    label(ax, 15.0, 42.2, "双通道 2×8GB", fs=6.3, color=SOFT)
    arrow(ax, (25.8, 43.8), (37.7, 43.8), color=ACCENT_2, lw=1.0,
          style="<|-|>", ms=7)
    label(ax, 31.7, 46.0, "内存通道", fs=6.2, color=GREY)

    # 显卡
    box(ax, 73.5, 37.5, 23.0, 12.0, fc=PALE_WARN, ec=LINE)
    label(ax, 85.0, 45.6, "显卡", fs=8.6, color=INK, weight="bold")
    label(ax, 85.0, 41.6, "GPU 与显存", fs=6.3, color=SOFT)
    arrow(ax, (61.3, 43.8), (73.2, 43.8), color=ACCENT_2, lw=1.0,
          style="<|-|>", ms=7)
    label(ax, 67.2, 46.0, "PCIe x16", fs=6.2, color=GREY)

    # 芯片组与慢速设备
    box(ax, 47.0, 23.0, 21.0, 9.5, fc=PALE, ec=LINE)
    label(ax, 57.5, 27.8, "芯片组", fs=8.2, color=INK, weight="bold")
    arrow(ax, (57.5, 32.7), (57.5, 37.2), color=ACCENT_2, lw=1.0,
          style="<|-|>", ms=7)
    label(ax, 58.8, 35.0, "片内链路", fs=6.2, color=GREY, ha="left")

    box(ax, 3.6, 23.0, 22.0, 9.5, fc=PALE, ec=LINE)
    label(ax, 14.6, 27.8, "固态硬盘", fs=8.2, color=INK, weight="bold")
    arrow(ax, (25.9, 27.8), (46.7, 27.8), color=ACCENT_2, lw=1.0,
          style="<|-|>", ms=7)
    label(ax, 36.3, 29.9, "PCIe x4 或 SATA", fs=6.2, color=GREY)

    box(ax, 74.5, 23.0, 20.5, 9.5, fc=PALE, ec=LINE)
    label(ax, 84.8, 27.8, "USB　网口　音频", fs=7.0, color=SOFT)
    arrow(ax, (68.3, 27.8), (74.2, 27.8), color=ACCENT_2, lw=1.0, ms=7)

    return save(fig, "01", "layout.png")


def path():
    fig, ax = setup(5.3, 2.95)

    stages = [
        ("硬盘", "读出文件", "几十微秒"),
        ("内存", "放指令与数据", "几十纳秒"),
        ("处理器", "解码与排版", "约一纳秒"),
        ("显卡", "算像素颜色", "每帧数毫秒"),
        ("显示接口", "变成电信号", "每秒 60 帧"),
        ("显示器", "液晶偏转", "十几毫秒"),
    ]
    w, gap = 14.0, 2.2
    x = 2.2
    for i, (name, note, t) in enumerate(stages):
        fc = PALE_BLUE if i == 2 else (PALE_WARN if i == 3 else PALE)
        box(ax, x, 33.0, w, 14.5, fc=fc, ec=LINE)
        label(ax, x + w / 2, 43.2, name, fs=8.0, color=INK, weight="bold")
        label(ax, x + w / 2, 38.4, note, fs=5.4, color=SOFT)
        label(ax, x + w / 2, 28.9, t, fs=6.0, color=GREY)
        if i < len(stages) - 1:
            arrow(ax, (x + w + 0.2, 40.2), (x + w + gap - 0.2, 40.2),
                  color=ACCENT_2, lw=1.0, ms=7)
        x += w + gap

    # 对数刻度尺
    label(ax, 1.8, 17.4, "同一条链上的时间尺度（对数）", fs=6.4, color=GREY,
          ha="left")
    x0, x1, y = 1.8, 96.0, 12.0
    ax.plot([x0, x1], [y, y], color="#9aa7b4", lw=0.9)
    ticks = [(0, "1 纳秒"), (2, "100 纳秒"), (4.5, "30 微秒"),
             (6, "1 毫秒"), (7, "10 毫秒")]
    for dec, txt in ticks:
        px = x0 + (x1 - x0) * dec / 7.0
        ax.plot([px, px], [y - 1.0, y + 1.0], color="#9aa7b4", lw=0.9)
        label(ax, px, 8.0, txt, fs=6.0, color=GREY)

    label(ax, 1.8, 2.6, "最慢的一跳与最快的一跳相差六个数量级，等待就藏在这条链的缝隙里",
          fs=6.4, color=GREY, ha="left")
    return save(fig, "01", "path.png")


if __name__ == "__main__":
    layout()
    path()
