"""Q2, Chapter 11, fig:chg-problem-scales. Two walls, each with a scale of its own, for a problem."""

from _q2_11 import FULL, SMALL, colour_bar, look, page, wall_at, words

from chb.figlib import figure


@figure("q2-11-problem-red-place", size=(FULL, 2.4), kind="three-views",
        alt="Two walls with two scales. The left one, formaldehyde, is strongly red at the oxygen atom, and its scale ends at 80 kilojoule per mole. The right one, methanol, is paler, and "
            "its scale ends at 320.")
def fig(c):
    page(c, FULL, 2.4)
    for n, s, x, top in (("left", "formaldehyde", 3.4, 80), ("right", "methanol", 9.9, 320)):
        wall_at(c, s, (x, 3.75), 0.88, look(15, 12), top)
        words(c, x - 2.5, 5.5, n)
        colour_bar(c, x - 2.0, 0.8, 4.0, top, ticks=(-top, -top / 2, 0, top / 2, top))
    words(c, 6.65, 0.15, "kJ/mol for one $e$", size=SMALL)
