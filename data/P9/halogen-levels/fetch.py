#!/usr/bin/env python3
"""The two lowest levels of four halogen atoms and three measured lifetimes.

usage:
  python3 -I fetch.py --check   compare the two typings and print the table of the lab, without the network
  python3 -I fetch.py DIR       read the four pages of NIST again, keep them in DIR and compare the levels

The robots file of the site is asked first. When it says no, nothing is fetched.
The three lifetimes come from an article. They are typed by hand and are not fetched.
"""

import csv
import html
import os
import re
import sys
import time
import urllib.error
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://physics.nist.gov"
PAGE = SITE + "/PhysRefData/Handbook/Tables/{}table5.htm"
AGENT = "chemistry3-handbook-fetch"

# The same numbers, typed a second time by columns and in other units.
AGAIN = """column,fluorine,chlorine,bromine,iodine
protons,9,17,35,53
distance_per_m,40414.1,88235,368524,760315
lifetime_ms,1000,,6.3,
"""

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(*path):
    with open(os.path.join(HERE, *path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    levels = {r["atom"]: r for r in table("extract", "levels.csv")}
    lives = {r["atom_at_the_edge"]: float(r["lifetime_s"]) for r in table("extract", "lifetimes.csv")}
    again = {r["column"]: r for r in csv.DictReader(AGAIN.splitlines())}
    for atom, r in levels.items():
        if r["protons"] != again["protons"][atom]:
            fault(f"{atom}: the protons differ")
        if abs(100 * float(r["distance_per_cm"]) - float(again["distance_per_m"][atom])) > 1e-6:
            fault(f"{atom}: the distance differs")
        typed = again["lifetime_ms"][atom]
        if bool(typed) != (atom in lives) or (typed and abs(float(typed) / 1000 - lives[atom]) > 1e-9):
            fault(f"{atom}: the lifetime differs")
    d = {a: float(r["distance_per_cm"]) for a, r in levels.items()}
    k_br, k_own = 1 / lives["bromine"], 1 / lives["hydrogen"]
    for a in d:
        q = (d[a] / d["bromine"]) ** 2
        rule, repaired = 1 / (k_br * q), 1 / (k_own + (k_br - k_own) * q)
        print(f"{a:9} squared {q:.4f}   by the rule {rule:.3g} s   by the repaired rule {repaired:.3g} s   measured {lives.get(a, 'none')}")
    return d


def fetch(out, d):
    robots = urllib.robotparser.RobotFileParser(SITE + "/robots.txt")
    try:
        with urllib.request.urlopen(urllib.request.Request(robots.url, headers={"User-Agent": AGENT}), timeout=60) as a:
            robots.parse(a.read().decode("utf-8", "replace").splitlines())
    except urllib.error.HTTPError as e:
        if e.code != 404:
            sys.exit(f"the robots file cannot be read: {e.code}")
        robots.allow_all = True
    os.makedirs(out, exist_ok=True)
    for atom, distance in d.items():
        url = PAGE.format(atom)
        if not robots.can_fetch(AGENT, url):
            sys.exit("the robots file says no")
        path = os.path.join(out, atom + ".html")
        if not os.path.exists(path):
            time.sleep(2)
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=60) as a:
                data = a.read()
            with open(path, "wb") as f:
                f.write(data)
        with open(path, encoding="utf-8", errors="replace") as f:
            words = " ".join(html.unescape(re.sub(r"<[^>]*>", " ", f.read())).split())
        m = re.search(r"3/2\s+0\.0+\s+\S+\s+1/2\s+([\d.]+)", words)
        if not m or float(m.group(1)) != distance:
            fault(f"{atom}: {distance} here and {m.group(1) if m else 'nothing'} on the page")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    d = check()
    if args[0] != "--check":
        fetch(args[0], d)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
