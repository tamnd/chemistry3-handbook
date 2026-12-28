#!/usr/bin/env python3
"""The ground states of all nuclides, from the data service of the Live Chart of Nuclides of the International Atomic Energy Agency.

usage:
  python3 -I fetch.py --download FILE   get the table from the service (about 1 MB), after a look at its robots.txt
  python3 -I fetch.py --write FILE      make extract/ground-states.csv and SHA256SUMS from that file
  python3 -I fetch.py --check [FILE]    make it again and compare; without FILE it compares only the check sum

We keep 14 of the 55 columns. The text of each cell is that of the service.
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
NAME = "extract/ground-states.csv"
COLUMNS = (("z", "z"), ("n", "n"), ("symbol", "symbol"), ("half_life", "half_life"), ("unc", "unc_hl"), ("unit", "unit_hl"), ("half_life_s", "half_life_sec"),
           ("way_1", "decay_1"), ("percent_1", "decay_1_%"), ("way_2", "decay_2"), ("percent_2", "decay_2_%"), ("percent_in_nature", "abundance"),
           ("charge_radius_fm", "radius"), ("discovery", "discovery"))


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
    w.writerow([a for a, _ in COLUMNS])
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in sorted(rows, key=lambda r: (int(r["z"]), int(r["n"]))):
        w.writerow([r[b].strip() for _, b in COLUMNS])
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
