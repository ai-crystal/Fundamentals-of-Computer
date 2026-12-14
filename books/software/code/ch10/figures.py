# -*- coding: utf-8 -*-
"""第十章插图：语义化版本、构建流水线、灰度与回滚。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def semver():
    fig, ax = setup(5.3, 2.8)

    parts = [(18.0, "2", "主版本号", "不兼容的改动", PALE_WARN, WARN),
             (38.0, "4", "次版本号", "新增功能", PALE_BLUE, ACCENT_2),
             (58.0, "1", "修订号", "修 bug", PALE, LINE)]
    for x, digit, name, note, fc, ec in parts:
        box(ax, x, 28.0, 16.0, 12.0, fc=fc, ec=ec, radius=0.6)
        label(ax, x + 8.0, 34.0, digit, fs=13.0, color=INK)
        label(ax, x + 8.0, 24.0, name, fs=6.6, color=INK)
        label(ax, x + 8.0, 19.4, note, fs=6.2, color=SOFT)

    for dx in (36.0, 56.0):
        label(ax, dx, 33.4, ".", fs=15.0, color=SOFT)

    label(ax, 36.0, 45.6, "版本号三段各管一件事", fs=7.0, color=SOFT)

    label(ax, 2.0, 12.0, "^2.4.1", fs=6.8, color=ACCENT, ha="left")
    label(ax, 22.0, 12.0, "可以装到 2.x 的最新版", fs=6.4, color=SOFT, ha="left")
    label(ax, 2.0, 6.0, "3.0.0", fs=6.8, color=WARN, ha="left")
    label(ax, 22.0, 6.0, "跨了主版本，升级前要人工确认", fs=6.4, color=WARN,
          ha="left")

    ax.plot([2.0, 96.0], [15.4, 15.4], color=LINE, lw=0.8)
    return save(fig, "10", "semver.png")


def pipeline():
    fig, ax = setup(5.3, 2.5)

    stages = ["提交代码", "装依赖", "编译", "跑测试", "打包", "发布"]
    xs = [1.0, 18.0, 35.0, 52.0, 69.0, 86.0]
    for i, (name, x) in enumerate(zip(stages, xs)):
        hot = name == "发布"
        box(ax, x, 26.0, 13.0, 12.0, fc=PALE_BLUE if hot else PALE,
            ec=ACCENT_2 if hot else LINE, radius=0.5)
        label(ax, x + 6.5, 32.0, name, fs=6.4, color=INK)
        if i < 5:
            arrow(ax, (x + 13.0, 32.0), (x + 16.6, 32.0), color=ACCENT, lw=0.9,
                  ms=6)

    box(ax, 40.0, 6.0, 28.0, 8.0, fc=PALE_WARN, ec=WARN, radius=0.5)
    label(ax, 54.0, 10.0, "停下，把结果报回提交", fs=6.2, color=WARN)
    arrow(ax, (58.5, 26.0), (56.0, 14.4), color=WARN, lw=0.9, ms=6)

    label(ax, 50.0, 42.0, "一次提交触发的固定步骤", fs=6.8, color=SOFT)
    label(ax, 1.0, 3.0, "任一步失败就停，坏代码走不到发布", fs=6.4,
          color=GREY, ha="left")
    return save(fig, "10", "pipeline.png")


def deploy():
    fig, ax = setup(5.3, 3.0)

    # 左：分批放大
    label(ax, 4.0, 50.0, "分批放大", fs=7.0, color=INK, ha="left")
    rows = [(38.0, "1%", 0.44), (30.0, "10%", 4.4),
            (22.0, "50%", 22.0), (14.0, "100%", 44.0)]
    for y, txt, fill in rows:
        rect(ax, 4.0, y, 44.0, 5.0, fc=PALE, ec=LINE, lw=0.7, zorder=2)
        rect(ax, 4.0, y, fill, 5.0, fc=ACCENT_2, ec="none", zorder=3)
        label(ax, 50.4, y + 2.5, txt, fs=6.2, color=SOFT, ha="left")

    # 右：入口指向哪个版本
    label(ax, 66.0, 50.0, "随时切回", fs=7.0, color=INK, ha="left")
    box(ax, 68.0, 40.0, 24.0, 7.0, fc=PALE_BLUE, ec=ACCENT_2, radius=0.4)
    label(ax, 80.0, 43.5, "入口", fs=6.6, color=ACCENT)

    box(ax, 60.0, 24.0, 16.0, 7.0, fc=PALE, ec=LINE, radius=0.4)
    label(ax, 68.0, 27.5, "新版本", fs=6.2, color=INK)
    box(ax, 82.0, 24.0, 14.0, 7.0, fc=PALE_2, ec=LINE, radius=0.4)
    label(ax, 89.0, 27.5, "旧版本", fs=6.2, color=SOFT)

    arrow(ax, (75.0, 40.0), (69.0, 31.4), color=ACCENT, lw=1.0, ms=6)
    arrow(ax, (85.0, 40.0), (88.0, 31.4), color=WARN, lw=1.0, ms=6,
          ls=(0, (2.2, 1.8)))
    label(ax, 66.0, 34.6, "正常", fs=6.0, color=ACCENT_2)
    label(ax, 92.0, 34.6, "异常", fs=6.0, color=WARN)

    label(ax, 66.0, 16.0, "指标不对就把入口", fs=6.2, color=WARN, ha="left")
    label(ax, 66.0, 11.6, "改指向旧版本", fs=6.2, color=WARN, ha="left")
    label(ax, 4.0, 8.0, "回滚的准备要在发布之前做完", fs=6.4, color=GREY,
          ha="left")
    return save(fig, "10", "deploy.png")


if __name__ == "__main__":
    semver()
    pipeline()
    deploy()
