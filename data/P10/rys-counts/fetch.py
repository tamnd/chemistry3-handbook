"""Makes the three invented series of Chapter 5 of P10: python3 data/P10/rys-counts/fetch.py

Nobody counted anything. A true rate is computed from the law of the square and the law of attenuation, and chance is added with a fixed seed: each count is drawn from the bell
with the square root of the true count as its width, and rounded. The coefficients are single values of the National Institute of Standards and Technology.
"""

import csv
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
LEAD = 0.1102 * 11.35  # for each centimetre, at 661.7 keV
WATER = 0.0960  # for each centimetre, at 511 keV
BACKGROUND, MINUTES = 25.0, 5  # counts per minute; minutes for each point


def count(rnd, mean):
    return round(rnd.gauss(mean, math.sqrt(mean)))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name), "w", newline="", encoding="utf-8") as f:
        f.write("# INVENTED counts, computed in fetch.py from two laws and chance. Nobody measured them.\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def main():
    rnd = random.Random(20261228)
    empty = count(rnd, 60 * BACKGROUND)
    far = [(d, count(rnd, MINUTES * (BACKGROUND + 2000 * (10 / d) ** 2))) for d in (10, 14, 20, 28, 40)]
    lead = [(x, count(rnd, MINUTES * (BACKGROUND + 500 * math.exp(-LEAD * x / 10)))) for x in (0, 4, 8, 12, 16, 20)]
    water = [(x, count(rnd, 4000 * math.exp(-WATER * x))) for x in (0, 3, 6, 9, 12, 15)]
    write("background.csv", ["minutes", "counts"], [(60, empty)])
    write("distance.csv", ["distance_cm", "counts_in_5_min"], far)
    write("lead.csv", ["lead_mm", "counts_in_5_min"], lead)
    write("water.csv", ["water_cm", "net_counts"], water)


if __name__ == "__main__":
    main()
