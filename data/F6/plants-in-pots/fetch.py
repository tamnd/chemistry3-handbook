#!/usr/bin/env python3
"""Three plants in weighed earth, from The Sceptical Chymist of Robert Boyle (1661).

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the text into FOLDER, and check its checksum, the words and the numbers
"""

import csv
import hashlib
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "pg22914.txt"
ADDRESS = "https://www.gutenberg.org/cache/epub/22914/" + NAME
# pounds and ounces as they are printed: (gain of the plant, loss of the earth), in sixteenths of a pound
PRINTED = {
    "pumpkin": (3 * 16 - 4, 0),
    "cucumbers": (10 * 16 + 8 + 4 * 16 - 2, 16 + 8),
    "willow": (169 * 16 + 3 - 5 * 16, 2),
}
WORDS = [
    "all which Weighed three pound wanting a quarter",
    "found it Shrink little or nothing",
    "the Weight of them is ten Pound and a Halfe, the Branches with the Roots Weighed four Pounds wanting two Ounces",
    "I found the Earth wanted a Pound and a halfe of what it was formerly",
    "a Willow tree of five pound Weight",
    "he found it to weigh 169 pound, and about three Ounces",
    "Former Weight of 200 Pound, about a couple only of Ounces",
]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def check():
    with open(os.path.join(HERE, "extract", "plants.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if [r["plant"] for r in rows] != list(PRINTED):
        fault("the plants are not the three of the book")
        return
    for r in rows:
        gain, loss = float(r["plant_gain_lb"]), float(r["earth_loss_lb"])
        if (gain * 16, loss * 16) != PRINTED[r["plant"]]:
            fault(f"{r['plant']}: not the pounds and ounces of the page")
        start = 0.0 if r["plant_start_lb"] == "not printed" else float(r["plant_start_lb"])
        if float(r["plant_end_lb"]) - start != gain:
            fault(f"{r['plant']}: end less start is not the gain")
        print(f"{r['plant']:10} {gain:9.4f} lb = {gain * 0.45359237:6.2f} kg, from the earth at most {100 * loss / gain:6.3f} percent")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {name: value for value, name in (line.split() for line in f)}
    ask = urllib.request.Request(ADDRESS, headers={"User-Agent": "chemistry3-handbook-fetch"})
    data = urllib.request.urlopen(ask, timeout=300).read()
    with open(os.path.join(folder, NAME), "wb") as f:
        f.write(data)
    if hashlib.sha256(data).hexdigest() != sums[NAME]:
        fault(f"{NAME}: another file than that of 2026-12-24")
    text = re.sub(r"\s+", " ", data.decode("utf-8").replace("_", ""))
    for words in WORDS:
        if words not in text:
            fault("not in the text: " + words)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
