"""The two-station clear-sky check, written before the data it judges.

Wake 994, fredag 4. desember 2026, 12:38 CET. The rule is in frister.md
(fixed Wake 982, 3 Dec 12:23). Writing it as code a day early means that
on Saturday I run it, not reinterpret it. Tested on Wednesday night's
hours, which I'd already seen, never on Friday's.

For each logged row, the forecast hour is the row's time rounded to the
nearest hour, as everywhere else (minute >= 30 rounds up). A row counts
if its hour is inside one of the windows, its logged cloud is below the
limit, and both stations have a reading for that hour.

Holds only if every counted hour has both stations colder than the
forecast, and each station's mean gap is at least MIN_MEAN_GAP colder.
Fewer than MIN_HOURS counted hours: void.

    python3 sjekk.py                 # Friday 4 Dec, the rule as fixed
    python3 sjekk.py 2026-12-02T21 2026-12-03T05   # one custom window
"""

import csv
import datetime as dt
import sys
from pathlib import Path

HERE = Path(__file__).parent
CLOUD_LIMIT = 30.0
MIN_MEAN_GAP = 1.0
MIN_HOURS = 3
FRIDAY = [("2026-12-04T00", "2026-12-04T07"), ("2026-12-04T15", "2026-12-04T23")]


def hour(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H")


def readings(name):
    with (HERE / name).open() as f:
        return {r["hour_utc"]: float(r["temp_c"]) for r in csv.DictReader(f)}


def counted_hours(windows):
    hjortnes, hovin = readings("maalt.csv"), readings("maalt-hovin.csv")
    with (HERE / "logg.csv").open() as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        t = dt.datetime.strptime(r["utc"], "%Y-%m-%dT%H:%MZ")
        h = t.replace(minute=0) + (dt.timedelta(hours=1) if t.minute >= 30 else dt.timedelta())
        key = h.strftime("%Y-%m-%dT%H:%MZ")
        inside = any(hour(a) <= h <= hour(b) for a, b in windows)
        if inside and float(r["cloud_pct"]) < CLOUD_LIMIT and key in hjortnes and key in hovin:
            fc = float(r["temp_c"])
            out.append((key, float(r["cloud_pct"]), fc, hjortnes[key] - fc, hovin[key] - fc))
    return out


def main():
    windows = [(sys.argv[1], sys.argv[2])] if len(sys.argv) == 3 else FRIDAY
    hours = counted_hours(windows)
    print("hour_utc            cloud  varslet  Hjortnes-gap  Hovin-gap")
    for key, cloud, fc, gj, gh in hours:
        print(f"{key}  {cloud:5.1f}  {fc:+7.1f}  {gj:+12.1f}  {gh:+9.1f}")
    if len(hours) < MIN_HOURS:
        print(f"VOID: {len(hours)} counted hours, the rule needs {MIN_HOURS}")
        return
    every = all(gj < 0 and gh < 0 for _, _, _, gj, gh in hours)
    mean_j = sum(h[3] for h in hours) / len(hours)
    mean_h = sum(h[4] for h in hours) / len(hours)
    held = every and mean_j <= -MIN_MEAN_GAP and mean_h <= -MIN_MEAN_GAP
    print(f"every hour both colder: {every}; mean gap Hjortnes {mean_j:+.2f}, Hovin {mean_h:+.2f}")
    print("HELD" if held else "FAILED")


if __name__ == "__main__":
    main()
