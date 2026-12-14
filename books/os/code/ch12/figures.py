# -*- coding: utf-8 -*-
"""第十二章插图：目录树与路径、三个口与管道、ssh 连接。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def tree():
    fig, ax = setup(5.3, 3.25)

    box(ax, 42.0, 46.0, 16.0, 7.0, "/", fc=PALE_BLUE, ec=LINE, fs=8.0,
        color=INK)
    box(ax, 18.0, 34.0, 16.0, 7.0, "home", fc=PALE, ec=LINE, fs=7.0, color=SOFT)
    box(ax, 66.0, 34.0, 16.0, 7.0, "etc", fc=PALE_2, ec=LINE, fs=7.0, color=GREY)
    box(ax, 18.0, 22.0, 16.0, 7.0, "dezeming", fc=PALE_BLUE, ec=LINE, fs=6.8,
        color=SOFT)
    box(ax, 4.0, 10.0, 16.0, 7.0, "notes", fc=PALE_BLUE, ec=LINE, fs=7.0,
        color=SOFT)
    box(ax, 28.0, 10.0, 13.0, 7.0, "bin", fc=PALE_2, ec=LINE, fs=7.0, color=GREY)
    box(ax, 4.0, 0.5, 16.0, 6.0, "ch12.md", fc=PALE_WARN, ec=LINE, fs=6.4,
        color=SOFT)

    ax.plot([50.0, 50.0], [46.0, 43.0], color=GREY, lw=0.9)
    ax.plot([26.0, 74.0], [43.0, 43.0], color=GREY, lw=0.9)
    ax.plot([26.0, 26.0], [43.0, 41.0], color=GREY, lw=0.9)
    ax.plot([74.0, 74.0], [43.0, 41.0], color=GREY, lw=0.9)
    ax.plot([26.0, 26.0], [34.0, 29.0], color=GREY, lw=0.9)
    ax.plot([26.0, 26.0], [22.0, 19.0], color=GREY, lw=0.9)
    ax.plot([12.0, 34.5], [19.0, 19.0], color=GREY, lw=0.9)
    ax.plot([12.0, 12.0], [19.0, 17.0], color=GREY, lw=0.9)
    ax.plot([34.5, 34.5], [19.0, 17.0], color=GREY, lw=0.9)
    ax.plot([12.0, 12.0], [10.0, 6.5], color=GREY, lw=0.9)

    box(ax, 46.0, 0.5, 52.0, 24.0, fc="#fbfbf8", ec=LINE)
    label(ax, 49.0, 20.0, "绝对路径", fs=6.4, color=ACCENT, ha="left",
          weight="bold")
    label(ax, 49.0, 16.5, "/home/dezeming/notes/ch12.md", fs=6.0, color=SOFT,
          ha="left")
    label(ax, 49.0, 11.5, "相对路径", fs=6.4, color=ACCENT, ha="left",
          weight="bold")
    label(ax, 49.0, 8.0, "notes/ch12.md　　或　　~/notes/ch12.md", fs=6.0,
          color=SOFT, ha="left")
    label(ax, 49.0, 3.6, "一条从根写起，一条从当前位置写起", fs=6.2, color=GREY,
          ha="left")
    return save(fig, "12", "tree.png")


def pipe():
    fig, ax = setup(5.3, 3.1)

    box(ax, 6.0, 34.0, 20.0, 10.0, "程序 A", fc=PALE_BLUE, ec=LINE, fs=7.2,
        color=INK)
    box(ax, 44.0, 34.0, 20.0, 10.0, "程序 B", fc=PALE_BLUE, ec=LINE, fs=7.2,
        color=INK)
    box(ax, 79.0, 34.0, 17.0, 10.0, "终端", fc=PALE_2, ec=LINE, fs=7.2,
        color=SOFT)

    arrow(ax, (26.2, 39.0), (43.6, 39.0), color=ACCENT, lw=1.4, ms=8)
    label(ax, 35.0, 47.5, "管道：前一个的输出接后一个的输入", fs=6.2, color=ACCENT)
    arrow(ax, (64.2, 39.0), (78.6, 39.0), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 71.5, 42.0, "标准输出", fs=6.2, color=ACCENT_2)

    ax.plot([16.0, 16.0], [34.0, 18.0], color=WARN, lw=1.0, ls="--")
    ax.plot([16.0, 87.5], [18.0, 18.0], color=WARN, lw=1.0, ls="--")
    arrow(ax, (87.5, 18.2), (87.5, 33.6), color=WARN, lw=1.0, ms=7, ls="--")
    label(ax, 17.6, 30.5, "标准错误", fs=6.2, color=WARN, ha="left")

    label(ax, 52.0, 12.0, "错误不经过管道，直接落到终端上", fs=6.6, color=WARN)
    label(ax, 52.0, 6.0, "左边一出数据，右边立刻就能读，两个程序同时在跑", fs=6.4,
          color=GREY)
    return save(fig, "12", "pipe.png")


def ssh():
    fig, ax = setup(5.3, 2.6)

    box(ax, 2.0, 22.0, 15.0, 10.0, "终端窗口", fc=PALE_2, ec=LINE, fs=6.4,
        color=SOFT)
    box(ax, 22.0, 22.0, 15.0, 10.0, "ssh 客户端", fc=PALE_BLUE, ec=LINE, fs=6.4,
        color=SOFT)
    box(ax, 43.0, 22.0, 15.0, 10.0, "加密链路", fc=PALE_WARN, ec=LINE, fs=6.4,
        color=WARN)
    box(ax, 63.0, 22.0, 15.0, 10.0, "sshd", fc=PALE_BLUE, ec=LINE, fs=6.6,
        color=SOFT)
    box(ax, 83.0, 22.0, 15.0, 10.0, "shell", fc=PALE_2, ec=LINE, fs=6.6,
        color=SOFT)

    for x in (17.2, 37.2, 58.2, 78.2):
        arrow(ax, (x, 27.0), (x + 4.4, 27.0), color=ACCENT, lw=1.0, ms=7)

    label(ax, 19.5, 37.5, "本地机器", fs=7.0, color=INK, weight="bold")
    ax.plot([2.0, 37.0], [34.5, 34.5], color=LINE, lw=0.9)
    label(ax, 80.5, 37.5, "远程机器", fs=7.0, color=INK, weight="bold")
    ax.plot([63.0, 98.0], [34.5, 34.5], color=LINE, lw=0.9)

    label(ax, 50.5, 16.5, "按键从左边一路传到右边，命令在远端执行", fs=6.4,
          color=GREY)
    label(ax, 50.5, 10.5, "输出沿原路返回，中间的路由器只看得到密文", fs=6.4,
          color=GREY)
    return save(fig, "12", "ssh.png")


if __name__ == "__main__":
    tree()
    pipe()
    ssh()
