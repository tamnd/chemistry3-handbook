"""Shared by the figures of F1, Chapter 2: the colours of the chapter, the ruler of powers of ten, and the numbers of the text.

Each number that the text gives is computed here again and checked with an `assert`.
"""

import math

# The colours of the chapter. All have 4:1 or more on white.
BLUE = "#4C7391"         # a ruler that counts amounts, and the first of two things
GREEN = "#0F6868"        # a ruler that counts factors, and a logarithm
RED = "#B3471B"          # the thing to look at, or a step
VIOLET = "#5B3E8C"       # the third thing
BROWN = "#8A5A12"        # sugar

N_A = 6.02214076e23      # 1/mol
lg = math.log10


def power(k):
    """The label of a power of ten."""
    return f"10^{{{k}}}"


def comma(n):
    """A whole number with commas, for a label in math."""
    return f"{n:,}".replace(",", "{,}")


def ruler(c, x0, y, unit, lo, hi, color="ink", minor=True, every=1, names=None, side="below", length=5.0):
    """A ruler of powers of ten from 10^lo to 10^hi at the height y. Returns the function from a number to its place."""
    c.segment((x0, y), (x0 + unit * (hi - lo), y), color=color, width=1.0)
    for k in range(lo, hi + 1):
        c.tick((x0 + unit * (k - lo), y), (0, 1), length=length, color=color, width=0.9)
        if (k - lo) % every == 0:
            c.label((x0 + unit * (k - lo), y), names[k - lo] if names else power(k), pos=side, size="footnotesize", gap=5,
                    tick=True)
        if minor and k < hi:
            for m in range(2, 10):
                c.tick((x0 + unit * (k - lo + lg(m)), y), (0, 1), length=length * 0.55, color=color, width=0.5)
    return lambda x: x0 + unit * (lg(x) - lo)


def arc(c, a, b, y, height, color=RED, width=1.0, arrow="->"):
    """A jump from a to b above the line y."""
    pts = [((a + b) / 2 - (b - a) / 2 * math.cos(math.pi * i / 24), y + height * math.sin(math.pi * i / 24)) for i in range(25)]
    c.path(pts, color=color, width=width, arrow=arrow)


# ------------------------------------------------------------------------------- the ruler to the Moon (nasamoon2026)
MOON = 385000                                          # km
PLACE = {ph: 10.0 ** (14 - ph) for ph in range(1, 15)}  # mm from the zero, 1 mm for 1e-14 mol/L
assert PLACE[14] == 1 and PLACE[13] == 10 and PLACE[11] == 1000 and PLACE[8] == 1e6 and PLACE[5] == 1e9
assert PLACE[4] / 1e6 == 1e4 and round(40000 / 1e4) == 4                         # km, a quarter of the way round
assert PLACE[3] / 1e6 < MOON < PLACE[2] / 1e6 and round(PLACE[1] / 1e6 / MOON) == 26


# ------------------------------------------------------------------------------- the row of glasses
DROP = 5.0e-5                                          # L
IN_DROP = 1.0 * DROP * N_A                             # sugar molecules in a drop of the first glass, 1 mol/L
SUGAR = 12 * 12.011 + 22 * 1.008 + 11 * 15.999         # g/mol, sucrose
assert round(SUGAR) == 342 and f"{IN_DROP:.1e}" == "3.0e+19"
assert round(IN_DROP / 1e19) == 3 and round(IN_DROP / 1e20, 1) == 0.3


# ------------------------------------------------------------------------------- the two ends of the scale of concentrations
WATER = 997.05 / 18.015                                # mol/L, water at 25 °C
ONE_LITRE, ONE_DROP = 1 / N_A, 1 / N_A / DROP          # mol/L, one molecule in a litre and in a drop
CUBE = 3.0 / SUGAR / 2.5e6                             # mol/L, a sugar cube of 3 g in a pool of 2,500,000 L
SALT = 9.0 / 58.44                                     # mol/L, 9 g of table salt in a litre
assert round(WATER) == 55 and f"{ONE_LITRE:.1e}" == "1.7e-24" and f"{ONE_DROP:.1e}" == "3.3e-20"
assert round(lg(WATER / ONE_DROP)) == 21 and f"{CUBE:.1e}" == "3.5e-09" and round(SALT, 2) == 0.15


# ------------------------------------------------------------------------------- the places inside one step
PLACES = [lg(k) for k in range(1, 11)]
assert [round(p, 2) for p in PLACES] == [0, 0.30, 0.48, 0.60, 0.70, 0.78, 0.85, 0.90, 0.95, 1]
assert round(math.sqrt(10), 2) == 3.16 and round(3.16 ** 2, 2) == 9.99 and 2 ** 10 == 1024
assert round(lg(0.0038), 2) == -2.42


# ------------------------------------------------------------------------------- doublings
ROUNDS = 9 / lg(2)
assert round(ROUNDS, 1) == 29.9 and round(9 / 0.301, 1) == 29.9 and 2 ** 29 < 1e9 < 2 ** 30
assert round(lg(6.02214076e23), 2) == 23.78 and f"{10 ** -3.30:.1e}" == "5.0e-04" and round(lg(200), 2) == 2.30


# ------------------------------------------------------------------------------- the logarithm of a quantity
EDGE = 55e-9                                           # m, a cube with one hydrogen ion at pH 5
assert round(1e-5 * N_A * 1e3 * EDGE ** 3) == 1 and round(1e-3 * N_A * 1e3 * EDGE ** 3) == 100
assert WATER * N_A * 1e3 * EDGE ** 3 > 5e6
MIX = (1e-3 + 1e-5) / 2                                # mol/L, equal volumes of pH 3 and pH 5
assert round(-lg(MIX), 2) == 3.30 and round((1e-3 + 10 * 1e-5) / 11, 12) == 1e-4
for step, percent in ((0.01, 2.33), (0.02, 4.71), (0.04, 9.65), (0.10, 25.89), (0.30, 99.53)):
    assert round(100 * (10 ** step - 1), 2) == percent
assert [f"{10 ** -p:.1e}" for p in (4.26, 4.28, 4.24)] == ["5.5e-05", "5.2e-05", "5.8e-05"]
TEN_STEP = 8.314462618 * 298.15 * math.log(10) / 1000  # kJ/mol, one factor of ten in K at 25 °C
assert round(TEN_STEP, 3) == 5.708 and round(20 / TEN_STEP, 3) == 3.504 and round(40 / TEN_STEP, 3) == 7.008
assert f"{10 ** 3.504:.1e}" == "3.2e+03" and f"{10 ** 7.008:.1e}" == "1.0e+07" and f"{10 ** (1 / TEN_STEP):.2f}" == "1.50"


# ------------------------------------------------------------------------------- the number e
RADON = 3.8232                                         # d, the half-life of radon-222 (lnhb)
K_RADON = math.log(2) / RADON
assert round(K_RADON, 4) == 0.1813 and round(K_RADON / math.log(10), 4) == 0.0787
assert [round(1000 * (1 - K_RADON / n) ** n, 1) for n in (1, 2, 4, 24, 1000)] == [818.7, 826.9, 830.7, 833.6, 834.2]
assert round(math.exp(-K_RADON), 4) == 0.8342 and round(math.exp(-10 * K_RADON), 3) == 0.163
assert round(3 / lg(2), 2) == 9.97 and round(3 / lg(2) * RADON, 1) == 38.1
assert [round((1 + 1 / n) ** n, 4) for n in (1, 2, 12, 365)] == [2, 2.25, 2.6130, 2.7146]
assert round((1 + 1e-6) ** 1e6, 5) == 2.71828 and round(math.log(10), 6) == 2.302585
