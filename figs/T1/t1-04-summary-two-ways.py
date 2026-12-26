"""T1, Chapter 4, summary. fig:rxb-summary-two-ways. Two ways to count, and three words, on one card."""

from _t1 import page, words
from _t1_04 import card, split_square

from chb.figlib import FULL, figure

H = 3.4


@figure("t1-04-summary-two-ways", size=(FULL, H), kind="drawing",
        alt="Three cards. Count atoms: atoms in are atoms out, when you know the streams. Count extents: the flow out is the flow in plus the number in the equation times the extent, when you know the reactions. Percent of what: the square with the conversion across and the selectivity up, and the yield as the area.")
def way(c):
    page(c, FULL, H)
    card(c, 0.15, 4.45, 6.75, 8.45, "count atoms")
    words(c, 3.45, 6.75, "atoms in = atoms out")
    words(c, 3.45, 5.35, ["when you know", "the streams"], colour="mutedtext")
    card(c, 0.15, 0.15, 6.75, 4.15, "count extents")
    words(c, 3.45, 2.5, r"$\dot n_\mathrm{out}=\dot n_\mathrm{in}+\nu\,\dot\xi$")
    words(c, 3.45, 1.1, ["when you know", "the reactions"], colour="mutedtext")
    card(c, 7.05, 0.15, 13.3, 8.45, "percent of what?")
    x0, y0, side, x, s = 8.4, 2.3, 4.4, 0.6, 0.75
    split_square(c, x0, y0, side, x, s, names=False)
    words(c, x0 + x * side / 2, y0 + s * side / 2, "$Y=X\\,S$")
    words(c, x0 + x * side / 2, y0 + (1 + s) * side / 2, "lost")
    words(c, x0 + (1 + x) * side / 2, y0 + side / 2, ["not", "changed"])
    c.brace((x0 + x * side, y0 - 0.1), (x0, y0 - 0.1))
    words(c, x0 + x * side / 2, y0 - 0.65, "$X$")
    c.brace((x0 - 0.1, y0), (x0 - 0.1, y0 + s * side))
    words(c, x0 - 0.7, y0 + s * side / 2, "$S$")
    words(c, 10.2, 1.0, r"X and Y: of what went in", colour="mutedtext")
    words(c, 10.2, 0.55, r"S: of what reacted", colour="mutedtext")
