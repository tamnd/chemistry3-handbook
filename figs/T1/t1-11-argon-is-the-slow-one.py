"""T1, Chapter 11, Section 2. Reactants and argon in the recycle as shares of their last values, over 200 rounds."""

from _t1 import page, words
from _t1_05 import plot
from _t1_11 import ARGON, END, REACT, rounds

from chb.figlib import FULL, figure

H = 3.0
ALL = rounds(200)
SHARE = [tuple(100 * v / e for v, e in zip(s, END)) for s in ALL]
assert [round(100 - v) for v in SHARE[20]] == [1, 60] and round(SHARE[200][1], 1) == 99.4


@figure("t1-11-argon-is-the-slow-one", size=(FULL, H), kind="graph",
        alt="Two curves over 200 rounds, each as percent of its last value. The reactants shoot up and are at 99 percent after 20 rounds. The argon is at 40 percent after 20 rounds, at 72 percent after 50, at 92 percent after 100 and at 99 percent after 200.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.2, 12.9, 6.3), (0, 200), (0, 100), (0, 20, 50, 100, 150, 200), (0, 25, 50, 75, 100), "round", "percent of the last value", grid=True)
    for j, colour in ((0, REACT), (1, ARGON)):
        c.path([at(k, s[j]) for k, s in enumerate(SHARE)], color=colour, width=2.2)
        c.circle(at(20, SHARE[20][j]), 0.09, color=colour, fill="white", width=1.2)
    c.path([at(20, 0), at(20, SHARE[20][0])], color="muted", width=0.9, dash="dashed")
    words(c, *at(33, 90), "reactants, 99", pos="right", gap=0, colour=REACT)
    words(c, *at(25, 37), "argon, 40", pos="right", gap=0, colour=ARGON)
    words(c, *at(118, 80), "it is still on its way", pos="right", gap=0, colour=ARGON)
