# -*- coding: utf-8 -*-
"""第七章插图：DNS 名字空间、一次完整解析、DHCP 四步交换。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def tree():
    fig, ax = setup(5.3, 3.45)

    # 左侧层次说明
    stages = [
        (57.0, "根区"),
        (43.0, "顶级域"),
        (29.0, "二级域"),
        (15.0, "主机名"),
    ]
    for y, txt in stages:
        label(ax, 2.0, y, txt, fs=7.0, color=GREY, ha="left")

    # 根
    box(ax, 50.0, 53.5, 20.0, 7.0, fc=PALE_WARN, ec=ACCENT, lw=1.0)
    label(ax, 60.0, 57.0, "根　.", fs=9.5, color=INK, weight="bold")

    # 顶级域
    lv2 = [(26.0, "org"), (46.0, "com"), (64.0, "cn")]
    for x, name in lv2:
        box(ax, x, 39.5, 14.0, 7.0, fc=PALE_BLUE, ec=LINE)
        label(ax, x + 7.0, 43.0, name, fs=9.0, color=INK)
        ax.plot([60.0, x + 7.0], [53.5, 46.5], color=LINE, lw=0.8, zorder=1)

    # 二级域
    box(ax, 38.0, 25.5, 30.0, 7.0, fc=PALE, ec=ACCENT_2, lw=1.0)
    label(ax, 53.0, 29.0, "example.com", fs=9.0, color=INK)
    ax.plot([53.0, 53.0], [39.5, 32.5], color=LINE, lw=0.8, zorder=1)

    # 主机名
    lv4 = [(30.0, "www"), (56.0, "mail")]
    for x, name in lv4:
        box(ax, x, 11.5, 16.0, 7.0, fc=PALE_2, ec=LINE)
        label(ax, x + 8.0, 15.0, name, fs=8.6, color=INK)
        ax.plot([53.0, x + 8.0], [25.5, 18.5], color=LINE, lw=0.8, zorder=1)

    label(ax, 2.0, 3.4, "读到名字从右往左看，越靠右越靠近根", fs=7.0,
          color=GREY, ha="left")
    return save(fig, "07", "tree.png")


def resolve():
    fig, ax = setup(5.3, 3.7)

    box(ax, 1.5, 33.0, 19.5, 9.0, fc=PALE_2, ec=LINE)
    label(ax, 11.25, 37.5, "客户端", fs=9.0, color=INK)

    box(ax, 28.0, 18.0, 28.0, 30.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 42.0, 42.0, "递归解析器", fs=9.0, color=INK, weight="bold")
    ax.plot([33.0, 51.0], [36.4, 36.4], color=LINE, lw=0.7)
    label(ax, 42.0, 32.0, "缓存按 TTL 保留答案", fs=6.6, color=SOFT)
    label(ax, 42.0, 26.0, "替客户端跑完全程", fs=6.6, color=SOFT)

    servers = [
        (50.0, "根服务器"),
        (33.5, ".com 服务器"),
        (17.0, "example.com 权威"),
    ]
    for y, name in servers:
        box(ax, 66.0, y, 32.0, 8.0, fc=PALE, ec=LINE)
        label(ax, 82.0, y + 4.0, name, fs=8.0, color=INK)

    # ① 递归请求
    arrow(ax, (21.0, 37.5), (28.0, 37.5), color=ACCENT, lw=1.2)
    label(ax, 24.5, 40.4, "①", fs=8.0, color=ACCENT, weight="bold")

    # ②③④ 迭代查询
    arrow(ax, (56.0, 44.0), (66.0, 52.5), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 59.0, 51.6, "②", fs=8.0, color=ACCENT_2, weight="bold")

    arrow(ax, (56.0, 37.5), (66.0, 37.5), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 61.0, 40.4, "③", fs=8.0, color=ACCENT_2, weight="bold")

    arrow(ax, (56.0, 30.0), (66.0, 21.0), color=ACCENT_2, lw=1.0, ms=7)
    label(ax, 58.4, 23.4, "④", fs=8.0, color=ACCENT_2, weight="bold")

    # ⑤ 答案返回
    arrow(ax, (28.0, 33.0), (21.0, 33.0), color=ACCENT, lw=1.0, ms=7, ls=(0, (3, 2)))
    label(ax, 24.5, 30.1, "⑤", fs=8.0, color=ACCENT, weight="bold")

    label(ax, 42.0, 10.0, "②③④只给下一步的线索，最后一步才拿到地址",
          fs=6.8, color=GREY)
    return save(fig, "07", "resolve.png")


def dhcp():
    fig, ax = setup(5.3, 3.9)

    box(ax, 6.0, 60.0, 28.0, 7.5, fc=PALE_2, ec=LINE)
    label(ax, 20.0, 63.75, "新接入的设备", fs=8.4, color=INK)
    box(ax, 60.0, 60.0, 32.0, 7.5, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 76.0, 63.75, "DHCP 服务器", fs=8.4, color=INK)

    for x in (20.0, 76.0):
        ax.plot([x, x], [60.0, 5.0], color=LINE, lw=0.8, ls=(0, (4, 3)), zorder=1)

    steps = [
        (54.0, "→", "① DISCOVER", "广播：谁能给我一个地址"),
        (44.0, "←", "② OFFER", "回应：这个地址还空着"),
        (34.0, "→", "③ REQUEST", "确认：我要这一个"),
        (24.0, "←", "④ ACK", "确认：归你了，租期若干"),
    ]
    for y, direction, name, note in steps:
        if direction == "→":
            arrow(ax, (20.0, y), (76.0, y), color=ACCENT, lw=1.1)
        else:
            arrow(ax, (76.0, y), (20.0, y), color=ACCENT_2, lw=1.1)
        label(ax, 23.2, y + 2.4, name, fs=7.4, color=INK, ha="left")
        label(ax, 23.2, y - 2.6, note, fs=6.6, color=SOFT, ha="left")

    label(ax, 23.2, 14.0, "租期过半时，客户端会主动请求续租",
          fs=6.8, color=GREY, ha="left")
    return save(fig, "07", "dhcp.png")


if __name__ == "__main__":
    tree()
    resolve()
    dhcp()
