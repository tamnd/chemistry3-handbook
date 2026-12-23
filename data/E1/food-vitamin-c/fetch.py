#!/usr/bin/env python3
"""Vitamin C in eight raw foods, from SR Legacy (April 2018) of USDA FoodData Central.

usage:
  python3 -I fetch.py DIR       get the archive (6 MB) into DIR and compare each number of the extract with it, then check
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import io
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_csv_2018-04.zip"
ARCHIVE = "FoodData_Central_sr_legacy_food_csv_2018-04.zip"
VITAMIN_C = "1162"                                    # the number of "Vitamin C, total ascorbic acid" in nutrient.csv
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table():
    with open(os.path.join(HERE, "extract", "vitamin-c.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table()
    if len(rows) != 8:
        fault("the table has not eight foods")
    for r in rows:
        mean = float(r["mg_per_100_g"])
        if r["min"] and not float(r["min"]) <= mean <= float(r["max"]):
            fault(f"{r['food']}: the mean lies outside the smallest and the largest sample")
    order = [float(r["mg_per_100_g"]) for r in rows]
    if order != sorted(order, reverse=True):
        fault("the foods do not stand in the order of their vitamin C")
    print(f"eight foods from {order[0]} to {order[-1]} mg of vitamin C in 100 g")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, ARCHIVE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with zipfile.ZipFile(path) as z:
        def read(name):
            inside = next(n for n in z.namelist() if n.rsplit("/", 1)[-1] == name)
            return csv.DictReader(io.TextIOWrapper(z.open(inside), encoding="utf-8", newline=""))
        names = {r["fdc_id"]: r["description"] for r in read("food.csv")}
        found = {r["fdc_id"]: r for r in read("food_nutrient.csv") if r["nutrient_id"] == VITAMIN_C}
    for r in table():
        there = found.get(r["fdc_id"])
        if names.get(r["fdc_id"]) != r["name_in_the_table"] or there is None:
            fault(f"record {r['fdc_id']} is not {r['name_in_the_table']}")
            continue
        for ours, theirs in (("mg_per_100_g", "amount"), ("samples", "data_points"), ("min", "min"), ("max", "max")):
            a, b = r[ours], there[theirs]
            if (a or b) and float(a or -1) != float(b or -1):
                fault(f"{r['food']}: {ours} is {a}, and the archive has {b}")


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
