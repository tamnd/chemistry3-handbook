"""Q2, Chapter 11, fig:chg-check-colours. Two molecules with two different scales."""

from _q2_11 import FULL, SMALL, colour_bar, look, page, wall_at, words

from chb.figlib import figure


@figure("q2-11-check-read-the-colours", size=(FULL, 2.4), kind="three-views",
        alt="Two walls. A is water with a scale that ends at 300 kilojoule per mole. B is formaldehyde with a scale that ends at 100. B looks redder. Each has a red place at its "
            "oxygen atom.")
def fig(c):
    page(c, FULL, 2.4)
    for n, s, x, top, frame in (("A", "water", 3.4, 300, look(20, 15, ((0, 1, 0), (0, 0, -1), (-1, 0, 0)))), ("B", "formaldehyde", 9.9, 100, look(15, 12))):
        wall_at(c, s, (x, 3.75), 0.95 if s == "water" else 0.86, frame, top)
        words(c, x - 2.5, 5.5, n)
        colour_bar(c, x - 2.0, 0.8, 4.0, top, ticks=(-top, -top / 2, 0, top / 2, top))
    words(c, 6.65, 0.15, "kJ/mol for one $e$", size=SMALL)
