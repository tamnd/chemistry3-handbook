"""P2, Chapter 5, fig:far-starch-iodine-setup. All things of the home lab with the blue glass, with their amounts."""

import math

from _p2_05 import WATER
from _p2_05_home import BLUE, FREE, STARCH

from chb.figlib import BACK, FILL, FULL, figure, glass, tint

UP, LOW = 23.8, 4.2                                    # the floors of the two rows
TABLET = "#E0A100"


def vessel(c, x, y, outline, liquid=0.0, colour=WATER):
    """An open glass with the outline [(radius, height), ...] in cm and its liquid in mL, on the floor y."""
    ring = [(x - r, y + z) for r, z in reversed(outline)] + [(x + r, y + z) for r, z in outline]
    c.path(ring, closed=True, color=None, fill="white", layer=FILL)
    if liquid:
        glass.pour(c, outline, (x, y), glass.level(outline, liquid), colour)
    c.path(ring, width=0.9)


def names(c, x, y, *lines):
    for i, line in enumerate(lines):
        c.text((x, y - 1.6 - 1.95 * i), line, pos="center")


def lid(c, x, y, r):
    c.path([(x - r, y), (x + r, y), (x + r, y + 1.0), (x - r, y + 1.0)], closed=True, width=0.7, fill="muted")


@figure("p2-05-starch-iodine-setup", size=(FULL, 3.5), kind="apparatus",
        alt="A drawing of the things for the lab. Upper row: a vitamin C tablet of 1000 milligrams, a small bottle of iodine tincture, "
            "a little starch on a teaspoon, safety glasses and gloves, then the jars with vitamin C water, iodine water and starch "
            "water. Lower row: a jug of warm water of at most 50 degrees Celsius, ice, a bowl of water with the clear glass N, the "
            "blue glass B and a thermometer, a syringe, and a phone that looks down on white paper.")
def setup(c):
    c.view(0, 74, 0, 35)
    for y in (UP, LOW):
        c.segment((0, y), (74, y), color="muted", width=0.8, layer=BACK)
    c.path([(3.2, UP), (5.4, UP), (5.4, UP + 0.9), (3.2, UP + 0.9)], closed=True, width=0.8, fill=tint(TABLET, 0.4))
    names(c, 4.3, UP, "vitamin C", "1000 mg")
    x, r, h = 14.5, 1.6, 7
    c.path([(x - r, UP), (x + r, UP), (x + r, UP + 0.68 * h), (x + 0.45 * r, UP + 0.82 * h), (x - 0.45 * r, UP + 0.82 * h),
            (x - r, UP + 0.68 * h)], closed=True, width=0.9, fill=tint(FREE, 0.35))
    c.path([(x - 0.9, UP + 0.82 * h), (x + 0.9, UP + 0.82 * h), (x + 0.9, UP + h), (x - 0.9, UP + h)], closed=True, width=0.7, fill="muted")
    names(c, x, UP, "tincture, 2 \\%", "1 or 2 drops")
    c.path([(21.5, UP + 0.9), (22.1, UP + 0.2), (23.6, UP + 0.2), (24.6, UP + 0.9), (29, UP + 1.8)], width=1.1, smooth=True)
    c.path([(21.7, UP + 0.9), (22.4, UP + 1.5), (23.2, UP + 1.4), (23.8, UP + 0.9)], closed=True, width=0.6, fill=tint(STARCH, 0.8))
    names(c, 24.4, UP, "starch", "under 1 g")
    for x in (32.2, 37.2):
        c.rounded_rect(x - 2.2, UP + 6.2, x + 2.2, UP + 9.4, 1.1, width=1.0, fill=tint(WATER, 0.9))
        s = 1 if x < 34.7 else -1
        hand = [(-1.3, 0), (1.3, 0), (1.3, 2.0), (2.3, 3.0), (1.9, 3.5), (1.3, 3.1)]
        for i in range(4):
            tip = 4.9 + (0.3, 0.6, 0.4, 0)[i]
            hand += [(1.3 - 0.65 * i, tip), (0.75 - 0.65 * i, tip), (0.7 - 0.65 * i, 3.5)]
        c.path([(x + s * u, UP + v) for u, v in hand], closed=True, width=0.7, fill=tint(WATER, 0.72))
    c.segment((34.4, UP + 8.2), (35.0, UP + 8.2), width=1.2)
    names(c, 34.7, UP, "glasses, gloves", "for each person")
    jar = [(0, 0), (2.5, 0), (2.5, 7)]
    for x, amount, colour, words in ((47.4, 100, TABLET, ("vitamin C water", "100 mL")), (58.5, 50, FREE, ("iodine water", "50 mL")),
                                     (68.8, 100, STARCH, ("starch water", "100 mL"))):
        vessel(c, x, UP, jar, amount, colour)
        if x == 58.5:
            lid(c, x, UP + 7, 2.7)
        names(c, x, UP, *words)
    # the lower row
    vessel(c, 6.5, LOW, [(0, 0), (4.0, 0), (4.0, 11)], 480, WATER)
    c.path([(10.5, LOW + 9), (13.0, LOW + 8.4), (13.0, LOW + 3.8), (10.5, LOW + 3)], width=1.1, smooth=True)
    names(c, 6.5, LOW, "warm water", "at most 50 °C")
    for x, y, a in ((16.8, 1.2, 0), (19.4, 1.2, 0), (18.1, 3.6, 12)):
        q = [(math.cos(math.radians(a + t)), math.sin(math.radians(a + t))) for t in (45, 135, 225, 315)]
        c.path([(x + 1.65 * u, LOW + y + 1.65 * v) for u, v in q], closed=True, width=0.6, color=WATER, fill="white")
    names(c, 18.1, LOW, "ice")
    bowl = [(0, 0), (7.0, 0), (9.0, 2.0), (9.8, 7.0)]
    vessel(c, 34, LOW, bowl, 900, "#759FCC")                # a paler water, so that the glasses stand out
    small = [(0, 0), (2.6, 0), (2.9, 7.2)]
    for x, colour, name in ((30.4, STARCH, "N"), (37.4, BLUE, "B")):
        vessel(c, x, LOW + 0.5, small, 60, colour)
        c.text((x, LOW + 9.0), name, pos="center")
    glass.thermometer(c, (38.6, LOW + 1.2), length=11.0, reading=0.35)
    names(c, 34, LOW, "both glasses in the bowl", "50 mL in each")
    c.path([(47.5, LOW + 0.9), (54.0, LOW + 0.9), (54.0, LOW + 2.3), (47.5, LOW + 2.3)], closed=True, width=0.8, fill="white")
    c.path([(46.2, LOW + 1.4), (47.5, LOW + 1.4), (47.5, LOW + 1.8), (46.2, LOW + 1.8)], closed=True, width=0.7, fill="white")
    c.segment((49.0, LOW + 1.6), (56.6, LOW + 1.6), width=1.4, color="muted")
    c.segment((56.6, LOW + 0.8), (56.6, LOW + 2.4), width=1.6)
    names(c, 51.4, LOW, "syringe")
    c.segment((59.5, LOW + 0.25), (73, LOW + 0.25), width=2.2, color="light")
    for x, colour in ((63.0, STARCH), (69.5, BLUE)):
        vessel(c, x, LOW + 0.5, [(0, 0), (2.2, 0), (2.4, 5.4)], 42, colour)
    c.rounded_rect(61.6, LOW + 9.4, 70.9, LOW + 10.5, 0.4, width=0.9, fill="muted")
    for x in (63.0, 69.5):
        c.segment((66.25, LOW + 9.3), (x, LOW + 6.2), color="muted", width=0.6, dash="dashed")
    c.text((66.25, LOW + 12.0), "phone", pos="center")
    names(c, 66.25, LOW, "one picture of both", "on white paper")
