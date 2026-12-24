#!/usr/bin/env python3
"""The 63 cards of the paper lab: the weights of the printed table of 1869, the highest oxide, the hydrogen and one word.

usage:
  python fetch.py --check     check the tables, without the network
  python fetch.py FOLDER      get the source into FOLDER, and compare it with the one that was read
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "pg54210.txt"
URL = "https://www.gutenberg.org/cache/epub/54210/pg54210.txt"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    cards = table("cards")
    if len(cards) != 63 or len({r["symbol"] for r in cards}) != 63:
        fault("there are not 63 different cards")
    weights = [float(r["weight_1869"]) for r in cards]
    if weights != sorted(weights):
        fault("the cards are not in the order of the weights")
    if not all(r["word"] for r in cards):
        fault("a card has no word")
    sheet = os.path.join(HERE, "..", "..", "S13", "mendeleev-1871", "extract", "table-1869.csv")
    with open(sheet, newline="", encoding="utf-8") as f:
        old = {r["symbol"] or r["printed"]: float(r["mass_1869"]) for r in csv.DictReader(f) if r["doubt"] != "no element"}
    if old != {r["symbol"]: float(r["weight_1869"]) for r in cards}:
        fault("a weight is not the one of the printed table in data/S13/mendeleev-1871")
    print(f"{len(cards)} cards, and {sum(1 for r in cards if r['doubt'])} of them have a question mark on the sheet")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    ask = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
    data = urllib.request.urlopen(ask, timeout=600).read()
    with open(os.path.join(out, SOURCE), "wb") as f:
        f.write(data)
    if hashlib.sha256(data).hexdigest() != want[SOURCE]:
        print(f"{SOURCE} is not the file that was read on 2026-12-24; compare the numbers by eye")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
