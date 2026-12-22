"""P2, Chapter 11, fig:ele-lab-setup. The things of the home lab, and the row of four cups with the lamp."""

import math

from _p2_11 import COPPER, ZINC, plate

from chb.figlib import BACK, FILL, FULL, figure, glass, tint

WATER, CLOUD, RED = "#2F6DB5", "#6B7280", "#C8102E"
CUP = [(0, 0), (2.3, 0), (2.9, 6.0)]                   # a clear cup, about 130 mL
UP, LOW = 19.5, 2.4                                    # the floors of the two rows, in cm: the drawing has one scale


def cup(c, x, y, name=""):
    glass.pour(c, CUP, (x, y), glass.level(CUP, 50), WATER)
    c.path([(x - r, y + z) for r, z in reversed(CUP)] + [(x + r, y + z) for r, z in CUP], width=0.9)
    if name:
        c.text((x, y + 1.3), name, pos="center")


def names(c, x, y, *lines):
    for i, line in enumerate(lines):
        c.text((x, y - 1.5 - 1.8 * i), line, pos="center")


@figure("p2-11-lab-setup", size=(FULL, 3.0), kind="apparatus",
        alt="Upper row: a bottle of vinegar, a cup of salt with a teaspoon, four cups with the numbers 1 to 4, a meter, strips "
            "of pH paper, safety glasses and gloves. Lower row: four cups, each with a copper strip on the left and a zinc strip on the right. "
            "Wires join the zinc of one cup to the copper of the next. A wire from the first copper strip goes through a "
            "resistor and a red lamp to the last zinc strip.")
def lab_setup(c):
    for y in (UP, LOW):
        c.segment((0, y), (70, y), color="muted", width=0.8, layer=BACK)
    c.path([(1.5, UP), (6.5, UP), (6.5, UP + 7.4), (4.9, UP + 9.2), (3.1, UP + 9.2), (1.5, UP + 7.4)], closed=True, width=0.9,
           fill=tint(CLOUD, 0.86))
    c.path([(2.9, UP + 9.2), (5.1, UP + 9.2), (5.1, UP + 10.8), (2.9, UP + 10.8)], closed=True, width=0.7, fill="muted")
    names(c, 4, UP, "vinegar", "5 \\%")
    c.path([(10.0, UP), (14.6, UP), (14.6, UP + 3.0), (10.0, UP + 3.0)], closed=True, color=None, fill=tint(CLOUD, 0.8), layer=BACK)
    c.path([(10.0, UP + 4.6), (10.0, UP), (14.6, UP), (14.6, UP + 4.6)], width=0.9)
    c.segment((12.4, UP + 2.2), (16.0, UP + 8.2), width=1.6, color="muted")
    names(c, 12.4, UP, "salt,", "teaspoon")
    for i in range(4):
        cup(c, 20.6 + 6.6 * i, UP, str(i + 1))
    names(c, 30.5, UP, "the four liquids, 50 mL each", "1 water, 2 and 3 thin vinegar, 4 vinegar")
    c.rounded_rect(46.2, UP, 52.2, UP + 10.4, 0.6, width=0.9, fill=tint(CLOUD, 0.75))
    c.path([(46.9, UP + 7.3), (51.5, UP + 7.3), (51.5, UP + 9.7), (46.9, UP + 9.7)], closed=True, width=0.6, fill="white")
    c.text((49.2, UP + 8.5), "0.00", pos="center")
    c.circle((49.2, UP + 4.4), 1.5, width=0.8, fill="white")
    c.segment((49.2, UP + 4.4), (48.3, UP + 5.4), width=1.1)
    for x, colour in ((47.6, "ink"), (50.8, RED)):
        c.circle((x, UP + 1.4), 0.4, width=0.7, fill=colour)
    names(c, 49.2, UP, "meter")
    for i, colour in enumerate(("#D9A03C", "#D98A3C", "#CF6A3C")):
        x = 54.2 + 1.3 * i
        c.path([(x, UP), (x + 0.7, UP), (x + 0.7, UP + 6), (x, UP + 6)], closed=True, width=0.6, fill="white")
        c.path([(x, UP), (x + 0.7, UP), (x + 0.7, UP + 1.4), (x, UP + 1.4)], closed=True, width=0.6, fill=tint(colour, 0.2))
    names(c, 55.9, UP, "pH paper")
    for x in (62.0, 67.0):
        c.rounded_rect(x - 2.2, UP + 7.2, x + 2.2, UP + 10.4, 1.1, width=1.0, fill=tint(WATER, 0.9))
        s = 1 if x < 64 else -1
        hand = [(-1.3, 0), (1.3, 0), (1.3, 2.2), (2.3, 3.4), (1.9, 3.9), (1.3, 3.5)]
        for i in range(4):
            hand += [(1.3 - 0.65 * i, 5.6 + (0.3, 0.7, 0.5, 0)[i]), (0.75 - 0.65 * i, 5.6 + (0.3, 0.7, 0.5, 0)[i]),
                     (0.7 - 0.65 * i, 3.9)]
        c.path([(x + s * u, UP + v) for u, v in hand], closed=True, width=0.7, fill=tint(WATER, 0.72))
    c.segment((64.2, UP + 9.2), (64.8, UP + 9.2), width=1.2)
    names(c, 64.5, UP, "safety glasses", "and gloves")
    # the row: copper on the left and zinc on the right in each cup
    xs = [6.5 + 11.5 * i for i in range(4)]
    for x in xs:
        cup(c, x, LOW)
        for dx, colour in ((-1.45, COPPER), (1.45, ZINC)):
            plate(c, x + dx - 0.5, LOW + 0.4, x + dx + 0.5, LOW + 8.6, colour, 0.15, layer=FILL)
    for a, b in zip(xs, xs[1:], strict=False):
        c.path([(a + 1.45, LOW + 8.6), (a + 1.45, LOW + 9.8), (b - 1.45, LOW + 9.8), (b - 1.45, LOW + 8.6)], width=1.0)
    c.text((xs[0] - 2.1, LOW + 7.6), "copper", pos="left", gap=1)
    c.text((xs[3] + 2.1, LOW + 7.6), "zinc", pos="right", gap=1)
    names(c, 23.7, LOW, "four cups in a row, each with vinegar and salt")
    top, end = LOW + 11.6, 60.0
    c.path([(xs[0] - 1.45, LOW + 8.6), (xs[0] - 1.45, top), (52.0, top)], width=1.0)
    c.path([(52.0, top - 0.6), (56.0, top - 0.6), (56.0, top + 0.6), (52.0, top + 0.6)], closed=True, width=0.9, fill="white")
    c.path([(56.0, top), (end, top), (end, LOW + 6.6)], width=1.0)
    c.text((54.0, top - 1.7), "100 ohm", pos="center")
    lx, ly = end, LOW + 5.2                            # the lamp lies on its side and shines to the right
    for r, k in ((2.6, 0.9), (1.8, 0.78)):
        c.circle((lx + 1.4, ly), r, color=None, fill=tint(RED, k), layer=BACK)
    dome = [(lx + 1.3 + 1.0 * math.sin(math.radians(a)), ly + 1.0 * math.cos(math.radians(a))) for a in range(0, 181, 6)]
    c.path([(lx - 0.6, ly + 1.0), *dome, (lx - 0.6, ly - 1.0)], closed=True, width=0.8, fill=tint(RED, 0.25))
    c.path([(end, LOW + 6.6), (end - 1.4, LOW + 6.6), (end - 1.4, ly + 0.5), (end - 0.6, ly + 0.5)], width=0.9)
    c.path([(end - 0.6, ly - 0.5), (end - 1.4, ly - 0.5), (end - 1.4, LOW + 3.2), (49.6, LOW + 3.2), (49.6, LOW + 9.8),
            (xs[3] + 1.45, LOW + 9.8), (xs[3] + 1.45, LOW + 8.6)], width=1.0)
    c.text((lx + 1.4, ly - 3.9), "red lamp", pos="center")
