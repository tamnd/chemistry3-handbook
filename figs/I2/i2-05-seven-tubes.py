"""I2, Chapter 5, fig:hue-tubes. One ion in seven tubes, and the computed colours of one spectrum in thinner and thicker layers."""

import numpy as np
from _i2_05 import W, colour, page, solution, square
from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("i2-05-seven-tubes", size=(FULL, 2.9), aspect="auto", kind="photograph",
        alt="Above: a photograph of seven test tubes with cobalt(II) chloride in water, from pale pink on the left to a dark red that is nearly black on the right. Below: seven squares, "
            "computed from one measured spectrum for thicker and thicker layers, from pale pink to dark red.")
def seven_tubes(c):
    page(c, FULL, 2.9)
    p = photo.read("photos/cobalt-seven-tubes")
    wide = 9.1
    x0 = 3.4
    photo.show(c, p, wide, at=(x0, 7.3), bar=False, credit=False)
    c.text((3.1, 4.6), r"\strut photograph", pos="left", gap=0, color="muted")
    w, a = solution("cobalt")
    t = np.interp(W, w, a) / a.max()
    for k, depth in enumerate((0.15, 0.4, 1.0, 2.0, 3.5, 6.0, 10.0)):
        square(c, x0 + wide * (0.077 + 0.137 * k), 1.0, colour(np.power(10.0, -depth * t)), 0.95)
    c.text((3.1, 1.0), r"\strut computed", pos="left", gap=0, color="muted")
