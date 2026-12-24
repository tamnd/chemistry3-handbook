#!/usr/bin/env python3
"""The thirteen substances of Petit and Dulong, 1819, with the weights of Berzelius of 1814 and the numbers of today.

usage:
  python fetch.py --check     multiply again and compare with the printed products, without the network
  python fetch.py FOLDER      get two transcriptions into FOLDER, and look for the numbers of 1814 and 1819 in them
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {
    "petit.html": ("https://web.lemoyne.edu/giunta/petit.html", ("heat_1819_water_1", "weight_1819_oxygen_1", "product_printed_1819")),
    "berzelius.html": ("https://web.lemoyne.edu/giunta/berzelius.html", ("weight_berzelius_1814_oxygen_100",)),
}
# the printed product of platinum does not belong to the printed heat and weight
PRINTED_FAULT = {"Pt"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "thirteen-substances.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    table = rows()
    for r in table:
        product = float(r["heat_1819_water_1"]) * float(r["weight_1819_oxygen_1"])
        gap = abs(product - float(r["product_printed_1819"]))
        if (gap > 0.0006) != (r["symbol"] in PRINTED_FAULT):
            fault(f"{r['name']}: {product:.4f} by calculation, {r['product_printed_1819']} in print")
        molar = float(r["heat_today_J_per_g_K"]) * float(r["weight_today"])
        if not 22 < molar < 28:
            fault(f"{r['name']}: {molar:.1f} J/(mol K) today")
    mean = sum(float(r["product_printed_1819"]) for r in table) / len(table)
    print(f"{len(table)} substances, mean of the printed products {mean:.4f}")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    for name, (address, columns) in PAGES.items():
        ask = urllib.request.Request(address, headers={"User-Agent": "chemistry3-handbook-fetch"})
        data = urllib.request.urlopen(ask, timeout=60).read()
        with open(os.path.join(folder, name), "wb") as f:
            f.write(data)
        text = html.unescape(re.sub(r"<[^>]+>", " ", data.decode("utf-8", "replace")))
        # the English table of 1819 has commas in its numbers
        text = re.sub(r"(?<=\d),(?=\d)", ".", text)
        for r in rows():
            for column in columns:
                if r[column].rstrip("0") not in text:
                    fault(f"{name} does not have {r[column]} ({r['name']})")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
