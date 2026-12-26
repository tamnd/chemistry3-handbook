"""I2, Chapter 5, fig:hue-windows. The measured spectra of a ruby and of an emerald, the light that is left, and the colour."""

import numpy as np
from _i2_05 import GREY, Strip, colour, low, page, square, stone, top
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-two-windows", size=(FULL, 3.5), aspect="auto", kind="spectrum",
        alt="Two measured spectra from 400 to 700 nm under one another. Ruby: hills with tops at 414 and 560 nm, a small gap at 480 nm, and from 620 nm on nearly nothing is taken; the light that is left "
            "is mostly red. Emerald: hills at 434 and 605 nm, a wide gap at 510 nm; the light that is left is mostly green. On the right two squares for each stone, thin and thick: pink and "
            "deep crimson for ruby, light green and deep green for emerald.")
def two_windows(c):
    page(c, FULL, 3.5)
    for name, title, y, tops, hole in (("ruby", "ruby", 5.35, (414, 560), 480), ("emerald-a", "emerald", 1.25, (434, 605), 510)):
        a, s = stone(name), Strip(c, 1.9, 10.3)
        high = a[(s.a <= np.arange(380, 781, 2.0)) & (np.arange(380, 781, 2.0) <= s.b)].max()
        a = a / high
        s.curve(y + 0.65, y + 3.0, a, 1.1, color=GREY, fill="#E2E8F0")
        c.segment((1.9, y + 0.65), (10.3, y + 0.65), color="muted", width=0.8)
        s.rainbow(y, y + 0.55, np.power(10.0, -1.6 * a))
        for nm in tops:
            v = float(np.interp(nm, np.arange(380, 781, 2.0), a))
            c.text((s.x(nm), y + 0.98 + 2.35 * v / 1.1), rf"\strut {nm}", gap=0)
        c.text((s.x(hole), y + 0.95 + 2.35 * float(np.interp(hole, np.arange(380, 781, 2.0), a)) / 1.1), rf"\strut {hole}", gap=0, color="muted")
        c.text((1.65, y + 1.8), r"\strut " + title, pos="left", gap=0)
        s.ticks(y - 0.05, names=name != "ruby")
        for k, depth in enumerate((0.5, 2.0)):
            square(c, 11.4 + 1.3 * k, y + 1.5, colour(np.power(10.0, -depth * a)), 1.0)
            c.text((11.4 + 1.3 * k, y + 0.6), r"\strut " + ("thin", "thick")[k], gap=0, color="muted")
    assert abs(top("ruby", 520, 620) - 560) < 1 and abs(top("emerald-a", 550, 660) - 605) < 1 and abs(low("ruby", 440, 520) - 480) < 2
