"""P6, Chapter 11, fig:rdf-screen. A crystal gives points, a liquid gives soft rings."""

from _p6_11 import BACK, FULL, GREY, MARK, WARM, WATER_S, cos, hypot, page, screen, sin, tint, words

from chb.figlib import figure


@figure("p6-11-rings-on-a-screen", size=(FULL, 2.5), kind="photograph",
        alt="Two round pictures. Left: dark points in a square net around the white middle, which is the beam. Right: no "
            "points, but two soft dark rings close to each other and a weak wide one outside them, all around the middle.")
def fig(c):
    page(c, FULL, 2.5)
    c.circle((3.5, 3.5), 2.45, color=GREY, width=1.0, fill="white", layer=BACK)
    for i in range(-5, 6):
        for j in range(-5, 6):
            d = hypot(i, j)
            if 0 < d and 0.52 * d < 2.25:
                c.circle((3.5 + 0.52 * i * cos(0.2) - 0.52 * j * sin(0.2), 3.5 + 0.52 * i * sin(0.2) + 0.52 * j * cos(0.2)), 0.1 / (1 + 0.12 * d), color=None, fill=tint("#111827", 0.1 + 0.11 * d), layer=MARK)
    c.circle((3.5, 3.5), 0.2, color=GREY, width=0.8, fill="white", layer=MARK)
    screen(c, 9.8, 3.5, 2.45, WATER_S[WARM], 75)
    words(c, 3.5, 0.6, "a crystal, drawn")
    words(c, 9.8, 0.6, "water at 20 °C, from the measured curve")
