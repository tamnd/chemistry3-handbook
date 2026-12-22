"""Shared by the figures of F1, Chapter 11, Sections 11.2 to 11.5: the spread of a count, the flashes, and the cell."""

import csv
import math
from pathlib import Path

from _f1_11 import BR81, IONS, NA, binomial


# ------------------------------------------------------------------------------- mean and spread (Section 11.2)
def poisson(mean, top):
    """The chances of 0, 1, ... top cases when the mean is `mean`, each from the one before it, as in the derivation."""
    out = [math.exp(-mean)]
    for k in range(1, top + 1):
        out.append(out[-1] * mean / k)
    return out


def spread(chances):
    """(mean, standard deviation) of a list of chances for 0, 1, 2 and so on."""
    total = sum(chances)
    mean = sum(k * x for k, x in enumerate(chances)) / total
    return mean, math.sqrt(sum((k - mean) ** 2 * x for k, x in enumerate(chances)) / total)


COINS20, COINS100 = binomial(20, 0.5), binomial(100, 0.5)
assert all(math.isclose(spread(binomial(n, p))[1], math.sqrt(n * p * (1 - p))) for n, p in ((1, 0.3), (2, 0.5), (20, 0.5), (100, 0.5), (400, BR81)))
assert f"{100 * COINS20[10]:.1f} {100 * sum(COINS20[8:13]):.1f} {100 * (sum(COINS20[:6]) + sum(COINS20[15:])):.1f}" == "17.6 73.7 4.1"
assert f"{100 * COINS100[50]:.1f} {100 * sum(COINS100[45:56]):.0f} {100 * sum(COINS100[40:61]):.1f}" == "8.0 73 96.5"
assert round((1 - COINS100[50]) ** 10, 2) == 0.44 and round(math.sqrt(5), 2) == 2.24

# Rutherford and Geiger 1910, data/F1/rutherford-geiger-1910
_DATA = Path(__file__).resolve().parents[2] / "data" / "F1" / "rutherford-geiger-1910" / "extract"
with open(_DATA / "intervals.csv", encoding="utf-8") as _f:
    INTERVALS = [int(row["sum"]) for row in csv.DictReader(_f)]
with open(_DATA / "five-minutes.csv", encoding="utf-8") as _f:
    MINUTES = [[int(row[f"interval_{i}"]) for i in range(1, 9)] for row in csv.DictReader(_f)]
FLASHES = 10097 / 2608
assert sum(INTERVALS) == 2608 and sum(k * x for k, x in enumerate(INTERVALS)) == 10097 and f"{FLASHES:.2f}" == "3.87"
assert f"{spread(INTERVALS)[1]:.2f} {math.sqrt(FLASHES):.2f}" == "1.92 1.97"
assert [f"{x:.3f}" for x in poisson(FLASHES, 5)] == ["0.021", "0.081", "0.156", "0.201", "0.195", "0.151"]
assert round(2608 * poisson(FLASHES, 0)[0]) == 54 and round(1 / poisson(FLASHES, 0)[0]) == 48
assert [sum(m) for m in MINUTES] == [25, 30, 24, 29, 42]             # the paper prints 31 for the fourth minute

# the cell of the opening
SIGMA = math.sqrt(IONS)
CELL = poisson(IONS, 120)
assert round(SIGMA, 1) == 5.3 and round(100 * SIGMA / IONS) == 19 and round(sum(CELL[20:41]), 2) == 0.94 and round(sum(CELL[23:35]), 2) == 0.74
LARGE = 4.4e-15 * 10 ** -7.5 * NA
assert round(LARGE) == 84 and round(100 / math.sqrt(LARGE)) == 11 and round(math.sqrt(LARGE), 1) == 9.2


def ph(count, litres):
    """The pH of a volume with this many free ions."""
    return -math.log10(count / (NA * litres))


assert f"{ph(IONS - SIGMA, 1.5e-15):.2f} {ph(IONS + SIGMA, 1.5e-15):.2f}" == "7.59 7.43"
assert round(0.010 * 1.5e-15 * NA, -6) == 9e6 and round(9.03e6 / IONS, -4) == 320000


def draw(rng, mean):
    """One simulated count with the mean `mean`: flashes that come at random moments, until the time is over."""
    count, t = 0, rng.expovariate(mean)
    while t < 1:
        count, t = count + 1, t + rng.expovariate(mean)
    return count


def bars(c, values, colors, first=0, width=0.76):
    """Bars that stand on the axis at first, first + 1 and so on. `colors` is one colour, or a function of the place."""
    for i, x in enumerate(values):
        k = first + i
        if x > 0:
            c.polygon([(k - width / 2, 0), (k + width / 2, 0), (k + width / 2, x), (k - width / 2, x)],
                      fill=colors(k) if callable(colors) else colors, color="none", width=0)


def rod(c, x, y, scale, color, fill, width=1.2):
    """The bacterium, 2.66 um by 0.9 um, with its lower left corner at (x, y)."""
    c.rounded_rect(x, y, x + 2.66 * scale, y + 0.9 * scale, 0.45 * scale, fill=fill, color=color, width=width)


def in_rod(rng, count, rim=0.07, apart=0.1):
    """`count` places in the rod, in um from its lower left corner, chosen by chance and a little apart from each other."""
    spots = []
    while len(spots) < count:
        x, y = rng.uniform(0, 2.66), rng.uniform(0, 0.9)
        if math.hypot(x - min(max(x, 0.45), 2.21), y - 0.45) < 0.45 - rim and all(math.dist((x, y), q) > apart for q in spots):
            spots.append((x, y))
    return spots
