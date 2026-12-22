"""F1, Chapter 5, fig:are-ice-question. One mole of ice before and after it is warmed, and two answers for the heat."""

import math

from _f1_05 import FLAT, GAP, THIRD, WAY

from chb.figlib import BACK, FULL, figure, tint

ICE = "#8FB8D6"
assert round(FLAT / 1000, 1) == 9.6 and round(WAY[0][1] * 253.15 / 1000, 1) == 0.5


def block(c, x, y, a):
    """A block of ice with the edge a, seen a little from above and from the right."""
    u, v = 0.38 * a, 0.24 * a
    c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill=tint(ICE, 0.45), color="ink", width=0.9)
    c.polygon([(x, y + a), (x + a, y + a), (x + a + u, y + a + v), (x + u, y + a + v)], fill=tint(ICE, 0.75), color="ink", width=0.9)
    c.polygon([(x + a, y), (x + a + u, y + v), (x + a + u, y + a + v), (x + a, y + a)], fill=tint(ICE, 0.2), color="ink", width=0.9)


def thermometer(c, x, y, kelvin, words):
    """A thermometer with a scale from 0 to 300 K on a length of 3.4 cm."""
    h = 3.4 * kelvin / 300
    c.rounded_rect(x - 0.14, y, x + 0.14, y + 3.6, 0.13, fill="white", width=0.8)
    c.circle((x, y - 0.1), 0.27, fill=GAP, color="ink", width=0.8)
    c.polygon([(x - 0.07, y), (x + 0.07, y), (x + 0.07, y + 0.1 + h), (x - 0.07, y + 0.1 + h)], fill=GAP, color="none", width=0)
    for t in (0, 100, 200, 300):
        c.segment((x + 0.14, y + 0.1 + 3.4 * t / 300), (x + 0.3, y + 0.1 + 3.4 * t / 300), width=0.6)
    c.text((x + 0.42, y + 0.1 + h), words, pos="right", gap=0)


@figure("f1-05-ice-question", size=(FULL, 2.3), kind="drawing",
        alt="On the left a block of ice of 18.0 grams and a thermometer at 20 kelvin. On the right the same block and a "
            "thermometer at 273 kelvin. An arrow with the words heat and a question mark leads from one to the other. Below "
            "the arrow stand two answers: 9.6 kilojoules and 0.5 kilojoules.")
def ice_question(c):
    c.segment((0, 0), (15.6, 0), color="muted", width=0.8, layer=BACK)
    for x, t, w in ((0.4, 20, "20 K"), (11.0, 273.15, "273 K")):
        block(c, x, 0, 1.9)
        thermometer(c, x + 3.35, 0.45, t, w)
    c.text((1.35, 0.95), "18.0 g", pos="center")
    c.text((11.95, 0.95), "18.0 g", pos="center")
    c.arrow((5.7, 2.7), (10.1, 2.7), color=GAP, width=2.4)
    c.text((7.9, 3.35), "heat: how much?", pos="center")
    c.text((7.9, 1.75), "37.8 J/K times 253 K: 9.6 kJ", pos="center", color=GAP)
    c.text((7.9, 0.95), "2.0 J/K times 253 K: 0.5 kJ", pos="center", color=THIRD)
    assert math.isclose(37.8 * 253, 9563, rel_tol=1e-3) and round(2.0 * 253) == 506
