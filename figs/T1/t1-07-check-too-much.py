"""T1, Chapter 7, check question. Another feed, another curve, three guesses."""

from _t1 import page, words
from _t1_07 import LIQ, left_side, plot, solve
from _t1_08 import dot

from chb.figlib import FULL, figure

H = 2.7
Z, K = (0.43, 0.57), (2.6, 0.45)
ROOT = solve(Z, K)
assert abs(ROOT - 0.43) < 0.012, ROOT
GUESS = {"A": 0.1, "B": 0.3, "C": 0.8}


@figure("t1-07-check-too-much", size=(FULL, H), kind="graph",
        alt="The left side of the equation against the guess for the share of vapour. A curve falls from left to right and crosses zero a little above 0.4. The guess A, at 0.1, lies high above zero. The guess B, at 0.3, lies a little above zero. The guess C, at 0.8, lies far below zero.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.35, 11.8, 5.75), (0, 1), (-0.5, 0.5), (0, 0.2, 0.4, 0.6, 0.8, 1), (-0.4, -0.2, 0, 0.2, 0.4), "Share of the feed that is vapour, the guess", "Left side of the equation", grid=True,
              tick=lambda v: f"{v:g}", ytick=lambda v: f"{v:g}".replace("-", "−"))
    c.segment(at(0, 0), at(1, 0), color="ink", width=1.1)
    c.path([at(k / 60, left_side(Z, K, k / 60)) for k in range(61)], color=LIQ, width=2.2)
    for name, b in GUESS.items():
        p = at(b, left_side(Z, K, b))
        dot(c, p, "ink", 0.11)
        words(c, p[0] + 0.2, p[1] + 0.32, name)
