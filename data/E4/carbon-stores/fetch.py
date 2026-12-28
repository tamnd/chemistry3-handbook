#!/usr/bin/env python3
"""The stores of carbon near the surface of the Earth (Wikipedia, Carbon cycle): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the sources to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"carbon-cycle.txt": "https://en.wikipedia.org/wiki/Carbon_cycle?action=raw"}
FILES = ["stores.csv"]
PHRASES = {"carbon-cycle.txt": ["|| 720", "|| 38,400", "|| > 60,000,000", "|| 15,000,000", "|| 4,130"]}      # a page changes in its frame, so these words are looked for

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def check():
    rows = {r["store"]: r for r in table("extract", "stores.csv")}
    whole = {k: (float(r["low"]) + float(r["high"])) / 2 for k, r in rows.items() if r["part_of"] == "-"}
    rock = whole["carbonate-rock"] + whole["kerogen"]
    total = math.fsum(whole.values())
    print(f"all {total:.0f} billion tonnes, outside rock {total - rock:.0f}, that is {1e4 * (1 - rock / total):.2f} of 10,000")
    if round(1e4 * rock / total) != 9994:
        fault("the share in rock is not the share of the chapter")
    if float(rows["sea-surface"]["low"]) + float(rows["sea-deep"]["low"]) != 37400:
        fault("the two parts of the inorganic carbon of the sea do not add up")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, address in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(address, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            body = f.read()
        if hashlib.sha256(body).hexdigest() != want[name]:
            text = " ".join(re.sub(r"<[^>]+>", "", body.decode("utf-8", "replace")).split())
            for words in PHRASES.get(name, []):
                if words not in text:
                    fault(f"{name}: {words} is not on the page any more")
            if name not in PHRASES:
                fault(f"{name} is not the file of 2026-12-28; compare the numbers by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    for name in FILES:
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings are not the same")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
