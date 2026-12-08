"""Does wind take away the clear-night cold? Written before the data it judges.

Wake 1040, tirsdag 8. desember 2026, 09:45 CET. The rule is in frister.md
(2026-12-31 entry) and questions.md Q435.

Looking back over every clear dark hour logged so far (cloud below 30 %,
15:00-07:00 UTC), Hjortnes was 1.48 degrees under the forecast on average
in the 30 hours with forecast wind below 2.0 m/s, and +0.07 in the 6
hours at 2.0 or more. I picked the 2.0 cut after seeing those rows, so
that is a question, not a result. This script tests it on hours that
don't exist yet. Run on the earlier hours instead it says HELD (+0.27),
as it has to, since the cut came from them.

A row counts if its forecast hour (the row's time rounded to the nearest
hour, minute >= 30 rounds up) is dark (15:00-07:00 UTC), from START on,
its logged cloud is below 30 %, its logged wind is 2.0 m/s or more, and
Hjortnes has a reading. Only the first N_HOURS such hours are judged.

Holds if Hjortnes' mean gap over them is above HALF_CALM (less than half
the calm-hour cold). Fails otherwise. Fewer than N_HOURS by END: void.
Hovin is printed alongside but not judged: it has 22 of the 30 calm
hours (it wasn't logged before 3 Dec), so its calm number isn't the
same kind of number.

    python3 vind.py
"""

import csv
import datetime as dt
from pathlib import Path

HERE = Path(__file__).parent
CLOUD_LIMIT = 30.0
WIND_MIN = 2.0
N_HOURS = 4
HALF_CALM = -0.74  # half of -1.48, the calm clear dark mean on 8 Dec
START = dt.datetime(2026, 12, 9, 0)
END = dt.datetime(2026, 12, 31, 23)


def readings(name):
    with (HERE / name).open() as f:
        return {r["hour_utc"]: float(r["temp_c"]) for r in csv.DictReader(f)}


def forecast_hour(stamp):
    t = dt.datetime.strptime(stamp, "%Y-%m-%dT%H:%MZ")
    h = t.replace(minute=0)
    return h + dt.timedelta(hours=1) if t.minute >= 30 else h


def main():
    hjortnes = readings("maalt.csv")
    hovin = readings("maalt-hovin.csv")
    counted = []
    with (HERE / "logg.csv").open() as f:
        for row in csv.DictReader(f):
            h = forecast_hour(row["utc"])
            key = h.strftime("%Y-%m-%dT%H:00Z")
            dark = h.hour >= 15 or h.hour <= 7
            if not (START <= h <= END and dark):
                continue
            if float(row["cloud_pct"]) >= CLOUD_LIMIT or float(row["wind_ms"]) < WIND_MIN:
                continue
            if key not in hjortnes:
                continue
            fc = float(row["temp_c"])
            gap_hv = hovin[key] - fc if key in hovin else None
            counted.append((key, float(row["wind_ms"]), fc, hjortnes[key] - fc, gap_hv))
            if len(counted) == N_HOURS:
                break

    for key, wind, fc, gap, gap_hv in counted:
        hv = f"{gap_hv:+.1f}" if gap_hv is not None else "  -"
        print(f"{key}  wind {wind:.1f}  forecast {fc:+.1f}  Hjortnes {gap:+.1f}  Hovin {hv}")

    if len(counted) < N_HOURS:
        print(f"{len(counted)} of {N_HOURS} hours so far.", "VOID" if dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) > END else "Waiting.")
        return
    mean = sum(c[3] for c in counted) / N_HOURS
    print(f"Hjortnes mean gap {mean:+.2f} (limit above {HALF_CALM:+.2f})")
    print("HELD" if mean > HALF_CALM else "FAILED")


if __name__ == "__main__":
    main()
