"""M1, Chapter 12, fig:rop-error-beads. Closed rings on a string, which is wrong, and the rings after they have opened."""

from _m1_12 import FULL, GREY, ONE, RIGHT, TWO, W, WRONG, cross, figure, hook, math, page, words


def dots(c, places, colour):
    for p in places:
        c.circle(p, 0.09, fill=colour, color=colour)


@figure("m1-12-error-ring-stays-in-the-chain", size=(FULL, 1.6), kind="structure",
        alt="Above, with a cross, five closed rings of six dots hang on a line. Below, with a hook, the same thirty dots stand in one zigzag line; each group of six dots has opened between two of its dots and is joined to the next group.")
def f(c):
    page(c, FULL, 1.6)
    r = 0.38
    for k in range(5):
        x, y = 1.6 + 2.0 * k, 3.05
        ring = [(x + r * math.cos(math.radians(60 * i)), y + r * math.sin(math.radians(60 * i))) for i in range(6)]
        colour = TWO if k % 2 else ONE
        c.path([*ring, ring[0]], color=colour, width=1.4)
        dots(c, ring, colour)
        if k < 4:
            c.segment((x + r, y), (x + 2.0 - r, y), color="ink", width=1.2)
    cross(c, 11.2, 3.05, 0.2, WRONG)
    words(c, 11.55, 3.05, "not so", GREY, "right")
    places = [(1.22 + 0.302 * n, 1.2 + 0.13 * (-1) ** n) for n in range(30)]
    for k in range(5):
        six = places[6 * k:6 * k + 6]
        colour = TWO if k % 2 else ONE
        c.path(six, color=colour, width=1.4)
        dots(c, six, colour)
        if k < 4:
            c.segment(places[6 * k + 5], places[6 * k + 6], color="ink", width=1.8)
    hook(c, 11.2, 1.2, colour=RIGHT)
    words(c, 11.55, 1.2, "all open", GREY, "right")
    words(c, 5.6, 0.45, "each ring has given one bond, and this bond joins it to the next", GREY)
    assert W
