# -*- coding: utf-8 -*-
"""第十章插图：权限检查顺序、三种隔离边界、提权路径。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def check():
    fig, ax = setup(5.3, 3.2)

    box(ax, 14.0, 50.0, 26.0, 8.0, "一次访问请求", fc=PALE_2, ec=LINE, fs=7.4,
        color=INK)
    arrow(ax, (27.0, 49.6), (27.0, 48.4), color=ACCENT_2, lw=1.0, ms=6)

    rows = [(40.0, "是文件的属主吗", "用属主那三位", "是"),
            (26.0, "属于文件的组吗", "用组那三位", "是"),
            (12.0, "以上都不是", "用其他人的三位", "则")]
    for y, cond, result, mark in rows:
        box(ax, 14.0, y, 26.0, 9.0, cond, fc=PALE_BLUE, ec=LINE, fs=7.0,
            color=SOFT)
        box(ax, 56.0, y, 38.0, 9.0, result, fc=PALE, ec=LINE, fs=7.0,
            color=SOFT)
        arrow(ax, (40.4, y + 4.5), (55.6, y + 4.5), color=ACCENT, lw=1.0, ms=6)
        label(ax, 48.0, y + 7.0, mark, fs=6.2, color=ACCENT)

    for y in (40.0, 26.0):
        arrow(ax, (27.0, y - 0.2), (27.0, y - 4.8), color=ACCENT_2, lw=1.0,
              ms=6)
        label(ax, 28.8, y - 2.6, "否", fs=6.2, color=ACCENT_2, ha="left")

    label(ax, 50.0, 4.0, "命中一条就停下，后面的规则不再看，组权限不会盖过属主权限",
          fs=6.4, color=GREY)
    return save(fig, "10", "check.png")


def sandbox():
    fig, ax = setup(5.3, 3.05)

    panels = [(4.0, "进程内的沙箱"), (38.0, "容器"), (72.0, "虚拟机")]
    for x, title in panels:
        label(ax, x + 12.0, 50.0, title, fs=7.4, color=INK, weight="bold")
        rect(ax, x, 5.0, 24.0, 8.0, fc="#eeeeea", ec=LINE, lw=0.8, zorder=1)
        label(ax, x + 12.0, 9.0, "硬件", fs=6.4, color=SOFT)

    box(ax, 7.0, 28.0, 18.0, 14.0, "应用进程", fc=PALE_BLUE, ec=LINE, fs=6.8,
        color=SOFT)
    box(ax, 4.0, 15.0, 24.0, 11.0, "内核", fc=PALE, ec=LINE, fs=6.8, color=SOFT)
    ax.plot([4.0, 28.0], [27.0, 27.0], color=WARN, lw=1.6)

    box(ax, 38.5, 28.0, 11.0, 14.0, "容器 A", fc=PALE_BLUE, ec=LINE, fs=6.4,
        color=SOFT)
    box(ax, 50.5, 28.0, 11.0, 14.0, "容器 B", fc=PALE_BLUE, ec=LINE, fs=6.4,
        color=SOFT)
    box(ax, 38.0, 15.0, 24.0, 11.0, "内核（共用）", fc=PALE, ec=LINE, fs=6.6,
        color=SOFT)
    ax.plot([38.0, 62.0], [27.0, 27.0], color=WARN, lw=1.6, ls="--")

    box(ax, 72.5, 28.0, 11.0, 14.0, "客户机\n内核 + 应用", fc=PALE_WARN, ec=LINE,
        fs=5.8, color=SOFT)
    box(ax, 84.5, 28.0, 11.0, 14.0, "客户机\n内核 + 应用", fc=PALE_WARN, ec=LINE,
        fs=5.8, color=SOFT)
    box(ax, 72.0, 15.0, 24.0, 11.0, "虚拟机监视器", fc=PALE, ec=LINE, fs=6.6,
        color=SOFT)
    ax.plot([72.0, 96.0], [27.0, 27.0], color=WARN, lw=1.6)

    label(ax, 50.0, 2.0, "粗线是隔离边界：越靠右，越难从里面跑到外面",
          fs=6.4, color=GREY)
    return save(fig, "10", "sandbox.png")


def escalate():
    fig, ax = setup(5.3, 3.2)

    box(ax, 3.0, 26.0, 17.0, 13.0, "普通用户", fc=PALE_BLUE, ec=LINE, fs=7.2,
        color=INK)
    box(ax, 81.0, 26.0, 16.0, 13.0, "root", fc=PALE_WARN, ec=LINE, fs=7.4,
        color=WARN, weight="bold")

    paths = [(43.0, "程序自身有缺陷"), (32.5, "配置给多了"),
             (22.0, "内核有漏洞"), (11.5, "骗取凭据")]
    for y, text in paths:
        box(ax, 30.0, y, 35.0, 8.0, text, fc=PALE_2, ec=LINE, fs=6.6,
            color=SOFT)
        arrow(ax, (20.2, 32.5), (29.6, y + 4.0), color=ACCENT_2, lw=0.9, ms=6)
        arrow(ax, (65.4, y + 4.0), (73.0, y + 4.0), color=ACCENT_2, lw=0.9,
              ms=6)

    ax.plot([73.0, 73.0], [15.5, 47.0], color=LINE, lw=1.0)
    arrow(ax, (73.0, 32.5), (80.4, 32.5), color=ACCENT, lw=1.2, ms=7)

    label(ax, 50.0, 4.0, "路径不同，终点都是编号 0 的那个账号", fs=6.4,
          color=GREY)
    return save(fig, "10", "escalate.png")


if __name__ == "__main__":
    check()
    sandbox()
    escalate()
