# -*- coding: utf-8 -*-
"""第七章插图：构建的四个阶段、进程地址空间、三种执行方式。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def build():
    fig, ax = setup(5.3, 3.6)          # y: 0–67.9
    rows = [
        ("hello.c", "源代码，人写的文本", PALE_2),
        ("hello.i", "预处理后，头文件已展开", PALE),
        ("hello.s", "汇编代码，助记符", PALE_BLUE),
        ("hello.o", "目标文件，地址还没定", PALE_BLUE),
        ("hello", "可执行文件，加载即可运行", PALE_WARN),
    ]
    stages = ["预处理", "编译", "汇编", "链接"]
    y, h, gap = 59.0, 8.4, 4.6
    for i, (name, note, fc) in enumerate(rows):
        box(ax, 6.0, y, 58.0, h, fc=fc, ec=LINE)
        label(ax, 10.0, y + h / 2, name, fs=8.2, color=INK, ha="left",
              weight="bold")
        label(ax, 61.0, y + h / 2, note, fs=6.4, color=GREY, ha="right")
        if i < len(stages):
            arrow(ax, (35.0, y - 0.3), (35.0, y - gap + 0.5),
                  color=ACCENT_2, lw=1.1, ms=7)
            label(ax, 39.4, y - gap / 2 - 0.2, stages[i], fs=6.4, color=ACCENT)
        y -= (h + gap)

    label(ax, 6.0, 1.6, "每一步都留下一个文件，出错时可以从中间停下来看",
          fs=6.6, color=SOFT, ha="left")
    return save(fig, "07", "build.png")


def layout():
    fig, ax = setup(5.3, 3.5)          # y: 0–66.0
    x, w = 26.0, 30.0

    # 栈
    box(ax, x, 44.0, w, 16.0, fc=PALE_WARN, ec="#c9a08c")
    label(ax, x + w / 2, 55.0, "栈", fs=8.4, color=INK, weight="bold")
    label(ax, x + w / 2, 49.4, "参数、返回地址", fs=6.2, color=GREY)
    label(ax, x + w / 2, 46.2, "局部变量", fs=6.2, color=GREY)

    # 留白
    label(ax, x + w / 2, 39.4, "未映射的空白", fs=6.2, color=GREY)

    # 堆
    box(ax, x, 24.0, w, 12.0, fc=PALE, ec=LINE)
    label(ax, x + w / 2, 32.6, "堆", fs=8.4, color=INK, weight="bold")
    label(ax, x + w / 2, 27.6, "运行中申请的内存", fs=6.2, color=GREY)

    # 数据段
    box(ax, x, 15.0, w, 9.0, fc=PALE_BLUE, ec="#9ab4c9")
    label(ax, x + w / 2, 21.4, "数据段", fs=7.6, color=INK, weight="bold")
    label(ax, x + w / 2, 17.4, "全局变量与静态变量", fs=6.0, color=GREY)

    # 代码段
    box(ax, x, 5.0, w, 10.0, fc="#e4e8ea", ec=LINE)
    label(ax, x + w / 2, 12.2, "代码段", fs=7.6, color=INK, weight="bold")
    label(ax, x + w / 2, 8.0, "机器指令，只读", fs=6.0, color=GREY)

    # 增长方向
    arrow(ax, (20.0, 50.0), (20.0, 42.0), color=WARN, lw=1.1, ms=8)
    label(ax, 17.6, 46.0, "向下长", fs=6.0, color=WARN, ha="right")
    arrow(ax, (20.0, 28.0), (20.0, 37.0), color=ACCENT, lw=1.1, ms=8)
    label(ax, 17.6, 32.0, "向上长", fs=6.0, color=ACCENT, ha="right")

    # 地址刻度
    ax.plot([58.4, 60.0], [5.0, 5.0], color=GREY, lw=0.8)
    label(ax, 61.0, 5.0, "低地址", fs=6.0, color=GREY, ha="left")
    ax.plot([58.4, 60.0], [60.0, 60.0], color=GREY, lw=0.8)
    label(ax, 61.0, 60.0, "高地址", fs=6.0, color=GREY, ha="left")

    label(ax, 26.0, 1.6, "每个进程都以为自己独占这样一整片空间，实际由页表映射到物理内存",
          fs=6.4, color=SOFT, ha="left")
    return save(fig, "07", "layout.png")


def exec_paths():
    fig, ax = setup(5.3, 3.0)          # y: 0–56.6
    cols = [
        ("提前编译", ["发布前编译", "得到机器码", "运行时直接执行"], PALE_BLUE),
        ("解释执行", ["发布的只是字节码", "运行时逐条解释", "每条都要判断一次"], PALE_2),
        ("即时编译", ["发布的也是字节码", "先解释并统计热点", "热点编译成机器码"], PALE_WARN),
    ]
    w, gap = 28.6, 3.6
    x = 3.0
    for i, (name, steps, fc) in enumerate(cols):
        box(ax, x, 20.0, w, 32.0, fc=fc, ec=LINE)
        label(ax, x + w / 2, 46.4, name, fs=8.4, color=INK, weight="bold")
        ax.plot([x + 4.0, x + w - 4.0], [42.6, 42.6], color=LINE, lw=0.7)
        for j, s in enumerate(steps):
            label(ax, x + w / 2, 37.4 - j * 5.6, s, fs=6.3, color=SOFT)
            if j < len(steps) - 1:
                arrow(ax, (x + w / 2, 34.9 - j * 5.6),
                      (x + w / 2, 33.9 - j * 5.6), color="#9aa7b4",
                      lw=0.7, ms=5)
        x += w + gap

    label(ax, 3.0, 13.0, "启动速度上，提前编译最快，即时编译要先热身一段时间",
          fs=6.4, color=SOFT, ha="left")
    label(ax, 3.0, 8.0, "跑起来之后，即时编译接近提前编译，解释执行慢一个量级",
          fs=6.4, color=SOFT, ha="left")
    label(ax, 3.0, 3.0, "换平台时，解释与即时编译不用改程序，提前编译要重新编译一次",
          fs=6.4, color=SOFT, ha="left")
    return save(fig, "07", "exec.png")


if __name__ == "__main__":
    build()
    layout()
    exec_paths()
