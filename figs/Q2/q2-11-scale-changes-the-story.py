"""Q2, Chapter 11, fig:chg-scale. Methanol with three colour scales."""

from _q2_11 import FULL, SMALL, colour_bar, look, page, wall_at, words

from chb.figlib import figure


@figure("q2-11-scale-changes-the-story", size=(FULL, 2.35), kind="three-views",
        alt="Three times the same wall of methanol. Left nearly white, in the middle light red and blue, right strong red and strong blue. The scales under them end at 600, 200 and 60 "
            "kilojoule per mole.")
def fig(c):
    page(c, FULL, 2.35)
    for x, top in ((2.2, 600), (6.75, 200), (11.3, 60)):
        wall_at(c, "methanol", (x, 3.6), 0.74, look(15, 12), top)
        colour_bar(c, x - 1.6, 0.85, 3.2, top)
    words(c, 6.75, 0.17, "kJ/mol for one $e$", size=SMALL)
