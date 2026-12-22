"""Shared by the figures of F1, Section 6.3: the three ways of one mole of gas from 10 L to 20 L, and their works.

A state is a pair (T in K, V in L). Each part of a way has the colour of the quantity that is held on it, as in _f1_06.
"""

import math

from _f1_06 import HOLD_P, HOLD_T, HOLD_V, R, p

TB = 298.15                                        # K, the bath
START, END = (TB, 10.0), (TB, 20.0)
HOT, COLD = (2 * TB, 20.0), (TB / 2, 10.0)         # the corner of way B and that of way C
P1, P2 = p(*START), p(*END)                        # bar
J = 100.0                                          # joules in one litre times one bar

WAYS = {"A": ((START, END, HOLD_T),),
        "B": ((START, HOT, HOLD_P), (HOT, END, HOLD_V)),
        "C": ((START, COLD, HOLD_V), (COLD, END, HOLD_P))}


def steps(a, b, n=400):
    """n + 1 states from a to b on a straight line of the map of T and V. All the parts of the ways are such lines."""
    return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]


def work(way):
    """The work in joules that the gas gives on a way: the sum of p dV, in small steps."""
    total = 0.0
    for a, b, _ in WAYS[way]:
        s = steps(a, b)
        total += sum((p(*q) + p(*r)) / 2 * (r[1] - q[1]) for q, r in zip(s, s[1:], strict=False)) * J
    return total


WORK = {k: work(k) for k in WAYS}
assert (round(P1, 3), round(P2, 4)) == (2.479, 1.2395)
assert {k: round(w) for k, w in WORK.items()} == {"A": 1718, "B": 2479, "C": 1239}
assert math.isclose(WORK["A"], R * TB * math.log(2) * J, rel_tol=1e-5)
assert math.isclose(p(*HOT), P1) and math.isclose(p(*COLD), P2)
assert round(WORK["B"] - WORK["A"]) == 761
assert (round(HOT[0]), round(COLD[0])) == (596, 149)
