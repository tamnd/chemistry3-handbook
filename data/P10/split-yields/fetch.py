#!/usr/bin/env python3
"""The yields of the pieces of uranium-235 that split with slow neutrons, from the data service of the Live Chart of Nuclides of the International Atomic
Energy Agency.

usage:
  python3 -I fetch.py --download FOLDER   get the two tables from the service into FOLDER, after a look at its robots.txt
  python3 -I fetch.py --write FOLDER      make the files of extract/ and SHA256SUMS from the two tables
  python3 -I fetch.py --check [FOLDER]    make them again and compare; without FOLDER it compares only the check sums

We keep only the columns for slow neutrons. The text of each cell of yields.csv is that of the service.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www-nds.iaea.org/relnsd/v1/data?fields={}&parents=235u"
FIELDS = ("independent_fy", "cumulative_fy")
FILES = ("extract/elements.csv", "extract/mass-numbers.csv", "extract/yields.csv")


def download(folder):
    robots = urllib.robotparser.RobotFileParser("https://www-nds.iaea.org/robots.txt")
    robots.read()
    for name in FIELDS:
        if not robots.can_fetch("*", URL.format(name)):
            sys.exit("robots.txt does not allow this address")
        with urllib.request.urlopen(URL.format(name), timeout=120) as r, open(os.path.join(folder, name + ".csv"), "wb") as f:
            f.write(r.read())


def rows(folder, name):
    with open(os.path.join(folder, name + ".csv"), encoding="utf-8") as f:
        return {(int(r["z_daughter"]), int(r["a_daughter"]), int(r["daughter_level_idx"] or 0)): r for r in csv.DictReader(f)}


def text(head, lines):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(head)
    w.writerows(lines)
    return out.getvalue()


def tables(folder):
    born, chain = (rows(folder, name) for name in FIELDS)
    keep, by_z, by_a, symbol = [], {}, {}, {}
    for k in sorted(set(born) | set(chain)):
        a, b = born.get(k, {}), chain.get(k, {})
        one, two = a.get("independent_thermal_fy", "").strip(), b.get("cumulative_thermal_fy", "").strip()
        symbol[k[0]] = (a or b)["element_daughter"].strip()
        if one:
            by_z[k[0]] = by_z.get(k[0], 0) + 100 * float(one)
            by_a[k[1]] = by_a.get(k[1], 0) + 100 * float(one)
        if one or two:
            keep.append([k[0], k[1], symbol[k[0]], k[2], one, a.get("unc_it", "").strip(), two, b.get("unc_ct", "").strip()])
    return {
        FILES[0]: text(("z", "symbol", "atoms_from_100_splits"), [(z, symbol[z], f"{v:.4f}") for z, v in sorted(by_z.items())]),
        FILES[1]: text(("mass_number", "atoms_from_100_splits"), [(m, f"{v:.5f}") for m, v in sorted(by_a.items())]),
        FILES[2]: text(("z", "mass_number", "symbol", "level", "born_from_one_split", "born_unc", "with_all_mothers", "with_all_mothers_unc"), keep),
    }


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return f.read()


def main():
    way, folder = (sys.argv[1:] + ["", ""])[:2]
    if way == "--download" and folder:
        download(folder)
    elif way == "--write" and folder:
        for name, words in tables(folder).items():
            with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
                f.write(words)
        with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8") as f:
            for name in (*FILES, "fetch.py"):
                f.write(f"{hashlib.sha256(read(name).encode()).hexdigest()}  {name}\n")
    elif way == "--check":
        sums = read("SHA256SUMS")
        good = all(f"{hashlib.sha256(read(name).encode()).hexdigest()}  {name}" in sums for name in FILES)
        good = good and (not folder or all(read(name) == words for name, words in tables(folder).items()))
        print("the same" if good else "DIFFERENT")
        sys.exit(0 if good else 1)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
