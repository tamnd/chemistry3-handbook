#!/usr/bin/env python3
"""Alcohol left in a dish: get the page of Wikipedia, look for the numbers of the table in it, and check the table.

usage:
  python3 -I fetch.py DIR       download the page to DIR, compare the numbers with it, then check the table
  python3 -I fetch.py --check   check the table only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://en.wikipedia.org/wiki/Cooking_with_alcohol"
SAID = {
    "added to boiling liquid, taken from the heat": r"removed from heat: (\d+)%",
    "flamed": r"alcohol flamed: (\d+)%",
    "no heat, stored overnight": r"stored overnight: (\d+)%",
    "baked": r"not stirred into mixture: (\d+)%",
}
faults = []


def table():
    with open(os.path.join(HERE, "extract", "retained.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def words(folder):
    request = urllib.request.Request(PAGE, headers={"User-Agent": "handbook-check/1.0"})
    with urllib.request.urlopen(request, timeout=90) as page:
        text = page.read().decode("utf-8")
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text)))
    text = re.sub(r"\s+([:%])", r"\1", text)
    start = text.index("alcohol added to boiling liquid")
    part = text[start : text.index("5.0%", start) + 4]
    long = dict(re.findall(r"(\d\.\d+) (\d+)(?:\.0)?%", part))
    for row in table():
        if row["way"] in SAID:
            m = re.search(SAID[row["way"]], part)
            found = m and m[1]
        else:
            found = {float(k): v for k, v in long.items()}.get(float(row["hours"]))
        if found != row["retained_percent"]:
            faults.append(f"{row['way']} {row['hours']}: the page says {found}")
    with open(os.path.join(folder, "retained.txt"), "w", encoding="utf-8") as f:
        f.write(part + "\n")


def check():
    rows = table()
    if len(rows) != 10:
        faults.append("the table has not its ten rows")
    slow = [r for r in rows if r["way"] == "baked or simmered"]
    left = [int(r["retained_percent"]) for r in slow]
    if left != sorted(left, reverse=True):
        faults.append("the share grows with the time")
    for r in rows:
        print(f"{r['way']}, {r['hours'] or 'no time given'}: {r['retained_percent']} % stays")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] != "--check":
        words(sys.argv[1])
    check()
    for f in faults:
        print("FAULT", f)
    print("the table is good" if not faults else "the table is not good")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
