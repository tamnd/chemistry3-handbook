#!/usr/bin/env python3
"""The calibration curve IntCal20, and the dates that Chapter 7 of volume P10 reads from it. Only the standard library.

usage:
  python3 -I fetch.py --check   check the file and the printed numbers, without the network
  python3 -I fetch.py --make    ask the robots file, load the curve again, compare its checksum, and write the table of extract/
"""

import csv
import hashlib
import math
import os
import sys
import urllib.error
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw", "intcal20.14c")
TABLE = os.path.join(HERE, "extract", "chances.csv")
SITE, URL = "https://intcal.org/robots.txt", "https://intcal.org/curves/intcal20.14c"
SHA = "974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e"

# The counts of the milestone page. They are ours: no laboratory measured them
COUNTS = {"sample": 204510, "standard": 267840, "background": 8640}
MINUTES = 4320


def curve():
    """cal BP: (radiocarbon age, its standard uncertainty)"""
    with open(RAW, encoding="utf-8") as f:
        rows = [line.split(",") for line in f if line[0].isdigit()]
    return {int(r[0]): (float(r[1]), float(r[2])) for r in rows}


def at(c, year):
    """The curve in a year between two rows is a straight line."""
    if year in c:
        return c[year]
    a = max(k for k in range(year - 20, year) if k in c)
    b = min(k for k in range(year + 1, year + 21) if k in c)
    f = (year - a) / (b - a)
    return tuple(x + f * (y - x) for x, y in zip(c[a], c[b]))


def chances(c, age, u, new, old):
    """The chance of each year from cal BP new to old, for a measured age with its uncertainty. Before the count all years are alike."""
    w = {}
    for y in range(new, old + 1):
        a, s = at(c, y)
        v = u * u + s * s
        w[y] = math.exp(-((age - a) ** 2) / (2 * v)) / math.sqrt(v)
    total = sum(w.values())
    return {y: x / total for y, x in w.items()}


def ranges(p, share):
    """The years with the highest chance that hold the share, as pieces: first year BC, last year BC, percent."""
    kept, held = set(), 0.0
    for y in sorted(p, key=lambda k: -p[k]):
        if held >= share:
            break
        kept.add(y)
        held += p[y]
    out = []
    for y in sorted(kept, reverse=True):
        if out and out[-1][1] == y + 1:
            out[-1][1] = y
            out[-1][2] += p[y]
        else:
            out.append([y, y, p[y]])
    return [(a - 1949, b - 1949, round(100 * w, 1)) for a, b, w in out]


def share_and_doubt():
    rate = {k: n / MINUTES for k, n in COUNTS.items()}
    doubt = {k: math.sqrt(n) / MINUTES for k, n in COUNTS.items()}
    s, m, b = rate["sample"], rate["standard"], rate["background"]
    f = (s - b) / (m - b)
    u = math.hypot(math.hypot(doubt["sample"], doubt["background"]) / (s - b), math.hypot(doubt["standard"], doubt["background"]) / (m - b))
    return f, u


def decades(c):
    """The chance for each ten years, from 440 to 180 BC, for the count 2,250 +- 25 BP."""
    p = chances(c, 2250, 25, 1000, 4000)
    return [(y + 5, y - 4, round(100 * sum(p[1949 + k] for k in range(y - 4, y + 6)), 1)) for y in range(435, 175, -10)]


def check():
    with open(RAW, "rb") as f:
        assert hashlib.sha256(f.read()).hexdigest() == SHA, "the curve is another file"
    c = curve()
    assert min(c) == 0 and max(c) == 55000 and len(c) == 9501
    f, u = share_and_doubt()
    age, doubt = -8033 * math.log(f), 8033 * u
    assert (round(f, 4), round(100 * u, 2), round(age), round(doubt)) == (0.7557, 0.31, 2250, 25)
    assert [round(at(c, 1949 + y)[0]) for y in (370, 330, 260)] == [2255, 2163, 2236]
    p = chances(c, 2250, 25, 1000, 5000)
    assert ranges(p, 0.6827) == [(384, 355, 26.7), (281, 231, 42.1)], ranges(p, 0.6827)
    assert ranges(p, 0.9545) == [(389, 350, 31.3), (311, 207, 64.2)], ranges(p, 0.9545)
    # Three published samples (bruins2025, rosemeadows2024): the first and the last year of the 95 percent, within five years
    for a, d, first, last in ((3310, 25, 1624, 1510), (3224, 30, 1535, 1426)):
        r = ranges(chances(c, a, d, 2500, 5000), 0.954)
        assert abs(r[0][0] - first) <= 5 and abs(r[-1][1] - last) <= 5, r
    r = ranges(chances(c, 2163, 28, 1000, 4000), 0.6827)
    assert len(r) == 2 and all(abs(x - y) <= 5 for x, y in zip((*r[0][:2], *r[1][:2]), (350, 305, 208, 156))), r
    with open(TABLE, encoding="utf-8", newline="") as t:
        rows = [(int(x["from_bc"]), int(x["to_bc"]), float(x["chance_percent"])) for x in csv.DictReader(t)]
    assert rows == decades(c), "the table of the decades is an old one"
    print("intcal20: %d rows, two ranges for 2,250 +- 25 BP, three published samples agree, all right" % len(c))


def make():
    agent = "chemistry3-handbook-fetch"
    rules = urllib.robotparser.RobotFileParser()
    try:
        with urllib.request.urlopen(urllib.request.Request(SITE, headers={"User-Agent": agent}), timeout=60) as r:
            rules.parse(r.read().decode("utf-8", "replace").splitlines())
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        rules.parse([])                      # the site has no such file
    assert rules.can_fetch(agent, URL), "the site does not want this"
    with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": agent}), timeout=120) as r:
        data = r.read()
    assert hashlib.sha256(data).hexdigest() == SHA, "the curve on the site is another file than that of 28 December 2026"
    with open(RAW, "wb") as f:
        f.write(data)
    write()


def write():
    with open(TABLE, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["from_bc", "to_bc", "chance_percent"])
        w.writerows(decades(curve()))


if __name__ == "__main__":
    if sys.argv[1:] == ["--make"]:
        make()
        check()
    elif sys.argv[1:] == ["--check"]:
        check()
    else:
        sys.exit(__doc__)
