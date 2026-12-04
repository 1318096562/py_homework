import argparse
import re
from collections import Counter
from pathlib import Path

WORD_RE = re.compile(r"[A-Za-z][A-Za-z0-9_+-]*")


def top_words(path: Path, n: int = 10) -> list[tuple[str, int]]:
    text = path.read_text(encoding="utf-8").lower()
    words = WORD_RE.findall(text)
    return Counter(words).most_common(n)


def main() -> None:
    parser = argparse.ArgumentParser(description="统计文本词频")
    parser.add_argument("path", type=Path, help="要统计的文件")
    parser.add_argument("-n", "--top", type=int, default=10, help="输出前 N 个")
    args = parser.parse_args()

    for word, count in top_words(args.path, args.top):
        print(f"{count:>5}  {word}")


if __name__ == "__main__":
    main()