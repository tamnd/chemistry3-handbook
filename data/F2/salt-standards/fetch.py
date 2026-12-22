"""Make the simulated data set salt-standards and check its numbers.

Nobody made these solutions. This program makes the masses, so the program is the source of the set. It uses the random numbers of Python (random.Random, https://docs.python.org/3/library/random.html) with a fixed seed.

usage:
  python3 -I fetch.py           print the readings
  python3 -I fetch.py --write   write extract/weighings.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers, without the network
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "weighings.csv")

SEED = 4
SALT = 58.44           # g/mol
WATER = 0.998204       # g/mL at 20 degrees
AIR, STEEL = 0.0012, 8.0
PIPETTE = 24.985       # mL, what the pipette of 25 mL delivers on the average
HAND = 0.006           # mL, the standard deviation of one delivery
# the density of the solution at 20 degrees from 0.90 to 1.05 mol/L, a line through values from Rogers and Pitzer (1982)
RHO_ONE, SLOPE = 1.03860, 0.0393
# flask: the mass of salt in the notebook in g, the share of it that reached the flask, the volume in mL, and the share of the mean strength in the first and in the second portion
FLASKS = {
    "A": (14.61, 1.0, 250.0, 1.0, 1.0),
    "B": (14.62, 1.0, 250.0, 1.0, 1.0),
    "C": (14.61, 1.0, 250.0, 0.94, 1.03),   # turned over only once
    "D": (14.16, 1.0, 250.0, 1.0, 1.0),     # two digits changed places
    "E": (14.61, 1.0, 250.53, 1.0, 1.0),    # 3 mm over a ring in a neck of 15 mm
    "F": (14.61, 0.99, 250.0, 1.0, 1.0),    # the beaker was not rinsed
}
HEAD = "flask,salt_in_the_notebook_g,first_portion_g,second_portion_g"


def density(c):
    return RHO_ONE + SLOPE * (c - 1)


def shown(rho, rng):
    """What the balance shows for one delivery of the pipette, in g."""
    v = PIPETTE + rng.gauss(0, HAND)
    return round(v * (rho - AIR) / (1 - AIR / STEEL), 3)


def readings(seed=SEED):
    rng = random.Random(seed)
    rows = [("water", None, shown(WATER, rng), shown(WATER, rng))]
    for name, (salt, arrived, volume, one, two) in FLASKS.items():
        c = salt * arrived / SALT / (volume / 1000)
        rows.append((name, salt, shown(density(c * one), rng), shown(density(c * two), rng)))
    return rows


def strength(mass, water):
    """The concentration from the mass of a portion and that of the same volume of water, as the lab computes it."""
    return 1.000 + (mass / water - 1.0405) / 0.0395


def text(rows):
    lines = ["# SIMULATED masses of 25 mL portions, made by fetch.py. Nobody weighed them.", HEAD]
    return "\n".join(lines + [f"{n},{'' if s is None else f'{s:.2f}'},{a:.3f},{b:.3f}" for n, s, a, b in rows]) + "\n"


def main(argv):
    rows = readings()
    if argv == ["--write"]:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text(rows))
        return 0
    if argv != ["--check"]:
        print(text(rows), end="")
        return 0
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text(rows):
            print("fault: extract/weighings.csv is not what the program makes")
            return 1
    water = (rows[0][2] + rows[0][3]) / 2
    found = {n: (strength(a, water), strength(b, water)) for n, _, a, b in rows[1:]}
    for n, (a, b) in found.items():
        print(f"{n}: {a:.3f} and {b:.3f}, mean {(a + b) / 2:.3f} mol/L")
    middle = {n: (a + b) / 2 for n, (a, b) in found.items()}
    gap = {n: abs(a - b) for n, (a, b) in found.items()}
    if not (max(gap, key=gap.get) == "C" and gap["C"] > 0.07 and max(v for n, v in gap.items() if n != "C") < 0.03
            and min(middle, key=middle.get) == "D" and 0.955 < middle["D"] < 0.982):
        print("fault: the masses do not show the two slips that the lab asks about")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
