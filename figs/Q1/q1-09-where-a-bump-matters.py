"""Q1, Chapter 9, fig:nud-where. A bump and the clouds of the states 1, 2 and 3, with the share of each cloud on it."""

from _q1_09 import FULL, page, share, three

from chb.figlib import figure

H = 2.5
MID = [100 * share(n, n, 0.45, 0.55) for n in (1, 2, 3)]
assert [round(s, 1) for s in MID] == [19.8, 0.6, 18.6]


@figure("q1-09-where-a-bump-matters", size=(FULL, H), kind="graph",
        alt="Three boxes with the same narrow bump in the middle and the clouds of the states 1, 2 and 3 with one, two and three hills. States 1 and 3 have a hill on the bump, 19.8 and 18.6 percent of the cloud. State 2 has a node there, 0.6 percent.")
def where(c):
    page(c, FULL, H)
    three(c, 0.45, 0.55, MID)
