"""P6, Chapter 14, fig:top-larger-ball. Two pairs with the same masses; the second touches at twice the distance."""

from _p6_14 import BACK, ball, cos, ENERGY, FACTOR, FULL, GREY, MANY, MARK, page, radians, sin, SMALL, WAY, words

from chb.figlib import figure


@figure("p6-14-check-larger-ball", size=(FULL, 2.4), kind="particles",
        alt="Two pairs of balls. In the left pair the centres are the distance d apart, in the right pair 2d. The dashed circle of "
        "the turning pair is twice as wide on the right.")
def f(c):
    page(c, FULL, 2.4)
    for x, d, name in ((3.2, 0.95, "$d$"), (9.7, 1.9, "$2d$")):
        y = 3.35
        c.circle((x, y), d, color=FACTOR, width=1.2, dash="dashed", layer=BACK)
        ball(c, x, y, 0.45 * d, color=MANY)
        ball(c, x + d * cos(radians(30)), y + d * sin(radians(30)), 0.5 * d, color=WAY)
        c.segment((x, y), (x + d * cos(radians(30)), y + d * sin(radians(30))), color=ENERGY, width=1.8, layer=MARK)
        words(c, x - 0.12, y + 0.24 if d < 1 else y + 0.35, name, color=ENERGY)
        words(c, x, 0.75, f"touch at {name}")
    words(c, 6.3, 3.35, "same masses", size=SMALL, color=GREY)
