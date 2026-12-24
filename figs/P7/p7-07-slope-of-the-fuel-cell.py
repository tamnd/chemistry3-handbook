"""P7, Chapter 7, fig:btv-slope-of-the-fuel-cell. Two ways to describe the ten lowest loads of the fuel cell."""

import math

from _p7 import STRUT, measured, page
from _p7_07 import line, loads, minor, names, steps

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TEN = loads()[:10]
K, HIGH = line([(math.log10(j), u) for j, u in TEN])
U1, B, OHM = 755.1, 81.7, 58.0                                            # mV, mV, milliohm cm^2: least squares, made again below


def ruler(x):
    return HIGH + K * x


def full(x):
    return U1 - B * x - OHM * 10**x


def fit():
    """The three numbers by least squares."""
    rows = [(1.0, -math.log10(j), -j, u) for j, u in TEN]
    m = [[sum(r[a] * r[b] for r in rows) for b in range(3)] + [sum(r[a] * r[3] for r in rows)] for a in range(3)]
    for a in range(3):
        for b in range(3):
            if a != b:
                q = m[b][a] / m[a][a]
                m[b] = [s - q * t for s, t in zip(m[b], m[a], strict=True)]
    return [m[a][3] / m[a][a] for a in range(3)]


assert round(-K) == 116 and round(max(abs(ruler(math.log10(j)) - u) for j, u in TEN)) == 12
assert max(abs(p - q) for p, q in zip(fit(), (U1, B, OHM), strict=True)) < 0.6
assert max(abs(full(math.log10(j)) - u) for j, u in TEN) < 3 and len(steps(TEN)) == 9


@figure("p7-07-slope-of-the-fuel-cell", size=(FULL, 3.0), kind="graph",
        alt="The voltage of a fuel cell from 700 to 900 millivolts against the current density on an axis with powers of ten from 0.02 to 1 ampere for "
            "each square centimetre. Ten filled dots fall to the right and form a bow. A dashed straight line misses them: the dots in the middle "
            "lie above it, the first and the last below. A solid curve that bends goes through all of them.")
def slope(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (-1.7, 0.1), (680, 900), box=(1.5, 1.3, 12.2, 6.4))
    minor(c, f, -1, 0)
    f.axes("", "", "", "", xticks=(math.log10(0.02), math.log10(0.05), -1, math.log10(0.2), math.log10(0.5), 0),
           xticklabels=("0.02", "0.05", "0.1", "0.2", "0.5", "1"), yticks=(700, 750, 800, 850, 900), over=0.15)
    names(c, f, "current density, A/cm²", "voltage of one cell, mV", down=0.85, up=0.2)
    f.curve(full, -1.7, 0.08, color="accent", width=1.6)
    f.curve(ruler, -1.7, 0.08, color="ink", width=1.2, dash="dashed")
    measured(c, [f(math.log10(j), u) for j, u in TEN])
    c.text(f(-0.88, 874), STRUT + "with a resistance: 82 mV", pos="right", color="accent", gap=0)
    c.text(f(-0.88, 857), STRUT + "for a factor of ten", pos="right", color="accent", gap=0)
    c.text(f(-1.62, 745), STRUT + "one straight line: 116 mV", pos="right", gap=0)
    c.text(f(-1.62, 728), STRUT + "for a factor of ten", pos="right", gap=0)
