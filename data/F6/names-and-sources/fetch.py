#!/usr/bin/env python3
"""The count of Chapter 14 of F6: the names of Chapters 1 to 13, and the sources that these chapters cite.

We made both tables from our own files, so there is nothing to get from the network.

usage:
  python fetch.py --check     check the tables, and say how far the lists of people have moved since the count
  python fetch.py --count     print the counts that the chapter uses
"""

import collections
import csv
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WHO = ("man", "woman", "no name", "not known")
PLACE = ("Europe", "North America", "elsewhere", "not known")
faults = []


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def age(year):
    if year == "after 1945":
        return "after 1945"
    y = int(year)
    return "before 1800" if y < 1800 else "1800 to 1899" if y < 1900 else "1900 to 1945" if y <= 1945 else "after 1945"


def check():
    names, sources = table("names"), table("sources")
    for r in names:
        if r["who"] not in WHO or r["place"] not in PLACE or r["chapter"] not in {str(n) for n in range(1, 14)}:
            faults.append(f"a row of names.csv is not right: {r}")
    if len({(r["chapter"], r["name"]) for r in names}) != len(names):
        faults.append("a name stands two times in one chapter")
    if len({r["key"] for r in sources}) != len(sources):
        faults.append("a source stands two times")
    for r in sources:
        try:
            age(r["year"])
        except ValueError:
            faults.append(f"{r['key']}: no year")
    print(f"{len(names)} names in {len({r['chapter'] for r in names})} chapters, {len(sources)} sources")
    ours = collections.Counter(int(r["chapter"]) for r in names)
    for path in sorted(glob.glob(os.path.join(HERE, "..", "people", "extract", "*.csv"))):
        chapter = int(os.path.basename(path)[:2])
        with open(path, newline="", encoding="utf-8") as f:
            now = sum(1 for _ in csv.DictReader(f))
        if chapter < 14 and abs(now - ours[chapter]) > 3:
            print(f"note: the list of Chapter {chapter} has {now} rows today, and the count has {ours[chapter]} names")


def count():
    names, sources = table("names"), table("sources")
    print("chapter", *WHO)
    for n in range(1, 14):
        here = collections.Counter(r["who"] for r in names if r["chapter"] == str(n))
        print(n, *(here[w] for w in WHO))
    for w in WHO:
        here = collections.Counter(r["place"] for r in names if r["who"] == w)
        print(w, *(f"{p} {here[p]}" for p in PLACE))
    print(collections.Counter(age(r["year"]) for r in sources))
    print(collections.Counter(r["language"] for r in sources))


if __name__ == "__main__":
    if sys.argv[1:] not in (["--check"], ["--count"]):
        sys.exit(__doc__)
    check()
    if sys.argv[1] == "--count":
        count()
    for text in faults:
        print("fault: " + text)
    sys.exit(1 if faults else 0)
