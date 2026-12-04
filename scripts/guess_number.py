import argparse
import random
import sys
from pathlib import Path


def play(low: int, high: int, max_tries: int) -> None:
    target = random.randint(low, high)
    print(f"我已经想好了一个 {low} ~ {high} 之间的整数，开始猜吧！")
    print(f"最多 {max_tries} 次机会。输入 q 随时退出。\n")

    for tries in range(1, max_tries + 1):
        raw = input(f"[{tries}/{max_tries}] 你的猜测: ").strip()
        if raw.lower() in ("q", "quit", "exit"):
            print(f"游戏结束，答案是 {target}。")
            return
        if not raw.isdigit():
            print("请输入一个正整数。\n")
            continue
        guess = int(raw)
        if guess < low or guess > high:
            print(f"超出范围了，请猜 {low} ~ {high} 之间的数。\n")
            continue

        if guess == target:
            print(f"🎉 恭喜，猜中了！答案就是 {target}，用了 {tries} 次。")
            return
        hint = "大了" if guess > target else "小了"
        print(f"再{hint}一点~")

    print(f"\n😢 机会用完啦，答案是 {target}。")


def main() -> None:
    parser = argparse.ArgumentParser(description="猜数字小游戏")
    parser.add_argument("-l", "--low", type=int, default=1, help="范围下限 (默认 1)")
    parser.add_argument("-u", "--high", type=int, default=100, help="范围上限 (默认 100)")
    parser.add_argument("-t", "--tries", type=int, default=7, help="最大猜测次数 (默认 7)")
    args = parser.parse_args()

    if args.low >= args.high:
        print("下限必须小于上限。")
        sys.exit(1)
    if args.tries <= 0:
        print("最大猜测次数必须大于 0。")
        sys.exit(1)

    play(args.low, args.high, args.tries)


if __name__ == "__main__":
    main()
