#!/usr/bin/env python3
"""Fatty acids of seven fats from the USDA food data (SR Legacy, April 2018): get the file, and check the numbers.

usage:
  python fetch.py --check   check the numbers, without the network
  python fetch.py FOLDER    get the zip file into FOLDER (or read the one that is there), write extract/fats.csv from it,
                            and check the numbers
"""

import csv
import io
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_csv_2018-04.zip"
FATS = {"173430": "butter", "171400": "beef tallow", "171401": "lard", "171412": "coconut oil", "171413": "olive oil",
        "172336": "canola oil", "171025": "sunflower oil"}
COLUMNS = {"fat": "Total lipid (fat)", "saturated": "Fatty acids, total saturated", "one_double_bond": "Fatty acids, total monounsaturated",
           "more_double_bonds": "Fatty acids, total polyunsaturated", "trans": "Fatty acids, total trans", "c18_1": "MUFA 18:1",
           "c18_2": "PUFA 18:2", "c18_3": "PUFA 18:3"}


def check():
    faults = 0
    with open(os.path.join(HERE, "extract", "fats.csv"), newline="", encoding="utf-8") as f:
        table = list(csv.DictReader(f))
    if [r["fat_name"] for r in table] != list(FATS.values()):
        faults += 1
        print("fault: the seven fats are not there in their order")
    for r in table:
        a, b, c, fat = (float(r[k]) for k in ("saturated", "one_double_bond", "more_double_bonds", "fat"))
        total = a + b + c
        # the three groups are chains, and a fat holds about 4 to 5 percent of its mass in glycerol
        if not 0.90 < total / fat < 0.99:
            faults += 1
            print(f"fault: the three groups of {r['fat_name']} are {total / fat:.3f} of the fat")
        print(f"{r['fat_name']:14} straight {100 * a / total:5.1f}  one {100 * b / total:5.1f}  more {100 * c / total:5.1f} percent")
    return faults


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "sr.zip")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with zipfile.ZipFile(path) as z:
        names = {n.rsplit("/", 1)[-1]: n for n in z.namelist()}

        def rows(name):
            return csv.DictReader(io.TextIOWrapper(z.open(names[name]), encoding="utf-8"))

        label = {r["fdc_id"]: r["description"] for r in rows("food.csv") if r["fdc_id"] in FATS}
        nutrient = {r["id"]: r["name"] for r in rows("nutrient.csv") if r["name"] in COLUMNS.values()}
        found = {}
        for r in rows("food_nutrient.csv"):
            if r["fdc_id"] in FATS and r["nutrient_id"] in nutrient:
                found[r["fdc_id"], nutrient[r["nutrient_id"]]] = r["amount"]
    with open(os.path.join(HERE, "extract", "fats.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["fdc_id", "fat_name", "description", *COLUMNS])
        for i, name in FATS.items():
            w.writerow([i, name, label[i], *(found.get((i, c), "") for c in COLUMNS.values())])


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    return 1 if check() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
