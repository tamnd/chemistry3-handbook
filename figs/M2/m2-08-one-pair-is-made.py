"""M2, Chapter 8, fig:mse-pair. Warmth lifts one electron over the gap, and two things can move."""

from _m2_08 import ELECTRON, FULL, HOLE, axis, dot, figure, page, rungs, say


@figure("m2-08-one-pair-is-made", size=(FULL, 2.7), kind="graph",
        alt="Two pictures of a full band below and an empty band above. In the left one all rungs below are filled. In the right one an arrow leads from an empty ring in the "
            "lower band to a blue disc in the upper band. The ring is marked as electron hole, the disc as electron.")
def pair(c):
    page(c, FULL, 2.7)
    axis(c, 0.7, 1.2, 6.0)
    for x, words in ((3.0, "at the lowest temperature"), (8.4, "warmer")):
        rungs(c, x, 2.4, 1.2, 2.8, 1, n=9)
        rungs(c, x, 2.4, 4.4, 5.8, 0, n=9)
        say(c, x, 0.55, words)
    c.path([(4.65, 2.9), (4.65, 4.3)], color="ink", width=0.9, arrow="<->")
    say(c, 4.8, 3.6, "gap", pos="right")
    c.path([(8.4, 2.85), (8.4, 4.3)], color=ELECTRON, width=1.4, arrow="->")
    dot(c, 8.4, 4.48, r=0.15)
    dot(c, 8.4, 2.71, HOLE, r=0.15)
    say(c, 9.85, 4.75, "an electron with", "many free seats", pos="right")
    say(c, 9.85, 2.6, "an electron hole", pos="right")
