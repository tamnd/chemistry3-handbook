#!/usr/bin/env python3
"""Five substances that glow: compare the typed numbers, compute the two rate constants, ask the data base again.

usage:
  python3 -I fetch.py --check   compare the two typings and print the rate constants, without the network
  python3 -I fetch.py DIR       ask FPbase for the three proteins, keep the answers in DIR and compare them

The robots file of the site is asked first. When it says no, nothing is fetched.
"""

import csv
import json
import os
import sys
import time
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.fpbase.org"
AGENT = "chemistry3-handbook-fetch"
SLUGS = {"EGFP": "egfp", "mTurquoise2": "mturquoise2", "mVenus": "mvenus"}

# The same numbers, typed by columns, the yields in thousandths and the lifetimes in tenths of a nanosecond.
AGAIN = """\
column,quinine in acid,EGFP,mTurquoise2,mVenus,Ru(bpy)3 in water
takes_nm,347.5,488,434,515,452
gives_nm,450,507,474,527,620
epsilon_l_per_mol_cm,,55900,30000,104000,14600
yield_thousandths,546,600,930,640,28
lifetime_tenths_ns,193,26,40,27,6500
"""

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(*path):
    with open(os.path.join(HERE, *path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def check():
    rows = table("extract", "five.csv")
    again = {r["column"]: r for r in csv.DictReader(AGAIN.splitlines())}
    for r in rows:
        n = r["name"]
        for c in ("takes_nm", "gives_nm", "epsilon_l_per_mol_cm"):
            if r[c] != again[c][n]:
                fault(f"{n}: {c} differs")
        if round(1000 * float(r["yield"])) != int(again["yield_thousandths"][n]):
            fault(f"{n}: the yield differs")
        if round(10 * float(r["lifetime_ns"])) != int(again["lifetime_tenths_ns"][n]):
            fault(f"{n}: the lifetime differs")
        phi, tau = float(r["yield"]), float(r["lifetime_ns"]) * 1e-9
        print(f"{n:18} k_f {phi / tau:.3g} 1/s   k_nr {(1 - phi) / tau:.3g} 1/s   natural lifetime {tau / phi * 1e9:.4g} ns")
    return rows


def fetch(out, rows):
    robots = urllib.robotparser.RobotFileParser(SITE + "/robots.txt")
    robots.read()
    os.makedirs(out, exist_ok=True)
    for r in rows:
        if r["name"] not in SLUGS:
            continue
        url = f"{SITE}/api/proteins/?slug={SLUGS[r['name']]}&format=json"
        if not robots.can_fetch(AGENT, url):
            sys.exit("the robots file says no")
        path = os.path.join(out, SLUGS[r["name"]] + ".json")
        if not os.path.exists(path):
            time.sleep(2)
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=60) as a:
                data = a.read()
            with open(path, "wb") as f:
                f.write(data)
        with open(path, encoding="utf-8") as f:
            s = json.load(f)[0]["states"][0]
        for c, k in (("takes_nm", "ex_max"), ("gives_nm", "em_max"), ("epsilon_l_per_mol_cm", "ext_coeff"), ("yield", "qy"), ("lifetime_ns", "lifetime")):
            if float(r[c]) != float(s[k]):
                fault(f"{r['name']}: {c} is {r[c]} here and {s[k]} in the data base")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    rows = check()
    if args[0] != "--check":
        fetch(args[0], rows)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
