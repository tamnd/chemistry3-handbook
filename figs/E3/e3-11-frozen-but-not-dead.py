"""E3, Chapter 11, fig:hur-frozen. Crystals of ice with a syrup between them, and cells in the syrup."""

from _e3_11 import FULL, LIVE, SUGAR, WATER, figure, lines, page, rod, tint, words

ICE = [
    [(0.35, 0.4), (2.6, 0.35), (3.2, 1.6), (2.3, 2.9), (0.4, 2.5)],
    [(0.4, 3.05), (2.4, 3.45), (2.9, 4.6), (1.9, 5.5), (0.4, 5.45)],
    [(3.2, 0.35), (5.9, 0.4), (6.3, 1.5), (5.2, 2.5), (3.8, 1.9)],
    [(2.95, 3.2), (3.85, 2.45), (5.0, 3.05), (5.1, 4.4), (4.0, 5.0), (3.3, 4.35)],
    [(5.65, 2.85), (6.75, 1.9), (8.3, 2.3), (8.4, 3.7), (6.9, 4.3), (5.7, 3.9)],
    [(6.5, 0.4), (8.4, 0.4), (8.4, 1.75), (6.95, 1.35)],
    [(2.6, 5.5), (3.25, 4.95), (4.1, 5.5)],
    [(4.75, 5.5), (5.6, 4.6), (6.7, 4.85), (8.4, 4.25), (8.4, 5.5)],
]


@figure("e3-11-frozen-but-not-dead", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A field of large pale blue crystals of ice. Between them run narrow ways filled with a syrup in ochre. Seven rods, the "
            "resting cells, lie in these ways, and one of them is grey and crossed out.")
def frozen(c):
    page(c, FULL, 2.35)
    c.polygon([(0.25, 0.25), (8.5, 0.25), (8.5, 5.6), (0.25, 5.6)], fill=tint(SUGAR, 0.55), color=SUGAR, width=1.0)
    for p in ICE:
        c.polygon(p, fill=tint(WATER, 0.85), color=WATER, width=1.0)
    for x, y, a in ((1.4, 2.98, 10), (3.05, 3.0, -50), (5.35, 3.6, 88), (6.35, 2.1, -40), (4.5, 5.05, -32), (6.85, 4.55, -10)):
        rod(c, x, y, 0.42, 0.1, a, LIVE, "rest")
    rod(c, 3.42, 2.05, 0.42, 0.1, -65, LIVE, "dead")
    words(c, 1.45, 1.4, "ice", color=WATER)
    words(c, 7.1, 3.1, "ice", color=WATER)
    c.segment((8.95, 4.6), (7.3, 4.52), color=LIVE, width=0.8)
    lines(c, 9.05, 4.6, ["a resting cell,", "ready to go on"], pos="right", color=LIVE)
    c.segment((8.95, 2.0), (7.55, 1.75), color=SUGAR, width=0.8)
    lines(c, 9.05, 2.0, ["a thick syrup with", "all the salt and sugar"], pos="right", color=SUGAR)
