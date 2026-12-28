"""Make the data set a-cell-for-a-year, the monthly readings of a row of cells that was made up for this book, and check the sums of the lab.

Nobody measured these cells and no works has them. A small model with errors of chance gives the numbers, so this program is the source of the set.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/a-cell-for-a-year.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers of lab:brn-a-cell-for-a-year, without the network
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "a-cell-for-a-year.csv")
MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
STOPPED = (0, 0, 12, 0, 0, 24, 0, 0, 0, 72, 0, 8)                       # hours without current
PRICE = (104, 96, 82, 66, 58, 55, 60, 63, 70, 78, 92, 98)               # euros for one megawatt-hour
CELLS = 160
KG_PER_KAH = 3600 * 1000 / 96485.33 * 39.997 / 1000                     # kg of sodium hydroxide from one thousand ampere-hours
MEMBRANES, LIFE = 240000, 48                                            # euros for new membranes in the whole row, and their life in months
NEW = 9                                                                 # October, the first month with the new ones


def model():
    """One row for each month: volts of a cell, thousand amperes, hours, tonnes of caustic soda, price."""
    chance = random.Random(1892)
    rows = []
    for k in range(12):
        current = 13.0 if k == 7 else 16.0
        age = k if k < NEW else k - NEW
        volts, share = (3.010, 0.9735) if k < NEW else (3.000, 0.9750)
        volts, share = volts + 0.003 * age, share - 0.0005 * age
        if 4 <= k < NEW:                                                # from May on: calcium in the salt water
            volts, share = volts + 0.037 * (k - 3), share - 0.0095 * (k - 3)
        volts += 0.037 * (current - 16) + chance.gauss(0, 0.002)
        share += chance.gauss(0, 0.0006)
        hours = 24 * DAYS[k] - STOPPED[k]
        rows.append((MONTHS[k], round(volts, 2), current, hours, round(CELLS * current * hours * KG_PER_KAH * share / 1000), PRICE[k]))
    return rows


def text():
    lines = [f"# MADE UP: our own model of a row of {CELLS} cells with errors of chance. Nobody measured it, and the prices are invented.",
             "month,volts_per_cell,current_kA,hours,caustic_soda_t,price_euro_per_MWh"]
    return "\n".join(lines + [f"{m},{u:.2f},{i:.1f},{h},{t},{p}" for m, u, i, h, t, p in model()]) + "\n"


def lab():
    """The numbers under "What we found"."""
    rows = model()
    used = [CELLS * u * i * h / 1000 for _, u, i, h, _, _ in rows]                                   # MWh
    each = [1000 * e / r[4] for e, r in zip(used, rows)]                                             # kWh for a tonne
    share = [r[4] * 1000 / (CELLS * r[2] * r[3] * KG_PER_KAH) for r in rows]
    fresh = sum(each[NEW:]) / 3
    extra = [(e - fresh) * r[4] * r[5] / 1000 for e, r in zip(each, rows)]
    out = {f"kWh {k + 1}": each[k] for k in range(12)}
    out.update({f"share {k + 1}": 100 * share[k] for k in range(12)})
    out.update({f"bill {k + 1}": used[k] * rows[k][5] / 1000 for k in range(12)})
    out.update({f"extra {k + 1}": extra[k] for k in range(9)})
    out.update({"fresh": fresh, "one month of life": MEMBRANES / LIFE, "June to September": sum(extra[5:9]), "saved": sum(extra[5:9]) - 4 * MEMBRANES / LIFE})
    return out


# as printed in the lab: the value and how far the exact one may be away
PRINTED = {
    "bill 1": (596, 0.5), "kWh 1": (2072, 0.5), "share 1": (97.3, 0.06), "extra 1": (2000, 510),
    "bill 4": (367, 0.5), "kWh 4": (2082, 0.5), "share 4": (97.2, 0.06), "extra 4": (3000, 510),
    "bill 5": (338, 0.5), "kWh 5": (2133, 0.5), "share 5": (96.1, 0.06), "extra 5": (11000, 510),
    "bill 6": (304, 0.5), "kWh 6": (2180, 0.5), "share 6": (95.3, 0.06), "extra 6": (16000, 510),
    "bill 7": (359, 0.5), "kWh 7": (2234, 0.5), "share 7": (94.2, 0.06), "extra 7": (27000, 510),
    "bill 8": (299, 0.5), "kWh 8": (2209, 0.5), "share 8": (93.1, 0.06), "extra 8": (19000, 510),
    "bill 9": (415, 0.5), "kWh 9": (2339, 0.5), "share 9": (92.2, 0.06), "extra 9": (49000, 510),
    "bill 10": (403, 0.5), "kWh 10": (2061, 0.5), "share 10": (97.5, 0.06),
    "one month of life": (5000, 0.5), "June to September": (111000, 500), "saved": (90000, 1000),
}


def check():
    wrong = [k for k, (v, d) in PRINTED.items() if abs(lab()[k] - v) > d]
    with open(OUT, encoding="utf-8") as f:
        same = f.read() == text()
    print("extract", "is as the program makes it" if same else "DIFFERS from the program")
    print("numbers of the lab", "fit" if not wrong else "do not fit: " + ", ".join(wrong))
    return 0 if same and not wrong else 1


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(check())
    if "--write" in sys.argv:
        with open(OUT, "w", encoding="utf-8", newline="\n") as f:
            f.write(text())
    elif "--lab" in sys.argv:
        for name, value in lab().items():
            print(f"{name:24s} {value:10.2f}")
    else:
        print(text(), end="")
