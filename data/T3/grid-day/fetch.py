#!/usr/bin/env python3
"""Carbon dioxide for one kilowatt-hour in Great Britain, November 2025: make the two tables of extract/ and check the numbers of the book.

usage:
  python3 -I fetch.py DIR           download the half hours of the month to DIR and compare the tables with them
  python3 -I fetch.py --write DIR   the same, and write the tables
  python3 -I fetch.py --check       check the numbers of the book only, without the network
"""

import csv
import io
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DAY = os.path.join(HERE, "extract", "half-hours-2025-11-17.csv")
MONTH = os.path.join(HERE, "extract", "days-2025-11.csv")
URL = "https://api.carbonintensity.org.uk/intensity/"
SPANS = (("2025-11-01T00:00Z", "2025-11-15T00:00Z"), ("2025-11-15T00:00Z", "2025-12-01T00:00Z"))
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def half_hours(folder):
    """The estimated value of each half hour of the month, with its beginning in UTC."""
    out = {}
    for i, (start, end) in enumerate(SPANS, 1):
        path = os.path.join(folder, f"part{i}.json")
        if not os.path.exists(path):
            ask = urllib.request.Request(URL + start + "/" + end, headers={"User-Agent": "handbook-link-check/1.0", "Accept": "application/json"})
            with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, encoding="utf-8") as f:
            for row in json.load(f)["data"]:
                if row["from"].startswith("2025-11"):
                    out[row["from"]] = row["intensity"]["actual"]
    return out


def tables(values):
    day, month = io.StringIO(), io.StringIO()
    w = csv.writer(day, lineterminator="\n")
    w.writerow(("begins_utc", "g_co2_per_kwh"))
    for k in sorted(values):
        if k.startswith("2025-11-17"):
            w.writerow((k[11:16], values[k]))
    w = csv.writer(month, lineterminator="\n")
    w.writerow(("day", "half_hours", "lowest", "highest", "mean"))
    for d in sorted({k[:10] for k in values}):
        x = [v for k, v in values.items() if k.startswith(d)]
        w.writerow((d, len(x), min(x), max(x), f"{sum(x) / len(x):.1f}"))
    return day.getvalue(), month.getvalue()


def check():
    with open(DAY, encoding="utf-8", newline="") as f:
        rows = [(r["begins_utc"], int(r["g_co2_per_kwh"])) for r in csv.DictReader(f)]
    with open(MONTH, encoding="utf-8", newline="") as f:
        days = {r["day"]: (int(r["half_hours"]), int(r["lowest"]), int(r["highest"]), float(r["mean"])) for r in csv.DictReader(f)}
    x = [v for _, v in rows]
    if len(x) != 48 or len(days) != 30 or any(d[0] != 48 for d in days.values()):
        fault("a half hour or a day is missing")
    low, high, mean = min(x), max(x), sum(x) / len(x)
    if days["2025-11-17"] != (48, low, high, round(mean, 1)):
        fault("the two tables do not agree")
    if max(days, key=lambda d: days[d][2] / days[d][1]) != "2025-11-17":
        fault("another day has the largest ratio of highest to lowest")
    print(f"lowest {low} at {rows[x.index(low)][0]}, highest {high} at {rows[x.index(high)][0]}, mean {mean:.1f} g for 1 kWh, ratio {high / low:.2f}")
    print(f"5 kWh: {5 * low / 1000:.2f} kg, {5 * high / 1000:.2f} kg, on the mean {5 * mean / 1000:.2f} kg")
    runs = [(sum(x[i : i + 16]) / 16, rows[i][0]) for i in range(33)]
    print("eight hours in one piece: best %.1f g from %s, worst %.1f g from %s" % (min(runs) + max(runs)))
    print("eight hours from 08:00: %.1f g, sixteen best half hours: %.1f g" % (sum(x[16:32]) / 16, sum(sorted(x)[:16]) / 16))
    if (low, high, round(mean)) != (48, 215, 141):
        fault("the book has 48, 215 and 141 g")
    means = [d[3] for d in days.values()]
    print(f"means of the days from {min(means)} to {max(means)}, mean of the month {sum(means) / 30:.1f}")


def main(argv):
    if argv != ["--check"]:
        folder = [a for a in argv if a != "--write"]
        if len(folder) != 1:
            print(__doc__)
            return 2
        for path, text in zip((DAY, MONTH), tables(half_hours(folder[0]))):
            if "--write" in argv:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
            with open(path, encoding="utf-8") as f:
                if f.read() != text:
                    fault(os.path.basename(path) + " is not what the source gives today")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
