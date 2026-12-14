# -*- coding: utf-8 -*-
"""第九章插图：两种加密的分工、证书链、TLS 握手的往返。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def two_keys():
    fig, ax = setup(5.3, 3.6)

    # 左：对称
    label(ax, 2.0, 55.0, "对称加密", fs=8.6, color=INK, ha="left", weight="bold")
    label(ax, 2.0, 49.6, "同一把钥匙，速度快", fs=6.6, color=SOFT, ha="left")
    box(ax, 2.0, 36.0, 13.0, 9.0, fc=PALE_2, ec=LINE)
    label(ax, 8.5, 40.5, "甲方", fs=8.4, color=INK)
    box(ax, 33.0, 36.0, 13.0, 9.0, fc=PALE_2, ec=LINE)
    label(ax, 39.5, 40.5, "乙方", fs=8.4, color=INK)
    box(ax, 16.2, 37.2, 15.6, 6.6, fc=PALE_WARN, ec=WARN, lw=0.9, radius=0.5)
    label(ax, 24.0, 40.5, "同一把钥匙", fs=6.4, color=WARN)
    arrow(ax, (15.0, 40.5), (16.2, 40.5), color=WARN, lw=0.9, ms=5)
    arrow(ax, (31.8, 40.5), (33.0, 40.5), color=WARN, lw=0.9, ms=5)
    label(ax, 2.0, 31.0, "钥匙得先安全送到对方手里", fs=6.4, color=GREY, ha="left")

    ax.plot([50.0, 50.0], [26.0, 58.0], color=LINE, lw=0.8, ls=(0, (4, 3)))

    # 右：非对称
    label(ax, 54.0, 55.0, "非对称加密", fs=8.6, color=INK, ha="left", weight="bold")
    label(ax, 54.0, 49.6, "一对钥匙，速度慢", fs=6.6, color=SOFT, ha="left")
    box(ax, 55.0, 36.0, 17.0, 9.0, fc=PALE_BLUE, ec=LINE)
    label(ax, 63.5, 40.5, "公钥", fs=8.4, color=INK)
    box(ax, 79.0, 36.0, 17.0, 9.0, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 87.5, 40.5, "私钥", fs=8.4, color=INK)
    ax.plot([72.0, 79.0], [40.5, 40.5], color=LINE, lw=0.9, ls=(0, (2, 2)))
    label(ax, 75.5, 43.2, "成对", fs=6.0, color=GREY)
    label(ax, 54.0, 31.0, "公钥加密的东西只有私钥能解开", fs=6.4, color=GREY, ha="left")

    # 底部：组合使用
    rect(ax, 2.0, 8.0, 96.0, 12.0, fc=PALE, zorder=1)
    label(ax, 5.0, 14.0, "实际做法：先用非对称或密钥交换商定一把临时密钥，",
          fs=7.0, color=INK, ha="left")
    label(ax, 5.0, 10.6, "再用这把临时密钥做对称加密，兼顾安全与速度。",
          fs=7.0, color=INK, ha="left")
    return save(fig, "09", "two-keys.png")


def chain():
    fig, ax = setup(5.3, 2.9)

    nodes = [
        (42.0, "根证书机构", "公钥预装在系统与浏览器里", PALE_WARN, ACCENT),
        (25.0, "中间证书机构", "由根机构签发，面向客户", PALE_BLUE, LINE),
        (8.0, "站点证书", "example.com 的公钥与域名", PALE, LINE),
    ]
    for y, name, note, fc, ec in nodes:
        box(ax, 26.0, y, 44.0, 10.0, fc=fc, ec=ec, lw=1.0)
        label(ax, 48.0, y + 6.4, name, fs=8.4, color=INK, weight="bold")
        label(ax, 48.0, y + 3.0, note, fs=6.2, color=SOFT)

    for y0, y1 in ((42.0, 35.0), (25.0, 18.0)):
        arrow(ax, (44.0, y0), (44.0, y1), color=ACCENT, lw=1.0, ms=6)
        label(ax, 46.5, (y0 + y1) / 2, "签发", fs=6.2, color=ACCENT, ha="left")

    label(ax, 8.0, 30.0, "自下而上验证", fs=6.4, color=GREY, rotation=90)

    label(ax, 72.0, 31.0, "签名用上一层的私钥", fs=6.4, color=SOFT, ha="left")
    label(ax, 72.0, 26.0, "验证用上一层的公钥", fs=6.4, color=SOFT, ha="left")
    ax.plot([71.5, 71.5], [21.0, 35.0], color=LINE, lw=0.8)
    return save(fig, "09", "chain.png")


def handshake():
    fig, ax = setup(5.3, 3.2)

    box(ax, 4.0, 50.0, 28.0, 7.5, fc=PALE_2, ec=LINE)
    label(ax, 18.0, 53.75, "客户端", fs=8.4, color=INK)
    box(ax, 56.0, 50.0, 28.0, 7.5, fc=PALE_BLUE, ec=ACCENT, lw=1.0)
    label(ax, 70.0, 53.75, "服务器", fs=8.4, color=INK)

    for x in (18.0, 70.0):
        ax.plot([x, x], [50.0, 3.0], color=LINE, lw=0.8, ls=(0, (4, 3)), zorder=1)

    msgs = [
        (42.0, True, "① ClientHello　算法清单与密钥参数"),
        (34.0, False, "② ServerHello　选中算法、证书、签名"),
        (26.0, True, "③ Finished　校验前面收到的内容"),
    ]
    for y, to_right, text in msgs:
        if to_right:
            arrow(ax, (18.0, y), (70.0, y), color=ACCENT, lw=1.1)
        else:
            arrow(ax, (70.0, y), (18.0, y), color=ACCENT_2, lw=1.1)
        label(ax, 20.0, y + 2.4, text, fs=6.5, color=INK, ha="left")

    arrow(ax, (85.0, 42.0), (85.0, 26.0), color=GREY, lw=0.8, ms=6, style="<|-|>")
    label(ax, 88.5, 34.0, "一个往返", fs=6.4, color=GREY, rotation=90)

    rect(ax, 18.0, 8.0, 52.0, 8.0, fc=PALE, zorder=0)
    label(ax, 44.0, 12.0, "此后所有数据用会话密钥加密", fs=6.6, color=INK)
    return save(fig, "09", "handshake.png")


if __name__ == "__main__":
    two_keys()
    chain()
    handshake()
