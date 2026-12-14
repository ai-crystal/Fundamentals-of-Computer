# -*- coding: utf-8 -*-
"""第六章插图：提交链、分支与合并、合并冲突。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)

def history():
    fig, ax = setup(5.3, 2.7)

    commits = [
        ("初始化仓库", "7c02e15"),
        ("加订单表", "b41d8a3"),
        ("修正金额误差", "e9f3c07"),
        ("加导出功能", "a76b2d1"),
    ]
    xs = [2.0, 26.5, 51.0, 75.5]
    w, h, y0 = 21.0, 15.0, 26.0
    for i, ((msg, sha), x) in enumerate(zip(commits, xs)):
        last = i == len(commits) - 1
        box(ax, x, y0, w, h, fc=PALE_BLUE if last else PALE,
            ec=ACCENT_2 if last else LINE, radius=0.6)
        label(ax, x + w / 2, y0 + h - 4.4, msg, fs=7.0, color=INK)
        label(ax, x + w / 2, y0 + 4.6, sha, fs=6.2, color=GREY)

    for i in range(3):
        arrow(ax, (xs[i + 1], y0 + h / 2), (xs[i] + w, y0 + h / 2),
              color=ACCENT, lw=1.1, ms=8)

    label(ax, 86.0, y0 + h + 5.2, "HEAD", fs=7.0, color=ACCENT, weight="bold")
    arrow(ax, (86.0, y0 + h + 3.4), (86.0, y0 + h + 0.4),
          color=ACCENT, lw=0.9, ms=6)

    ax.plot([2.0, 96.5], [17.0, 17.0], color=LINE, lw=0.8)
    for x in xs:
        ax.plot([x + w / 2, x + w / 2], [17.0, 18.4], color=LINE, lw=0.7)
    label(ax, 2.0, 11.0, "箭头指向上一个提交，每个方框是那一刻的完整状态",
          fs=6.6, color=SOFT, ha="left")
    label(ax, 2.0, 4.6, "编号由内容算出，改动任一处，它和之后的所有编号都要重算",
          fs=6.6, color=ACCENT, ha="left")
    return save(fig, "06", "history.png")


def branch():
    fig, ax = setup(5.3, 2.6)

    def dot(x, y, hot=False, fs=6.2, txt=None):
        ax.plot([x], [y], marker="o", ms=5.2 if hot else 4.6,
                color=ACCENT if hot else ACCENT_2, zorder=5)
        if txt:
            label(ax, x, y, txt, fs=fs, color="white", zorder=6)

    # 主线
    ax.plot([6.0, 94.0], [18.0, 18.0], color=LINE, lw=1.4, zorder=1)
    for x in (6.0, 30.0, 74.0, 92.0):
        dot(x, 18.0)
    # 分支
    ax.plot([30.0, 44.0], [18.0, 33.0], color=ACCENT_2, lw=1.3, zorder=1)
    ax.plot([44.0, 60.0], [33.0, 33.0], color=ACCENT_2, lw=1.3, zorder=1)
    ax.plot([60.0, 74.0], [33.0, 18.0], color=ACCENT_2, lw=1.3, zorder=1)
    for x in (44.0, 60.0):
        dot(x, 33.0)
    dot(30.0, 18.0, hot=True)
    dot(74.0, 18.0, hot=True)

    label(ax, 6.0, 12.0, "主线", fs=6.8, color=SOFT)
    label(ax, 52.0, 38.4, "功能分支", fs=6.8, color=ACCENT_2)
    label(ax, 30.0, 10.6, "共同祖先", fs=6.6, color=ACCENT)
    label(ax, 74.0, 10.6, "合并", fs=6.6, color=ACCENT)
    label(ax, 50.0, 25.0, "两边都往前走了", fs=6.4, color=GREY, ha="center")

    return save(fig, "06", "branch.png")


def conflict():
    fig, ax = setup(5.3, 3.2)

    def panel(x, y, w, h, title, lines, hl=None, ec=LINE, fc="white",
              tcolor=INK, mark=None):
        box(ax, x, y, w, h, fc=fc, ec=ec, lw=0.9, radius=0.5)
        label(ax, x + 2.0, y + h - 3.4, title, fs=6.8, color=tcolor, ha="left")
        for i, ln in enumerate(lines):
            ly = y + h - 9.0 - i * 5.6
            if hl is not None and i == hl:
                rect(ax, x + 1.4, ly - 2.1, w - 2.8, 4.8, fc=PALE_WARN,
                     zorder=3)
            color = WARN if (mark and i in mark) else INK
            label(ax, x + 2.0, ly, ln, fs=6.4, color=color, ha="left",
                  zorder=4)

    body_a = ["cache = {}", "timeout = 30", "retry = 3"]
    body_b = ["cache = {}", "timeout = 60", "retry = 3"]
    panel(2.0, 32.0, 42.0, 22.0, "甲的分支：超时改成 30", body_a, hl=1,
          ec=ACCENT_2)
    panel(2.0, 4.0, 42.0, 22.0, "乙的分支：超时改成 60", body_b, hl=1,
          ec=ACCENT_2)

    merged = ["<<<<<<< 甲", "timeout = 30", "=======", "timeout = 60",
              ">>>>>>> 乙"]
    panel(54.0, 6.0, 44.0, 44.0, "合并后的文件", merged, ec=WARN,
          fc=PALE_2, tcolor=WARN, mark=(0, 2, 4))

    arrow(ax, (44.6, 44.0), (53.4, 38.4), color=ACCENT_2, lw=0.9, ms=7)
    arrow(ax, (44.6, 15.0), (53.4, 20.0), color=ACCENT_2, lw=0.9, ms=7)

    label(ax, 2.0, 58.6, "同一行被改成两个值，工具没有依据判断该留哪个",
          fs=6.6, color=SOFT, ha="left")
    label(ax, 54.0, 2.0, "选定后删掉标记再提交", fs=6.2, color=GREY, ha="left")
    return save(fig, "06", "conflict.png")


if __name__ == "__main__":
    history()
    branch()
    conflict()
