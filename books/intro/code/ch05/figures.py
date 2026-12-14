# -*- coding: utf-8 -*-
"""第五章插图：从半加器到多位加法、芯片制造流程、处理器内部单元。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def adder():
    fig, ax = setup(5.3, 3.4)          # y: 0–64.2

    # 左：真值表
    label(ax, 4.0, 57.6, "一位加法的规则", fs=7.2, color=SOFT, ha="left")
    xs = [5.0, 12.0, 19.0, 27.0]
    heads = ["A", "B", "和", "进位"]
    for x, h in zip(xs, heads):
        label(ax, x + 2.4, 52.0, h, fs=6.8, color=GREY)
    ax.plot([4.0, 32.0], [50.0, 50.0], color=LINE, lw=0.8)
    rows = [("0", "0", "0", "0"), ("0", "1", "1", "0"),
            ("1", "0", "1", "0"), ("1", "1", "0", "1")]
    for i, r in enumerate(rows):
        yy = 46.0 - i * 4.2
        for x, v in zip(xs, r):
            label(ax, x + 2.4, yy, v, fs=7.2, color=INK)
    label(ax, 4.0, 28.4, "本位和 = A 异或 B", fs=6.8, color=ACCENT, ha="left")
    label(ax, 4.0, 24.4, "进位　 = A 与 B", fs=6.8, color=ACCENT, ha="left")

    ax.plot([36.0, 36.0], [22.0, 60.0], color="#eceae6", lw=0.9)

    # 右：半加器
    label(ax, 68.0, 57.6, "半加器就是两个门", fs=7.2, color=SOFT, ha="center")
    box(ax, 44.0, 44.0, 48.0, 8.0, fc=PALE_BLUE, ec=ACCENT_2)
    label(ax, 68.0, 48.0, "异或门　输出本位和", fs=7.4, color=INK)
    box(ax, 44.0, 33.0, 48.0, 8.0, fc=PALE_BLUE, ec=ACCENT_2)
    label(ax, 68.0, 37.0, "与门　　输出进位", fs=7.4, color=INK)
    label(ax, 68.0, 28.4, "两个门拿到同样的 A 和 B，各算一件事", fs=6.4, color=GREY)

    # 下：进位链
    label(ax, 4.0, 21.0, "八位加法器：进位从最低位一路传到最高位", fs=6.6,
          color=SOFT, ha="left")
    x, w = 4.0, 16.0
    for i in range(4):
        box(ax, x, 10.0, w, 8.0, fc="white", ec=LINE)
        label(ax, x + w / 2, 14.0, "全加器", fs=6.4, color=SOFT)
        if i:
            arrow(ax, (x - 6.1, 14.0), (x - 0.4, 14.0), color=WARN, lw=0.9, ms=6)
        x += w + 6.5
    label(ax, 12.0, 7.0, "低位", fs=6.2, color=GREY)
    label(ax, 79.5, 7.0, "高位", fs=6.2, color=GREY)
    label(ax, 47.0, 2.4, "位数越多，最高位要等的级数越多，这是最早被优化掉的部分",
          fs=6.4, color=GREY, ha="center")
    return save(fig, "05", "adder.png")


def fab():
    fig, ax = setup(5.3, 3.0)          # y: 0–56.6
    steps = [
        ("设计", ["写描述、跑仿真", "布局布线"], PALE_2),
        ("光刻", ["涂胶、曝光", "留下图案"], PALE_BLUE),
        ("蚀刻", ["刻出沟槽", "刻出通孔"], PALE),
        ("镀膜", ["长绝缘层", "铺金属连线"], PALE_WARN),
        ("封装", ["切割、连线", "装壳、测试"], PALE_2),
    ]
    w, gap = 16.0, 3.0
    x, y, h = 4.0, 26.0, 15.0
    for i, (name, notes, fc) in enumerate(steps):
        box(ax, x, y, w, h, fc=fc, ec=LINE)
        label(ax, x + w / 2, y + h - 4.0, name, fs=8.0, color=INK, weight="bold")
        label(ax, x + w / 2, y + 5.6, notes[0], fs=5.9, color=SOFT)
        label(ax, x + w / 2, y + 2.0, notes[1], fs=5.9, color=SOFT)
        if i:
            arrow(ax, (x - gap + 0.9, y + h / 2), (x - 0.4, y + h / 2),
                  color=ACCENT_2, lw=1.0, ms=7)
        x += w + gap

    # 循环标注
    ax.plot([31.0, 31.0], [26.0, 18.0], color=WARN, lw=0.9)
    ax.plot([31.0, 69.0], [18.0, 18.0], color=WARN, lw=0.9)
    arrow(ax, (69.0, 18.0), (69.0, 25.4), color=WARN, lw=0.9, ms=7)
    label(ax, 50.0, 20.6, "重复几十次，一层层叠起来", fs=6.4, color=WARN)

    ax.plot([3.0, 96.0], [14.4, 14.4], color=LINE, lw=0.8)
    label(ax, 3.0, 10.4, "光刻决定能画多细，蚀刻与掺杂决定电学性质，镀膜决定怎么连线，",
          fs=6.4, color=SOFT, ha="left")
    label(ax, 3.0, 5.6, "封装决定散热和对外通路。", fs=6.4, color=SOFT, ha="left")
    return save(fig, "05", "fab.png")


def cpu():
    fig, ax = setup(5.3, 3.15)         # y: 0–59.4

    # 前端
    box(ax, 3.0, 32.0, 17.0, 10.0, fc=PALE_BLUE, ec=ACCENT_2)
    label(ax, 11.5, 38.6, "取指", fs=7.6, color=INK)
    label(ax, 11.5, 34.6, "一级指令缓存", fs=5.9, color=GREY)
    box(ax, 24.0, 32.0, 17.0, 10.0, fc=PALE_BLUE, ec=ACCENT_2)
    label(ax, 32.5, 38.6, "译码", fs=7.6, color=INK)
    label(ax, 32.5, 34.6, "分支预测", fs=5.9, color=GREY)
    arrow(ax, (20.4, 37.0), (23.6, 37.0), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 11.5, 46.4, "前端", fs=6.6, color=ACCENT)
    label(ax, 3.0, 24.0, "前端把指令取进来，拆成微操作", fs=6.2, color=GREY, ha="left")
    label(ax, 3.0, 20.0, "后端按依赖关系调度执行", fs=6.2, color=GREY, ha="left")

    # 后端
    label(ax, 56.0, 57.0, "后端", fs=6.6, color=ACCENT)
    box(ax, 45.0, 46.0, 22.0, 8.0, fc=PALE, ec=LINE)
    label(ax, 56.0, 50.0, "调度（乱序）", fs=6.8, color=INK)
    box(ax, 45.0, 32.0, 10.0, 8.0, fc=PALE, ec=LINE)
    label(ax, 50.0, 36.0, "整数", fs=6.4, color=INK)
    box(ax, 57.0, 32.0, 10.0, 8.0, fc=PALE, ec=LINE)
    label(ax, 62.0, 36.0, "浮点", fs=6.4, color=INK)
    box(ax, 45.0, 18.0, 22.0, 8.0, fc=PALE, ec=LINE)
    label(ax, 56.0, 22.0, "访存与写回", fs=6.6, color=INK)
    arrow(ax, (41.4, 39.0), (44.6, 46.8), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (50.0, 45.6), (50.0, 40.4), color=ACCENT_2, lw=0.9, ms=6)
    arrow(ax, (62.0, 45.6), (62.0, 40.4), color=ACCENT_2, lw=0.9, ms=6)
    arrow(ax, (50.0, 31.6), (50.0, 26.4), color=ACCENT_2, lw=0.9, ms=6)
    arrow(ax, (62.0, 31.6), (62.0, 26.4), color=ACCENT_2, lw=0.9, ms=6)

    # 寄存器与缓存
    box(ax, 72.0, 36.0, 16.0, 18.0, fc="#e4e8ea", ec=LINE)
    label(ax, 80.0, 49.4, "寄存器堆", fs=6.4, color=INK)
    label(ax, 80.0, 43.4, "最快", fs=5.9, color=GREY)
    label(ax, 80.0, 40.4, "数量最少", fs=5.9, color=GREY)
    box(ax, 90.0, 42.0, 8.0, 14.0, fc=PALE_BLUE, ec="#9ab4c9")
    label(ax, 94.0, 49.0, "二级", fs=6.2, color=INK, rotation=-90)
    box(ax, 90.0, 24.0, 8.0, 14.0, fc=PALE_BLUE, ec="#9ab4c9")
    label(ax, 94.0, 31.0, "三级", fs=6.2, color=INK, rotation=-90)
    arrow(ax, (88.4, 46.0), (89.6, 47.4), color=ACCENT_2, lw=0.9, ms=6)
    arrow(ax, (94.0, 41.6), (94.0, 38.4), color=ACCENT_2, lw=0.9, ms=6)
    box(ax, 64.0, 8.0, 32.0, 9.0, fc=PALE_WARN, ec="#c9a08c")
    label(ax, 80.0, 12.5, "内存条与内存控制器", fs=6.2, color=INK)
    arrow(ax, (94.0, 23.6), (94.0, 17.4), color=WARN, lw=0.9, ms=6)
    return save(fig, "05", "cpu.png")


if __name__ == "__main__":
    adder()
    fab()
    cpu()
