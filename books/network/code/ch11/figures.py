# -*- coding: utf-8 -*-
"""第十一章插图：运营商分层、数据中心脊叶结构、路径与延迟下限。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def tiers():
    fig, ax = setup(5.3, 3.2)

    box(ax, 8.0, 50.0, 34.0, 9.0, fc=PALE_WARN, ec=ACCENT, lw=1.0)
    label(ax, 25.0, 54.5, "一级运营商", fs=8.4, color=INK, weight="bold")
    box(ax, 56.0, 50.0, 34.0, 9.0, fc=PALE_BLUE, ec=LINE)
    label(ax, 73.0, 54.5, "内容与云服务商", fs=8.4, color=INK, weight="bold")
    arrow(ax, (42.0, 54.5), (56.0, 54.5), color=ACCENT_2, lw=1.0, ms=6,
          style="<|-|>")
    label(ax, 49.0, 57.2, "对等", fs=6.2, color=ACCENT_2)

    box(ax, 24.0, 34.0, 52.0, 9.0, fc=PALE, ec=LINE)
    label(ax, 50.0, 38.5, "二级运营商", fs=8.4, color=INK)

    box(ax, 24.0, 18.0, 52.0, 9.0, fc=PALE, ec=LINE)
    label(ax, 50.0, 22.5, "接入商（宽带、移动网络）", fs=8.0, color=INK)

    box(ax, 24.0, 3.0, 52.0, 9.0, fc=PALE_2, ec=LINE)
    label(ax, 50.0, 7.5, "家庭与企业用户", fs=8.0, color=INK)

    for (y0, y1, note) in ((50.0, 43.0, "转接付费"), (34.0, 27.0, ""),
                           (18.0, 12.0, "")):
        arrow(ax, (30.0, y0), (30.0, y1), color=ACCENT, lw=1.0, ms=6,
              style="<|-|>")
        if note:
            label(ax, 32.0, (y0 + y1) / 2, note, fs=6.2, color=ACCENT, ha="left")
    return save(fig, "11", "tiers.png")


def spine():
    fig, ax = setup(5.3, 2.8)

    cols = [14.0, 34.0, 54.0, 74.0]
    for x in cols:
        box(ax, x, 42.0, 12.0, 7.0, fc=PALE_BLUE, ec=ACCENT, lw=0.9)
        box(ax, x, 26.0, 12.0, 7.0, fc=PALE, ec=LINE)

    for lx in cols:
        for sx in cols:
            ax.plot([lx + 6.0, sx + 6.0], [33.0, 42.0], color=LINE, lw=0.5,
                    zorder=1)

    for x in cols:
        for dx in (0.0, 6.4):
            box(ax, x + dx, 11.0, 5.4, 6.0, fc=PALE_2, ec=LINE, radius=0.5)
        ax.plot([x + 6.0, x + 6.0], [26.0, 19.5], color=LINE, lw=0.6, zorder=1)
        ax.plot([x + 2.7, x + 9.1], [19.5, 19.5], color=LINE, lw=0.6, zorder=1)
        for cx in (x + 2.7, x + 9.1):
            ax.plot([cx, cx], [19.5, 17.2], color=LINE, lw=0.6, zorder=1)

    label(ax, 12.0, 45.5, "脊交换机", fs=6.6, color=INK, ha="right")
    label(ax, 12.0, 29.5, "叶交换机", fs=6.6, color=INK, ha="right")
    label(ax, 12.0, 14.0, "服务器", fs=6.6, color=GREY, ha="right")
    return save(fig, "11", "spine.png")


def path():
    fig, ax = setup(5.3, 3.0)

    label(ax, 2.0, 52.0, "路径", fs=6.8, color=GREY, ha="left")
    label(ax, 32.0, 52.0, "往返延迟下限", fs=6.8, color=GREY, ha="left")

    rows = [
        ("同城", "50 公里", 0.5),
        ("北京到上海", "1300 公里", 13.0),
        ("上海到新加坡", "4500 公里", 45.0),
        ("上海到洛杉矶", "10500 公里", 105.0),
        ("北京到伦敦", "13000 公里", 130.0),
    ]
    y = 45.0
    for name, span, ms in rows:
        label(ax, 2.0, y + 2.0, name, fs=7.0, color=INK, ha="left")
        label(ax, 2.0, y - 1.4, span, fs=6.0, color=GREY, ha="left")
        w = max(2.0, ms / 140.0 * 48.0)
        box(ax, 32.0, y - 0.6, w, 5.2, fc=PALE_BLUE if ms < 50 else PALE_WARN,
            ec=LINE, radius=0.4)
        txt = f"{ms:g} ms" if ms >= 1 else f"{ms:g} ms"
        label(ax, 32.0 + w + 1.6, y + 2.0, txt, fs=6.2, color=SOFT, ha="left")
        y -= 8.6

    label(ax, 32.0, 3.0, "按光在光纤中每秒二十万公里估算，实际总比这个数大",
          fs=6.4, color=GREY, ha="left")
    return save(fig, "11", "path.png")


if __name__ == "__main__":
    tiers()
    spine()
    path()
