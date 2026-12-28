#!/usr/bin/env python3
"""The longest half-lives at the end of the table, from the data service of the Live Chart of Nuclides of the International Atomic Energy Agency.

usage:
  python3 -I fetch.py --download FOLDER   get the table of all ground states from the service, after a look at its robots.txt
  python3 -I fetch.py --write FOLDER      make the files of extract/ from it
  python3 -I fetch.py --check FOLDER      make them again and compare; without FOLDER it compares only the check sums
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www-nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all"
FILES = ("longest.csv", "flerovium.csv", "far-end.csv", "outline.csv")


def download(folder):
    robots = urllib.robotparser.RobotFileParser("https://www-nds.iaea.org/robots.txt")
    robots.read()
    if not robots.can_fetch("*", URL):
        sys.exit("robots.txt does not allow this address")
    with urllib.request.urlopen(URL, timeout=300) as r, open(os.path.join(folder, "all.csv"), "wb") as f:
        f.write(r.read())


def tables(folder):
    """One text for each file of extract/."""
    with open(os.path.join(folder, "all.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if int(r["z"]) > 0]
    timed = [r for r in rows if r["half_life_sec"]]
    parts = {"longest.csv": [("protons", "neutrons", "symbol", "half_life", "unit", "half_life_s", "service_date")],
             "flerovium.csv": [("neutrons", "mass_number", "half_life", "uncertainty", "unit", "half_life_s")],
             "far-end.csv": [("protons", "neutrons", "half_life_s")],
             "outline.csv": [("protons", "first_neutrons", "last_neutrons")]}
    for z in range(90, 119):
        r = max((r for r in timed if int(r["z"]) == z), key=lambda r: float(r["half_life_sec"]))
        parts["longest.csv"].append((z, r["n"], r["symbol"], r["half_life"].strip(), r["unit_hl"], r["half_life_sec"], r["Extraction_date"]))
    for r in timed:
        if r["z"] == "114":
            parts["flerovium.csv"].append((r["n"], 114 + int(r["n"]), r["half_life"].strip(), r["unc_hl"], r["unit_hl"], r["half_life_sec"]))
    for r in rows:
        if int(r["z"]) >= 100:
            parts["far-end.csv"].append((r["z"], r["n"], r["half_life_sec"]))
    for z in range(1, 119):
        n = [int(r["n"]) for r in rows if int(r["z"]) == z]
        parts["outline.csv"].append((z, min(n), max(n)))
    made = {}
    for name, lines in parts.items():
        out = io.StringIO()
        csv.writer(out, lineterminator="\n").writerows(lines)
        made[name] = out.getvalue()
    return made


def digest(name):
    with open(os.path.join(HERE, name), "rb") as f:
        return f"{hashlib.sha256(f.read()).hexdigest()}  {name}\n"


def main():
    way, path = (sys.argv[1:] + ["", ""])[:2]
    if way == "--download":
        download(path)
    elif way == "--write":
        for name, text in tables(path).items():
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(text)
        with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8") as f:
            f.writelines(digest(name) for name in ("fetch.py", *("extract/" + n for n in FILES)))
    elif way == "--check":
        with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
            sums = f.read()
        good = all(digest("extract/" + n) in sums for n in FILES)
        if path:
            for name, text in tables(path).items():
                with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
                    good = good and f.read() == text
        print("the same" if good else "DIFFERENT")
        sys.exit(0 if good else 1)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
