"""Q1, Chapter 9, fig:nud-check-bump. For a check: a bump between 0.2 and 0.3 of the box and three clouds."""

from _q1_09 import FULL, page, share, three

from chb.figlib import figure

H = 2.5
assert [round(100 * share(n, n, 0.2, 0.3), 1) for n in (1, 2, 3)] == [10.0, 19.4, 10.0]


@figure("q1-09-check-bump", size=(FULL, H), kind="graph",
        alt="Three boxes with the same narrow bump between 0.2 and 0.3 of the length, and the clouds of the states 1, 2 and 3 with one, two and three hills. The bump stands on the left slope of state 1, on the left hill of state 2 and on a slope of state 3.")
def bump(c):
    page(c, FULL, H)
    three(c, 0.2, 0.3)
