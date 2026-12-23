"""The curve of blue copper sulfate on a heated balance, for the problem of Chapter 9 of A1 and for its answer. The masses come from the formulas, the
temperatures are invented."""

from _a1_09 import ANALYTE, STRUT, page

from chb.figlib import FULL
from chb.figlib import physics as ph

H = 2.75
DRY, ONE = 159.60, 18.015
MASS = [25.00 * (DRY + n * ONE) / (DRY + 5 * ONE) for n in (5, 3, 1, 0)]
assert [round(m, 2) for m in MASS] == [25.00, 21.39, 17.78, 15.98]
STEPS = ((55, 75), (100, 125), (200, 230))


def smooth(u):
    return u * u * (3 - 2 * u)


def mass(t):
    out = MASS[0]
    for (a, b), m, n in zip(STEPS, MASS, MASS[1:], strict=False):
        out -= (m - n) * smooth(min(1, max(0, (t - a) / (b - a))))
    return out


assert round(mass(90), 2) == 21.39 and MASS[2] < mass(110) < MASS[1]


def draw(c):
    """The axes and the curve. Gives the frame."""
    page(c, FULL, H)
    f = ph.Frame(c, (0, 300), (14, 26), box=(1.2, 1.1, 12.9, 6.1))
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(14, 16, 18, 20, 22, 24, 26), grid=True)
    c.text((1.3, 6.55), STRUT + "mass, mg", pos="right", color="mutedtext")
    c.text((7.0, 0.3), STRUT + "temperature, °C", color="mutedtext")
    f.curve(mass, 20, 300, color=ANALYTE, width=1.9)
    return f
