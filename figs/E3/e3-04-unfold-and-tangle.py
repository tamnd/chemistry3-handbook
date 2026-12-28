"""E3, Chapter 4, fig:egg-unfold-and-tangle. Three chains: folded, open, joined. Six ends in each picture."""

from _e3_04 import FULL, GREY, KINDS, ball, card, chain, figure, joined, page, spline, way, words

OPEN = ([(0.4, 4.9), (1.0, 5.4), (1.6, 4.7), (2.3, 5.3), (2.9, 4.6), (3.6, 5.1)],
        [(0.4, 3.1), (1.0, 3.7), (1.7, 3.0), (2.4, 3.7), (3.0, 3.0), (3.6, 3.5)],
        [(0.5, 1.2), (1.1, 1.9), (1.8, 1.1), (2.4, 2.0), (3.1, 1.3), (3.6, 1.9)])


@figure("e3-04-unfold-and-tangle", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="Three pictures of the same three protein chains, a plain line, a dashed line and a line with beads. First each is "
            "folded to a ball by itself. Then each is an open wavy line. Then the three lines cross and are tied to each other at "
            "four places marked with rings. Each chain has a dot at both ends, six dots in each picture.")
def unfold(c):
    page(c, FULL, 2.7)
    for k, name in enumerate(("folded", "open", "joined")):
        x = 0.15 + 4.6 * k
        card(c, x, 0.2, x + 3.95, 5.95, color=GREY)
        words(c, x + 1.98, 6.4, name)
        if k:
            way(c, (x - 0.6, 3.1), (x - 0.05, 3.1))
    for k, (x, y) in enumerate(((1.25, 4.5), (2.9, 3.3), (1.3, 1.6))):
        ball(c, x, y, 0.82, KINDS[k], 0.9 * k, 1.8)
    for k in range(3):
        chain(c, spline([(4.75 + x, y) for x, y in OPEN[k]]), KINDS[k], 1.9)
    joined(c, 9.35, 0)
