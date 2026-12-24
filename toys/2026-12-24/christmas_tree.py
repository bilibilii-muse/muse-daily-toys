#!/usr/bin/env python3
"""Christmas Eve ASCII tree generator 🎄

Draw a little Christmas tree in your terminal, decorated with
seeded-random ornaments so the same seed always grows the same tree.

Usage:
    python3 christmas_tree.py                 # default tree
    python3 christmas_tree.py --height 14     # taller tree
    python3 christmas_tree.py --seed 42       # a different decoration
    python3 christmas_tree.py --message "Merry Christmas Eve!"
    python3 christmas_tree.py --plain         # no ornaments, just the tree

No dependencies. Made on 2026-12-24 (Christmas Eve) ✨
"""

import argparse
import random
import sys

ORNAMENTS = ["o", "*", "+", "@", "•"]
GREETINGS = [
    "Merry Christmas Eve! 🎄",
    "平安夜快乐，愿灯火可亲 ✨",
    "May your night be merry and bright ⭐",
]


def build_tree(height: int, seed: int, plain: bool) -> list[str]:
    """Return the tree as a list of lines (star, branches, trunk)."""
    if height < 3:
        raise ValueError("height must be at least 3")
    rng = random.Random(seed)
    width = 2 * height - 1
    lines = ["★".center(width)]
    for row in range(height):
        branch_width = 2 * row + 1
        cells = []
        for col in range(branch_width):
            edge = col == 0 or col == branch_width - 1
            if not plain and not edge and rng.random() < 0.18:
                cells.append(rng.choice(ORNAMENTS))
            else:
                cells.append("^" if edge else "*")
        lines.append("".join(cells).center(width))
    trunk = "|||".center(width)
    lines.extend([trunk, trunk])
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Grow an ASCII Christmas tree 🎄")
    parser.add_argument("--height", type=int, default=10,
                        help="tree height in rows (default: 10, min: 3)")
    parser.add_argument("--seed", type=int, default=20261224,
                        help="decoration seed; same seed, same tree")
    parser.add_argument("--message", default=None,
                        help="greeting printed under the tree")
    parser.add_argument("--plain", action="store_true",
                        help="skip the ornaments")
    args = parser.parse_args(argv)

    try:
        lines = build_tree(args.height, args.seed, args.plain)
    except ValueError as exc:
        parser.error(str(exc))

    print("\n".join(lines))
    message = args.message or GREETINGS[args.seed % len(GREETINGS)]
    print()
    print(message.center(2 * args.height - 1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
