"""小游戏。"""

from __future__ import annotations

import random
from collections.abc import Callable


def play_guess(
    target: int | None = None,
    *,
    max_tries: int = 7,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> bool:
    """猜 1-100 的数字，返回是否猜中。"""
    answer = target if target is not None else random.randint(1, 100)

    for attempt in range(1, max_tries + 1):
        raw = input_fn(f"第 {attempt}/{max_tries} 次，输入 1-100：")
        try:
            guess = int(raw)
        except ValueError:
            output_fn("请输入整数")
            continue

        if guess == answer:
            output_fn(f"猜对了，用了 {attempt} 次")
            return True
        output_fn("大了" if guess > answer else "小了")

    output_fn(f"次数用完，答案是 {answer}")
    return False
