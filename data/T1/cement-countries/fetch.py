#!/usr/bin/env python3
"""Cement and the carbon dioxide from its stone in 2024: make the table of extract/ and check the numbers of the lab.

usage:
  python3 -I fetch.py DIR           download the data set of R. M. Andrew to DIR and compare the last column of the table with it
  python3 -I fetch.py --write DIR   the same, and write the table
  python3 -I fetch.py --check       check the numbers of the lab only, without the network

The column cement_mt was read by an AI agent from page 2 of the report of the U.S. Geological Survey (cement.pdf). Its checksum is in SHA256SUMS too.
"""

import csv
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "cement-2024.csv")
URL = "https://zenodo.org/api/records/22178444/files/0.%20GCP-CEM.csv/content"
HEAD = ("iso", "country", "cement_mt", "stone_gas_mt")
# million tonnes of cement in 2024, estimates of the U.S. Geological Survey, Mineral Commodity Summaries 2025
CEMENT = {"BRA": ("Brazil", 68), "CHN": ("China", 1900), "EGY": ("Egypt", 50), "IND": ("India", 450), "IDN": ("Indonesia", 65),
          "IRN": ("Iran", 72), "JPN": ("Japan", 46), "KOR": ("Korea, Republic of", 52), "MEX": ("Mexico", 48), "RUS": ("Russia", 65),
          "SAU": ("Saudi Arabia", 50), "TUR": ("Turkey", 82), "USA": ("United States", 86), "VNM": ("Vietnam", 110)}
WORLD = 4000
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    at = rows[0].index("2024")
    gas = {r[0]: float(r[at] or 0) for r in rows[1:]}
    text = io.StringIO()
    w = csv.writer(text, lineterminator="\n")
    w.writerow(HEAD)
    for iso, (name, cement) in CEMENT.items():
        w.writerow((iso, name, cement, f"{gas[iso] / 1000:.2f}"))
    w.writerow(("WLD", "World", WORLD, f"{sum(gas.values()) / 1000:.1f}"))
    return text.getvalue()


def check():
    with open(OUT, encoding="utf-8", newline="") as f:
        rows = {r["iso"]: (float(r["cement_mt"]), float(r["stone_gas_mt"])) for r in csv.DictReader(f)}
    if len(rows) != 15:
        fault(f"{len(rows)} rows, and the lab has 14 countries and the world")
    stone = 0.65 * 44.009 / 56.077                                 # tonnes of CO2 for one tonne of clinker
    print(f"for one tonne of clinker {stone:.3f} t")
    for iso, want in {"CHN": 0.655, "VNM": 0.87, "SAU": 1.15, "EGY": 1.07, "TUR": 1.07}.items():
        cement, gas = rows[iso]
        share = gas / cement / 0.51
        print(f"{iso}: {100 * share:.1f} percent of clinker")
        if abs(share - want) > 0.006:
            fault(f"the text says {want} for {iso}")
    for iso, want, off in (("VNM", 39.8, -19), ("WLD", 1448, -3)):
        cement, gas = rows[iso]
        ours, gas = round(cement * 0.71 * 0.51, 1), round(gas, 1)      # with the digits that the page prints
        if abs(ours / want - 1) > 0.002 or round(100 * (ours / gas - 1)) != off:
            fault(f"our estimate for {iso} is {ours:.1f}")


def main(argv):
    if argv != ["--check"]:
        folder = [a for a in argv if a != "--write"]
        if len(folder) != 1:
            print(__doc__)
            return 2
        path = os.path.join(folder[0], "GCP-CEM.csv")
        if not os.path.exists(path):
            ask = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; reader)"})
            with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        text = table(path)
        if "--write" in argv:
            with open(OUT, "w", encoding="utf-8") as f:
                f.write(text)
        with open(OUT, encoding="utf-8") as f:
            if f.read() != text:
                fault("extract/cement-2024.csv is not what the source gives")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
