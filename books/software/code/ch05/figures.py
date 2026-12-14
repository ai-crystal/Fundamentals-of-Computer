# -*- coding: utf-8 -*-
"""第五章插图：外键、索引与全表扫描、事务的提交与回滚。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def _table(ax, x, y_top, cols, rows, row_h=6.0, head_h=7.0, hi=None):
    total_w = sum(w for _, w in cols)
    rect(ax, x, y_top - head_h, total_w, head_h, fc=PALE_2,
         ec=LINE, lw=0.8, zorder=2)
    cx = x
    for name, w in cols:
        label(ax, cx + w / 2, y_top - head_h / 2, name, fs=6.4, color=INK)
        cx += w
    y = y_top - head_h
    for r in rows:
        y -= row_h
        rect(ax, x, y, total_w, row_h, fc="white", ec="none", zorder=2)
        cx = x
        for (name, w), val in zip(cols, r):
            label(ax, cx + w / 2, y + row_h / 2, val, fs=6.2, color=SOFT)
            cx += w
        ax.plot([x, x + total_w], [y, y], color=LINE, lw=0.6, zorder=3)
    cx = x
    for name, w in cols:
        ax.plot([cx, cx], [y, y_top], color=LINE, lw=0.6, zorder=3)
        cx += w
    ax.plot([cx, cx], [y, y_top], color=LINE, lw=0.6, zorder=3)
    if hi is not None:
        hx = x + sum(w for _, w in cols[:hi])
        rect(ax, hx, y, cols[hi][1], y_top - y, fc=PALE_BLUE,
             ec=ACCENT_2, lw=0.7, alpha=0.45, zorder=3)
    rect(ax, x, y, total_w, y_top - y, fc="none", ec=LINE,
         lw=0.9, zorder=4)
    return y


def keys():
    fig, ax = setup(5.3, 3.3)

    left_cols = [("客户编号", 12), ("姓名", 12), ("城市", 12)]
    left_rows = [("1", "张明", "北京"), ("2", "李青", "上海"), ("3", "王岩", "杭州")]
    _table(ax, 2.0, 45.0, left_cols, left_rows, hi=0)
    label(ax, 2.0, 15.6, "客户表", fs=7.4, color=INK, ha="left", weight="bold")

    right_cols = [("订单号", 14), ("客户编号", 14), ("金额", 14)]
    right_rows = [("A1001", "1", "259"), ("A1002", "1", "88"),
                  ("A1003", "3", "430"), ("A1004", "2", "120")]
    _table(ax, 56.0, 45.0, right_cols, right_rows, hi=1)
    label(ax, 56.0, 9.6, "订单表", fs=7.4, color=INK, ha="left", weight="bold")

    ax.plot([77.0, 77.0, 8.0], [45.0, 51.0, 51.0], color=ACCENT, lw=0.9)
    arrow(ax, (8.0, 51.0), (8.0, 45.6), color=ACCENT, lw=0.9, ms=7)
    label(ax, 42.0, 54.0, "外键：这个编号必须在客户表里存在",
          fs=6.6, color=ACCENT)
    label(ax, 2.0, 4.4, "地址只存一份，改地址只改一行",
          fs=6.5, color=GREY, ha="left")
    return save(fig, "05", "keys.png")


def index():
    fig, ax = setup(5.3, 3.2)

    label(ax, 3.0, 57.0, "没有索引", fs=8.6, color=INK, ha="left", weight="bold")
    label(ax, 3.0, 53.4, "从第一页翻到最后一页", fs=6.4, color=GREY, ha="left")
    for i in range(6):
        y = 46.2 - i * 5.9
        fc = PALE_WARN if i == 5 else PALE
        ec = WARN if i == 5 else LINE
        box(ax, 3.0, y, 26.0, 5.0, fc=fc, ec=ec, radius=0.4)
        label(ax, 16.0, y + 2.5, f"第 {i + 1} 页", fs=6.4,
              color=WARN if i == 5 else SOFT)
        if i < 5:
            arrow(ax, (16.0, y), (16.0, y - 0.9), color=ACCENT_2, lw=0.8, ms=5)
    label(ax, 3.0, 11.0, "平均要看掉一半的页", fs=6.4, color=GREY, ha="left")

    label(ax, 56.0, 57.0, "有索引", fs=8.6, color=INK, ha="left", weight="bold")
    label(ax, 56.0, 53.4, "从根走到叶子，三层", fs=6.4, color=GREY, ha="left")

    box(ax, 56.0, 44.0, 40.0, 6.0, fc=PALE_BLUE, ec=ACCENT_2, radius=0.4)
    label(ax, 76.0, 47.0, "根节点", fs=6.6, color=ACCENT)
    box(ax, 52.0, 32.0, 18.0, 6.0, fc=PALE_WARN, ec=WARN, radius=0.4)
    label(ax, 61.0, 35.0, "中间节点", fs=6.4, color=WARN)
    box(ax, 78.0, 32.0, 18.0, 6.0, fc=PALE, ec=LINE, radius=0.4)
    label(ax, 87.0, 35.0, "中间节点", fs=6.4, color=SOFT)

    leaves = [(50.0, "第 1 页"), (62.0, "第 2 页"), (74.0, "第 3 页"), (86.0, "第 4 页")]
    for i, (x, txt) in enumerate(leaves):
        hot = i == 1
        box(ax, x, 20.0, 11.0, 6.0, fc=PALE_WARN if hot else PALE,
            ec=WARN if hot else LINE, radius=0.4)
        label(ax, x + 5.5, 23.0, txt, fs=6.2, color=WARN if hot else SOFT)

    arrow(ax, (74.0, 44.0), (61.0, 38.4), color=WARN, lw=1.1, ms=7)
    arrow(ax, (80.0, 44.0), (87.0, 38.4), color=ACCENT_2, lw=0.9, ms=7)
    arrow(ax, (59.0, 32.0), (55.0, 26.4), color=ACCENT_2, lw=0.8, ms=6)
    arrow(ax, (64.0, 32.0), (67.0, 26.4), color=WARN, lw=1.1, ms=7)
    arrow(ax, (84.0, 32.0), (79.0, 26.4), color=ACCENT_2, lw=0.8, ms=6)
    arrow(ax, (89.0, 32.0), (91.0, 26.4), color=ACCENT_2, lw=0.8, ms=6)

    label(ax, 56.0, 11.0, "三次页读取，和表的行数关系不大", fs=6.4,
          color=ACCENT, ha="left")
    return save(fig, "05", "index.png")


def txn():
    fig, ax = setup(5.3, 2.4)

    box(ax, 3.0, 18.0, 16.0, 8.0, fc=PALE_2, ec=LINE, radius=0.5)
    label(ax, 11.0, 22.0, "开始", fs=7.2, color=INK)
    box(ax, 23.0, 18.0, 20.0, 8.0, fc=PALE, ec=LINE, radius=0.5)
    label(ax, 33.0, 22.0, "A 账户 −100", fs=7.2, color=INK)
    box(ax, 47.0, 18.0, 20.0, 8.0, fc=PALE, ec=LINE, radius=0.5)
    label(ax, 57.0, 22.0, "B 账户 +100", fs=7.2, color=INK)
    arrow(ax, (19.0, 22.0), (22.8, 22.0), color=ACCENT_2, lw=0.9, ms=7)
    arrow(ax, (43.0, 22.0), (46.8, 22.0), color=ACCENT_2, lw=0.9, ms=7)

    box(ax, 73.0, 29.0, 24.0, 9.0, fc=PALE_BLUE, ec=ACCENT_2, radius=0.5)
    label(ax, 85.0, 33.5, "提交\n两笔都留下", fs=7.0, color=ACCENT)
    box(ax, 73.0, 7.0, 24.0, 9.0, fc=PALE_WARN, ec=WARN, radius=0.5)
    label(ax, 85.0, 11.5, "回滚\n像没发生过", fs=7.0, color=WARN)
    arrow(ax, (67.0, 23.6), (72.8, 32.0), color=ACCENT_2, lw=0.9, ms=7, rad=0.1)
    arrow(ax, (67.0, 20.4), (72.8, 12.8), color=WARN, lw=0.9, ms=7, rad=-0.1)

    label(ax, 3.0, 9.6, "做到一半出错时", fs=6.6, color=GREY, ha="left")
    label(ax, 3.0, 5.0, "已经改过的那一步必须能撤回", fs=6.6, color=GREY, ha="left")
    return save(fig, "05", "txn.png")


if __name__ == "__main__":
    keys()
    index()
    txn()
