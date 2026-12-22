#!/usr/bin/env python3
"""Five solubility tables of Seidell, "Solubilities of Inorganic and Organic Substances" (1919): check the typed numbers.

Benzoic acid (page 133), magnesium sulfate (396), salicylic acid (588), sodium chloride (640) and sucrose (693), in water.

usage:
  python3 -I fetch.py DIR       download the pictures of the five pages to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = (133, 396, 588, 640, 693)                          # the picture n of the scan is the printed page + 27
SOURCES = {f"page-{p}.jpg": f"https://archive.org/download/2ndsolubilitieso00seiduoft/page/n{p + 27}_w1000.jpg" for p in PAGES}
ROWS = {"benzoic-acid": 10, "magnesium-sulfate": 14, "salicylic-acid": 21, "sodium-chloride": 12, "sucrose": 16}
PAIRS = {"benzoic-acid": "g_per_100g_water", "sodium-chloride": "andrae_g_per_100g_water", "sucrose": "g_per_100g_water"}
# the largest difference between the printed grams in water and those from the printed grams in solution, as a share
NEAR = {"benzoic-acid": 0.003, "sodium-chloride": 0.001, "sucrose": 0.001}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for name, count in ROWS.items():
        rows = table(name)
        if len(rows) != count:
            fault(f"{name}: {len(rows)} rows and not {count}")
        for column in [k for k in rows[0] if k not in ("temperature_c", "water_in_solid")]:
            pairs = [(float(r["temperature_c"]), float(r[column])) for r in rows]
            for (t1, s1), (t2, s2) in zip(pairs, pairs[1:]):
                if not (t1 < t2 and s1 < s2):
                    fault(f"{name}, {column}: {s1} at {t1:g} and {s2} at {t2:g} degrees")
        if name in PAIRS:
            worst = 0.0
            for r in rows:
                water, solution = float(r[PAIRS[name]]), float(r["g_per_100g_solution"])
                off = abs(100 * solution / (100 - solution) / water - 1)
                worst = max(worst, off)
                if off > NEAR[name]:
                    fault(f"{name} at {r['temperature_c']}: {water} g in water and {solution} g in solution do not agree")
            print(f"{name}: the two columns agree within {100 * worst:.2f} percent")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(2)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-23; compare the numbers by eye")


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
