"""Check the numbers of the data set cooking-loss.

R. Vaskoska, M. Ha, Z. B. Naqvi, J. D. White and R. D. Warner, "Muscle, Ageing and Temperature Influence the Changes in Texture, Cooking
Loss and Shrinkage of Cooked Beef", Foods 9, 1289 (2020), doi:10.3390/foods9091289, licence CC BY 4.0. The numbers were read off three
pictures of the paper, so there is nothing to download that holds them as text. This program says where the paper is, and tests the numbers
against the ranges that the text of the paper gives.

usage:
  python3 -I fetch.py --check   check the numbers, without the network

Date of the reading: 2026-12-27.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def check():
    with open(os.path.join(HERE, "extract", "beef.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    faults = []
    if len(rows) != 24:
        faults.append(f"{len(rows)} rows and not 24")
    means = {}
    for muscle in ("semitendinosus", "biceps femoris", "psoas major"):
        for t in (50, 60, 70, 80):
            loss = [float(r["mass_lost_percent"]) for r in rows if r["muscle"] == muscle and int(r["temperature_c"]) == t]
            if len(loss) != 2:
                faults.append(f"{muscle} at {t} has {len(loss)} rows")
            means[muscle, t] = sum(loss) / len(loss)
    for t, low, high in ((50, 7, 11.5), (60, 17, 21), (70, 28.5, 32)):
        for (muscle, u), m in means.items():
            if u == t and not low - 0.5 <= m <= high + 0.5:
                faults.append(f"{muscle} at {t}: {m:.1f}, the text says {low} to {high}")
    for muscle, m in (("semitendinosus", 40), ("biceps femoris", 38), ("psoas major", 34)):
        if abs(means[muscle, 80] - m) > 0.6:
            faults.append(f"{muscle} at 80: {means[muscle, 80]:.1f}, the text says {m}")
    for text in faults:
        print("fault:", text)
    print("mean loss at 50, 60, 70 and 80:", *(f"{sum(means[m, t] for m in ('semitendinosus', 'biceps femoris', 'psoas major')) / 3:.1f}" for t in (50, 60, 70, 80)))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(check() if sys.argv[1:] == ["--check"] else (print(__doc__) or 2))
