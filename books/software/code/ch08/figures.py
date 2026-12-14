# -*- coding: utf-8 -*-
"""第八章插图：分层依赖方向、两种切法的耦合、三种架构风格。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def deps():
    fig, ax = setup(5.3, 3.0)

    layers = [("表现层", 40.0, PALE_BLUE, ACCENT_2),
              ("业务层", 26.0, PALE, LINE),
              ("数据层", 12.0, PALE_2, LINE)]
    for name, y, fc, ec in layers:
        box(ax, 16.0, y, 58.0, 10.0, fc=fc, ec=ec, radius=0.5)
        label(ax, 45.0, y + 5.0, name, fs=7.6, color=INK)

    for y in (36.0, 22.0):
        arrow(ax, (45.0, y), (45.0, y - 3.6), color=ACCENT, lw=1.0, ms=7)

    label(ax, 16.0, 54.0, "依赖只能向下", fs=7.0, color=ACCENT, ha="left")

    # 反向依赖被禁止
    arrow(ax, (86.0, 17.0), (86.0, 44.0), color=WARN, lw=1.1, ms=7,
          ls=(0, (2.4, 1.8)))
    ax.plot([83.4, 88.6], [28.6, 33.4], color=WARN, lw=1.6)
    ax.plot([83.4, 88.6], [33.4, 28.6], color=WARN, lw=1.6)
    label(ax, 86.0, 46.8, "反向调用", fs=6.4, color=WARN)
    label(ax, 86.0, 6.0, "下层一旦知道上层，\n就无法单独测试与复用", fs=6.2,
          color=GREY)
    label(ax, 16.0, 6.0, "界面调业务，业务调数据", fs=6.4, color=SOFT,
          ha="left")
    return save(fig, "08", "deps.png")


def coupling():
    fig, ax = setup(5.3, 3.6)

    rows = ["审批", "查验", "导出"]
    cols = ["页面", "规则", "存储"]
    cw, ch = 11.0, 11.0
    y0 = 20.0

    def grid(x0, by_row, thick_row, thick_col):
        fills = [PALE_BLUE, PALE_WARN, PALE]
        for r in range(3):
            for c in range(3):
                color = fills[r] if by_row else fills[c]
                rect(ax, x0 + c * cw, y0 + (2 - r) * ch, cw, ch,
                     fc=color, ec=LINE, lw=0.8, zorder=2)
        for c in range(1, 3):
            ax.plot([x0 + c * cw, x0 + c * cw], [y0, y0 + 3 * ch],
                    color=INK, lw=1.7, zorder=4) if thick_col else                 ax.plot([x0 + c * cw, x0 + c * cw], [y0, y0 + 3 * ch],
                        color=WHITE_LINE, lw=0.7, zorder=4)
        for r in range(1, 3):
            yy = y0 + r * ch
            if thick_row:
                ax.plot([x0, x0 + 3 * cw], [yy, yy], color=INK, lw=1.7,
                        zorder=4)
            else:
                ax.plot([x0, x0 + 3 * cw], [yy, yy], color=WHITE_LINE,
                        lw=0.7, zorder=4)
        rect(ax, x0 - 0.7, y0 + 2 * ch - 0.7, 3 * cw + 1.4, ch + 1.4,
             fc="none", ec=ACCENT, lw=1.1, zorder=6)
        ax.patches[-1].set_linestyle((0, (3.4, 2.2)))
        for r in range(3):
            label(ax, x0 - 2.6, y0 + (2 - r) * ch + ch / 2, rows[r], fs=6.4,
                  color=SOFT, ha="right")

    WHITE_LINE = "#dcdcd8"

    grid(22.0, by_row=False, thick_row=False, thick_col=True)
    grid(68.0, by_row=True, thick_row=True, thick_col=False)

    for c in range(3):
        label(ax, 22.0 + c * cw + cw / 2, y0 + 3 * ch + 3.4, cols[c],
              fs=6.4, color=GREY)
        label(ax, 68.0 + c * cw + cw / 2, y0 + 3 * ch + 3.4, cols[c],
              fs=6.4, color=GREY)

    label(ax, 38.5, 62.0, "按技术分层切", fs=7.2, color=INK)
    label(ax, 84.5, 62.0, "按功能切", fs=7.2, color=INK)
    label(ax, 38.5, 12.6, "一次改动要横穿三个模块", fs=6.4, color=ACCENT)
    label(ax, 84.5, 12.6, "一次改动只落在一个模块", fs=6.4, color=ACCENT)
    label(ax, 3.0, 4.6, "虚线框是同一次改动涉及的三段代码，深色实线是模块边界",
          fs=6.2, color=GREY, ha="left")
    return save(fig, "08", "coupling.png")


def styles():
    fig, ax = setup(5.3, 2.8)

    label(ax, 17.0, 44.0, "分层", fs=7.4, color=INK, weight="bold")
    for y, name in ((34.0, "界面"), (24.0, "业务"), (14.0, "数据")):
        box(ax, 5.0, y, 24.0, 7.0, fc=PALE_BLUE if y == 34.0 else PALE,
            ec=LINE, radius=0.4)
        label(ax, 17.0, y + 3.5, name, fs=6.6, color=INK)
    for y in (34.0, 24.0):
        arrow(ax, (17.0, y), (17.0, y - 2.6), color=ACCENT_2, lw=0.8, ms=6)

    label(ax, 17.0, 6.0, "请求自上而下走完几层", fs=6.2, color=GREY)

    label(ax, 50.0, 44.0, "事件驱动", fs=7.4, color=INK, weight="bold")
    box(ax, 39.0, 32.0, 22.0, 7.0, fc=PALE_BLUE, ec=ACCENT_2, radius=0.4)
    label(ax, 50.0, 35.5, "下单完成", fs=6.6, color=ACCENT)
    for x, name in ((36.0, "积分"), (46.0, "库存"), (56.0, "通知")):
        box(ax, x, 16.0, 9.0, 7.0, fc=PALE, ec=LINE, radius=0.4)
        label(ax, x + 4.5, 19.5, name, fs=6.4, color=SOFT)
        arrow(ax, (50.0, 32.0), (x + 4.5, 23.4), color=ACCENT_2, lw=0.7,
              ms=5, rad=0.0)
    label(ax, 50.0, 6.0, "谁关心谁订阅，发的人不知道", fs=6.2, color=GREY)

    label(ax, 83.0, 44.0, "微服务", fs=7.4, color=INK, weight="bold")
    nodes = [(70.0, 32.0, "订单"), (84.0, 32.0, "库存"), (77.0, 18.0, "支付")]
    for x, y, name in nodes:
        box(ax, x, y, 12.0, 7.0, fc=PALE, ec=LINE, radius=0.4)
        label(ax, x + 6.0, y + 3.5, name, fs=6.4, color=INK)
    ax.plot([82.0, 84.0], [35.5, 35.5], color=ACCENT_2, lw=0.8)
    ax.plot([82.0, 80.0], [32.0, 25.0], color=ACCENT_2, lw=0.8)
    ax.plot([90.0, 86.0], [32.0, 25.0], color=ACCENT_2, lw=0.8)
    label(ax, 83.0, 6.0, "各自部署，调用走网络", fs=6.2, color=GREY)
    return save(fig, "08", "styles.png")


if __name__ == "__main__":
    deps()
    coupling()
    styles()
