"""P6, Chapter 13, fig:nei-game-count. Ten games of the program against the full count."""

from _p6_13 import (
    DIE,
    FULL,
    MANY,
    MARK,
    SMALL,
    WAY,
    count_sixteen,
    decades,
    games,
    graph,
    log10,
    page,
    words,
)
from chb.figlib import figure


@figure("p6-13-your-game-against-the-count", size=(FULL, 2.8), kind="graph",
        alt="Rounds of 5, 10, 100, 1000 and 10,000 in powers of ten, mean mark from 0.5 to 1. After 5 and 10 rounds the ten games "
            "lie between about 0.7 and 1. After 1000 rounds they are near the line at 0.856, and after 10,000 they lie on it.")
def f(c):
    page(c, FULL, 2.8)
    at, names = decades(1, 4)
    g = graph(c, (1.6, 1.3, 11.0, 6.2), (0.5, 4.3), (0.5, 1.03), at, [0.5, 0.6, 0.7, 0.8, 0.9, 1.0], "rounds", "mean mark over all rounds",
              xticklabels=names)
    want = count_sixteen(DIE)
    c.segment(g(0.5, want), g(4.3, want), color=MANY, width=1.6)
    words(c, *g(4.36, want), "full count: 0.856", pos="right", color=MANY, size=SMALL)
    for n in (5, 10, 100, 1000, 10000):
        for k, m in enumerate(games(n)):
            c.circle(g(log10(n) + 0.013 * (k - 4.5), m), 0.065, color=WAY, fill="white", width=0.9, layer=MARK)
    words(c, *g(0.5, 0.53), "each ring: one game", pos="right", color=WAY, size=SMALL)
