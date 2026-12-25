"""T1, Chapter 11, Section 3. What is still missing in each round, on a scale of factors of ten."""

import math

from _t1 import page, words
from _t1_05 import plot
from _t1_11 import ARGON, END, KEEP, REACT, RED

from chb.figlib import FULL, figure

H = 3.2
TEN = [math.log(0.1) / math.log(k) for k in KEEP]
assert round(TEN[0], 1) == 9.3 and round(TEN[1]) == 91


@figure("t1-11-equal-ratios", size=(FULL, H), kind="graph",
        alt="A graph with a scale of factors of ten, from 1000 down to 0.1 mol, over 120 rounds. The error of the reactants is a steep straight line from 351 mol. It falls to a tenth in 9 rounds. The error of the argon is a flat straight line from 39 mol. It falls to a tenth in 91 rounds. The two lines cross near round 10.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.2, 12.6, 6.8), (0, 120), (-1, 3), (0, 20, 40, 60, 80, 100, 120), (-1, 0, 1, 2, 3), "round", "still missing, mol", grid=True, ytick=lambda v: f"{10.0 ** v:g}")
    for e, k, colour in zip(END, KEEP, (REACT, ARGON)):
        n = min(120, (math.log10(e) + 1) / -math.log10(k))
        c.path([at(0, math.log10(e)), at(n, math.log10(e) + n * math.log10(k))], color=colour, width=2.2)
    # one tenth, for each line
    y = math.log10(35.1)
    a = (math.log10(END[0]) - y) / -math.log10(KEEP[0])
    c.path([at(0, y + 1), at(a, y + 1), at(a, y)], color=RED, width=1.1, dash="dashed")
    words(c, at(a, 0)[0] + 0.2, at(0, y + 0.75)[1], "a tenth in 9 rounds", pos="right", gap=0, colour=RED)
    y = math.log10(END[1])
    c.path([at(0, y), at(TEN[1], y), at(TEN[1], y - 1)], color=RED, width=1.1, dash="dashed")
    words(c, *at(TEN[1] - 2, y + 0.18), "a tenth in 91 rounds", pos="left", gap=0, colour=RED)
    words(c, *at(26.5, 0.1), "reactants", pos="right", gap=0, colour=REACT)
    words(c, *at(64, 0.55), "argon", pos="right", gap=0, colour=ARGON)
