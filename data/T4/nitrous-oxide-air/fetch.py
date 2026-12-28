"""Fetch the source of the data set nitrous-oxide-air, compare the table, and check the numbers of the chapter "Nitric Acid and Fertilizer".

The yearly mean of nitrous oxide in the air of the whole world from 2001 on, a chart of Our World in Data.

usage:
  python3 -I fetch.py DIR          download the tables to DIR and compare them with extract/
  python3 -I fetch.py DIR --write  the same, and write extract/ again
  python3 -I fetch.py --check      check the numbers of the chapter only, without the network
  python3 -I fetch.py --show       print the numbers too

The source grows each year, so a new download can differ from the tables of 2026-12-28.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {"nitrous-oxide.csv": "https://ourworldindata.org/grapher/nitrous-oxide-long.csv"}

faults = []


def tables(out):
    """The table of extract/. The rows before 2001 come from air in old ice and are left out."""
    with open(os.path.join(out, "nitrous-oxide.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["Entity"] == "World" and int(r["Year"]) >= 2001]
    return {"air.csv": [["year", "nitrous_oxide_ppb"]] + [[r["Year"], r["Annual average"]] for r in rows]}


def numbers():
    """Every number of the chapter that comes from the table, by name."""
    air = {int(r["year"]): float(r["nitrous_oxide_ppb"]) for r in csv.DictReader(io.StringIO(ours("air.csv")))}
    out = {f"air {y}": air[y] for y in (2001, 2011, 2015, 2025)}
    out["rise a year 2001-2011"] = (air[2011] - air[2001]) / 10
    out["rise a year 2015-2025"] = (air[2025] - air[2015]) / 10
    return out


PRINTED = {"air 2001": "316.4", "air 2025": "338.9", "rise a year 2001-2011": "0.8", "rise a year 2015-2025": "1.1"}


def text(name, table):
    """One table as the text of a CSV file."""
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerows(table)
    return out.getvalue()


def ours(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return f.read()


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:44} {value:12.4f}")
    for name, words in PRINTED.items():
        digits = len(words.partition(".")[2])
        if name not in got or abs(got[name] - float(words)) > 0.5001 * 10 ** -digits:
            faults.append(name)
            print(f"fault: {name} is {got.get(name)}, the chapter prints {words}")
    print(f"{len(got)} numbers were computed, {len(PRINTED)} of them compared with the chapter")


def fetch(out, write=False):
    os.makedirs(out, exist_ok=True)
    for name, url in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3 data check"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            print(name, hashlib.sha256(f.read()).hexdigest())
    for name, table in tables(out).items():
        new = text(name, table)
        if write:
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(new)
        elif new != ours(name):
            faults.append(name)
            print("the source has changed:", name)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1], write=sys.argv[-1] == "--write")
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)
