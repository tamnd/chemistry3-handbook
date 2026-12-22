"""Shared by the lab figures of P2, Chapter 2: the glasses of lab:sol-colour-meter and what a set of readings can tell.
Each glass has 100 mL. All readings are simulated."""

import random
import statistics

from _p2_02_light import FOUND, fit, read

ML = [0, 2, 4, 6, 8, 10, 12]                      # mL of the stock in 100 mL
CAMERA, SYRINGE = 0.007, 0.1                     # spread of an absorbance; spread of a volume of stock in mL
SETS = 2000


def one_set(rnd, syringe):
    xs = [v + (rnd.gauss(0, syringe) if v else 0) for v in ML]
    slope, cut, *_ = fit(ML, [read(x / 100) + rnd.gauss(0, CAMERA) for x in xs])
    return (read((7 + rnd.gauss(0, syringe)) / 100) + rnd.gauss(0, CAMERA) - cut) / slope


def sets(syringe):
    rnd = random.Random(20)
    return [one_set(rnd, syringe) for _ in range(SETS)]


FINE, COARSE = sets(0), sets(SYRINGE)
S_FINE, S_COARSE = statistics.stdev(FINE), statistics.stdev(COARSE)

if __name__ == "__main__":
    print(statistics.mean(FINE), S_FINE, statistics.mean(COARSE), S_COARSE, FOUND)
    print(sum(abs(v - 7) < 0.2 for v in FINE) / SETS, sum(abs(v - 7) < 0.4 for v in COARSE) / SETS)
