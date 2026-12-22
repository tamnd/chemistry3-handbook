"""P2, Chapter 4, fig:why-lab-setup. All things of the home lab of the four salts, on one scale, with their amounts."""

from _p2_04 import SURR, WATER

from chb.figlib import BACK, FILL, FULL, figure, tint

UP, LOW = 21.0, 3.6                                    # the floors of the two rows, in cm: the drawing has one scale
R_CUP, H_CUP = 3.6, 9.0                                # cm, a paper cup
LEVEL = 50 / (3.1416 * R_CUP ** 2)                     # cm, 50 g of water in it
assert f"{LEVEL:.1f}" == "1.2"
POWDERS = (("table salt", "15 g"), ("baking soda", "9 g"), ("washing soda", "15 g"), ("Epsom salt", "15 g"))
ALT = ("A drawing of the things for the lab. Upper row: four bags with 15 grams of table salt, 9 grams of baking soda, 15 grams of "
       "washing soda and 15 grams of Epsom salt, then safety glasses and gloves. Lower row: a jug of water, two paper cups one inside "
       "the other with 50 grams of water, a thermometer and a spoon in them, and a pocket scale with a folded paper that holds "
       "5.00 grams of a powder.")


def names(c, x, y, *lines):
    for i, line in enumerate(lines):
        c.text((x, y - 1.3 - 1.75 * i), line, pos="center")


@figure("p2-04-lab-setup", size=(FULL, 3.15), kind="apparatus", alt=ALT)
def lab_setup(c):
    c.view(0, 62, 0, 34)
    for y in (UP, LOW):
        c.segment((0, y), (62, y), color="muted", width=0.8, layer=BACK)
    for k, (name, mass) in enumerate(POWDERS):
        x = 5.2 + 9.6 * k
        c.path([(x - 3.6, UP), (x + 3.6, UP), (x + 3.3, UP + 9), (x - 3.3, UP + 9)], closed=True, width=0.9, fill="white")
        c.path([(x - 3.6, UP), (x + 3.6, UP), (x + 3.4, UP + 3.6), (x - 3.4, UP + 3.2)], closed=True, color=None, fill=tint("ink", 0.85))
        c.segment((x - 3.3, UP + 7.8), (x + 3.3, UP + 7.8), width=0.6)
        names(c, x, UP, name, mass)
    for x in (45.0, 50.2):
        c.rounded_rect(x - 2.3, UP + 1.2, x + 2.3, UP + 4.6, 1.1, width=1.0, fill=tint(WATER, 0.9))
    c.segment((47.3, UP + 3.4), (47.9, UP + 3.4), width=1.2)
    names(c, 47.6, UP, "safety glasses")
    fingers = [(55.9, 4.6), (54.6, 6.2), (55.4, 6.9), (56.8, 5.7)]
    for k, top in enumerate((8.8, 9.7, 9.5, 8.5)):
        fingers += [(56.8 + 1.1 * k, top), (57.7 + 1.1 * k, top), (57.8 + 1.1 * k, 5.9)]
    c.path([(55.9, UP), *((x, UP + y) for x, y in fingers), (61.0, UP)], closed=True, width=0.8, fill=tint(SURR, 0.8))
    names(c, 58.4, UP, "gloves")
    # the jug
    c.path([(3.5, LOW), (11.5, LOW), (11.5, LOW + 8), (3.5, LOW + 8)], closed=True, color=None, fill=tint(WATER, 0.75), layer=FILL)
    c.path([(2.9, LOW + 12), (3.5, LOW + 11), (3.5, LOW), (11.5, LOW), (11.5, LOW + 12)], width=1.1)
    c.path([(11.5, LOW + 10), (14.2, LOW + 9.4), (14.2, LOW + 4.4), (11.5, LOW + 3.6)], width=1.1, smooth=True)
    names(c, 8, LOW, "a jug of water")
    # two cups, one inside the other
    x = 29
    for dr, dy in ((0.45, 0), (0, 0.6)):
        c.path([(x - R_CUP - dr - 0.5, LOW + dy + H_CUP), (x - R_CUP - dr, LOW + dy), (x + R_CUP + dr, LOW + dy),
                (x + R_CUP + dr + 0.5, LOW + dy + H_CUP)], width=1.0)
    c.polygon([(x - R_CUP, LOW + 0.6), (x + R_CUP, LOW + 0.6), (x + R_CUP + 0.07, LOW + 0.6 + LEVEL), (x - R_CUP - 0.07, LOW + 0.6 + LEVEL)],
              color=None, fill=tint(WATER, 0.6))
    c.path([(x - 1.6, LOW + 1.1), (x - 3.2, LOW + 13.5), (x - 2.5, LOW + 13.6), (x - 0.9, LOW + 1.2)], closed=True, width=0.8, fill="white")
    c.segment((x - 1.25, LOW + 1.2), (x - 2.0, LOW + 7.4), color=SURR, width=1.4)
    c.segment((x + 1.6, LOW + 1.4), (x + 6.6, LOW + 12.6), width=1.3)
    c.circle((x + 1.45, LOW + 1.2), 0.55, width=0.8, fill="white")
    names(c, x, LOW, "two paper cups, 50 g of water")
    # the scale
    c.path([(44.5, LOW), (57.5, LOW), (57.5, LOW + 2.6), (44.5, LOW + 2.6)], closed=True, width=0.9, fill=tint("ink", 0.86))
    c.rounded_rect(47.6, LOW + 0.4, 54.4, LOW + 2.2, 0.3, width=0.5, fill="white")
    c.text((51, LOW + 1.3), "5.00 g", pos="center")
    pan = LOW + 2.8
    c.segment((45.5, pan), (56.5, pan), width=1.2, color="muted")
    c.path([(46.5, pan + 1.7), (51, pan + 0.15), (55.5, pan + 1.7)], width=1.0)
    c.path([(48.8, pan + 0.95), (50.3, pan + 2.1), (51.7, pan + 2.1), (53.2, pan + 0.95), (51, pan + 0.2)], closed=True, width=0.6,
           fill=tint("ink", 0.85))
    names(c, 51, LOW, "scale to 0.01 g")
