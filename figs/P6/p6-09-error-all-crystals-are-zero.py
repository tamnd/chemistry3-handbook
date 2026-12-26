"""P6, Chapter 9, fig:lef-error-zero. Two sheets in which nothing moves: one way, and one of 2970 ways."""

from _p6_09 import (
    FULL,
    GREY,
    MANY,
    SHEETS,
    STORE,
    WAY,
    draw_sheet,
    page,
    random_sheet,
    words,
)
from chb.figlib import figure


@figure("p6-09-error-all-crystals-are-zero", size=(FULL, 2.7), kind="drawing",
        alt="Two flat sheets of ice with sixteen points and arrows. Left the ice that found its order, and all level arrows point to the right and all upright ones down: this crystal has "
            "one way, and its entropy is zero. Right the arrows have no pattern: this is one of 2970 ways, and the entropy is not zero.")
def f(c):
    page(c, FULL, 2.7)
    tidy = [[True] * 4 for _ in range(4)], [[True] * 4 for _ in range(4)]
    a, y = 1.0, 5.1
    for x, s, color, t, u in ((1.85, tidy, WAY, "one way", "$S_0 = 0$"),
                              (8.6, random_sheet(4, 4, 21), MANY, f"one of {SHEETS[16]} ways", "$S_0$ is not zero")):
        draw_sheet(c, x, y, *s, a, stub=0.62, color=color, width=1.1, pale=False)
        words(c, x + 1.5 * a, 6.4, "nothing moves here", color=GREY)
        words(c, x + 1.5 * a, 0.95, t, color=color)
        words(c, x + 1.5 * a, 0.42, u, color=color)
    c.segment((6.73, 0.3), (6.73, 6.6), color=STORE, width=0.5)
