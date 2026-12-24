"""P6, Chapter 4, fig:mon-why-h. A box of points, which has no count, and the same box with levels."""

from _p6_04 import FULL, GREY, SMALL, WAY, card, ladder_in_box, page, places, rect, sinus, words

from chb.figlib import figure


@figure("p6-04-count-states-in-a-box", size=(FULL, 2.7), kind="drawing",
        alt="Left, a box full of small points, with a magnified corner that is full of points again: no count comes to "
            "an end. Right, the same box with four levels. On them are waves with one, two, three and four half "
            "waves, and the numbers 1 to 4.")
def f(c):
    page(c, FULL, 2.7)
    words(c, 3.2, 6.45, "each point is a place")
    words(c, 10.0, 6.45, "each wave is a state")
    rect(c, 0.7, 1.5, 4.0, 5.7, width=1.6)
    for x, y in places(1, 260, 0.78, 1.58, 3.92, 5.62, 0.13):
        c.circle((x, y), 0.028, color=WAY, width=0.2, fill=WAY)
    c.circle((3.1, 2.6), 0.32, width=0.9)
    c.circle((5.2, 3.2), 1.05, width=0.9)
    c.segment((3.18, 2.91), (4.65, 4.1), width=0.6, color=GREY)
    c.segment((3.22, 2.31), (4.85, 2.21), width=0.6, color=GREY)
    for x, y in places(2, 150, 4.15, 2.15, 6.25, 4.25, 0.1):
        if (x - 5.2) ** 2 + (y - 3.2) ** 2 < 0.99:
            c.circle((x, y), 0.028, color=WAY, width=0.2, fill=WAY)
    card(c, 0.7, 0.3, 6.25, 1.0, "no end of the count", color=GREY)
    x0, x1, y0, step = 8.0, 12.0, 1.5, 0.235
    ladder_in_box(c, x0, y0, x1 - x0, 4.2, step, color=GREY, numbers=0)
    for j in range(1, 5):
        y = y0 + step * j * j
        sinus(c, x0, x1, y, 0.17 + 0.05 * j, j)
        words(c, x1 + 0.2, y, str(j), pos="right")
    words(c, x1 + 0.75, 5.75, "number", size=SMALL, color=GREY, pos="center")
    card(c, 8.0, 0.3, 12.0, 1.0, "1, 2, 3, 4, ...", color=WAY)
