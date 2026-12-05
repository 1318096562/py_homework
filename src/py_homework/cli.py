"""命令行入口。"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from . import __version__
from .config import load_settings
from .exceptions import AppError, InputError
from .games import play_guess
from .logging_setup import setup_logging
from .stats import collect_stats, human_size, top_words_in_file

logger = logging.getLogger(__name__)


def cmd_words(args: argparse.Namespace) -> int:
    path = Path(args.path)
    if not path.is_file():
        raise InputError(f"文件不存在: {path}")

    logger.debug("统计词频: %s (top=%d)", path, args.top)
    for word, count in top_words_in_file(path, args.top):
        print(f"{count:>5}  {word}")
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    root = Path(args.path)
    if not root.is_dir():
        raise InputError(f"目录不存在: {root}")

    stats = collect_stats(root, include_hidden=args.all)
    logger.debug("扫描目录: %s", root.resolve())

    print(f"目录: {root.resolve()}")
    print(f"文件: {stats.files}  子目录: {stats.dirs}  总大小: {human_size(stats.total_size)}")
    if stats.files == 0:
        logger.info("目录为空")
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
    parser.add_argument("-v", "--verbose", action="store_true", help="输出调试日志")
    parser.add_argument("--log-file", type=Path, default=None, help="日志文件路径")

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
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    parser = build_parser()
    args = parser.parse_args(argv)

    overrides: dict[str, object] = {}
    if args.verbose:
        overrides["log_level"] = "DEBUG"
    if args.log_file:
        overrides["log_file"] = Path(args.log_file)

    settings = load_settings(**overrides)
    setup_logging(settings.log_level, settings.log_file)

    try:
        return args.func(args)
    except AppError as exc:
        logger.error("%s", exc)
        return exc.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
