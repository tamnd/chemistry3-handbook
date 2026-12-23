"""P3, Chapter 11, fig:osm-tube. Water and sugar water in a bent tube with a wall, at the start and at the end."""

from _p3_11 import SUGAR, WATER, arrowhead, page, sugar, tube, words

from chb.figlib import WIDE, figure


@figure("p3-11-wall-with-holes", size=(WIDE, 3.0), aspect="auto", kind="apparatus",
        alt="Two U-shaped tubes with a wall full of holes at the lowest place, water on the left and sugar water on the right. At the start both levels are the same. At the end the left level has fallen and the right one has risen, and there is still sugar only on the right.")
def wall(c):
    page(c, WIDE, 3.0)
    for x, left, right, name in ((2.75, 3.1, 3.1, "start"), (8.1, 2.2, 4.0, "end")):
        p = tube(c, x, 0.85, 1.0, left, right, 4.9, half=1.25, bore=0.95)
        high = p["right"][1] - 0.28
        for i in range(8):                                 # the same ten molecules, spread over the height of the liquid
            sugar(c, x + 1.25 + (0.24 if i % 2 else -0.24) + 0.05 * ((i * 3) % 4 - 1.5), 2.2 + (high - 2.2) * i / 7, 0.09, (20, 100, 65, 150, 5, 120, 80, 40)[i])
        for i, (u, v) in enumerate(((x + 0.42, 1.25), (x + 0.95, 1.6))):
            sugar(c, u, v, 0.09, 60 * i)
        words(c, x, 6.35, name, size="normalsize")
        words(c, x - 1.25, 0.4, "water", WATER)
        words(c, x + 1.35, 0.4, "sugar water", SUGAR)
    for d in (-1, 1):
        c.segment((8.1 + 1.25 * d - 0.45, 0.85 + 3.1), (8.1 + 1.25 * d + 0.45, 0.85 + 3.1), color="muted", width=1.0, dash="dashed")
    arrowhead(c, (7.1 - 0.95, 3.9), (7.1 - 0.95, 3.1), WATER, 1.5)
    arrowhead(c, (8.1 + 1.98, 3.95), (8.1 + 1.98, 4.8), SUGAR, 1.5)
