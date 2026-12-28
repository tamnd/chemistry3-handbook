"""Q2, Chapter 11, fig:chg-two-walls. Water on two walls with one scale."""

from _q2_11 import FULL, SMALL, colour_bar, look, page, wall_at, words

from chb.figlib import figure


@figure("q2-11-wall-changes-the-colour", size=(FULL, 2.4), kind="three-views",
        alt="Water twice with the same scale. The wall at 0.002 is smaller and has stronger colours. The wall at 0.001 is larger and a little paler.")
def fig(c):
    page(c, FULL, 2.4)
    top, frame = 240, look(20, 15, ((0, 1, 0), (0, 0, -1), (-1, 0, 0)))
    for x, wall in ((3.6, 0.002), (9.9, 0.001)):
        low, high = wall_at(c, "water", (x, 4.0), 0.84, frame, top, wall)
        words(c, x, 1.75, f"wall at {wall}")
        words(c, x, 1.27, rf"$-{-low:.0f}$ to {high:.0f}", size=SMALL)
    colour_bar(c, 4.25, 0.5, 5.0, top)
    words(c, 9.5, 0.62, "kJ/mol for one $e$", pos="right", size=SMALL)
