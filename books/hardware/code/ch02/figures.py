# -*- coding: utf-8 -*-
"""第二章插图：四种基本门、全加器结构、时钟与触发器采样。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

import matplotlib.path as mpath
from matplotlib.patches import Circle, PathPatch

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)

K = 0.5523


def _shape(ax, verts, codes, fc, ec=ACCENT, lw=1.1):
    path = mpath.Path(verts, codes)
    ax.add_patch(PathPatch(path, facecolor=fc, edgecolor=ec, lw=lw, zorder=3))


def gate_and(ax, x, y, w=12.0, h=12.0, fc=PALE_BLUE):
    r = h / 2
    x0 = x + w - r
    k = K * r
    verts = [(x, y - r), (x0, y - r), (x0 + k, y - r), (x0 + k, y + r),
             (x0, y + r), (x, y + r), (x, y - r)]
    codes = [mpath.Path.MOVETO, mpath.Path.LINETO, mpath.Path.CURVE4,
             mpath.Path.CURVE4, mpath.Path.CURVE4, mpath.Path.LINETO,
             mpath.Path.CLOSEPOLY]
    _shape(ax, verts, codes, fc)
    return x + w


def gate_or(ax, x, y, w=12.0, h=12.0, fc=PALE_BLUE):
    r = h / 2
    verts = [(x, y + r),
             (x + 0.25 * w, y + 0.52 * r), (x + 0.25 * w, y - 0.52 * r),
             (x, y - r),
             (x + 0.5 * w, y - r), (x + 0.82 * w, y - 0.3 * r), (x + w, y),
             (x + 0.82 * w, y + 0.3 * r), (x + 0.5 * w, y + r), (x, y + r),
             (x, y + r)]
    codes = [mpath.Path.MOVETO, mpath.Path.CURVE4, mpath.Path.CURVE4,
             mpath.Path.CURVE4, mpath.Path.CURVE4, mpath.Path.CURVE4,
             mpath.Path.CURVE4, mpath.Path.CURVE4, mpath.Path.CURVE4,
             mpath.Path.CURVE4, mpath.Path.CLOSEPOLY]
    _shape(ax, verts, codes, fc)
    return x + w


def gate_xor(ax, x, y, w=12.0, h=12.0, fc=PALE_BLUE):
    r = h / 2
    d = 1.5
    verts = [(x - d, y + r),
             (x - d + 0.25 * w, y + 0.52 * r),
             (x - d + 0.25 * w, y - 0.52 * r), (x - d, y - r)]
    codes = [mpath.Path.MOVETO, mpath.Path.CURVE4, mpath.Path.CURVE4,
             mpath.Path.CURVE4]
    _shape(ax, verts, codes, "none", ec=ACCENT, lw=1.1)
    return gate_or(ax, x, y, w, h, fc)


def gate_not(ax, x, y, w=10.0, h=11.0, fc=PALE_BLUE):
    r = h / 2
    verts = [(x, y + r), (x, y - r), (x + w, y), (x, y + r)]
    codes = [mpath.Path.MOVETO, mpath.Path.LINETO, mpath.Path.LINETO,
             mpath.Path.CLOSEPOLY]
    _shape(ax, verts, codes, fc)
    ax.add_patch(Circle((x + w + 1.0, y), 1.0, facecolor="white",
                        edgecolor=ACCENT, lw=1.1, zorder=4))
    return x + w + 2.0


def gates():
    fig, ax = setup(5.3, 2.6)

    gates_def = [
        ("与", "两个都为 1 才输出 1", gate_and, PALE_BLUE),
        ("或", "有一个为 1 就输出 1", gate_or, PALE_BLUE),
        ("非", "把输入反过来", gate_not, PALE_BLUE),
        ("异或", "两个不同才输出 1", gate_xor, PALE_WARN),
    ]
    centers = [14.0, 39.0, 63.0, 86.0]
    yc = 30.0

    for (name, note, fn, fc), cx in zip(gates_def, centers):
        if fn is gate_not:
            tip = fn(ax, cx - 6.0, yc, w=10.0, h=11.0, fc=fc)
            back = cx - 6.0
            ax.plot([cx - 11.5, back], [yc, yc], color=INK, lw=0.9, zorder=2)
            off = 0.0
        else:
            back = cx - 6.0
            tip = fn(ax, back, yc, w=12.0, h=12.0, fc=fc)
            off = 1.5 if fn is gate_xor else 0.0
            for dy in (3.0, -3.0):
                ax.plot([cx - 11.5, back - off], [yc + dy, yc + dy],
                        color=INK, lw=0.9, zorder=2)
        arrow(ax, (tip, yc), (tip + 3.6, yc), color=INK, lw=0.9, ms=6)

        label(ax, cx, 16.5, name, fs=9.0, color=INK, weight="bold")
        label(ax, cx, 10.6, note, fs=6.0, color=SOFT)

    return save(fig, "02", "gates.png")


def adder():
    fig, ax = setup(5.3, 3.0)

    box(ax, 14.0, 37.0, 18.0, 10.5, "半加器 1", fc=PALE_BLUE, ec=ACCENT_2, fs=8.0)
    box(ax, 48.0, 28.5, 18.0, 10.5, "半加器 2", fc=PALE_BLUE, ec=ACCENT_2, fs=8.0)
    box(ax, 28.0, 11.5, 19.0, 9.0, "或门", fc=PALE, ec=LINE, fs=8.0)

    for y, name in ((44.8, "A"), (40.2, "B")):
        ax.plot([10.0, 14.0], [y, y], color=INK, lw=0.9)
        label(ax, 2.0, y + 1.6, name, fs=7.0, color=SOFT, ha="left")

    ax.plot([32.0, 40.0, 40.0, 48.0], [44.8, 44.8, 36.0, 36.0], color=ACCENT,
            lw=1.0)
    label(ax, 40.0, 46.4, "A⊕B", fs=6.4, color=GREY)

    ax.plot([10.0, 48.0], [33.5, 33.5], color=INK, lw=0.9)
    label(ax, 2.0, 31.2, "低位进位", fs=6.4, color=SOFT, ha="left")

    arrow(ax, (66.0, 36.0), (74.6, 36.0), color=ACCENT, lw=1.0)
    label(ax, 76.6, 36.0, "本位和 S", fs=7.2, color=SOFT, ha="left")

    ax.plot([22.0, 22.0], [37.0, 24.0], color=WARN, lw=1.0)
    ax.plot([22.0, 34.0], [24.0, 24.0], color=WARN, lw=1.0)
    ax.plot([34.0, 34.0], [24.0, 20.5], color=WARN, lw=1.0)
    label(ax, 23.6, 27.4, "A·B", fs=6.4, color=WARN, ha="left")

    ax.plot([57.0, 57.0], [28.5, 22.3], color=WARN, lw=1.0)
    ax.plot([57.0, 41.0], [22.3, 22.3], color=WARN, lw=1.0)
    ax.plot([41.0, 41.0], [22.3, 20.5], color=WARN, lw=1.0)
    label(ax, 55.8, 24.0, "(A⊕B)·Cin", fs=6.4, color=WARN, ha="right")

    arrow(ax, (47.0, 16.0), (56.0, 16.0), color=WARN, lw=1.0)
    label(ax, 58.0, 16.0, "进位 Cout", fs=7.2, color=SOFT, ha="left")

    label(ax, 1.8, 4.6,
          "两个半加器算和，一个或门合进位；位数越多，进位要走的路越长",
          fs=6.3, color=GREY, ha="left")
    return save(fig, "02", "adder.png")


def clock():
    fig, ax = setup(5.3, 2.65)

    x0, x1 = 16.0, 96.0
    period = 16.0
    edges = [x0 + period * (i + 0.5) for i in range(6)]

    # 时钟
    top, bot = 39.5, 33.5
    xs, ys = [x0], [bot]
    for e in edges:
        xs += [e, e]
        ys += [bot, top]
        xs += [e + period / 2, e + period / 2]
        ys += [top, bot]
    xs.append(x1)
    ys.append(bot)
    ax.plot(xs, ys, color=INK, lw=1.2)

    # 数据 D
    dlev = {x0: 25.0}
    d_steps = [(26.0, 31.0), (48.0, 25.0), (60.0, 31.0), (78.0, 25.0)]
    xs, ys = [x0], [25.0]
    for px, lv in d_steps:
        xs += [px, px]
        ys += [ys[-1], lv]
    xs.append(x1)
    ys.append(ys[-1])
    ax.plot(xs, ys, color=ACCENT_2, lw=1.2)

    # 输出 Q，只在上升沿变化
    q_top, q_bot = 15.5, 9.5
    samples = [(26.0, 1), (48.0, 1), (60.0, 1), (78.0, 0)]
    xs, ys = [x0], [q_bot]
    for e in edges:
        level = q_bot
        for i, (px, lv) in enumerate(samples):
            if px < e:
                level = q_top if lv else q_bot
        if level != ys[-1]:
            xs += [e, e]
            ys += [ys[-1], level]
    xs.append(x1)
    ys.append(ys[-1])
    ax.plot(xs, ys, color=WARN, lw=1.5)

    for e in edges:
        ax.plot([e, e], [5.0, 45.0], color="#c9d2da", lw=0.8, ls=(0, (2.5, 2.5)),
                zorder=1)

    for y, name in ((36.5, "时钟"), (28.0, "输入 D"), (12.5, "输出 Q")):
        label(ax, 14.2, y, name, fs=7.4, color=SOFT, ha="right")

    label(ax, edges[2] + 1.2, 46.4, "上升沿", fs=6.2, color=GREY, ha="left")
    label(ax, 16.0, 2.4, "虚线是上升沿；D 在沿之间的变化不会出现在 Q 上",
          fs=6.2, color=GREY, ha="left")
    return save(fig, "02", "clock.png")


if __name__ == "__main__":
    gates()
    adder()
    clock()
