"""E1, Chapter 12, fig:pil-two-boxes. Two invented brands from the front and from the back, with one active ingredient."""

from _e1 import page, polar
from _e1_12 import ACTIVE, words
from _e1_label import pack

from chb.figlib import FULL, figure, tint

BLUE, GREEN = "#1D4ED8", "#0F6868"


@figure("e1-12-two-boxes-one-substance", size=(FULL, 2.0), kind="drawing",
        alt="A blue box with the invented name Zickzack and a lightning, for headache, and a green box with the invented name Snowcalm and a snow star, for a cold. The backs of both boxes, in "
            "the middle, have the same line: 500 mg of substance A.")
def two(c):
    page(c, FULL, 2.0)
    fronts = ((0.2, "Zickzack", "for headache", BLUE), (10.05, "Snowcalm", "for a cold", GREEN))
    for x, name, use, col in fronts:
        c.rounded_rect(x, 0.6, x + 3.1, 4.6, 0.05, color=col, width=1.1, fill=tint(col, 0.86))
        words(c, x + 1.55, 4.05, name, color=col)
        words(c, x + 1.55, 1.1, use)
        m = (x + 1.55, 2.55)
        if name == "Zickzack":
            c.path([(m[0] + 0.25, m[1] + 0.95), (m[0] - 0.5, m[1] - 0.1), (m[0] - 0.02, m[1] - 0.05), (m[0] - 0.25, m[1] - 0.95), (m[0] + 0.5, m[1] + 0.15), (m[0] + 0.02, m[1] + 0.1)], closed=True,
                   color=col, width=1.0, fill="#E8B84A")
        else:
            for k in range(3):
                a, b = polar(m, 60 * k + 30, 0.9), polar(m, 60 * k + 210, 0.9)
                c.segment(a, b, color=col, width=1.6)
                for q in (a, b):
                    d = 60 * k + (210 if q is a else 30)
                    for s in (-45, 45):
                        r = polar(q, d, 0.28)
                        c.segment(r, polar(r, d + 180 + s, 0.3), color=col, width=1.2)
    left = pack(c, 3.7, 0.6, 2.9, 4.0, "back", ["500 mg", "of substance A"], colour=BLUE, head="One tablet has:", marks=(0, 1))
    right = pack(c, 6.75, 0.6, 2.9, 4.0, "back", ["500 mg", "of substance A"], colour=GREEN, head="One tablet has:", marks=(0, 1))
    assert left[1][0][1] == right[1][0][1]
    words(c, 6.68, 0.2, "the same substance: the amounts add up", color=ACTIVE)
