"""命令行入口。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .games import play_guess
from .stats import collect_stats, human_size, top_words_in_file


def cmd_words(args: argparse.Namespace) -> int:
    path = Path(args.path)
    if not path.is_file():
        print(f"文件不存在: {path}", file=sys.stderr)
        return 1
    for word, count in top_words_in_file(path, args.top):
        print(f"{count:>5}  {word}")
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    root = Path(args.path)
    if not root.is_dir():
        print(f"目录不存在: {root}", file=sys.stderr)
        return 1

    stats = collect_stats(root, include_hidden=args.all)
    print(f"目录: {root.resolve()}")
    print(f"文件: {stats.files}  子目录: {stats.dirs}  总大小: {human_size(stats.total_size)}")
    if stats.files == 0:
        return 0

    print("\n按扩展名:")
    for ext, count in stats.by_ext.most_common(args.top):
        print(f"{count:>6}  {ext}")

    print("\n最大文件:")
    for size, path in stats.largest[: args.top]:
        print(f"{human_size(size):>10}  {path.relative_to(root)}")
    return 0


def cmd_guess(_args: argparse.Namespace) -> int:
    play_guess()
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="py-homework", description="Python 练习工具集")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    sub = parser.add_subparsers(dest="command", required=True)

    p_words = sub.add_parser("words", help="统计英文词频")
    p_words.add_argument("path", type=Path, help="要统计的文件")
    p_words.add_argument("-n", "--top", type=int, default=10, help="输出前 N 个")
    p_words.set_defaults(func=cmd_words)

    p_stats = sub.add_parser("stats", help="统计目录")
    p_stats.add_argument("path", type=Path, nargs="?", default=Path("."), help="目录路径")
    p_stats.add_argument("-t", "--top", type=int, default=10, help="显示前 N 项")
    p_stats.add_argument("-a", "--all", action="store_true", help="包含隐藏文件")
    p_stats.set_defaults(func=cmd_stats)

    p_guess = sub.add_parser("guess", help="玩猜数字")
    p_guess.set_defaults(func=cmd_guess)

    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
