"""F7, Chapter 14, fig:flx-means. Four molecules, the time of a method, and the group."""

import math

from _f7_14 import HEAD, TURN, formula, group, page, square, tint, words

from chb.figlib import FULL, figure

many = lambda g: sum(k for k, _ in HEAD[g])  # noqa: E731
ROWS4 = (("H2O", "C2v", many("C2v"), "nothing moves"), ("NH3", "C3v", 2 * math.factorial(3), "the umbrella"), ("PF5", "D3h", 2 * math.factorial(5), "20 forms"),
         ("C10H10", "C3v", 2 * math.factorial(10), "1,209,600 forms"))


@figure("f7-14-what-symmetry-means-now", size=(FULL, 3.3), kind="drawing",
        alt="A table with four rows and two columns of time. Water: C2v with 4 moves for a short look and for a long look. Ammonia: C3v with 6 moves for a short look and an exchange group of 12 for a long one. Phosphorus pentafluoride: D3h with 12 moves, and 240 exchanges. Bullvalene: C3v with 6 moves, and 7,257,600 exchanges.")
def means(c):
    page(c, FULL, 3.3)
    c.label((5.0, 7.95), r"10^{-13}\ \mathrm{s}", pos="center")
    c.text((5.0, 7.3), "infrared bands", size="small", color="mutedtext")
    c.label((10.3, 7.95), r"10^{-3}\ \mathrm{s}", pos="center")
    c.text((10.3, 7.3), "lines in a magnet", size="small", color="mutedtext")
    c.arrow((6.7, 7.95), (8.6, 7.95), color="mutedtext", width=1.2)
    for j, (name, g, large, why) in enumerate(ROWS4):
        y = 6.05 - 1.62 * j
        c.segment((0.1, y + 0.82), (13.3, y + 0.82), width=0.7, color="light")
        c.label((1.35, y), formula(name), pos="center")
        square(c, (3.4, y - 0.6), (6.6, y + 0.6), color=TURN, fill=tint(TURN, 0.9), width=1.0)
        c.label((4.25, y), group(g), pos="center")
        c.text((5.55, y), f"{many(g)} moves", size="small")
        still = large == many(g)
        square(c, (8.0, y - 0.6), (13.2, y + 0.6), color=TURN, fill=tint(TURN, 0.9 if still else 0.72), width=1.0 if still else 1.8)
        if still:
            c.label((9.2, y), group(g), pos="center")
            c.text((11.4, y), f"{large} moves", size="small")
        else:
            words(c, (10.6, y), (f"{large:,} exchanges", why))
