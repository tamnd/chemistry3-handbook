"""T1, Chapter 5, Section 9. The wrong idea that more rounds give more product, and the ceiling that the feed sets."""

from _t1 import GREY, page, tint, words
from _t1_02 import card, cross
from _t1_05 import NH3, plot

from chb.figlib import FULL, figure

H = 2.75
ROUNDS = [(n, 49.5 * (1 - 0.8 ** n)) for n in range(1, 16)]
assert round(ROUNDS[0][1], 1) == 9.9


@figure("t1-05-error-recycle-makes-product", size=(FULL, H), kind="graph",
        alt="Left, crossed out: ammonia grows by the same step in each round, without an end. Right: ammonia after 1 to 15 rounds for the feed of 100 mol: 9.9, 17.8, 24.2 mol and so on. The columns come closer and closer to a ceiling at 49.5 mol and never reach it.")
def way(c):
    page(c, FULL, H)
    card(c, 0.1, 0.15, 4.75, 6.85)
    card(c, 4.95, 0.15, 13.35, 6.85)
    words(c, 2.42, 6.35, "the wrong idea")
    words(c, 9.1, 6.35, "what happens")
    c.path([(0.8, 1.35), (4.4, 1.35)], arrow="->", width=1.0)
    c.path([(0.8, 1.35), (0.8, 5.6)], arrow="->", width=1.0)
    for n in range(1, 9):
        x, y = 0.8 + 0.4 * n, 1.35 + 0.48 * n
        c.path([(x - 0.13, 1.35), (x + 0.13, 1.35), (x + 0.13, y), (x - 0.13, y)], closed=True, color=GREY, width=0.7, fill=tint(GREY, 0.7))
    cross(c, 0.6, 1.2, 4.3, 5.7)
    words(c, 2.5, 0.8, "rounds", colour="mutedtext")
    at = plot(c, (6.0, 1.35, 12.8, 5.0), (0, 15.8), (0, 55), (1, 5, 10, 15), (0, 25, 50))
    words(c, 11.6, 0.55, "rounds", colour="mutedtext")
    words(c, 5.25, 5.7, "ammonia, mol", pos="right", gap=0, colour="mutedtext")
    for n, v in ROUNDS:
        (x, y), z = at(n, v), at(0, 0)[1]
        c.path([(x - 0.14, z), (x + 0.14, z), (x + 0.14, y), (x - 0.14, y)], closed=True, color=NH3, width=0.7, fill=tint(NH3, 0.6))
    c.path([at(0, 49.5), at(15.8, 49.5)], color="#D9480F", width=1.8, dash="dashed")
    words(c, 12.9, at(0, 49.5)[1] + 0.33, "ceiling: 49.5 mol, from the feed", pos="left", gap=0, colour="#D9480F")
