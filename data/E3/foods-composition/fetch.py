#!/usr/bin/env python3
"""Water, protein, fat, carbohydrate, sugar and sodium of foods, from the USDA food data (SR Legacy, April 2018).

usage:
  python3 -I fetch.py --check   check the numbers, without the network
  python3 -I fetch.py DIR       get the zip file into DIR (or read the one that is there), write extract/foods.csv from it, then check
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_csv_2018-04.zip"
FOODS = {"168409": "cucumber, raw", "171265": "whole milk", "174611": "ham, cooked", "174277": "soy sauce", "174188": "caviar",
         "174924": "white bread", "172938": "hard salami, pork", "169641": "jam", "170848": "parmesan cheese", "169640": "honey",
         "173410": "butter, salted", "168165": "raisins", "168191": "dates", "173744": "kidney beans, dry", "169756": "white rice, raw",
         "172746": "salt crackers", "174950": "butter cookies", "170876": "dry milk, whole", "169677": "potato chips",
         "172470": "peanut butter", "169655": "sugar"}
COLUMNS = {"water": "1051", "protein": "1003", "fat": "1004", "carbohydrate": "1005", "sugar": "2000", "sodium_mg": "1093", "ash": "1007"}
faults = 0


def check():
    global faults
    with open(os.path.join(HERE, "extract", "foods.csv"), newline="", encoding="utf-8") as f:
        table = list(csv.DictReader(f))
    if [r["food"] for r in table] != list(FOODS.values()):
        faults += 1
        print("fault: the foods are not there in their order")
    for r in table:
        total = sum(float(r[k]) for k in ("water", "protein", "fat", "carbohydrate", "ash"))
        if not 98.5 < total < 101.5:
            faults += 1
            print(f"fault: the parts of {r['food']} are {total:.1f} g in 100 g")
        print(f"{r['food']:20} water {float(r['water']):6.2f} g, all parts {total:6.2f} g in 100 g")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "sr.zip")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        print(hashlib.sha256(f.read()).hexdigest(), " sr.zip")
    with zipfile.ZipFile(path) as z:
        member = next(n for n in z.namelist() if n.endswith("/food_nutrient.csv"))
        found = {}
        for r in csv.DictReader(io.TextIOWrapper(z.open(member), encoding="utf-8")):
            if r["fdc_id"] in FOODS:
                found.setdefault(r["fdc_id"], {})[r["nutrient_id"]] = r["amount"]
    with open(os.path.join(HERE, "extract", "foods.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["fdc_id", "food", *COLUMNS])
        for key, name in FOODS.items():
            w.writerow([key, name, *(found[key].get(c, "") for c in COLUMNS.values())])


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
