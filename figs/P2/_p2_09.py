"""Shared by the figures of P2, Chapter 9: the balance of the charges for any mixture, and the numbers of the text."""

import math

from _p2_08 import ACID, BASE, CABBAGE, JUICE, KA, KW, PROTON, juice, places

from chb.figlib import tint

__all__ = ["ACID", "BASE", "CABBAGE", "HA", "KA", "KW", "PROTON", "beta", "ethanoate", "juice", "juice_colour", "partner",
           "places", "ph_of"]

HA = "#C9CED6"           # the grey ball of a weak acid
CITRIC = tuple(10 ** -k for k in (2.96, 4.38, 5.68))   # iupac2026
LACTIC = 10 ** -3.83     # iupac2026, at 31 °C


def ph_of(charge, acids, kw=KW):
    """The pH of a mixture. `charge` is the strong base less the strong acid (mol/L), and `acids` is a list of pairs: the
    concentration of a weak acid with all its forms, and its acid constants, the first proton first."""
    def left(x):
        h = 10 ** -x
        s = h + charge - kw / h
        for c, ks in acids:
            t = [1.0]
            for k in ks:
                t.append(t[-1] * k / h)
            s -= c * sum(i * a for i, a in enumerate(t)) / sum(t)
        return s
    lo, hi = -2.0, 16.0                                # left() falls when the pH goes up
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if left(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def ethanoate(acid, base, extra=0.0, volume=100.0):
    """The pH of `acid` and `base` (mmol of ethanoic acid and of ethanoate) with `extra` mmol of strong base (or, below
    0, of strong acid) in `volume` mL."""
    return ph_of((base + extra) / volume, [((acid + base) / volume, (KA,))])


def beta(c, ph, ka=KA):
    """The buffer capacity in mol/L for one step of pH."""
    h = 10 ** -ph
    return math.log(10) * (c * ka * h / (ka + h) ** 2 + h + KW / h)


def juice_colour(ph):
    """The colour of the cabbage juice at a pH, after wu2022; the borders are ours."""
    for lo, hi, name in JUICE:
        if lo <= ph < hi:
            return CABBAGE[name]
    return CABBAGE["red" if ph < 2 else "yellow"]


def partner(c, at, kind, r=0.3, new=False):
    """A particle of a buffer: "HA" with its proton as a small ball, or "A-" with its minus sign. `new` marks the one
    that has just changed."""
    x, y = at
    if kind == "HA":
        c.circle((x + 0.92 * r, y + 0.42 * r), 0.52 * r, n=30, fill=tint(PROTON, 0.25), color="ink", width=0.7)
    c.circle((x, y), r, n=40, fill=HA if kind == "HA" else tint(BASE, 0.45), color=PROTON if new else "ink",
             width=1.6 if new else 0.7)
    if kind == "A-":
        c.segment((x - 0.45 * r, y), (x + 0.45 * r, y), width=1.2)


assert [round(ethanoate(10, 10, e, v), 2) for e, v in ((0, 100), (-1, 101), (1, 101))] == [4.76, 4.67, 4.85]
assert [round(ethanoate(10, 0, e, v), 2) for e, v in ((0, 100), (-1, 101), (1, 101))] == [2.88, 2.00, 3.81]
assert [round(ethanoate(0, 10, e, v), 2) for e, v in ((0, 100), (-1, 101), (1, 101))] == [8.88, 5.71, 12.00]
assert [round(ph_of(e / 101, []), 2) for e in (-1, 1)] == [2.00, 12.00]
assert round(ph_of(0, [(0.0174, (LACTIC,))]), 1) == 2.8
