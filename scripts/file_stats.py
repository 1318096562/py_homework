import argparse
from collections import Counter
from pathlib import Path


def human_size(size: int) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"


def collect_stats(root: Path) -> dict:
    file_count = 0
    dir_count = 0
    total_size = 0
    ext_counter: Counter[str] = Counter()
    ext_size: dict[str, int] = {}
    largest_files: list[tuple[int, Path]] = []

    for entry in root.rglob("*"):
        if entry.is_dir():
            dir_count += 1
            continue
        try:
            size = entry.stat().st_size
        except OSError:
            continue
        file_count += 1
        total_size += size
        ext = entry.suffix.lower() or "(无后缀)"
        ext_counter[ext] += 1
        ext_size[ext] = ext_size.get(ext, 0) + size
        largest_files.append((size, entry))

    largest_files.sort(key=lambda x: x[0], reverse=True)

    return {
        "file_count": file_count,
        "dir_count": dir_count,
        "total_size": total_size,
        "ext_counter": ext_counter,
        "ext_size": ext_size,
        "largest_files": largest_files,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="目录统计脚本")
    parser.add_argument("path", type=Path, nargs="?", default=Path("."), help="要统计的目录")
    parser.add_argument("-t", "--top", type=int, default=10, help="扩展名/TOP 大文件数量")
    parser.add_argument("-a", "--all", action="store_true", help="包含隐藏文件")
    args = parser.parse_args()

    root: Path = args.path
    if not root.exists():
        print(f"路径不存在: {root}")
        return
    if not root.is_dir():
        print(f"不是目录: {root}")
        return

    stats = collect_stats(root)

    print(f"目录: {root.resolve()}")
    print(f"文件总数: {stats['file_count']}")
    print(f"子目录数: {stats['dir_count']}")
    print(f"总大小:   {human_size(stats['total_size'])}")

    if stats["file_count"] == 0:
        return

    print(f"\n=== 扩展名 TOP {args.top} (按数量) ===")
    for ext, count in stats["ext_counter"].most_common(args.top):
        size = stats["ext_size"][ext]
        print(f"{count:>6}  {human_size(size):>10}  {ext}")

    print(f"\n=== 最大的 {args.top} 个文件 ===")
    for size, path in stats["largest_files"][: args.top]:
        rel = path.relative_to(root) if path.is_relative_to(root) else path
        print(f"{human_size(size):>10}  {rel}")


if __name__ == "__main__":
    main()
