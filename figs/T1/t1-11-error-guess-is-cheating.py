"""T1, Chapter 11, wrong idea 1. Another guess gives another answer (crossed out); three starts that run together."""

from _t1 import page, words
from _t1_02 import card, cross
from _t1_11 import NH3, REACT, RED, ROUND, rounds

from chb.figlib import FULL, figure

H = 2.8
WAY = [([sum(v) for v in rounds(60, s)], colour) for s, colour in (((800, 100), ROUND), ((340, 40), NH3), ((0, 0), REACT))]
assert max(w[60] for w, _ in WAY) - min(w[60] for w, _ in WAY) < 25


@figure("t1-11-error-guess-is-cheating", size=(FULL, H), kind="story",
        alt="Left, crossed out: three starts at 900, 380 and 0 mol run on as three level lines, so that each guess would have its own answer. Right: from the same three starts the curves bend and run together at 390 mol.")
def way(c):
    page(c, FULL, H)
    for k, title in enumerate(("another guess, another answer?", "three starts, one end")):
        x0 = 0.1 + 6.73 * k
        card(c, x0, 0.15, x0 + 6.53, 6.95, title)

        def at(n, v):
            return x0 + 1.35 + 4.1 * n / 60, 1.0 + 4.9 * v / 1000

        c.path([at(0, 0), at(64, 0)], width=1.0, arrow="->")
        c.path([at(0, 0), at(0, 1050)], width=1.0, arrow="->")
        words(c, *at(50, -75), "round", colour="mutedtext")
        for w, colour in WAY:
            v = w if k else [w[0]] * 61
            c.path([at(n, t) for n, t in enumerate(v)], color=colour, width=2.0)
            c.circle(at(0, w[0]), 0.09, color=colour, fill=colour)
            words(c, at(0, 0)[0] - 0.15, at(0, w[0])[1], f"{w[0]:.0f}", pos="left", gap=0, colour=colour)
        if k:
            words(c, *at(61, 390), "390", pos="right", gap=0, colour=RED)
        else:
            cross(c, *at(4, 60), *at(58, 960))
