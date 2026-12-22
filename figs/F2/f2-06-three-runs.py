"""F2, Chapter 6, fig:bat-three-runs. The three runs of lab:bat-two-cups: tip at the top, tip at the ground, and a spoon that goes round."""

import math

from _f2_06 import HOT, STEEL, tint

from chb.figlib import FULL, figure

WARM_WATER = "#E0A030"
BOTTOM, TOP, HIGH, LEVEL = 2.9, 3.3, 8.4, 5.2                  # cm: a steel cup, and how high the water stands in it


def half(h):
    return BOTTOM + (TOP - BOTTOM) * h / HIGH                  # half the width of the cup at the height h


def volume(h):
    return math.pi * h * (BOTTOM ** 2 + BOTTOM * half(h) + half(h) ** 2) / 3


assert round(volume(HIGH), -1) == 250 and round(volume(LEVEL), -1) == 150


def cup(c):
    c.path([(-BOTTOM, 0.4), (BOTTOM, 0.4), (half(LEVEL), 0.4 + LEVEL), (-half(LEVEL), 0.4 + LEVEL)], closed=True, color=None, fill=tint(WARM_WATER, 0.6))
    c.segment((-half(LEVEL), 0.4 + LEVEL), (half(LEVEL), 0.4 + LEVEL), width=0.7, color=WARM_WATER)
    c.path([(-TOP - 0.2, 0.4 + HIGH), (-TOP, 0.4 + HIGH), (-BOTTOM, 0.4), (BOTTOM, 0.4), (TOP, 0.4 + HIGH), (TOP + 0.2, 0.4 + HIGH)], width=1.6, color=STEEL)


def probe(c, tip):
    c.segment(tip, (tip[0], 10.2), width=2.0, color=STEEL)
    c.circle(tip, 0.34, fill=HOT, color=None)
    c.rounded_rect(tip[0] - 1.5, 10.2, tip[0] + 1.5, 11.8, 0.3, fill="white", width=0.9)


@figure("f2-06-three-runs", size=(FULL, 2.1), panels=3, kind="drawing",
        alt="The same cup three times. In run 1 the tip of the thermometer is one centimetre below the surface. In run 2 it is a little above the ground. In run 3 a spoon goes "
            "round in the cup, with an arrow, and the tip is at half the height.")
def runs(a, b, d):
    for c, words in ((a, "run 1, still, at the top"), (b, "run 2, still, at the ground"), (d, "run 3, stirred")):
        c.view(-7, 7, -0.4, 12.4)
        cup(c)
        c.caption = words
    probe(a, (0, 4.6))
    a.segment((-5.2, 5.6), (-3.3, 5.6), width=0.6, color="muted")
    a.segment((-5.2, 4.6), (-0.5, 4.6), width=0.6, color="muted")
    a.text((-5.3, 5.1), "1 cm", pos="left", gap=0, size="footnotesize")
    probe(b, (0, 1.1))
    probe(d, (1.6, 3.2))
    d.path([(-3.0, 12.0), (-1.7, 3.2)], width=2.4, color=STEEL)
    d.path([(-2.3, 3.0), (-1.6, 1.2), (-0.8, 1.7), (-1.2, 3.4)], closed=True, smooth=True, fill=tint(STEEL, 0.4), width=0.9)
    d.path([(-2.5, 4.7), (-1.0, 4.0), (1.0, 4.0), (2.5, 4.7)], arrow="->", width=1.2, color=HOT, smooth=True)
