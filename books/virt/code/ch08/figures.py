# -*- coding: utf-8 -*-
"""第八章插图：构建缓存、compose 的服务拓扑、Kubernetes 的对象层次。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

from figstyle import (ACCENT, ACCENT_2, BLUE, GREY, INK, LINE, PALE, PALE_2,
                      PALE_BLUE, PALE_WARN, SOFT, WARN, arrow, box, label,
                      rect, save, setup)


def build_cache():
    fig, ax = setup(5.3, 3.0)          # ymax = 56.6
    label(ax, 26.0, 52.6, "第一次构建", fs=8.2, color=INK, weight="bold")
    label(ax, 74.0, 52.6, "只改了应用代码，再构建一次", fs=8.2, color=INK, weight="bold")

    steps = ["FROM python:3.12-slim",
             "COPY requirements.txt",
             "RUN pip install",
             "COPY . /app",
             "CMD python app.py"]
    ys = [43.0, 34.5, 26.0, 17.5, 9.0]
    for i, (txt, y) in enumerate(zip(steps, ys)):
        box(ax, 3.0, y, 45.0, 7.0, fc=PALE, ec=LINE, lw=0.9)
        label(ax, 5.4, y + 3.5, txt, fs=6.4, color=INK, ha="left")
        label(ax, 46.2, y + 3.5, "第 %d 层" % (i + 1), fs=6.0, color=GREY, ha="right")

        hit = i < 3
        box(ax, 52.0, y, 45.0, 7.0, fc=PALE_BLUE if hit else PALE_WARN, ec=LINE, lw=0.9)
        label(ax, 54.4, y + 3.5, txt, fs=6.4, color=INK, ha="left")
        label(ax, 95.2, y + 3.5, "复用" if hit else "重建", fs=6.0,
              color=ACCENT if hit else WARN, ha="right")

    ax.plot([50.0, 50.0], [8.0, 51.0], color=LINE, lw=0.7, ls=(0, (4, 3)))
    label(ax, 50.0, 3.2, "前三步没有变，直接拿现成的层；后面的步骤失效，从头往下重做",
          fs=6.8, color=GREY)
    return save(fig, "08", "build-cache.png")


def compose_topology():
    fig, ax = setup(5.3, 3.05)         # ymax = 57.5
    rect(ax, 2.0, 2.2, 96.0, 49.4, fc="none", ec=LINE, lw=0.9, zorder=1)
    label(ax, 50.0, 55.2, "一条 compose up，四个容器和一个网络", fs=8.2, color=INK,
          weight="bold")

    label(ax, 18.0, 45.6, "对外映射 8080 端口", fs=6.4, color=GREY)
    box(ax, 6.0, 34.0, 26.0, 9.4, "web\n静态页面与反向代理", fc=PALE_BLUE, fs=6.8,
        color=BLUE)
    box(ax, 36.0, 34.0, 26.0, 9.4, "api\n业务逻辑", fc=PALE, fs=6.8)
    box(ax, 66.0, 34.0, 26.0, 9.4, "db\n数据库", fc=PALE_2, fs=6.8)

    box(ax, 36.0, 14.0, 26.0, 9.4, "cache\n缓存", fc=PALE_2, fs=6.8)
    box(ax, 66.0, 14.0, 26.0, 9.4, "卷\n数据落在宿主磁盘", fc=PALE_WARN, fs=6.6, color=WARN)

    arrow(ax, (32.4, 38.7), (35.6, 38.7), color=ACCENT, lw=1.1, ms=8)
    arrow(ax, (62.4, 38.7), (65.6, 38.7), color=ACCENT, lw=1.1, ms=8)
    arrow(ax, (46.0, 33.6), (46.0, 23.8), color=ACCENT, lw=1.1, ms=8)
    arrow(ax, (79.0, 33.6), (79.0, 23.8), color=ACCENT, lw=1.1, ms=8)

    label(ax, 50.0, 5.4, "服务名就是主机名，端口只在网络内部开放", fs=6.8, color=GREY)
    return save(fig, "08", "compose.png")


def k8s_objects():
    fig, ax = setup(5.3, 3.4)          # ymax = 64.2
    box(ax, 30.0, 54.0, 40.0, 6.6, "Deployment　声明要 3 个副本", fc=PALE_BLUE, fs=7.0,
        color=BLUE)
    box(ax, 30.0, 43.0, 40.0, 6.6, "ReplicaSet　盯着实际数量", fc=PALE, fs=7.0)
    arrow(ax, (50.0, 53.6), (50.0, 49.8), color=SOFT, lw=0.9, ms=7, ls=(0, (3, 2)))

    pods = [4.0, 39.0, 74.0]
    for x in pods:
        box(ax, x + 2.0, 25.0, 20.0, 10.0, "Pod\n最小调度单位", fc="white", fs=6.6,
            ec=LINE)
    arrow(ax, (44.0, 42.6), (26.0, 35.4), color=SOFT, lw=0.9, ms=7, ls=(0, (3, 2)))
    arrow(ax, (50.0, 42.6), (50.0, 35.4), color=SOFT, lw=0.9, ms=7, ls=(0, (3, 2)))
    arrow(ax, (56.0, 42.6), (74.0, 35.4), color=SOFT, lw=0.9, ms=7, ls=(0, (3, 2)))

    box(ax, 28.0, 12.0, 44.0, 6.8, "Service　一个不变的地址和端口", fc=PALE_WARN, fs=7.0,
        color=WARN)
    arrow(ax, (34.0, 18.8), (22.0, 24.6), color=ACCENT, lw=1.1, ms=8)
    arrow(ax, (50.0, 18.8), (50.0, 24.6), color=ACCENT, lw=1.1, ms=8)
    arrow(ax, (66.0, 18.8), (78.0, 24.6), color=ACCENT, lw=1.1, ms=8)

    box(ax, 26.0, 2.4, 20.0, 6.2, "外部请求", fc=PALE_2, fs=6.8)
    arrow(ax, (36.0, 9.0), (36.0, 11.6), color=ACCENT, lw=1.1, ms=8)

    ax.plot([60.0, 70.0], [6.6, 6.6], color=SOFT, lw=0.9, ls=(0, (3, 2)))
    label(ax, 72.0, 6.6, "谁管谁", fs=6.2, color=GREY, ha="left")
    ax.plot([60.0, 70.0], [3.4, 3.4], color=ACCENT, lw=1.1)
    label(ax, 72.0, 3.4, "谁连谁", fs=6.2, color=GREY, ha="left")
    return save(fig, "08", "k8s-objects.png")


if __name__ == "__main__":
    build_cache()
    compose_topology()
    k8s_objects()
