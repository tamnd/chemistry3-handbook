"""O1, Chapter 6, fig:mir-pocket. The two hands of ibuprofen on a pocket with three places, seen from above."""

import itertools
import math

import numpy as np
from _o1_06 import CENTRE, GREY, ONE, OTHER, cross, grey, hand_of, hook, named, page, polar, tint, words

from chb.figlib import FULL, figure

W = 0.95 * FULL
GROUPS = ("COOH", "ring", "CH3", "H")                    # in the order of their ranks
INK = {"COOH": "#BE123C", "ring": "#1D4ED8", "CH3": "#15803D", "H": "#64748B"}
UPSIDE = [np.array([0, 0, 1.0])] + [np.array([*polar(90 - 120 * k), -0.33]) for k in range(3)]   # up, and three places with the clock


def letter(up, places):
    """R or S for the group that points to the eye and the three groups on the places, with the clock from the top."""
    at = dict(zip((up, *places), UPSIDE, strict=True))
    a, b, d, h = (at[g] for g in GROUPS)
    return "R" if np.dot(np.cross(a, b), d) * 1.0 < 0 else "S"


def right_places(places):
    return sum(p == g for p, g in zip(places, GROUPS[:3], strict=True))


def best(hand):
    return max(right_places(p[1:]) for p in itertools.permutations(GROUPS) if letter(p[0], p[1:]) == hand)


assert letter("H", ("COOH", "ring", "CH3")) == "S" and best("S") == 3 and best("R") == 2
CASES = [("S", "H", ("COOH", "ring", "CH3")), ("R", "H", ("COOH", "CH3", "ring")), ("R", "CH3", ("COOH", "ring", "H"))]


def shape(c, x, y, group, r, **kw):
    """Each group has its own form: a round one, a six-sided one, a four-sided one, a small round one."""
    if group in ("COOH", "H"):
        c.circle((x, y), r if group == "COOH" else 0.72 * r, n=50, **kw)
        return
    n, a0 = (6, 90) if group == "ring" else (4, 45)
    c.path([tuple(np.array([x, y]) + polar(a0 + 360 * k / n, r * (1.08 if n == 6 else 1.18))) for k in range(n)], closed=True, **kw)


@figure("o1-06-two-hands-one-pocket", size=(W, 2.35), aspect="auto", kind="drawing",
        alt="Three views from above on a pocket with three places for the acid group, the ring and the methyl group. The S hand has all three groups on "
            "their places. The R hand with its hydrogen atom up has one of them right. The R hand with its methyl group up has two right and a "
            "hydrogen atom on the third place.")
def pocket(c):
    page(c, W, 2.35)
    for k, (hand, up, places) in enumerate(CASES):
        assert letter(up, places) == hand
        x, y, n = 2.15 + 4.25 * k, 3.05, right_places(places)
        c.circle((x, y), 1.95, n=90, fill=tint("#A78B6A", 0.72), color=GREY, width=0.8)
        for j, (group, target) in enumerate(zip(places, GROUPS, strict=False)):
            p = np.array([x, y]) + polar(90 - 120 * j, 1.18)
            shape(c, *p, target, 0.62, fill="white", color=INK[target], width=1.6)
            c.segment((x, y), tuple(p), color="ink", width=2.2)
        for j, group in enumerate(places):
            p = np.array([x, y]) + polar(90 - 120 * j, 1.18)
            shape(c, *p, group, 0.44, fill=tint(INK[group], 0.55), color=INK[group], width=1.0)
            words(c, *p, {"CH3": "$\\mathrm{CH_3}$", "COOH": "\\small COOH", "ring": "\\small ring"}.get(group, group))
        shape(c, x, y, up, 0.36, fill="white", color=INK[up], width=1.4)
        words(c, x, y, "$\\mathrm{CH_3}$" if up == "CH3" else up)
        words(c, x, 5.45, named(hand) + (", H up" if up == "H" else r", $\mathrm{CH_3}$ up"), ONE if hand == "S" else OTHER)
        words(c, x + 0.15, 0.5, f"{n} of 3 right")
        (hook if n == 3 else cross)(c, x - 1.35, 0.5, 0.16)
