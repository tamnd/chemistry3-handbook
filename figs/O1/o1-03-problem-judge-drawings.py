"""O1, Chapter 3, fig:whe-problem-judge. Three drawings of the nitrate ion, and one with ten electrons round nitrogen."""

import numpy as np
from _o1_03 import page, words

from chb.figlib import FULL, figure

TOP, LEFT, LOW = 90, 210, 330
FOUR = [("A", {TOP}), ("B", {LEFT}), ("C", {TOP, LEFT}), ("D", {LOW})]     # the places with a double bond


def charge(double):
    plus = 5 - (3 + len(double)) if len(double) < 2 else 0        # nitrogen with four lines has a plus; with five none
    return plus - (3 - len(double))


assert [charge(d) for _, d in FOUR] == [-1] * 4 and [2 * (3 + len(d)) for _, d in FOUR] == [8, 8, 10, 8]


def ion(c, x, y, double, bond=1.05):
    n = np.array([x, y])
    c.text(n, "N", pos="center", gap=0)
    if len(double) == 1:
        c.text(n + (0.24, 0.24), "$+$", pos="center", gap=0, size="footnotesize")
    for t in (TOP, LEFT, LOW):
        u = np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
        v = np.array([-u[1], u[0]])
        o = n + bond * u
        c.text(o, "O", pos="center", gap=0)
        for s in ((-0.055, 0.055) if t in double else (0,)):
            c.segment(n + 0.2 * u + s * v, o - 0.21 * u + s * v, color="ink", width=1.0)
        turns = (60, -60) if t in double else (90, 0, -90)
        for a in turns:
            r = np.radians(t + a)
            w = np.array([np.cos(r), np.sin(r)])
            k = np.array([-w[1], w[0]])
            for s in (-0.06, 0.06):
                c.circle(o + 0.25 * w + s * k, 0.024, fill="ink", color=None)
        if t not in double:
            r = np.radians(t + (45 if t != LEFT else -45))
            c.text(o + 0.46 * np.array([np.cos(r), np.sin(r)]), "$-$", pos="center", gap=0, size="footnotesize")


@figure("o1-03-problem-judge-drawings", size=(FULL, 1.3), kind="structure",
        alt="Four drawings with a nitrogen atom in the middle and three oxygen atoms round it, each oxygen with its lone pairs. In A, B and D there is one double bond, "
            "at the top, at the lower left and at the lower right, with a plus on nitrogen and a minus on the two other oxygen atoms. C has two double bonds, no "
            "plus on nitrogen and one minus.")
def judge(c):
    page(c, FULL, 1.3)
    for k, (letter, double) in enumerate(FOUR):
        x = 1.9 + 3.2 * k
        words(c, x - 1.3, 2.9, letter)
        ion(c, x, 1.45, double)
