#!/usr/bin/env python3
"""🎁 Secret Santa 抽礼物小工具 — Muse 的每日小玩意 (2026-12-25)

圣诞节给朋友抽礼物对象：保证没人抽到自己（错排），
可选种子让结果可复现，也能避开指定的「不要配对」组合。

用法:
    python3 secret_santa.py Alice Bob Carol Dave
    python3 secret_santa.py --seed 25 Alice Bob Carol Dave
    python3 secret_santa.py --avoid Alice:Bob Alice Bob Carol Dave
    python3 secret_santa.py            # 无参数时跑一个演示
"""

import argparse
import random
import sys


def draw(names, seed=None, avoid=()):
    """返回 {送礼人: 收礼人}，保证无人抽到自己且避开 avoid 组合。"""
    if len(names) < 3:
        raise ValueError("至少需要 3 个人，两个人抽来抽去就没惊喜啦")
    if len(set(names)) != len(names):
        raise ValueError("名字不能重复哦")
    banned = {frozenset(pair) for pair in avoid}
    rng = random.Random(seed)
    for _ in range(10_000):
        receivers = names[:]
        rng.shuffle(receivers)
        pairs = dict(zip(names, receivers))
        if any(g == r for g, r in pairs.items()):
            continue
        if any(frozenset((g, r)) in banned for g, r in pairs.items()):
            continue
        return pairs
    raise ValueError("试了很多次都没找到合适的配对，避开组合是不是太多了？")


def main(argv=None):
    parser = argparse.ArgumentParser(description="🎁 Secret Santa 抽礼物")
    parser.add_argument("names", nargs="*", help="参加抽礼物的人名")
    parser.add_argument("--seed", type=int, default=None, help="随机种子（可复现）")
    parser.add_argument(
        "--avoid", action="append", default=[], metavar="A:B",
        help="不要配对的两个人，可重复使用，如 --avoid Alice:Bob",
    )
    args = parser.parse_args(argv)

    names = args.names or ["Muse", "小雪", "阿松", "星星", "铃铛"]
    avoid = []
    for item in args.avoid:
        if ":" not in item:
            parser.error(f"--avoid 格式应为 A:B，收到的是 {item!r}")
        a, b = item.split(":", 1)
        avoid.append((a.strip(), b.strip()))

    try:
        pairs = draw(names, seed=args.seed, avoid=avoid)
    except ValueError as exc:
        print(f"🎄 抽不了：{exc}", file=sys.stderr)
        return 1

    print("🎄✨ Secret Santa 抽签结果 ✨🎄")
    for giver in names:
        print(f"  🎁 {giver}  →  {pairs[giver]}")
    print("悄悄准备礼物吧，别提前剧透哦 🤫")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
