#!/usr/bin/env python3
"""The loss without light in dibenzoterrylene against the size of the gap: check the typed table.

usage:
  python3 -I fetch.py --check   compare the two typings, compute the rate constants again and print the gaps
  python3 -I fetch.py DIR       the same, after a download of the open text of the paper to DIR

The text is asked from the interface of Europe PMC that is made for programs. The robots file is asked first.
"""

import csv
import os
import sys
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.ebi.ac.uk"
URL = SITE + "/europepmc/webservices/rest/PMC11600331/fullTextXML"
AGENT = "chemistry3-handbook-fetch"
HCN = 6.02214076e23 * 6.62607015e-34 * 299792458.0  # J m/mol

# The same table, typed by columns; lifetimes in tenths of a nanosecond, yields in hundredths, rate constants in 1e6 per second.
AGAIN = """\
column,H cyclohexane,H toluene,H dichloromethane,D cyclohexane,D toluene,D dichloromethane
glow_nm,743,780,830,743,780,830
lifetime,58,31,13,82,55,23
yield,38,16,5,47,25,7
k_rad,65,52,38,57,46,30
k_ic,110,270,730,60,140,400
"""

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(*path):
    with open(os.path.join(HERE, *path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def check():
    again = {r["column"]: r for r in csv.DictReader(AGAIN.splitlines())}
    for r in table("extract", "dbt.csv"):
        n = f"{r['hydrogen']} {r['liquid']}"
        for c, col, factor in (("glow_nm", "glow_nm", 1), ("lifetime_ns", "lifetime", 10), ("yield", "yield", 100), ("k_rad_1e7_per_s", "k_rad", 10), ("k_ic_1e8_per_s", "k_ic", 100)):
            if round(factor * float(r[c])) != int(again[col][n]):
                fault(f"{n}: {c} differs")
        phi, tau = float(r["yield"]), float(r["lifetime_ns"]) * 1e-9
        rad, dark = phi / tau, (1 - phi) / tau
        # the paper rounds after its own computation, so a last digit may differ
        if abs(rad / 1e7 - float(r["k_rad_1e7_per_s"])) > 0.16 or abs(dark / 1e8 - float(r["k_ic_1e8_per_s"])) > 0.06:
            fault(f"{n}: computed {rad:.2e} and {dark:.2e}")
        print(f"{n:18} gap {HCN / (float(r['glow_nm']) * 1e-9) / 1000:.1f} kJ/mol   k_rad {rad:.2e}   k_ic {dark:.2e} 1/s")


def fetch(out):
    robots = urllib.robotparser.RobotFileParser(SITE + "/robots.txt")
    robots.read()
    if not robots.can_fetch(AGENT, URL):
        sys.exit("the robots file says no")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "PMC11600331.xml")
    if not os.path.exists(path):
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": AGENT}), timeout=120) as a:
            data = a.read()
        with open(path, "wb") as f:
            f.write(data)
    print("read Table 1 in", path)


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
