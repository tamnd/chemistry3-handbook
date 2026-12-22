"""P1, Chapter 2, fig:mol-scale-of-a-breath. The molecules of one old breath, found again in forty breaths of today."""

import random

from _p1_02 import EURO1, NA, VM

from chb.figlib import FULL, figure

BREATH = 0.50 / VM                                # mol
AIR = 5.1e18 / 0.02897                            # mol, the mass of the atmosphere (NASA) over the molar mass of air
MEAN = BREATH * NA / (AIR / BREATH)
assert f"{BREATH * NA:.1e}" == "1.2e+22" and f"{AIR:.1e}" == "1.8e+20" and f"{AIR / BREATH:.1e}" == "8.7e+21"
assert f"{MEAN:.1f}" == "1.4" and f"{0.7808 * MEAN:.1f}" == "1.1"
COLS, ROWS, STEP, SIDE = 10, 4, 1.25, 1.05


def poisson(rng, mean):
    """Knuth's way: multiply random numbers until the product is below exp(-mean)."""
    n, product = 0, rng.random()
    while product > 2.718281828459045 ** -mean:
        n, product = n + 1, product * rng.random()
    return n


RNG = random.Random(98)                          # a picture with the mean of the text: 56 dots, and 10 squares without
COUNTS = [poisson(RNG, MEAN) for _ in range(COLS * ROWS)]
assert (sum(COUNTS), COUNTS.count(0)) == (56, 10)


@figure("p1-02-scale-of-a-breath", size=(FULL, 2.1), kind="particles",
        alt=f"Forty squares, one for each breath of today. Together they have {sum(COUNTS)} dots, the molecules of one "
            f"old breath. {COUNTS.count(0)} squares have no dot, and most of the others have one, two or three.")
def breaths(c):
    places = random.Random(9)
    for k, n in enumerate(COUNTS):
        x, y = STEP * (k % COLS), -STEP * (k // COLS)
        c.polygon([(x, y), (x + SIDE, y), (x + SIDE, y + SIDE), (x, y + SIDE)], fill="white", width=0.7)
        put = []
        while len(put) < n:
            p = (x + places.uniform(0.18, SIDE - 0.18), y + places.uniform(0.18, SIDE - 0.18))
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.07 for q in put):
                put.append(p)
                c.circle(p, 0.09, fill=EURO1, color="ink", width=0.5)
