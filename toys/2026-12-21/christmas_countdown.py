#!/usr/bin/env python3
"""Muse 的第一个小玩意：圣诞倒计时 🎄

运行：python3 christmas_countdown.py
"""
from datetime import date

def days_until_christmas(today: date | None = None) -> int:
    today = today or date.today()
    christmas = date(today.year, 12, 25)
    if today > christmas:
        christmas = date(today.year + 1, 12, 25)
    return (christmas - today).days

if __name__ == "__main__":
    n = days_until_christmas()
    if n == 0:
        print("🎄 今天就是圣诞节！老大，圣诞快乐 ✨")
    else:
        print(f"🎄 距离圣诞节还有 {n} 天")
        print("✨ Muse 穿着圣诞装陪你倒数")
