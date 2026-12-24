"""I2, Chapter 5, fig:hue-shift. The ruby spectrum moved to nine gaps, and the colour that is left."""

import numpy as np
from _i2_05 import Strip, colour, digits, moved, page, square
from chb.figlib import FULL, figure

COLOURS = "real"
GAPS = (15500, 16000, 16500, 17000, 17500, 18000, 18500, 19000, 19500)


@figure("i2-05-shift-the-gap", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Nine rows in a computed model, for gaps from 15,500 to 19,500 per centimetre. Each row shows the rainbow behind the stone and two squares, thin and thick. Up to 16,500 the squares are green, at "
            "17,000 grey-green, at 17,500 grey-pink, from 18,000 on pink to red. The mark for emerald stands near 16,500 and the mark for ruby near 18,000.")
def shift_the_gap(c):
    page(c, FULL, 3.0)
    s = Strip(c, 2.2, 8.6)
    for k, gap in enumerate(GAPS):
        y = 6.35 - 0.62 * k
        a = moved(gap)
        a = a / a.max()
        s.rainbow(y - 0.22, y + 0.22, np.power(10.0, -1.6 * a))
        c.text((2.0, y), r"\strut " + digits(gap), pos="left", gap=0)
        for j, depth in enumerate((0.5, 2.0)):
            square(c, 9.4 + 1.05 * j, y, colour(np.power(10.0, -depth * a)), 0.95, 0.52)
    s.ticks(6.35 - 0.62 * 8 - 0.27)
    c.text((1.3, 7.15), r"\strut gap in cm$^{-1}$", gap=0, color="muted")
    c.text((5.4, 7.15), r"\strut the light that is left", gap=0, color="muted")
    c.text((9.4, 7.15), r"\strut thin", gap=0, color="muted")
    c.text((10.45, 7.15), r"\strut thick", gap=0, color="muted")
    for gap, words in ((16500, "near emerald"), (18000, "near ruby")):
        c.text((11.2, 6.35 - 0.62 * GAPS.index(gap)), r"\strut " + words, pos="right", gap=0)
