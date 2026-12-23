"""Fetch the pages of the data set diatomic-constants and check the numbers.

The constants of the lowest state of nine molecules of two atoms, by K. P. Huber and G. Herzberg, single values from
nine pages of the NIST Chemistry WebBook, https://webbook.nist.gov/chemistry/, and the masses of eight atoms from the
page "Atomic Weights and Isotopic Compositions" of NIST.

usage:
  python3 -I fetch.py DIR       download the ten pages to DIR, 5 seconds between two requests, compare all values,
                                and write the rows with the numbers to DIR/rows.txt
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-23.
"""

import csv
import html
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://webbook.nist.gov/cgi/cbook.cgi?ID=C{}&Mask=1000"
MASSES = "https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=&ascii=ascii2&isotype=some"
SYMBOL = {"H": (1, 1), "D": (1, 2), "C": (6, 12), "N": (7, 14), "O": (8, 16), "F": (9, 19), "Cl35": (17, 35), "I": (53, 127)}
COLUMNS = [("we", 2), ("wexe", 3), ("weye", 4), ("be", 5), ("alphae", 6), ("re_angstrom", 10)]
H, C, U = 6.62607015e-34, 2.99792458e8, 1.66053906892e-27

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    """Each length must agree with the constant Be, which was measured apart from it, and isotopes must share one spring."""
    mass = {r["atom"]: float(r["mass_u"]) for r in read("masses.csv")}
    table = read("constants.csv")
    if len(table) != 9 or len(mass) != 8:
        fault(f"{len(table)} molecules and {len(mass)} masses")
    spring = {}
    for r in table:
        a, b = mass[r["atom_a"]], mass[r["atom_b"]]
        reduced = a * b / (a + b) * U
        spring[r["formula"]] = reduced * (2 * math.pi * 100 * C * float(r["we"])) ** 2
        if r["be"]:
            b_from_r = H / (8 * math.pi**2 * C * 100 * reduced * (float(r["re_angstrom"]) * 1e-10) ** 2)
            if abs(b_from_r / float(r["be"]) - 1) > 1.5e-3:
                fault(f"{r['formula']}: Be {r['be']}, from the length {b_from_r:.5f}")
    for light, heavy in (("H2", "D2"), ("HCl", "DCl")):
        if abs(spring[light] / spring[heavy] - 1) > 0.003:
            fault(f"{light} and {heavy}: {spring[light]:.1f} and {spring[heavy]:.1f} N/m")
    print("force constants in N/m:", {k: round(v) for k, v in spring.items()})


def get(url, path):
    if not os.path.exists(path):
        request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as reply, open(path, "wb") as f:
            f.write(reply.read())
        time.sleep(5)
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def number(text):
    """The first number of a cell. The cells end with the numbers of footnotes, and one has brackets."""
    m = re.search(r"-?\d*\.\d+(?:E[-+]?\d+)?", text)
    return float(m.group(0)) if m else None


def compare(out):
    os.makedirs(out, exist_ok=True)
    lines = []
    for r in read("constants.csv"):
        text = get(PAGE.format(r["cas"].replace("-", "")), os.path.join(out, f"{r['formula']}.html"))
        found = []
        for row in re.findall(r"<tr.*?</tr>", text, re.S):
            cells = [" ".join(html.unescape(re.sub(r"<[^>]+>", "", x)).split()) for x in re.findall(r"<t[dh].*?</t[dh]>", row, re.S)]
            if len(cells) == 13 and re.match(r"X\b", cells[0]):
                found.append(cells)
        if len(found) != 1:
            fault(f"{r['formula']}: {len(found)} rows of the lowest state")
            continue
        for name, column in COLUMNS:
            here = float(r[name]) if r[name] else None
            if name == "be" and found[0][column].startswith("["):
                continue
            if number(found[0][column]) != here:
                fault(f"{r['formula']} {name}: the page has {found[0][column]}, the table {r[name]}")
        lines.append(f"{r['formula']}: {' | '.join(found[0])}\n")
    text = get(MASSES, os.path.join(out, "masses.html"))
    for r in read("masses.csv"):
        z, a = SYMBOL[r["atom"]]
        m = re.search(rf"Atomic Number = {z}\s+Atomic Symbol = \w+\s+Mass Number = {a}\s+Relative Atomic Mass = ([\d.]+)", text)
        if not m or float(m.group(1).rstrip(".")) != float(r["mass_u"]):
            fault(f"{r['atom']}: the page has {m and m.group(1)}, the table {r['mass_u']}")
        else:
            lines.append(f"{r['atom']}: {m.group(1)}\n")
    # The pages change a little with each download, in the lines round the numbers. The rows stay, and SHA256SUMS holds their checksum.
    with open(os.path.join(out, "rows.txt"), "w", encoding="utf-8") as f:
        f.write("".join(lines))


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args != ["--check"]:
        compare(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
