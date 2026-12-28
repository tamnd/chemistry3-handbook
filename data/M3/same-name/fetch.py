#!/usr/bin/env python3
"""Nine pairs of bars with one name each: the numbers of section 1.3 and of lab:phn-same-name.

usage:
  python3 -I fetch.py            print the table in megapascals and the nine quotients
  python3 -I fetch.py --check    the same, for the check of the data folders; no network
  python3 -I fetch.py FOLDER     FOLDER holds bars.csv and curves.csv of data/M3/tensile-class-bars: compute the pairs of the class again and compare
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KSI = 6.894757293168  # MPa
SCALE = {"MPa": 1.0, "GPa": 1.0, "ksi": KSI}
PRINTED = [(394, 405), (209, 260), (452, 486), (807, 827), (896, 1427), (255, 745), (745, 951), (142, 247), (261, 311)]
QUOTIENTS = ["1.03", "1.24", "1.08", "1.02", "1.59", "2.92", "1.28", "1.74", "1.19"]
CLASS = {1: ("steel-1018-2", "steel-1018-1"), 2: ("copper-1", "copper-2"), 3: ("steel-4130-1", "steel-4130-2"), 9: ("aluminium-2", "aluminium-1")}


def table(name, folder=os.path.join(HERE, "extract")):
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        return list(csv.DictReader(x for x in f if x[0] != "#"))


def pairs():
    """(row, first, second) with the values in MPa, or in GPa for the modulus."""
    return [(r, float(r["first"]) * SCALE[r["unit"]], float(r["second"]) * SCALE[r["unit"]]) for r in table("pairs.csv")]


def checks():
    """The numbers that the chapter prints. The quotients are those of the rounded values, as a reader finds them."""
    for (r, a, b), printed, quotient in zip(pairs(), PRINTED, QUOTIENTS, strict=True):
        assert (round(a), round(b)) == printed, r
        assert f"{printed[1] / printed[0]:.2f}" == quotient, r
    soft, hard = ({k: float(v) * KSI for k, v in r.items() if k != "state"} for r in table("two-histories.csv"))
    assert (round(soft["yield_ksi"]), round(hard["yield_ksi"])) == (779, 1358)
    assert (round(soft["strength_ksi"]), round(hard["strength_ksi"])) == (896, 1427)
    assert (round(soft["modulus_mpsi"]), round(hard["modulus_mpsi"])) == (221, 200)


def compare(folder):
    """The largest load over the width and the thickness of each bar, beside the values of the extract."""
    bars = {b["bar"]: b for b in table("bars.csv", folder)}
    rows = {int(r["pair"]): (a, b) for r, a, b in pairs()}
    for n, names in CLASS.items():
        got = [float(bars[k]["largest_load_n"]) / float(bars[k]["width_mm"]) / float(bars[k]["thickness_mm"]) for k in names]
        same = all(abs(x - y) < 0.06 for x, y in zip(got, rows[n]))
        print(n, *names, *(f"{x:.2f}" for x in got), "the same" if same else "NOT the same")


def main():
    checks()
    for r, a, b in pairs():
        unit = "GPa" if r["unit"] == "GPa" else "MPa"
        print(f"{r['pair']} {r['name']}, {r['quantity']}: {a:.0f} and {b:.0f} {unit}, quotient {round(b) / round(a):.2f}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--check":
        compare(sys.argv[1])
    main()
