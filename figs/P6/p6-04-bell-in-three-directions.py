"""P6, Chapter 4, fig:mon-three-bells. Three half bells and their product."""

from _p6_04 import FACTOR, FULL, GREY, SMALL, WAY, arrow, card, exp, page, tint, words

from chb.figlib import figure


@figure("p6-04-bell-in-three-directions", size=(FULL, 2.4), kind="drawing",
        alt="Three half bells with coloured areas stand side by side, for the directions left and right, front and back, "
            "up and down. Each area is the length of the box divided by the wavelength. Between them are signs of "
            "multiplication, and the product is the volume divided by the cube of the wavelength.")
def f(c):
    page(c, FULL, 2.4)
    for i, s in enumerate(("left and right", "front and back", "up and down")):
        x = 0.5 + 3.35 * i
        pts = [(x + 2.3 * t / 60, 2.0 + 2.7 * exp(-((t / 60 * 2.6) ** 2))) for t in range(61)]
        c.path([(x, 2.0), *pts, (x + 2.3, 2.0)], closed=True, color=None, fill=tint(FACTOR, 0.75))
        c.path(pts, color=FACTOR, width=1.8)
        arrow(c, (x, 2.0), (x + 2.6, 2.0), width=0.9)
        arrow(c, (x, 2.0), (x, 5.1), width=0.9)
        words(c, x + 1.3, 5.5, s, color=WAY)
        words(c, x + 0.55, 2.75, r"$L/\Lambda$")
        words(c, x + 1.3, 1.65, "number of the state", size=SMALL, color=GREY)
        if i < 2:
            words(c, x + 2.95, 3.2, r"$\times$", size="large")
    words(c, 10.0, 3.2, "=", size="large")
    card(c, 10.4, 2.5, 13.2, 3.9, [r"$q = V/\Lambda^3$"], color=FACTOR)
    words(c, 6.7, 0.6, "The three directions are independent, so the sums multiply.", size=SMALL, color=GREY)
