"""P6, Chapter 1, fig:thr-problem-beads. A row of beads that obeys the rule, and one that does not."""

from _p6_01 import BACK, ENERGY, FACTOR, FULL, GREY, ODD, bead, page, words

from chb.figlib import figure


@figure("p6-01-problem-two-colours", size=(FULL, 1.5), kind="drawing",
        alt="Two rows of ten beads. In the first row the red beads are at the places 1, 4 and 8, and none touch. "
            "In the second row the red beads are at the places 3, 4 and 9, and the first two touch.")
def f(c):
    page(c, FULL, 1.5)
    for y, red, s, col in ((2.6, (1, 4, 8), "allowed", FACTOR), (1.0, (3, 4, 9), "not allowed", ENERGY)):
        assert len(red) == 3 and any(b - a == 1 for a, b in zip(red, red[1:])) == (s != "allowed")
        c.segment((0.5, y), (9.9, y), color=GREY, width=0.8, layer=BACK)
        for k in range(1, 11):
            bead(c, 0.3 + 0.9 * k, y, r=0.36, colour=ODD if k in red else GREY, light=k not in red)
        words(c, 10.3, y, s, pos="right", color=col)
    c.path([(0.3 + 0.9 * 3 - 0.45, 0.42), (0.3 + 0.9 * 4 + 0.45, 0.42)], color=ENERGY, width=1.4)
