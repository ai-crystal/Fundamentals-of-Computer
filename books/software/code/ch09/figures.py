# -*- coding: utf-8 -*-
"""第九章插图：许可证三类、依赖树、贡献流程。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def license():
    fig, ax = setup(5.3, 2.8)

    cards = [
        (2.0, 30.0, "宽松型", "MIT　BSD　Apache", "保留版权声明\n改动能商用能闭源",
         PALE_BLUE, ACCENT_2),
        (35.0, 30.0, "传染型", "GPL　LGPL　AGPL", "衍生作品\n必须同样开源",
         PALE_WARN, WARN),
        (68.0, 30.0, "商业限制型", "源码可见", "限制商用\n或按规模收费",
         PALE_2, GREY),
    ]
    for x, w, name, ex, note, fc, ec in cards:
        box(ax, x, 12.0, w, 26.0, fc=fc, ec=ec, lw=0.9, radius=0.6)
        label(ax, x + w / 2, 32.4, name, fs=7.4, color=INK)
        label(ax, x + w / 2, 26.4, ex, fs=6.3, color=SOFT)
        label(ax, x + w / 2, 17.6, note, fs=6.3, color=ec)

    for x in (32.4, 65.4):
        arrow(ax, (x, 25.0), (x + 2.2, 25.0), color=ACCENT, lw=0.9, ms=6)

    label(ax, 50.0, 44.0, "约束逐级加强", fs=6.8, color=ACCENT)
    label(ax, 2.0, 5.6, "开源不等于免费，也不等于可以拿来闭源发布", fs=6.6,
          color=GREY, ha="left")
    return save(fig, "09", "license.png")


def deptree():
    fig, ax = setup(5.3, 3.0)

    box(ax, 33.0, 44.0, 34.0, 8.0, fc=PALE_BLUE, ec=ACCENT_2, radius=0.5)
    label(ax, 50.0, 48.0, "你的项目", fs=7.2, color=ACCENT)

    l1 = [(4.0, "解析库"), (37.0, "网络库"), (70.0, "日志库")]
    for x, name in l1:
        box(ax, x, 30.0, 26.0, 7.0, fc=PALE, ec=LINE, radius=0.4)
        label(ax, x + 13.0, 33.5, name, fs=6.6, color=INK)

    leaves = [(2.0, "字符串", False), (18.0, "时间", False),
              (44.0, "编解码", True), (77.0, "序列化", False)]
    for x, name, hot in leaves:
        box(ax, x, 14.0, 12.0, 7.0, fc=PALE_WARN if hot else PALE_2,
            ec=WARN if hot else LINE, radius=0.4)
        label(ax, x + 6.0, 17.5, name, fs=6.3, color=WARN if hot else SOFT)

    for cx in (17.0, 50.0, 83.0):
        arrow(ax, (50.0, 44.0), (cx, 37.4), color=LINE, lw=0.9, ms=6)

    # 解析库的两个下游，用横杆汇合，避免连错
    ax.plot([17.0, 17.0], [30.0, 25.8], color=LINE, lw=0.9)
    ax.plot([8.0, 24.0], [25.8, 25.8], color=LINE, lw=0.9)
    for cx in (8.0, 24.0):
        arrow(ax, (cx, 25.8), (cx, 21.4), color=LINE, lw=0.9, ms=6)

    arrow(ax, (50.0, 30.0), (50.0, 21.4), color=LINE, lw=0.9, ms=6)
    arrow(ax, (83.0, 30.0), (83.0, 21.4), color=LINE, lw=0.9, ms=6)

    label(ax, 50.0, 9.4, "高危漏洞常常藏在这一层", fs=6.4, color=WARN)
    label(ax, 2.0, 3.0, "只有上面两层是你选的，下面几层是它们带进来的", fs=6.4,
          color=GREY, ha="left")
    return save(fig, "09", "deptree.png")


def contrib():
    fig, ax = setup(5.3, 2.3)

    steps = [("报告问题", "写清复现步骤"), ("复刻改代码", "在副本上动手"),
             ("发起请求", "说清改了什么"), ("自动检查", "测试与风格"),
             ("评审合并", "来回几轮")]
    xs = [2.0, 22.0, 42.0, 62.0, 82.0]
    for i, ((name, note), x) in enumerate(zip(steps, xs)):
        box(ax, x, 24.0, 16.0, 12.0, fc=PALE_BLUE if i == 4 else PALE,
            ec=ACCENT_2 if i == 4 else LINE, radius=0.5)
        label(ax, x + 8.0, 30.0, name, fs=6.6, color=INK)
        label(ax, x + 8.0, 19.0, note, fs=6.0, color=GREY)
        if i < 4:
            arrow(ax, (x + 16.0, 30.0), (x + 19.6, 30.0), color=ACCENT, lw=0.9,
                  ms=6)

    label(ax, 50.0, 40.0, "一份外部贡献要走完的五道关", fs=6.8, color=SOFT)
    label(ax, 2.0, 8.0, "每一道关卡都在替维护者省时间，绕过任何一道，代价都会落在别人身上",
          fs=6.4, color=GREY, ha="left")
    return save(fig, "09", "contrib.png")


if __name__ == "__main__":
    license()
    deptree()
    contrib()
