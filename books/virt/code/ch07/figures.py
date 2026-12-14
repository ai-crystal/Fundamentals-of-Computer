# -*- coding: utf-8 -*-
"""第七章插图：虚拟机与容器的分层对比、namespace 隔开的六样东西、镜像分层与可写层。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def stacks():
    fig, ax = setup(5.3, 3.4)          # ymax = 64.2

    # 左：一台物理机上跑两台虚拟机
    label(ax, 25.0, 60.4, "虚拟机：每个客户机自带内核", fs=9.0, color=INK, weight="bold")
    box(ax, 2.0, 3.2, 46.0, 6.2, "物理硬件", fc=PALE_2, fs=7.6)
    box(ax, 2.0, 11.6, 46.0, 5.6, "Hypervisor", fc=PALE_BLUE, fs=7.6, color=BLUE)

    for gx, name in ((3.6, "客户机 A"), (25.4, "客户机 B")):
        rect(ax, gx, 19.6, 21.0, 34.6, fc="none", ec=LINE, lw=0.8, zorder=1)
        box(ax, gx + 1.4, 44.4, 18.2, 6.4, "应用", fc="white", fs=7.0)
        box(ax, gx + 1.4, 35.8, 18.2, 6.4, "库与工具", fc="white", fs=7.0)
        box(ax, gx + 1.4, 25.2, 18.2, 7.6, "客户机内核", fc=PALE_WARN, fs=7.0, color=WARN)
        box(ax, gx + 1.4, 20.6, 18.2, 3.4, "虚拟硬件", fc=PALE_2, fs=6.2, ec=LINE)

    # 右：一台物理机上跑两个容器
    label(ax, 74.0, 60.4, "容器：所有容器共用一个内核", fs=9.0, color=INK, weight="bold")
    box(ax, 52.0, 3.2, 46.0, 6.2, "物理硬件", fc=PALE_2, fs=7.6)
    box(ax, 52.0, 11.6, 46.0, 5.6, "宿主内核（namespace + cgroup）", fc=PALE_WARN,
        fs=7.0, color=WARN)
    box(ax, 52.0, 19.6, 46.0, 4.6, "容器引擎", fc=PALE_BLUE, fs=7.0, color=BLUE)

    for cx, name in ((53.6, "容器 A"), (75.4, "容器 B")):
        rect(ax, cx, 26.4, 21.0, 27.8, fc="none", ec=LINE, lw=0.8, zorder=1)
        box(ax, cx + 1.4, 44.4, 18.2, 6.4, "应用", fc="white", fs=7.0)
        box(ax, cx + 1.4, 35.8, 18.2, 6.4, "库与工具", fc="white", fs=7.0)
        label(ax, cx + 10.5, 29.6, name, fs=6.6, color=GREY)

    label(ax, 50.0, 1.2, "同样的应用，左边各占一份内核，右边共享一份", fs=6.8, color=GREY)
    return save(fig, "07", "stacks.png")


def namespaces():
    fig, ax = setup(5.3, 3.05)         # ymax = 57.5
    label(ax, 21.0, 53.2, "宿主机上真实的样子", fs=8.4, color=INK, weight="bold")
    label(ax, 79.0, 53.2, "容器里的进程看到的", fs=8.4, color=INK, weight="bold")

    rows = [
        ("几千个进程同时存在", "PID", "自己是 1 号，别的看不见"),
        ("一块网卡、一个 IP", "网络", "自己有 IP，端口从 1 号起"),
        ("整棵目录树，从 / 开始", "挂载", "根目录是镜像里那一套"),
        ("主机名就是这台机器", "UTS", "名字由启动参数给"),
        ("共享内存段与消息队列", "IPC", "只有本容器的进程能用"),
        ("root 就是真的 root", "用户", "里面的 root 可以不是外面那个"),
    ]
    ys = [45.0, 37.6, 30.2, 22.8, 15.4, 8.0]
    for (left, ns, right), y in zip(rows, ys):
        label(ax, 40.6, y, left, fs=7.0, color=SOFT, ha="right")
        box(ax, 43.4, y - 2.5, 13.4, 5.0, ns, fc=PALE_BLUE, ec=ACCENT_2, lw=0.8, fs=6.6,
            color=BLUE)
        arrow(ax, (41.2, y), (43.2, y), color=ACCENT_2, lw=0.9, ms=6)
        arrow(ax, (57.0, y), (58.8, y), color=ACCENT_2, lw=0.9, ms=6)
        label(ax, 59.6, y, right, fs=7.0, color=SOFT, ha="left")

    label(ax, 50.0, 2.4, "每一行是一次改名换姓，真正的资源还是同一份", fs=6.8, color=GREY)
    return save(fig, "07", "namespaces.png")


def layers():
    fig, ax = setup(5.3, 3.05)         # ymax = 57.5
    label(ax, 24.0, 52.4, "容器 A", fs=8.0, color=INK, weight="bold")
    label(ax, 66.0, 52.4, "容器 B", fs=8.0, color=INK, weight="bold")

    box(ax, 8.0, 41.4, 32.0, 7.2, "可写层", fc=PALE_WARN, ec=WARN, lw=1.0, fs=7.4, color=WARN)
    box(ax, 50.0, 41.4, 32.0, 7.2, "可写层", fc=PALE_WARN, ec=WARN, lw=1.0, fs=7.4, color=WARN)

    rows = [
        ("应用代码", "COPY 进去的几 MB", 30.0, PALE_2),
        ("运行时与依赖", "装了哪些包，都记在这层", 19.6, PALE),
        ("基础镜像", "一个最小系统的文件树", 9.2, PALE_BLUE),
    ]
    for name, note, y, fc in rows:
        box(ax, 8.0, y, 74.0, 8.2, fc=fc, ec=LINE, lw=0.9)
        label(ax, 11.2, y + 4.1, name, fs=7.6, color=INK, ha="left", weight="bold")
        label(ax, 78.6, y + 4.1, note, fs=6.6, color=GREY, ha="right")

    for x in (24.0, 66.0):
        arrow(ax, (x, 39.0), (x, 40.8), color=WARN, lw=1.0, ms=7)

    ax.plot([86.8, 86.8], [9.2, 38.2], color=ACCENT_2, lw=0.9)
    ax.plot([86.8, 88.6], [9.2, 9.2], color=ACCENT_2, lw=0.9)
    ax.plot([86.8, 88.6], [38.2, 38.2], color=ACCENT_2, lw=0.9)
    label(ax, 92.4, 23.7, "只读，多个容器共用", fs=6.6, color=ACCENT, rotation=90)

    label(ax, 8.0, 3.6, "改一个文件不会动下面几层，副本先落在可写层里", fs=6.8, color=GREY,
          ha="left")
    return save(fig, "07", "layers.png")


if __name__ == "__main__":
    stacks()
    namespaces()
    layers()
