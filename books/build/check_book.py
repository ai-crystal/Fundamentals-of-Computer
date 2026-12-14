# -*- coding: utf-8 -*-
"""书稿体检：章节完整性、字数、图片引用、禁用词、格式平衡。

用法：python books/build/check_book.py [册名 ...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOKS = ROOT / "books"

BAN = [
    "首先", "其次", "最后一点", "总而言之", "值得注意的是", "不难发现",
    "让我们一起", "在当今时代", "本章将", "本章小结", "要点回顾",
    "综上所述", "众所周知", "随着科技的", "随着技术",
]


def han_count(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def check_book(book: Path) -> list[str]:
    problems: list[str] = []
    struct = json.loads((book / "structure.json").read_text(encoding="utf-8"))
    n = 0
    for part in struct.get("parts", []):
        for ch in part["chapters"]:
            n += 1
            p = book / "chapters" / (ch if ch.endswith(".md") else ch + ".md")
            if not p.exists():
                problems.append("缺章 %s" % p.name)
                continue
            text = p.read_text(encoding="utf-8")
            chars = han_count(text)
            if chars < 2600:
                problems.append("%s 字数偏少：%d" % (p.name, chars))
            m = re.match(r"^#\s+第\s*(\d+)\s*章", text)
            if not m:
                problems.append("%s 缺少“# 第 N 章”标题" % p.name)
            elif int(m.group(1)) != n:
                problems.append("%s 章号不符：标题 %s，应为 %d" % (p.name, m.group(1), n))
            for word in BAN:
                if word in text:
                    problems.append("%s 出现套话“%s”" % (p.name, word))
            for img in re.findall(r'<img[^>]+src="([^"]+)"', text) + \
                       re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text):
                if img.startswith("http"):
                    continue
                target = (p.parent / img).resolve()
                if not target.exists():
                    problems.append("%s 图片缺失：%s" % (p.name, img))
            if text.count(":::") % 2:
                problems.append("%s 的 ::: 数量为奇数" % p.name)
            for i, line in enumerate(text.splitlines(), 1):
                if line.startswith("## ") and not re.match(r"^##\s+\d+\.\d+", line):
                    problems.append("%s:%d 二级标题缺少编号" % (p.name, i))
            if "```" not in text:
                pass
            if len(re.findall(r"^## ", text, re.M)) < 4:
                problems.append("%s 小节数偏少（%d）" % (p.name, len(re.findall(r"^## ", text, re.M))))
    # 前置页
    for rel in ("front/preface.md", "front/copyright.md", "appendix/glossary.md"):
        if not (book / rel).exists():
            problems.append("缺文件 " + rel)
    if struct.get("back"):
        for b in struct["back"]:
            if not (book / b["file"]).exists():
                problems.append("缺文件 " + b["file"])
    return problems


def main() -> None:
    names = sys.argv[1:] or [d.name for d in sorted(BOOKS.iterdir())
                             if (d / "book.json").exists()]
    total = 0
    for name in names:
        book = BOOKS / name
        probs = check_book(book)
        chars = sum(han_count(p.read_text(encoding="utf-8"))
                    for p in (book / "chapters").glob("ch*.md"))
        print("== %-9s 正文 %6d 字，%d 个问题" % (name, chars, len(probs)))
        for x in probs[:40]:
            print("   -", x)
        total += len(probs)
    print("合计问题：", total)


if __name__ == "__main__":
    main()
