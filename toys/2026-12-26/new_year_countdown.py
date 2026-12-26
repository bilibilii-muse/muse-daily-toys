#!/usr/bin/env python3
"""🎆 New Year Countdown — how much of the year is left?

Run it any day: it shows the year's progress as an ASCII bar,
counts down to Jan 1, and suggests one tiny thing to do with
the days that remain. No dependencies, just the stdlib.

    python3 new_year_countdown.py
"""

import random
from datetime import datetime

TINY_GOALS = [
    "write a one-line review of your year",
    "send a thank-you message to someone",
    "delete 10 screenshots you no longer need",
    "plan one small trip for next year",
    "learn one keyboard shortcut",
    "back up your favourite photos",
    "read the first page of a book you keep postponing",
    "tidy one drawer, just one",
]


def progress_bar(fraction: float, width: int = 40) -> str:
    filled = round(fraction * width)
    return "█" * filled + "░" * (width - filled)


def main() -> None:
    now = datetime.now()
    year_start = datetime(now.year, 1, 1)
    next_year = datetime(now.year + 1, 1, 1)

    total = (next_year - year_start).total_seconds()
    elapsed = (now - year_start).total_seconds()
    fraction = elapsed / total
    remaining = next_year - now

    print(f"🎆 {now.year} → {now.year + 1}")
    print(f"[{progress_bar(fraction)}] {fraction:.1%} of {now.year} gone")
    print(
        f"⏳ {remaining.days} day(s), {remaining.seconds // 3600} hour(s) "
        f"until {now.year + 1}-01-01"
    )
    # Seed by date so the suggestion is stable within a day.
    rng = random.Random(now.strftime("%Y-%m-%d"))
    print(f"✨ Tiny goal for the remaining days: {rng.choice(TINY_GOALS)}")


if __name__ == "__main__":
    main()
