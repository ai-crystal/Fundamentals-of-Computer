# -*- coding: utf-8 -*-
"""第二章插图：开机的六个阶段、两种分区表、双系统的引导链。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def boot_stages():
    fig, ax = setup(5.3, 3.55)
    rows = [
        ("固件自检", "查内存、显卡、键盘，列出可启动的设备", "主板上的芯片", PALE_2),
        ("读引导记录", "从启动盘取出引导程序，交给处理器执行", "磁盘", PALE_2),
        ("引导程序", "显示菜单，把内核和初始内存盘读进内存", "磁盘到内存", PALE),
        ("内核启动", "建页表，初始化驱动，挂载根文件系统", "内存", PALE),
        ("第一个进程", "启动 init 或 systemd，由它拉起各项服务", "内存", PALE_BLUE),
        ("登录界面", "显示管理器启动，等密码或指纹", "内存", PALE_BLUE),
    ]
    h, gap = 7.4, 1.9
    y = 6.2
    for i, (name, what, where, fc) in enumerate(reversed(rows)):
        box(ax, 1.6, y, 23.0, h, name, fc=fc, ec=LINE, fs=7.8, weight="bold")
        box(ax, 26.6, y, 46.0, h, "", fc="white", ec=LINE, lw=0.8)
        label(ax, 28.4, y + h / 2, what, fs=6.7, color=SOFT, ha="left")
        label(ax, 74.6, y + h / 2, where, fs=6.4, color=GREY, ha="left")
        if i:
            arrow(ax, (13.1, y), (13.1, y - gap), color=ACCENT_2, lw=1.0, ms=6)
        y += h + gap
    label(ax, 1.6, 1.8, "六步走完之前，屏幕上只有厂家的标志", fs=7.0, color=GREY,
          ha="left")
    return save(fig, "02", "boot-stages.png")


def partition_tables():
    fig, ax = setup(5.3, 2.95)
    ax.plot([50.0, 50.0], [4.0, 50.0], color=LINE, lw=0.8, ls=(0, (3, 3)))

    label(ax, 3.0, 49.0, "MBR", fs=9.0, color=INK, ha="left", weight="bold")
    segs = [("引导代码", 446, 24.0, PALE), ("分区表", 64, 13.0, PALE_WARN),
            ("标志", 2, 7.0, PALE_BLUE)]
    x = 3.0
    for name, size, w, fc in segs:
        box(ax, x, 37.0, w, 7.0, name, fc=fc, ec=LINE, fs=6.6)
        label(ax, x + w / 2, 33.6, f"{size} 字节", fs=6.2, color=GREY)
        x += w
    notes = ["整块盘的第一个扇区里说清全部布局",
             "分区表只有 4 项，扩展分区是补丁",
             "用 32 位记扇区号，2 TB 以上吃力"]
    y = 26.0
    for n in notes:
        label(ax, 3.0, y, n, fs=6.4, color=SOFT, ha="left")
        y -= 5.4

    label(ax, 53.0, 49.0, "GPT", fs=9.0, color=INK, ha="left", weight="bold")
    segs = [("保护扇区", 12.0, PALE_2), ("GPT 头", 9.0, PALE_WARN),
            ("分区项（128 个）", 23.0, PALE)]
    x = 53.0
    for name, w, fc in segs:
        box(ax, x, 37.0, w, 7.0, name, fc=fc, ec=LINE, fs=6.2)
        x += w
    label(ax, 53.0, 33.6, "头部和分区项都有备份", fs=6.2, color=GREY, ha="left")
    notes = ["分区数量几乎不用操心",
             "靠 EFI 分区里的引导程序启动",
             "与旧固件不兼容，需要 UEFI"]
    y = 26.0
    for n in notes:
        label(ax, 53.0, y, n, fs=6.4, color=SOFT, ha="left")
        y -= 5.4

    label(ax, 50.0, 1.6, "两种表都只是描述，真正启动要靠表里指出的那段程序",
          fs=7.0, color=GREY)
    return save(fig, "02", "partition-tables.png")


def dual_boot():
    fig, ax = setup(5.3, 3.05)
    box(ax, 30.0, 46.0, 40.0, 7.4, "UEFI 固件", fc=PALE_BLUE, ec=ACCENT_2,
        lw=0.8, fs=7.8, color=ACCENT)
    box(ax, 5.0, 34.0, 40.0, 7.4, "启动项一　Windows", fc=PALE, ec=LINE, fs=7.2)
    box(ax, 55.0, 34.0, 40.0, 7.4, "启动项二　GRUB", fc=PALE, ec=LINE, fs=7.2)
    arrow(ax, (44.0, 46.0), (26.0, 41.4), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (56.0, 46.0), (74.0, 41.4), color=ACCENT_2, lw=1.0, ms=7)

    box(ax, 5.0, 21.5, 40.0, 8.4, "直接进 Windows", fc="white", ec=LINE, fs=7.0)
    box(ax, 55.0, 21.5, 40.0, 8.4, "菜单里选一个系统\n再交给它的内核",
        fc="white", ec=LINE, fs=6.8)
    arrow(ax, (25.0, 34.0), (25.0, 30.3), color=ACCENT_2, lw=1.0, ms=7)
    arrow(ax, (75.0, 34.0), (75.0, 30.3), color=ACCENT_2, lw=1.0, ms=7)

    box(ax, 5.0, 9.0, 40.0, 8.6, "两个系统各占自己的分区\n引导程序放在 EFI 分区",
        fc=PALE_2, ec=LINE, fs=6.6)
    box(ax, 55.0, 9.0, 40.0, 8.6, "重装 Windows 会写回自己的\n启动项并排在第一位",
        fc=PALE_WARN, ec=WARN, lw=0.8, fs=6.6, color=WARN)
    label(ax, 50.0, 3.2, "菜单消失通常不是系统坏了，是启动项的顺序被改了",
          fs=7.0, color=GREY)
    return save(fig, "02", "dual-boot.png")


if __name__ == "__main__":
    boot_stages()
    partition_tables()
    dual_boot()
