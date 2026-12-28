#!/usr/bin/env python3
"""Fourteen things of known age from Figure 3 of the lecture of Libby (1960), read by us from the printed graph. For Chapter 7 of volume P10.

usage:
  python3 -I fetch.py --check      check the numbers that the chapter prints, without the network
  python3 -I fetch.py --make DIR   ask the robots file, load the lecture to DIR and compare its checksum. The points are then compared by eye
"""

import csv
import hashlib
import importlib.util
import math
import os
import sys
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
SITE, URL = "https://www.nobelprize.org/robots.txt", "https://www.nobelprize.org/uploads/2018/06/libby-lecture.pdf"


def knowns():
    with open(os.path.join(HERE, "extract", "knowns.csv"), encoding="utf-8", newline="") as f:
        return [(r["sample"], r["laboratory"], int(r["known_age"]), float(r["share"]), float(r["arrow"])) for r in csv.DictReader(f)]


def curve():
    where = os.path.join(HERE, "..", "intcal20", "fetch.py")
    spec = importlib.util.spec_from_file_location("intcal20", where)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    c = module.curve()
    return lambda year: module.at(c, year)[0]


def best(rows):
    """The half-life of the curve that lies nearest to the points, each weighted with its arrow, and the sum of the squares."""
    def off(half):
        return sum(((f - 0.5 ** (t / half)) / u) ** 2 for _, _, t, f, u in rows)
    half = min(range(5000, 7001, 10), key=off)
    return half, off(half)


def check():
    rows = knowns()
    assert len(rows) == 14 and all(0.5 < f < 1 and u > 0 for _, _, _, f, u in rows)
    half, _ = best(rows)
    assert 5990 <= half <= 6030, half                                   # an air that never changed would need a half-life of about 6,000 years
    without, _ = best([r for r in rows if r[0] != "tree ring B"])
    assert 5900 <= without <= 6010, without
    air = curve()
    today = {(s, lab): (f - math.exp(-air(t) / 8033)) / u for s, lab, t, f, u in rows}
    assert today["tree ring B", "Chicago"] > 4 and today["Sneferu", "Chicago"] < -3
    assert all(abs(z) < 1.6 for (s, lab), z in today.items() if lab != "Chicago")
    print("curve-of-knowns: %d points, nearest half-life %d years, without tree ring B %d, all right" % (len(rows), half, without))


def make(out):
    agent = "chemistry3-handbook-fetch"
    rules = urllib.robotparser.RobotFileParser()
    with urllib.request.urlopen(urllib.request.Request(SITE, headers={"User-Agent": agent}), timeout=60) as r:
        rules.parse(r.read().decode("utf-8", "replace").splitlines())
    assert rules.can_fetch(agent, URL), "the site does not want this"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "libby-lecture.pdf")
    with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": agent}), timeout=120) as r, open(path, "wb") as f:
        f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (line.split() for line in f)}
    with open(path, "rb") as f:
        same = hashlib.sha256(f.read()).hexdigest() == want["libby-lecture.pdf"]
    print("the file is that of 28 December 2026" if same else "the file is another one: compare the points by eye")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--make":
        make(sys.argv[2])
        check()
    elif sys.argv[1:] == ["--check"]:
        check()
    else:
        sys.exit(__doc__)
