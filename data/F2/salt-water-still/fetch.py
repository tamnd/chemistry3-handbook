#!/usr/bin/env python3
"""Make the simulated data set salt-water-still and check its numbers.

Nobody boiled this flask. This program makes the two temperatures, so the program is the source of the set. It uses the random numbers of Python (random.Random, https://docs.python.org/3/library/random.html) with a fixed seed.

usage:
  python3 -I fetch.py           print the readings
  python3 -I fetch.py --write   write extract/temperatures.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers, without the network
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "temperatures.csv")

SEED = 1
SALT, WATER = 10.0, 190.0      # g in the flask at the start
MOLAR_MASS = 58.44             # g/mol, sodium chloride
KB = 0.513                     # K kg/mol, how much one mole of particles in 1 kg of water lifts the boiling point
PULL = 0.95                    # less than 1, because the ions pull at each other
READING = 0.05                 # K, the standard deviation of one reading
HEAD = "collected_g,liquid_C,arm_C"


def boils(collected):
    """The boiling point in degrees Celsius of what is left in the flask, at a pressure at which water boils at 100.0."""
    strength = SALT / MOLAR_MASS / ((WATER - collected) / 1000)
    return 100 + KB * 2 * PULL * strength


def readings(seed=SEED):
    rng = random.Random(seed)
    return [(m, boils(m) + rng.gauss(0, READING), 100 + rng.gauss(0, READING)) for m in range(0, 141, 20)]


def text(rows):
    lines = ["# SIMULATED temperatures of a distillation, made by fetch.py. Nobody measured them.", HEAD]
    return "\n".join(lines + [f"{m},{a:.1f},{b:.1f}" for m, a, b in rows]) + "\n"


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
            print("fault: extract/temperatures.csv is not what the program makes")
            return 1
    liquid = [round(a, 1) for _, a, _ in rows]
    if liquid != sorted(liquid) or liquid[-1] - liquid[0] < 2 or max(abs(b - 100) for _, _, b in rows) > 0.15:
        print("fault: the liquid does not climb, or the arm does not stand still")
        return 1
    print(f"{len(rows)} readings; the liquid goes from {liquid[0]} to {liquid[-1]} degrees")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
