"""Fetch the source of the data set formic-acid-volcano and check the numbers.

Formic acid on twelve metals: the temperature at which each metal reaches one fixed rate, and the heat of formation of its
formate. Measured by W. J. M. Rootsaert and W. M. H. Sachtler (1960) and read from their graph by the authors of the
program SPOCK: M. Suvarna and others, ACS Catalysis 15, 7296-7307 (2025), doi:10.1021/acscatal.5c00412.

usage:
  python3 -I fetch.py DIR           download the two files to DIR, make the table, compare it with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write extract/volcano.csv

The addresses hold the commit of the repository, so the files cannot change. Date of the first download: 2026-12-22.

The check: the repository has two files that were read from the same graph on two occasions. They must agree within 2 K and
1.5 kcal/mol. The largest difference is the uncertainty of reading that CITATION.md gives.
"""

import csv
import hashlib
import os
import sys
import urllib.request

BASE = "https://raw.githubusercontent.com/lcmd-epfl/spock/53ea973b8933a8b1ba8d9328ecb4f1ebe26f50c6/"
FILES = {"named.csv": "test/sabatier.csv", "second.csv": "manuscript_examples/case%201_sabatier.csv"}
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "volcano.csv")
HEAD = "metal,formate_kJ_per_mol,temperature_K,formate_second_kJ_per_mol,temperature_second_K"
KCAL = 4.184                                           # kJ

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def make(folder):
    """The text of the extract: the named file, and beside each metal the nearest point of the second one."""
    with open(os.path.join(folder, "named.csv"), encoding="utf-8") as f:
        named = [(r[0].strip(), float(r[2]), -float(r[1])) for r in list(csv.reader(f))[1:]]
    with open(os.path.join(folder, "second.csv"), encoding="utf-8") as f:
        second = [(float(a), -float(b)) for a, b in csv.reader(f)]
    lines = [HEAD]
    for metal, h, t in sorted(named, key=lambda r: r[1]):
        h2, t2 = min(second, key=lambda q: abs(q[0] - h) / 1.5 + abs(q[1] - t) / 2)
        second.remove((h2, t2))
        lines.append(f"{metal},{h * KCAL:.1f},{t:.1f},{h2 * KCAL:.1f},{t2:.1f}")
    return "\n".join(lines) + "\n"


def check():
    with open(OUT, encoding="utf-8") as f:
        rows = [(r["metal"], *(float(r[k]) for k in HEAD.split(",")[1:])) for r in csv.DictReader(f)]
    if len(rows) != 12:
        fault(f"{len(rows)} metals, want 12")
    dh = max(abs(r[1] - r[3]) for r in rows)
    dt = max(abs(r[2] - r[4]) for r in rows)
    if dh > 1.5 * KCAL or dt > 2:
        fault(f"the two readings differ by {dh:.1f} kJ/mol and {dt:.1f} K")
    best = min(rows, key=lambda r: r[2])[0]
    if best != "Pt":
        fault(f"the top is {best}, want Pt")
    print(f"{len(rows)} metals; the two readings differ by at most {dh:.1f} kJ/mol and {dt:.1f} K; the top is {best}")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, where in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + where, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(name):
                fault(f"{name} is not the file of 2026-12-22")
    text = make(out)
    if write:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text)
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text:
            fault("the extract is not made from the two files")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
