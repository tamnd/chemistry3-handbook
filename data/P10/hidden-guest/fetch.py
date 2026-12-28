#!/usr/bin/env python3
"""Nine cards of an invented mixture that is divided four times, for the lab "Who has the activity?" of volume P10.

usage:
  python3 -I fetch.py --check   check the two sums of each division and that the cards fit in one way only, without the network
  python3 -I fetch.py DIR       the same; there is no source outside this folder
"""

import csv
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
METAL = 10  # activity of one gram of the pure known metal, in units of the invented instrument
KNOWN = 100  # grams of the known metal in the start


def main():
    with open(os.path.join(HERE, "extract", "cards.csv"), newline="", encoding="utf-8") as f:
        cards = {r["card"]: (r["parent"], float(r["mass_g"]), float(r["activity"])) for r in csv.DictReader(f)}
    bad = 0
    for name in cards:
        parts = [c for c in cards if cards[c][0] == name]
        if not parts:
            continue
        mass, activity = (cards[name][k] - sum(cards[p][k] for p in parts) for k in (1, 2))
        print(f"{name} gives {' and '.join(parts)}: missing {mass:g} g and {activity:g} units")
        fits = [p for p in itertools.combinations([c for c in cards if c not in ("start", name)], 2)
                if 0 <= cards[name][1] - sum(cards[c][1] for c in p) <= 0.05 * cards[name][1] and 0 <= cards[name][2] - sum(cards[c][2] for c in p) <= 0.15 * cards[name][2]]
        if fits != [tuple(sorted(parts))]:
            print("fault: the cards fit in more than one way: ", fits)
            bad = 1
    for name, (_, mass, activity) in cards.items():
        print(f"{name}: {activity / mass:.3g} for one gram" + (", more than the pure metal" if activity / mass > METAL else ""))
    print(f"the known metal explains {KNOWN * METAL} of {cards['start'][2]:g} units of the start")
    return bad


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main())
