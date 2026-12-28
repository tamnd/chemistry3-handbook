"""Fetch the source of the data set accidents-by-year, look for each row in it and check the numbers of the chapter "Living Beside a Plant".

The source is the list of accidents with ammonium nitrate in the English Wikipedia. The table has a year, a place, a country and the kind of place.
It has no amounts, no causes and no numbers of dead.

usage:
  python3 -I fetch.py DIR      download the page to DIR, look for each year and place, check the numbers
  python3 -I fetch.py --check  check the numbers only, without the network
  python3 -I fetch.py --show   print the numbers too

Date of the first download: 2026-12-28.
"""

import csv
import html
import math
import os
import re
import sys
import unicodedata
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "list.html"
URL = "https://en.wikipedia.org/wiki/List_of_ammonium_nitrate_incidents_and_disasters"
FIRST, LAST = 1916, 2022                                # the years that the study of Sin (2026) counts too

faults = []


def read():
    with open(os.path.join(HERE, "extract", "accidents.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def decades(first=1921):
    """How many accidents each decade had, from 1921 to 1930 up to 2011 to 2020."""
    years = [int(r["year"]) for r in read()]
    return [sum(a <= y < a + 10 for y in years) for a in range(first, 2021, 10)]


def numbers():
    """Every number of the chapter that comes from the table, by name."""
    rows, ten = read(), decades()
    years = [int(r["year"]) for r in rows]
    mean = sum(ten) / len(ten)
    out = {"accidents": len(rows), "a year": len(rows) / (LAST - FIRST + 1), "in the ten decades": sum(ten), "for each decade": mean}
    for a, k in zip(range(1921, 2021, 10), ten, strict=True):
        out[f"{a} to {a + 9}"] = k
    for k in range(6):
        out[f"decades with {k}"] = ten.count(k)
        out[f"decades with {k}, rule"] = 10 * math.exp(-mean) * mean ** k / math.factorial(k)
    out["longest quiet time, years"] = max(b - a for a, b in zip(years, years[1:]))
    for kind in ("plant", "store", "road", "rail", "ship"):
        out[kind] = sum(r["where"] == kind for r in rows)
    return out


PRINTED = {"accidents": "23", "a year": "0.21", "in the ten decades": "20", "for each decade": "2.0", "decades with 0": "2", "decades with 1": "3", "decades with 2": "0", "decades with 3": "4",
           "decades with 4": "0", "decades with 5": "1", "decades with 0, rule": "1.4", "decades with 1, rule": "2.7", "decades with 2, rule": "2.7", "decades with 3, rule": "1.8",
           "decades with 4, rule": "0.9", "decades with 5, rule": "0.4", "longest quiet time, years": "22", "plant": "11", "store": "3", "road": "5", "rail": "2", "ship": "2"}


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:34} {value:10.3f}")
    for name, words in PRINTED.items():
        digits = len(words.partition(".")[2])
        if name not in got or abs(got[name] - float(words)) > 0.5001 * 10 ** -digits:
            faults.append(name)
            print(f"fault: {name} is {got.get(name)}, the chapter prints {words}")
    print(f"{len(got)} numbers were computed, {len(PRINTED)} of them compared with the chapter")


def plain(text):
    """Letters without their marks, and no soft hyphens."""
    text = unicodedata.normalize("NFD", text.replace("\u00ad", ""))
    return "".join(ch for ch in text if not unicodedata.combining(ch)).lower()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3 data check"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        text = plain(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", f.read()))))
    for r in read():
        place = plain(r["place"])
        if not any(r["year"] in text[max(0, m.start() - 200):m.end() + 400] for m in re.finditer(re.escape(place), text)):
            faults.append(place)
            print(f"fault: {r['place']} with {r['year']} is not on the page")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)
