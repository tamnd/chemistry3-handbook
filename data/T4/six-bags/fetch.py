#!/usr/bin/env python3
"""Make the data set six-bags, the labels of six bags of fertilizer that were made up for this book, and check the numbers of lab:ore-letters-on-a-bag.

No shop sells these bags. The shares are round numbers near those that are sold, and the prices are invented.

usage:
  python3 -I fetch.py           print the table and the results
  python3 -I fetch.py --write   write extract/bags.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers of the lab, without the network
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "bags.csv")
KG = 25
BAGS = {  # percent N, P2O5, K2O and S, the price in euros, and what stands in small letters
    "A": (46, 0, 0, 0, 17.00, "urea"), "B": (0, 18, 0, 12, 10.50, "superphosphate"), "C": (0, 45, 0, 0, 19.50, "triple superphosphate"),
    "D": (0, 0, 60, 0, 14.00, "potassium chloride"), "E": (15, 15, 15, 0, 21.00, "mixed"), "F": (0, 0, 50, 18, 19.00, "potassium sulfate")}
P, K, O = 30.974, 39.098, 15.999
SHARE = (1.0, 2 * P / (2 * P + 5 * O), 2 * K / (2 * K + O))                   # the element in N, P2O5 and K2O
PRINTED = {  # kilograms of N, P and K in a bag, as they stand in the lab
    "A": (11.5, 0, 0), "B": (0, 1.96, 0), "C": (0, 4.91, 0), "D": (0, 0, 12.5), "E": (3.75, 1.64, 3.11), "F": (0, 0, 10.4)}
EUROS = {"A": 1.48, "B": 5.35, "C": 3.97, "D": 1.12, "F": 1.83}               # for one kilogram of the only element, as printed


def text():
    lines = ["# MADE UP: labels of six bags of 25 kg. No shop sells them, and the prices are invented.", "bag,N_percent,P2O5_percent,K2O_percent,S_percent,price_euro,name"]
    return "\n".join(lines + [f"{b},{n},{p},{k},{s},{e:.2f},{w}" for b, (n, p, k, s, e, w) in BAGS.items()]) + "\n"


def kilograms(bag):
    return tuple(KG * BAGS[bag][i] / 100 * SHARE[i] for i in range(3))


def main():
    faults = []
    for bag, right in PRINTED.items():
        got = kilograms(bag)
        if any(abs(a - b) > 0.006 * max(b, 1) for a, b in zip(got, right)):
            faults.append(f"{bag}: {got} and not {right}")
        if bag in EUROS and abs(BAGS[bag][4] / max(got) - EUROS[bag]) > 0.006:
            faults.append(f"{bag}: {BAGS[bag][4] / max(got):.3f} euros and not {EUROS[bag]}")
    worth = sum(kg * euros for kg, euros in zip(kilograms("E"), (EUROS["A"], EUROS["C"], EUROS["D"])))
    if round(worth, 1) != 15.5:
        faults.append(f"the mixed bag is worth {worth:.2f}")
    return faults


if len(sys.argv) == 1:
    print(text())
    for b in BAGS:
        print(b, [round(x, 3) for x in kilograms(b)])
elif sys.argv[1] == "--write":
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text())
elif sys.argv[1] == "--check":
    found = main()
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text():
            found.append("extract/bags.csv is not what the program makes")
    for line in found:
        print("fault:", line)
    print("faults:", len(found))
    sys.exit(bool(found))
else:
    sys.exit(__doc__)
