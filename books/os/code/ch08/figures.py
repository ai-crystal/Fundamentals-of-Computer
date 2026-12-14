# -*- coding: utf-8 -*-
"""第八章插图：名字与索引节点、日志写入顺序、两种链接。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def name_inode():
    fig, ax = setup(5.3, 2.95)

    box(ax, 2.0, 16.0, 30.0, 34.0, fc=PALE_2, ec=LINE)
    label(ax, 17.0, 45.0, "目录（一张名字表）", fs=6.8, color=GREY)
    ax.plot([5.0, 29.0], [41.0, 41.0], color=LINE, lw=0.8)
    label(ax, 4.5, 36.0, "报告.md", fs=7.0, color=INK, ha="left")
    label(ax, 28.0, 36.0, "5271", fs=7.0, color=SOFT, ha="right")
    label(ax, 4.5, 30.0, "清单.txt", fs=7.0, color=INK, ha="left")
    label(ax, 28.0, 30.0, "5272", fs=7.0, color=SOFT, ha="right")
    label(ax, 4.5, 24.0, "旧稿.md", fs=7.0, color=INK, ha="left")
    label(ax, 28.0, 24.0, "5273", fs=7.0, color=SOFT, ha="right")

    box(ax, 42.0, 10.0, 26.0, 44.0, fc=PALE_BLUE, ec=LINE)
    label(ax, 55.0, 49.5, "索引节点 5271", fs=7.4, color=INK, weight="bold")
    ax.plot([44.5, 65.5], [45.5, 45.5], color=LINE, lw=0.8)
    fields = [("类型　普通文件", 41.0), ("大小　4.2 KB", 36.2),
              ("属主　1000", 31.4), ("改于　6 月 12 日", 26.6),
              ("链接数　1", 21.8), ("块指针　5 9 12 17…", 16.0)]
    for text, y in fields:
        label(ax, 55.0, y, text, fs=6.6, color=SOFT)

    arrow(ax, (32.0, 36.0), (41.5, 36.0), color=ACCENT, lw=1.1, ms=7)
    label(ax, 37.0, 39.5, "按编号", fs=6.2, color=ACCENT)

    blocks = [(42.0, "块 5"), (33.0, "块 9"), (24.0, "块 12"), (15.0, "块 17")]
    for y, text in blocks:
        box(ax, 76.0, y, 20.0, 7.5, text, fc=PALE, ec=LINE, fs=6.6, color=SOFT)
        arrow(ax, (68.5, y + 3.75), (75.5, y + 3.75), color=ACCENT_2, lw=0.9,
              ms=6)
    label(ax, 86.0, 52.5, "数据块（散落在盘上）", fs=6.8, color=GREY)
    return save(fig, "08", "name_inode.png")


def journal():
    fig, ax = setup(5.3, 3.4)

    left = [("① 写数据块", PALE), ("② 改索引节点", PALE), ("③ 改空闲位图", PALE),
            ("断电：结构自相矛盾", PALE_WARN)]
    right = [("① 写日志记录", PALE_2), ("② 日志落盘", PALE_2),
             ("③ 改正式结构", PALE_2), ("④ 清除日志", PALE_2)]

    label(ax, 24.0, 58.5, "直接改结构", fs=7.6, color=INK, weight="bold")
    label(ax, 76.0, 58.5, "先写日志", fs=7.6, color=INK, weight="bold")

    for i, (text, fc) in enumerate(left):
        y = 48.0 - i * 11.5
        color = WARN if i == 3 else SOFT
        box(ax, 4.0, y, 40.0, 9.0, text, fc=fc, ec=LINE, fs=7.0, color=color)
        if i < 3:
            arrow(ax, (24.0, y - 0.3), (24.0, y - 2.5), color=ACCENT_2, lw=0.9,
                  ms=6)

    for i, (text, fc) in enumerate(right):
        y = 48.0 - i * 11.5
        box(ax, 56.0, y, 40.0, 9.0, text, fc=fc, ec=LINE, fs=7.0, color=SOFT)
        if i < 3:
            arrow(ax, (76.0, y - 0.3), (76.0, y - 2.5), color=ACCENT_2, lw=0.9,
                  ms=6)

    label(ax, 24.0, 3.5, "重启只能全盘检查", fs=6.6, color=WARN)
    label(ax, 76.0, 3.5, "重启只重放日志，几秒完成", fs=6.6, color=ACCENT)
    return save(fig, "08", "journal.png")


def links():
    fig, ax = setup(5.3, 3.05)

    label(ax, 3.0, 53.0, "硬链接", fs=7.6, color=INK, ha="left", weight="bold")
    box(ax, 3.0, 38.0, 24.0, 8.0, "报告.md", fc=PALE_2, ec=LINE, fs=6.8,
        color=INK)
    box(ax, 3.0, 27.0, 24.0, 8.0, "备份/报告.md", fc=PALE_2, ec=LINE, fs=6.6,
        color=INK)
    box(ax, 36.0, 25.0, 24.0, 23.0, "索引节点 5271\n链接数 2", fc=PALE_BLUE,
        ec=LINE, fs=6.8, color=INK)
    box(ax, 68.0, 28.0, 28.0, 17.0, "同一份数据块", fc=PALE, ec=LINE, fs=6.8,
        color=SOFT)
    arrow(ax, (27.0, 42.0), (35.5, 39.5), color=ACCENT, lw=1.0, ms=7)
    arrow(ax, (27.0, 31.0), (35.5, 33.5), color=ACCENT, lw=1.0, ms=7)
    arrow(ax, (60.0, 36.5), (67.5, 36.5), color=ACCENT, lw=1.0, ms=7)

    label(ax, 3.0, 19.0, "软链接", fs=7.6, color=INK, ha="left", weight="bold")
    box(ax, 3.0, 5.0, 24.0, 8.0, "快捷方式", fc=PALE_2, ec=LINE, fs=6.8,
        color=INK)
    box(ax, 36.0, 3.0, 24.0, 12.0, "索引节点 5272\n内容是路径字符串", fc=PALE_WARN,
        ec=LINE, fs=6.4, color=SOFT)
    arrow(ax, (27.0, 9.0), (35.5, 9.0), color=ACCENT, lw=1.0, ms=7)

    arrow(ax, (48.0, 15.3), (48.0, 24.5), color=WARN, lw=1.0, ms=7, ls="--")
    label(ax, 50.0, 20.0, "按路径重新查找", fs=6.3, color=WARN, ha="left")
    return save(fig, "08", "links.png")


if __name__ == "__main__":
    name_inode()
    journal()
    links()
