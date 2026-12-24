"""B1, Chapter 6, fig:hbn-factor-81. The way from 10 to 90 percent for three Hill numbers, on a scale of powers of ten."""

import math

from _b1 import STRUT, page
from _b1_06 import BLOOD, HILL, LAZY, LUNG, P50, WORK, dot, words
from chb.figlib import FILL, FULL, figure
from chb.figlib.tikz import BACK

H = 2.1
X0, DEC, Y0 = 3.6, 4.3, 0.95              # the left end is 0.3 kPa
assert round(81 ** (1 / HILL), 1) == 5.1 and round(81 ** 0.25, 6) == 3 and round(LUNG / WORK, 1) == 4.9


def at(p):
    return X0 + DEC * math.log10(p / 0.3)


@figure("b1-06-factor-81", size=(FULL, H), kind="graph",
        alt="Three bars above a pressure scale in powers of ten. One seat goes from 0.39 to 32 kilopascals, a factor of 81. Blood goes from 1.6 to 8.0, a factor of 5.1. Four seats all at once go from 2.0 to 6.1, a factor of 3. A pale band marks the range from the muscle, 2.7, to the lung, 13.3 kilopascals.")
def f(c):
    page(c, FULL, H)
    top = 4.55
    c.polygon([(at(WORK), Y0), (at(LUNG), Y0), (at(LUNG), top), (at(WORK), top)], fill="#E9ECEF", color=None, layer=FILL)
    words(c, ((at(WORK) + at(LUNG)) / 2, top), "muscle to lung", "above")
    for p in (0.3, 1, 3, 10, 30):
        c.segment((at(p), Y0), (at(p), top), color="light", width=0.6, layer=BACK)
        c.text((at(p), Y0), STRUT + f"{p:g}", pos="below", tick=True)
    c.segment((X0, Y0), (at(40), Y0), width=0.8)
    words(c, (at(40), 0.62), "kPa", "center", "ink")
    for y, n, name, colour in ((3.75, 1, "one seat", LAZY), (2.7, HILL, "blood", BLOOD), (1.65, 4, "four at once", "#1D4ED8")):
        g = 9 ** (1 / n)
        a, b = at(P50 / g), at(P50 * g)
        c.polygon([(a, y - 0.16), (b, y - 0.16), (b, y + 0.16), (a, y + 0.16)], fill=colour, color=None)
        dot(c, (at(P50), y), "white")
        words(c, (3.3, y), name, "left", colour)
        words(c, (b, y), f"factor {round(g * g, 1):g}", "right", colour, gap=4) if n > 1 else words(c, (at(1.1), y + 0.16), "factor 81", "above", colour)
