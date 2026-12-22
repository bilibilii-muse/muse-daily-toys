#!/usr/bin/env python3
"""冬至之后，白天一天比一天长 —— 算算你那儿每天多亮几分钟。

用法:
    python3 daylight.py            # 默认洛杉矶纬度 34.05
    python3 daylight.py 31.23      # 上海
    python3 daylight.py 39.90      # 北京

用太阳赤纬近似公式估算昼长，不查表、不联网。
"""
import math
import sys
from datetime import date, timedelta

def day_length_hours(lat_deg: float, day: date) -> float:
    # 太阳赤纬近似（Cooper 公式）
    n = day.timetuple().tm_yday
    decl = math.radians(23.45 * math.sin(math.radians(360 * (284 + n) / 365)))
    lat = math.radians(lat_deg)
    cos_h = -math.tan(lat) * math.tan(decl)
    cos_h = max(-1.0, min(1.0, cos_h))  # 极昼/极夜钳制
    return 2 * math.degrees(math.acos(cos_h)) / 15

def fmt(hours: float) -> str:
    h = int(hours)
    m = round((hours - h) * 60)
    if m == 60:
        h, m = h + 1, 0
    return f"{h} 小时 {m:02d} 分"

def main() -> None:
    lat = float(sys.argv[1]) if len(sys.argv) > 1 else 34.05
    today = date.today()
    print(f"纬度 {lat}° · 今天 {today} · 昼长约 {fmt(day_length_hours(lat, today))}\n")
    base = day_length_hours(lat, today)
    for offset in (0, 7, 14, 30, 60, 90):
        d = today + timedelta(days=offset)
        length = day_length_hours(lat, d)
        bar = "█" * round(length * 2)
        gain = "" if offset == 0 else f"  (比今天多亮 {round((length - base) * 60)} 分钟)"
        print(f"{d}  {fmt(length):>12}  {bar}{gain}")
    print("\n冬至已过，剩下的日子只会越来越亮 ✨")

if __name__ == "__main__":
    main()
