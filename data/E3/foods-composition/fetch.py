#!/usr/bin/env python3
"""What is in 100 g of nine foods, from the USDA food data (SR Legacy, April 2018): get the file, and check the numbers.

usage:
  python fetch.py --check   check the numbers, without the network
  python fetch.py FOLDER    get the zip file into FOLDER (or read the one that is there), write extract/foods.csv and
                            extract/portions.csv from it, and check the numbers

A chapter that needs one more food adds a line to FOODS and runs the program again.
"""

import csv
import io
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_csv_2018-04.zip"
FOODS = {"169655": "white sugar", "168833": "brown sugar", "169640": "honey", "169661": "maple syrup", "169641": "jam",
         "169698": "corn starch", "174924": "white bread", "168935": "long-grain rice, cooked", "168932": "short-grain rice, cooked"}
GRAMS = {"water_g": "Water", "protein_g": "Protein", "fat_g": "Total lipid (fat)", "carbohydrate_g": "Carbohydrate, by difference",
         "ash_g": "Ash", "fibre_g": "Fiber, total dietary", "starch_g": "Starch", "sucrose_g": "Sucrose", "glucose_g": "Glucose",
         "fructose_g": "Fructose", "maltose_g": "Maltose", "galactose_g": "Galactose"}
MILLIGRAMS = {"calcium_mg": "Calcium, Ca", "potassium_mg": "Potassium, K", "iron_mg": "Iron, Fe"}
COLUMNS = GRAMS | MILLIGRAMS
SUGARS = ("sucrose_g", "glucose_g", "fructose_g", "maltose_g", "galactose_g")


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    faults = 0
    table = read("foods.csv")
    if [r["food"] for r in table] != list(FOODS.values()):
        faults += 1
        print("fault: the foods are not there in their order")
    for r in table:
        total = sum(float(r[k]) for k in ("water_g", "protein_g", "fat_g", "carbohydrate_g", "ash_g"))
        sugars = sum(float(r[k] or 0) for k in SUGARS)
        # the carbohydrate is what is left of 100 g, so the five groups must fill them
        if abs(total - 100) > 0.05:
            faults += 1
            print(f"fault: the five groups of {r['food']} are {total:.2f} g and not 100 g")
        if sugars > float(r["carbohydrate_g"]):
            faults += 1
            print(f"fault: {r['food']} has more sugars than carbohydrate")
        print(f"{r['food']:26} water {float(r['water_g']):6.2f}  carbohydrate {float(r['carbohydrate_g']):6.2f}  measured sugars {sugars:6.2f}")
    known = {r["food"] for r in table}
    for r in read("portions.csv"):
        if r["food"] not in known or not float(r["grams"]) > 0:
            faults += 1
            print(f"fault: the portion {r}")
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

        label = {r["fdc_id"]: r["description"] for r in rows("food.csv") if r["fdc_id"] in FOODS}
        nutrient = {r["id"]: r["name"] for r in rows("nutrient.csv") if r["name"] in COLUMNS.values()}
        found, portions = {}, []
        for r in rows("food_nutrient.csv"):
            if r["fdc_id"] in FOODS and r["nutrient_id"] in nutrient:
                found[r["fdc_id"], nutrient[r["nutrient_id"]]] = r["amount"]
        for r in rows("food_portion.csv"):
            if r["fdc_id"] in FOODS:
                portions.append((r["fdc_id"], r["amount"], r["modifier"], r["gram_weight"]))
    with open(os.path.join(HERE, "extract", "foods.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["fdc_id", "food", "description", *COLUMNS])
        for i, name in FOODS.items():
            w.writerow([i, name, label[i], *(found.get((i, c), "") for c in COLUMNS.values())])
    with open(os.path.join(HERE, "extract", "portions.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["food", "amount", "measure", "grams"])
        for i, name in FOODS.items():
            w.writerows([name, a, m, g] for j, a, m, g in portions if j == i)


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    return 1 if check() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
