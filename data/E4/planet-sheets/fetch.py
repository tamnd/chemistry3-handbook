#!/usr/bin/env python3
"""Five fact sheets of NASA, the cores of six bodies, and their turning numbers.

usage:
  python3 -I fetch.py --download DIR   get the five sheets into DIR, after a look at the robots.txt of the host
  python3 -I fetch.py --check [DIR]    check the typed numbers; with DIR also against the sheets

Without DIR the check needs no network. It asks whether mass, radius and density fit together, and whether a core
with the typed share and radius has a density that is possible.
"""

import csv
import math
import os
import re
import sys
import time
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://nssdc.gsfc.nasa.gov/planetary/factsheet/"


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return {r["body" if "body" in r else "element"]: r for r in csv.DictReader(f)}


def page(body):
    return body.lower() + "fact.html"


def download(folder):
    robots = urllib.robotparser.RobotFileParser("https://nssdc.gsfc.nasa.gov/robots.txt")
    robots.read()
    for body in table("sheets.csv"):
        if not robots.can_fetch("*", BASE + page(body)):
            sys.exit(f"robots.txt does not allow the sheet of {body}")
        with urllib.request.urlopen(BASE + page(body), timeout=60) as r, open(os.path.join(folder, page(body)), "wb") as f:
            f.write(r.read())
        time.sleep(3)


def check(folder):
    bad = []
    sheets, cores, turning = table("sheets.csv"), table("cores.csv"), table("turning.csv")
    for body, r in sheets.items():
        m, a, d = float(r["mass_1e24_kg"]) * 1e24, float(r["mean_radius_km"]) * 1e3, float(r["mean_density_kg_m3"])
        mine = m / (4 / 3 * math.pi * a**3)
        if abs(mine / d - 1) > 0.002:
            bad.append(f"{body}: mass and radius give {mine:.0f} kg/m3, the sheet has {d:.0f}")
        t = turning[body]
        if t["core_radius_low_km"]:
            c = (float(t["core_radius_low_km"]) + float(t["core_radius_high_km"])) / 2 * 1e3
            core = float(cores[body]["core_share"]) * m / (4 / 3 * math.pi * c**3)
            if not 5000 < core < 12000:
                bad.append(f"{body}: the core would have {core:.0f} kg/m3")
        if folder:
            with open(os.path.join(folder, page(body)), encoding="utf-8", errors="replace") as f:
                text = re.sub(r"<[^>]+>|\s+", " ", f.read())
            for name in ("mass_1e24_kg", "mean_radius_km", "mean_density_kg_m3"):
                if not re.search(rf"(?<![\d.]){re.escape(r[name])}(?![\d.])", text):
                    bad.append(f"{body}: {r[name]} is not in the sheet")
    whole = sum(float(r["percent"]) for r in table("whole-earth.csv").values())
    if not 96 < whole < 100:
        bad.append(f"the whole Earth adds up to {whole:.2f} percent")
    return bad


def main():
    way, folder = (sys.argv[1:] + ["", ""])[:2]
    if way == "--download" and folder:
        download(folder)
    elif way == "--check":
        bad = check(folder)
        print("\n".join(bad) or "the numbers fit together")
        sys.exit(1 if bad else 0)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
