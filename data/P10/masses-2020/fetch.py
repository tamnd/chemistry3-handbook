#!/usr/bin/env python3
"""Mass excesses and binding energies from the Atomic Mass Evaluation 2020.

usage:
  python3 -I fetch.py --download FILE   get mass_1.mas20 from the Atomic Mass Data Center (about 0.5 MB), after a look at its robots.txt
  python3 -I fetch.py --write FILE      make extract/masses.csv and SHA256SUMS from that file
  python3 -I fetch.py --check [FILE]    make it again and compare; without FILE it compares only the check sum

The columns of the file have fixed places. A mark "#" in it means a value that was estimated from its neighbours and not measured.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt"
NAME = "extract/masses.csv"
FIRST = "0  1    1    0    1  n"


def download(path):
    robots = urllib.robotparser.RobotFileParser("https://www-nds.iaea.org/robots.txt")
    robots.read()
    if not robots.can_fetch("*", URL):
        sys.exit("robots.txt does not allow this address")
    with urllib.request.urlopen(URL, timeout=120) as r, open(path, "wb") as f:
        f.write(r.read())


def table(path):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(("z", "n", "symbol", "mass_excess_keV", "unc_keV", "binding_per_particle_keV", "estimated"))
    with open(path, encoding="latin-1") as f:
        lines = f.read().split("\n")
    first = next(i for i, x in enumerate(lines) if x.startswith(FIRST))
    rows = []
    for x in lines[first:]:
        if len(x) < 100:
            continue
        cell = [x[28:42], x[42:54], x[54:67]]
        clean = [c.replace("#", ".").strip().rstrip(".") if "#" in c else c.strip() for c in cell]
        rows.append((int(x[9:14]), int(x[4:9]), x[20:23].strip(), *clean, "yes" if "#" in cell[0] else "no"))
    for r in sorted(rows):
        w.writerow(r)
    return out.getvalue()


def main():
    way, path = (sys.argv[1:] + ["", ""])[:2]
    target = os.path.join(HERE, NAME)
    if way == "--download" and path:
        download(path)
    elif way == "--write" and path:
        with open(target, "w", encoding="utf-8") as f:
            f.write(table(path))
        with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8") as f:
            for name in (NAME, "fetch.py"):
                with open(os.path.join(HERE, name), "rb") as g:
                    f.write(f"{hashlib.sha256(g.read()).hexdigest()}  {name}\n")
    elif way == "--check":
        with open(target, encoding="utf-8") as f:
            now = f.read()
        with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
            good = f"{hashlib.sha256(now.encode()).hexdigest()}  {NAME}" in f.read()
        good = good and (not path or table(path) == now)
        print("the same" if good else "DIFFERENT")
        sys.exit(0 if good else 1)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
