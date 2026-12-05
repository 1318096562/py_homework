"""词频统计与目录统计。"""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

WORD_RE = re.compile(r"[A-Za-z][A-Za-z0-9_+-]*")

IGNORED_DIRS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    "node_modules",
}


def top_words(text: str, n: int = 10) -> list[tuple[str, int]]:
    """返回出现次数最多的 n 个英文单词。"""
    words = WORD_RE.findall(text.lower())
    return Counter(words).most_common(n)


def top_words_in_file(path: Path, n: int = 10) -> list[tuple[str, int]]:
    return top_words(path.read_text(encoding="utf-8", errors="ignore"), n)


def human_size(size: float) -> str:
    """把字节数格式化成易读字符串。"""
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"


@dataclass
class DirStats:
    files: int = 0
    dirs: int = 0
    total_size: int = 0
    by_ext: Counter = field(default_factory=Counter)
    largest: list[tuple[int, Path]] = field(default_factory=list)


def collect_stats(root: Path, *, include_hidden: bool = False) -> DirStats:
    """遍历目录，统计文件数、大小与扩展名分布。"""
    stats = DirStats()
    for entry in root.rglob("*"):
        rel_parts = entry.relative_to(root).parts
        if any(part in IGNORED_DIRS for part in rel_parts):
            continue
        if not include_hidden and any(part.startswith(".") for part in rel_parts):
            continue
        if entry.is_dir():
            stats.dirs += 1
            continue
        try:
            size = entry.stat().st_size
        except OSError:
            continue
        stats.files += 1
        stats.total_size += size
        ext = entry.suffix.lower() or "(无后缀)"
        stats.by_ext[ext] += 1
        stats.largest.append((size, entry))

    stats.largest.sort(key=lambda item: item[0], reverse=True)
    return stats
