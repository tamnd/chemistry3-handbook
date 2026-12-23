#!/usr/bin/env python3
"""The readings of Thomas Andrews on carbon dioxide, 1869: the pressure and the volume at six temperatures.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the images of the five pages into FOLDER, to compare the tables by eye

The numbers are typed from the page images. The site makes each image when somebody asks for it. The checksums are those of 2026-12-23, and a new image can differ.

The checks:
  * the volume scale: Andrews counts 17,000 parts of gas at 0 °C and 760 mm, so volume * contraction = 17,000 (1 + 0.0037 t);
  * in each table the pressure grows and the volume falls from row to row;
  * the two typings are the same.
"""

import csv
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://archive.org/download/cu31924012212019/page/n{}_w1000.jpg"
PAGES = {305: 390, 307: 392, 309: 394, 310: 395, 311: 396}      # the page of the book, the image of the scan
ROWS = {1: 14, 2: 7, 3: 19, 4: 8, 5: 13, 6: 6}
KNOWN = {(3, 79.92): "the volume is 49.4 in print and 49.5 from the contraction"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def check():
    text = {}
    for folder in ("extract", "typed-again"):
        with open(os.path.join(HERE, folder, "isotherms.csv"), encoding="utf-8") as f:
            text[folder] = f.read()
    if text["extract"] != text["typed-again"]:
        fault("the two typings are not the same")
    rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(text["extract"].splitlines())]
    worst = 0
    for n, count in ROWS.items():
        part = [r for r in rows if r["table"] == n]
        if len(part) != count:
            fault(f"table {n} has {len(part)} rows")
        for a, b in zip(part, part[1:]):
            if not (b["p_atm"] > a["p_atm"] and b["volume"] < a["volume"] and b["contraction"] > a["contraction"]):
                fault(f"table {n}: the row with {b['p_atm']} atm does not follow the row before it")
        for r in part:
            v = 17000 * (1 + 0.0037 * r["t_C"]) / r["contraction"]
            off = abs(v - r["volume"])
            bad = off > 0.06 + 5e-4 * v          # the last digit of both numbers
            key = (n, r["p_atm"])
            if bad != (key in KNOWN):
                fault(f"table {n}, {r['p_atm']} atm: the volume is {r['volume']} in print and {v:.2f} from the contraction")
            if not bad:
                worst = max(worst, off / v)
    print(f"{len(rows)} readings in {len(ROWS)} tables; volume and contraction agree within {100 * worst:.2f} percent")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for page, image in PAGES.items():
        path = os.path.join(out, f"page-{page}.jpg")
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(image), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(3)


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
