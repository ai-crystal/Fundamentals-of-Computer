# -*- coding: utf-8 -*-
"""第十三章插图：两种密钥结构、密码存储、加密连接的建立。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def keys():
    fig, ax = setup(5.3, 2.9)
    ax.plot([49.0, 49.0], [12.0, 52.0], color=LINE, lw=0.8)

    label(ax, 24.0, 50.0, "对称加密", fs=7.8, color=INK, weight="bold")
    box(ax, 15.0, 40.0, 18.0, 6.4, fc="white", ec=GREY, lw=0.8,
        text="同一把钥匙", fs=6.2, color=SOFT)
    box(ax, 4.0, 24.0, 18.0, 12.0, fc=PALE_BLUE, ec=LINE, text="发送方",
        fs=6.8, color=BLUE)
    box(ax, 30.0, 24.0, 18.0, 12.0, fc=PALE_BLUE, ec=LINE, text="接收方",
        fs=6.8, color=BLUE)
    ax.plot([15.0, 11.0], [41.4, 36.6], color=GREY, lw=0.7, ls=(0, (2, 2)))
    ax.plot([33.0, 37.0], [41.4, 36.6], color=GREY, lw=0.7, ls=(0, (2, 2)))
    arrow(ax, (22.4, 30.0), (29.6, 30.0), color=ACCENT, lw=1.0, ms=7)
    label(ax, 24.0, 17.6, "钥匙必须事先送到对方手里", fs=6.4, color=GREY)

    label(ax, 72.0, 50.0, "公开密钥", fs=7.8, color=INK, weight="bold")
    box(ax, 54.0, 39.6, 16.0, 7.2, fc="white", ec=GREY, lw=0.8,
        text="公钥", fs=6.4, color=SOFT)
    box(ax, 80.0, 39.6, 16.0, 7.2, fc=PALE_WARN, ec=WARN, lw=0.8,
        text="私钥", fs=6.4, color=WARN)
    label(ax, 62.0, 36.0, "谁都能拿", fs=5.8, color=GREY)
    label(ax, 88.0, 36.0, "只有自己知道", fs=5.8, color=WARN)
    box(ax, 52.0, 24.0, 18.0, 10.0, fc=PALE_BLUE, ec=LINE, text="发送方",
        fs=6.8, color=BLUE)
    box(ax, 78.0, 24.0, 18.0, 10.0, fc=PALE_BLUE, ec=LINE, text="接收方",
        fs=6.8, color=BLUE)
    ax.plot([62.0, 61.0], [39.2, 34.4], color=GREY, lw=0.7, ls=(0, (2, 2)))
    ax.plot([88.0, 87.0], [39.2, 34.4], color=GREY, lw=0.7, ls=(0, (2, 2)))
    arrow(ax, (70.4, 29.0), (77.6, 29.0), color=ACCENT, lw=1.0, ms=7)
    label(ax, 74.0, 32.0, "密文", fs=6.0, color=ACCENT)
    label(ax, 71.0, 17.6, "公钥加密，私钥解开", fs=6.4, color=GREY)
    return save(fig, "13", "keys.png")


def hash_table():
    fig, ax = setup(5.3, 2.7)
    cols = [(4.0, 14.0, "账号"), (18.0, 16.0, "密码"),
            (34.0, 28.0, "直接哈希"), (62.0, 34.0, "加盐后哈希")]
    for x, w, name in cols:
        box(ax, x, 40.0, w, 6.6, fc="#e9edf0", ec=LINE, lw=0.7, text=name,
            fs=6.4, color=SOFT, radius=0)

    rows = [("alice", "123456", "e10adc39", "b71f0a2c", True),
            ("bob", "123456", "e10adc39", "5c93de07", True),
            ("carol", "qwerty", "7c4a8d09", "2f6b81c5", False)]
    y = 31.0
    for acc, pwd, h1, h2, same in rows:
        vals = [acc, pwd, h1, h2]
        for (x, w, _), v in zip(cols, vals):
            if same and v == "e10adc39":
                box(ax, x, y, w, 7.6, fc=PALE_WARN, ec=WARN, lw=0.8, text=v,
                    fs=6.4, color=WARN, radius=0)
            else:
                box(ax, x, y, w, 7.6, fc="white", ec=LINE, lw=0.7, text=v,
                    fs=6.4, color=SOFT, radius=0)
        y -= 8.4

    label(ax, 48.0, 9.6, "两行密码一样，直接哈希的结果也一样", fs=6.4,
          color=WARN)
    label(ax, 48.0, 4.4, "加了随机盐之后，相同的密码算出的值各不相同", fs=6.4,
          color=GREY)
    return save(fig, "13", "hash.png")


def tls():
    fig, ax = setup(5.3, 3.2)
    box(ax, 4.0, 48.0, 26.0, 8.0, fc=PALE_BLUE, ec=LINE, text="客户端",
        fs=7.0, color=BLUE)
    box(ax, 70.0, 48.0, 26.0, 8.0, fc=PALE_BLUE, ec=LINE, text="服务器",
        fs=7.0, color=BLUE)
    for x in (17.0, 83.0):
        ax.plot([x, x], [12.0, 47.0], color=LINE, lw=0.8, ls=(0, (3, 2)))

    steps = [(43.0, "right", "① 请求建立连接"),
             (35.0, "left", "② 出示证书，附上公钥"),
             (27.0, "right", "③ 验过身份，商定临时密钥"),
             (19.0, "left", "④ 用临时密钥收发数据")]
    for y, direct, text in steps:
        if direct == "right":
            arrow(ax, (17.0, y), (83.0, y), color=ACCENT, lw=1.0, ms=8)
            label(ax, 50.0, y + 2.4, text, fs=6.4, color=SOFT)
        else:
            arrow(ax, (83.0, y), (17.0, y), color=ACCENT_2, lw=1.0, ms=8)
            label(ax, 50.0, y + 2.4, text, fs=6.4, color=SOFT)

    label(ax, 50.0, 7.0, "前三步都在确认对面是谁，真正的数据从第四步才开始走",
          fs=6.6, color=GREY)
    return save(fig, "13", "tls.png")


if __name__ == "__main__":
    keys()
    hash_table()
    tls()
