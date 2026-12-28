#!/usr/bin/env python3
"""How much twenty solids grow, from Monograph 29, and Table G of M3, Chapter 10.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the monograph into FOLDER, and check it and the numbers
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph29.pdf"
SAME = {"diamond": "diamond", "silver": "silver", "copper": "copper", "aluminium": "aluminium", "silicon": "silicon", "carbon steel": "steel SAE 1095", "stainless steel": "steel AISI 304"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract/expansion.csv")
    if rows != table("typed-again/expansion.csv"):
        fault("the two typings differ")
    if len(rows) != 20 or len({r["name"] for r in rows}) != 20:
        fault("not twenty solids")
    grow = {r["name"]: float(r["expansion_1e-6_per_K"]) for r in rows}
    if min(grow, key=grow.get) != "diamond" or max(grow, key=grow.get) != "lead":
        fault("diamond has to grow least and lead most")
    if any(not 3 <= int(r["page"]) <= 11 for r in rows):
        fault("a page outside of the two tables")
    solids = table("extract/table-g.csv")
    for r in solids:
        name = SAME.get(r["solid"])
        if name and float(r["expansion_1e-6_per_K"]) != grow[name]:
            fault(f"{r['solid']}: the two files give two expansions")
        if any(bool(r[a]) != bool(r[b]) for a, b in (("heat_W_per_m_K", "heat_source"), ("expansion_1e-6_per_K", "expansion_source"))):
            fault(f"{r['solid']}: a number without a source, or a source without a number")
    lead = [sum(map(float, r["heat_W_per_m_K"].split(" to "))) / len(r["heat_W_per_m_K"].split(" to ")) for r in solids]
    if lead != sorted(lead, reverse=True) or not 0.1 < lead[-1] < lead[0] < 2500:
        fault("Table G is not in the order of the conductivity")
    print(f"{len(rows)} expansions, {len(solids)} lines of Table G; the typings are the same")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, "nbsmonograph29.pdf")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want["nbsmonograph29.pdf"]:
            fault("nbsmonograph29.pdf is another file now")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    raise SystemExit(1 if faults else 0)
