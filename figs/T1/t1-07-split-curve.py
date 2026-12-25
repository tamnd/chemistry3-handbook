"""T1, Chapter 7, Section 4. The left side of the equation of Rachford and Rice for the feed of the chapter."""

from _t1 import page, words
from _t1_07 import GREY, LIQ, VAP, A, B, left_side, plot, ring, solve
from _t1_08 import dot

from chb.figlib import FULL, figure

H = 3.0
Z = (0.5, 0.5)
K = (A[20] / 4.2, B[20] / 4.2)
ROOT = solve(Z, K)
assert round(ROOT, 3) == 0.486
assert [round(left_side(Z, K, b), 3) for b in (0, 0.25, 0.45, 0.6, 0.75, 1)] == [0.243, 0.108, 0.016, -0.051, -0.122, -0.261]


@figure("t1-07-split-curve", size=(FULL, H), kind="graph",
        alt="The left side of the equation against the guess for the share of vapour, from 0 to 1. The curve falls all the way, from 0.24 on the left to minus 0.26 on the right, and crosses zero at 0.486. To the left of the crossing stands: too little vapour. To the right: too much vapour.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.35, 11.8, 6.55), (0, 1), (-0.3, 0.3), (0, 0.2, 0.4, 0.6, 0.8, 1), (-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3), "Share of the feed that is vapour, your guess", "Left side of the equation", grid=True,
              tick=lambda v: f"{v:g}", ytick=lambda v: f"{v:g}".replace("-", "−"))
    c.segment(at(0, 0), at(1, 0), color="ink", width=1.1)
    c.path([at(k / 60, left_side(Z, K, k / 60)) for k in range(61)], color=LIQ, width=2.2)
    for b in (0.25, 0.75):
        dot(c, at(b, left_side(Z, K, b)), GREY, 0.08)
    ring(c, at(ROOT, 0), "ink", 0.13)
    words(c, at(ROOT, 0)[0] + 0.15, at(0, 0)[1] + 0.35, "0.486", pos="right")
    words(c, *at(0.55, 0.205), "above zero: too little vapour", colour=LIQ)
    words(c, *at(0.36, -0.205), "below zero: too much vapour", colour=VAP)
