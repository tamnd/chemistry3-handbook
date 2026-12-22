"""Make the simulated data set vinegar-titration and check its numbers.

Nobody measured these readings. This program makes them, so the program is the source of the set. It uses the random
numbers of Python (random.Random, https://docs.python.org/3/library/random.html) with a fixed seed.

usage:
  python3 -I fetch.py           print the readings
  python3 -I fetch.py --write   write extract/readings.csv
  python3 -I fetch.py --check   compare the extract with the program and check the numbers, without the network
"""

import os
import random
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "readings.csv")

SEED = 1           # the first seed from 0 with one titre 0.10 mL or more from the middle one and four within 0.05 mL
VINEGAR = 0.834    # mol/L in the bottle, chosen
BASE = 0.1000      # mol/L of the sodium hydroxide, taken as exact here
MEAN = 25.00 * VINEGAR * 10.00 / 100.0 / BASE     # mL, the titre with no error
PIPETTE = 0.03     # mL, the standard deviation of one filling of the 25 mL pipette
DROP = 0.05        # mL, one drop; the end comes somewhere in the last drop, so the error runs from -1/2 to +1/2 drop
READING = 0.02     # mL, the standard deviation of one reading of the burette
STARTS = {1: 0.10, 3: 0.05, 4: 0.40}              # mL; titrations 2 and 5 start where the one before them ended
HEAD = "titration,start_mL,end_mL"


def to_mark(v):
    """A reading to half of the smallest division, 0.05 mL."""
    return round(v * 20) / 20


def readings(seed=SEED):
    rng, rows, end = random.Random(seed), [], 0.0
    for n in range(1, 6):
        start = STARTS.get(n, end)
        titre = MEAN * (1 + rng.gauss(0, PIPETTE) / 25.00) + rng.uniform(-DROP / 2, DROP / 2)
        end = to_mark(start + titre + rng.gauss(0, READING) + rng.gauss(0, READING))
        rows.append((n, start, end))
    return rows


def text(rows):
    lines = ["# SIMULATED readings of a burette, made by fetch.py. Nobody measured them.", HEAD]
    return "\n".join(lines + [f"{n},{a:.2f},{b:.2f}" for n, a, b in rows]) + "\n"


def main(argv):
    rows = readings()
    if argv == ["--write"]:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text(rows))
    elif argv == ["--check"]:
        with open(OUT, encoding="utf-8") as f:
            if f.read() != text(rows):
                print("fault: extract/readings.csv is not what the program makes")
                return 1
        titres = [round(b - a, 2) for _, a, b in rows]
        mean = statistics.mean(titres)
        if abs(mean - MEAN) > 3 * 0.05 / 5 ** 0.5:
            print(f"fault: the mean is {mean:.3f} mL, and the program put in {MEAN:.3f} mL")
            return 1
        print(f"titres {titres}, mean {mean:.2f} mL, standard deviation {statistics.stdev(titres):.3f} mL")
    else:
        print(text(rows), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
