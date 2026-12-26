#!/usr/bin/env python3
"""Eleven years of prices: ammonia and natural gas in the United States, and natural gas in the European Union.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the table of Eurostat into FOLDER and compare it with extract/ as well

The prices of the U.S. Geological Survey stand in reports for people, as PDF files. This program does not read them. CITATION.md says where each number stands.
"""

import csv
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_203?format=JSON&lang=EN"
       "&geo=EU27_2020&nrg_cons=GJ_GE4000000&unit=GJ_GCV&tax=X_TAX&currency=EUR")
HEAD = ["year", "ammonia_us_usd_per_short_ton", "gas_us_usd_per_million_btu", "gas_eu_first_half_eur_per_GJ", "gas_eu_second_half_eur_per_GJ"]
SHORT_TON = 0.90718474      # tonnes
MILLION_BTU = 1.05506       # GJ
GAS_FOR_A_TONNE = 30        # GJ, the round number of the chapter
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "ammonia-and-gas.csv"), newline="", encoding="utf-8") as f:
        lines = list(csv.reader(line for line in f if not line.startswith("#")))
    if lines[0] != HEAD:
        fault("the columns are not as asked")
    return lines[1:]


def check():
    table = rows()
    if [int(r[0]) for r in table] != list(range(2015, 2026)):
        fault("the years are not 2015 to 2025")
    for r in table:
        ammonia = float(r[1]) / SHORT_TON
        us = GAS_FOR_A_TONNE * float(r[2]) / MILLION_BTU if r[2] else None
        eu = GAS_FOR_A_TONNE * (float(r[3]) + float(r[4])) / 2
        print(f"{r[0]}: ammonia {ammonia:.0f} dollars/t, gas for a tonne {'-' if us is None else round(us)} dollars (US), {eu:.0f} euros (EU)")
        if not 200 < ammonia < 1300 or not 100 < eu < 900 or (us is not None and not 50 < us < 250):
            fault(f"{r[0]}: a number that cannot be right")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "nrg_pc_203.json")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if [n for k, n in zip(data["id"], data["size"]) if k != "time" and n != 1]:
        fault("the answer has more than one row; the question of this program does not fit the table any more")
        return
    when = data["dimension"]["time"]["category"]["index"]
    for r in rows():
        for half, mine in (("S1", r[3]), ("S2", r[4])):
            now = data["value"].get(str(when.get(f"{r[0]}-{half}")))
            if now != float(mine):
                fault(f"{r[0]}-{half}: now {now}, and in extract/ {mine}")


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
