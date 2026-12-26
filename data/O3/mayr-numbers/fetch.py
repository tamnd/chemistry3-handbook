#!/usr/bin/env python3
"""Mayr's numbers for the partners and the cations of O3, Chapter 10. Check them, and compare them with the pages of the database.

usage:
  python3 -I fetch.py DIR       get eight lists of the database to DIR, and compare each number of this folder with them
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-24. Wait five seconds between two pages.
"""

import csv
import html
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
LIST = "https://www.cup.lmu.de/oc/mayr/reaktionsdatenbank2/fe/showclass/{}?num=10000&page=1"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name, folder="extract"):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def points(name):
    return [(float(r["x"]), float(r["y"])) for r in table("points") if r["set"] == name]


def fit(rows):
    """The slope of the best line and its value at 0."""
    mx, my = (sum(r[k] for r in rows) / len(rows) for k in (0, 1))
    b = sum((x - mx) * (y - my) for x, y in rows) / sum((x - mx) ** 2 for x, _ in rows)
    return b, my - b * mx


def number(partner, medium):
    return next((float(r["N"]), float(r["sN"])) for r in table("nucleophiles") if (r["partner"], r["in"]) == (partner, medium))


def check():
    first, again = table("foretold"), table("foretold", "typed-again")
    for a, b in zip(first, again, strict=True):
        if any(a[k] != b[k] for k in a):
            fault(f"foretold: {a} was typed another way the second time")
        q = float(b["foretold"]) / float(b["measured"])
        q = q if a["group"] == "1" else 1 / q                      # the paper prints the ratio the other way round for the second group
        if abs(q / float(b["printed_ratio"]) - 1) > 0.06:
            fault(f"foretold: the ratio {q:.2f} is printed as {b['printed_ratio']}")
    b, _ = fit(points("five runs"))
    print(f"five runs: {b:.0f} L/(mol s); the paper prints 523")
    if abs(b - 523) > 15:
        fault("five runs")
    for name, partner, low in (("DMAP", "4-(dimethylamino)pyridine", -99), ("DABCO", "DABCO", -8)):
        n, s = number(partner, "acetonitrile")
        rows = [p for p in points(name) if p[0] < (low if name == "DABCO" else 0)]
        miss = max(abs(y - s * (n + x)) for x, y in rows)
        print(f"{name}: the {len(rows)} slow points lie within {miss:.2f} of the line of the database")
        if miss > 0.25:
            fault(name)
    known = {r["E"] for r in table("cations")}
    for x, _ in points("DMAP"):
        if f"{x:.2f}" not in known:
            fault(f"DMAP: no cation has E = {x}")


def text(path):
    with open(path, encoding="utf-8", errors="ignore") as f:
        page = re.sub(r"<script.*?</script>", " ", f.read(), flags=re.S)
    rows = {}
    for row in re.findall(r"<tr>(.*?)</tr>", page, re.S):
        number = re.search(r'details/(\d+)" class="mol_name"', row)
        if number:
            rows[number[1]] = (re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", row))), row.count("star.png"))
    return rows


def compare(out):
    os.makedirs(out, exist_ok=True)
    pages = {}
    for name in ("nucleophiles", "cations"):
        for r in table(name):
            path = os.path.join(out, r["class"] + ".html")
            if not os.path.exists(path):
                request = urllib.request.Request(LIST.format(r["class"]), headers={"User-Agent": "chemistry3-handbook-fetch"})
                with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                    f.write(got.read())
                time.sleep(5)
            row, stars = pages.setdefault(r["class"], text(path)).get(r["page"], ("", 0))
            want = f"N Param.: {r['N']} s N Param.: {r['sN']}" if name == "nucleophiles" else f"E Param.: {r['E']} "
            if want not in row or stars != int(r["stars"]):
                fault(f"page {r['page']}: {want.strip()} with {r['stars']} stars is not in the list")
    print("compared with the database")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    check()
    if args[0] != "--check":
        compare(args[0])
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
