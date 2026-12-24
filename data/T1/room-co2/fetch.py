"""Fetch the source of the data set room-co2, take five evenings out, and check the numbers.

L. Candanedo, "Occupancy Detection", UCI Machine Learning Repository (2016), doi:10.24432/C5X01N.

usage:
  python3 -I fetch.py DIR           download the source to DIR, read it, and compare with extract/
  python3 -I fetch.py --write DIR   the same, and write extract/room-co2.csv
  python3 -I fetch.py --check       check the numbers only, without the network

Date of the first download: 2026-12-24. The numbers of the check are those of the lab lab:tim-room in Volume T1, Chapter 10.
"""

import csv
import datetime
import hashlib
import io
import math
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "occupancy+detection.zip"
URL = f"https://archive.ics.uci.edu/static/public/357/{SOURCE}"
FILES = ("datatraining.txt", "datatest.txt", "datatest2.txt")
DAYS = (2, 3, 5, 6, 9)                                     # February 2015
HOURS = (0, 0.5, 1, 1.5, 2, 3, 4, 5)
LAST = {2: "18:04", 3: "18:12", 5: "18:04", 6: "18:06", 9: "18:04"}
LAB = {5: (846, 706, 593, 522, 486, 471, 458, 442), 9: (1788, 1495, 1276, 1120, 986, 754, 627, 543)}
END = 440
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def extract(path):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["date", "time", "co2_ppm", "occupied"])
    seen = {}
    with zipfile.ZipFile(path) as z:
        for name in FILES:
            with z.open(name) as f:
                for row in list(csv.reader(io.TextIOWrapper(f, encoding="utf-8")))[1:]:
                    t = datetime.datetime.strptime(row[1], "%Y-%m-%d %H:%M:%S") + datetime.timedelta(seconds=30)
                    seen[t.replace(second=0)] = (float(row[5]), row[7])
    for t in sorted(seen):
        if t.month == 2 and t.day in DAYS and (t.hour, t.minute) >= (17, 30):
            w.writerow([t.date().isoformat(), t.strftime("%H:%M"), f"{seen[t][0]:.1f}", seen[t][1]])
    return out.getvalue()


def evenings():
    out = {}
    with open(os.path.join(HERE, "extract", "room-co2.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            h, m = r["time"].split(":")
            out.setdefault(int(r["date"][-2:]), []).append((int(h) * 60 + int(m), float(r["co2_ppm"]), r["occupied"]))
    return out


def check():
    all_days = evenings()
    if tuple(all_days) != DAYS:
        fault(f"the evenings are {tuple(all_days)}")
    for d, rows in all_days.items():
        t = [r[0] for r in rows]
        if t != list(range(17 * 60 + 30, 24 * 60)):
            fault(f"the evening of {d} February has a gap")
            continue
        last = max(r[0] for r in rows if r[2] == "1")
        clock = f"{last // 60}:{last % 60:02d}"
        if clock != LAST[d]:
            fault(f"on {d} February the last person left at {clock}")
        c = dict((r[0], r[1]) for r in rows)
        steps = [c[last + round(60 * h)] for h in HOURS]
        if d in LAB and any(abs(a - b) > 1 for a, b in zip(steps, LAB[d], strict=True)):
            fault(f"the table of the lab for {d} February: {steps}")
        tau = 1.5 / math.log((steps[0] - END) / (steps[3] - END))
        print(f"{d} February, from {clock}:", " ".join(f"{x:.0f}" for x in steps), f"ppm; mean time from the first 1.5 h: {tau:.2f} h")


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: x for x, name in (row.split() for row in f)}
    if got != want[SOURCE]:
        fault(f"{SOURCE} is not the file that was read for this data set")
    text = extract(path)
    target = os.path.join(HERE, "extract", "room-co2.csv")
    if write:
        with open(target, "w", encoding="utf-8") as f:
            f.write(text)
        return
    with open(target, encoding="utf-8") as f:
        if f.read() != text:
            fault("extract/room-co2.csv is not what the source says; run fetch.py --write DIR")


def main(args):
    write = args[:1] == ["--write"]
    if args != ["--check"]:
        if len(args) != 1 + write:
            print(__doc__)
            return 2
        fetch(args[-1], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
