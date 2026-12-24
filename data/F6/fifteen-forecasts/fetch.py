#!/usr/bin/env python3
"""Fifteen forecasts of Mendeleev and ten throws of the dice, with the elements of today that lie near.

usage:
  python fetch.py --check     check the tables, without the network
  python fetch.py FOLDER      get the source into FOLDER, and compare it with the one that was read
"""

import csv
import hashlib
import os
import random
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "stewart2018.pdf"
URL = "https://d-nb.info/1160866953/34"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def near(foretold, weight, percent):
    return bool(weight) and abs(float(foretold) / float(weight) - 1) * 100 <= percent


def check():
    rows, throws = table("forecasts"), table("throws")
    random.seed(1869)
    dice = [random.randint(100, 235) for _ in range(10)]
    if [int(r["weight_thrown"]) for r in throws] != dice:
        fault("the throws are not the ones of the seed 1869")
    bare = [r for r in rows if r["described"] == "no" and r["weight_foretold"]]
    full = [r for r in rows if r["described"] == "yes"]
    score = {
        "described, new element in the family within 3 percent": sum(near(r["weight_foretold"], r["in_place_weight"], 3) for r in full),
        "bare, any element within 1 percent": sum(near(r["weight_foretold"], r["nearest_weight"], 1) for r in bare),
        "bare, new element in the family within 3 percent": sum(near(r["weight_foretold"], r["in_place_weight"], 3) for r in bare),
        "dice, any element within 1 percent": sum(near(r["weight_thrown"], r["nearest_weight"], 1) for r in throws),
        "dice, new element in the family within 3 percent": sum(near(r["weight_thrown"], r["new_weight"], 3) for r in throws),
    }
    for name, count in score.items():
        print(f"{name}: {count}")
    if (len(rows), len(full), len(bare)) != (15, 3, 10) or list(score.values()) != [3, 7, 4, 9, 1]:
        fault("the score is not the one that Chapter 9 of F6 prints")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    ask = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
    data = urllib.request.urlopen(ask, timeout=600).read()
    with open(os.path.join(out, SOURCE), "wb") as f:
        f.write(data)
    if hashlib.sha256(data).hexdigest() != want[SOURCE]:
        print(f"{SOURCE} is not the file that was read on 2026-12-24; compare the numbers by eye")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
