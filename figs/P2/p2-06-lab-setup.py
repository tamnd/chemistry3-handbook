"""P2, Chapter 6, fig:fas-lab-setup. All things of the iodine clock at home, on one scale, with their amounts."""

import math

from _p2_06 import IODINE, VITC

from chb.figlib import BACK, FILL, FULL, figure, glass, tint

WATER, BOTTLE, CLOUD = "#2F6DB5", "#8A5A2B", "#6B7280"
UP, MID, LOW = 34.0, 18.0, 4.2                         # the floors of the three rows, in cm: the drawing has one scale


def vessel(c, x, y, outline, liquid=0.0, colour=WATER):
    """An open glass with the outline [(radius, height), ...] in cm and its liquid in mL, on the floor y."""
    ring = [(x - r, y + z) for r, z in reversed(outline)] + [(x + r, y + z) for r, z in outline]
    c.path(ring, closed=True, color=None, fill="white", layer=FILL)
    if liquid:
        glass.pour(c, outline, (x, y), glass.level(outline, liquid), colour)
    c.path(ring, width=0.9)


def lid(c, x, y, r):
    c.path([(x - r, y), (x + r, y), (x + r, y + 1.3), (x - r, y + 1.3)], closed=True, width=0.7, fill="muted")


def bottle(c, x, y, r, h, fill):
    """A bottle with a cap."""
    c.path([(x - r, y), (x + r, y), (x + r, y + 0.68 * h), (x + 0.45 * r, y + 0.82 * h), (x - 0.45 * r, y + 0.82 * h),
            (x - r, y + 0.68 * h)], closed=True, width=0.9, fill=fill)
    c.path([(x - 0.55 * r, y + 0.82 * h), (x + 0.55 * r, y + 0.82 * h), (x + 0.55 * r, y + h), (x - 0.55 * r, y + h)],
           closed=True, width=0.7, fill="muted")


def syringe(c, x, y, r, length, name, words):
    """A syringe with no needle that lies on the table, its tip on the left: the barrel, the plunger and its letter."""
    c.path([(x - 1.5, y - 0.25), (x, y - 0.25), (x, y + 0.25), (x - 1.5, y + 0.25)], closed=True, width=0.7, fill="white")
    c.path([(x, y - r), (x + length, y - r), (x + length, y + r), (x, y + r)], closed=True, width=0.8, fill="white")
    c.path([(x + 0.9, y - 0.8 * r), (x + 0.9, y + 0.8 * r)], width=2.6, color="muted")
    c.path([(x + 0.9, y), (x + length + 3.0, y)], width=1.4, color="muted")
    c.segment((x + length, y - r - 0.3), (x + length, y + r + 0.3), width=1.2)
    c.segment((x + length + 3.0, y - r), (x + length + 3.0, y + r), width=1.6)
    for i in range(1, 6):
        c.segment((x + 0.9 + i * (length - 1.5) / 5, y + r), (x + 0.9 + i * (length - 1.5) / 5, y + 0.35 * r), width=0.5)
    c.text((x - 1.7, y), name, pos="left", gap=2)
    c.text((x + length + 3.2, y), words, pos="right", gap=2)


def names(c, x, y, *lines):
    for i, line in enumerate(lines):
        c.text((x, y - 1.6 - 1.95 * i), line, pos="center")


@figure("p2-06-lab-setup", size=(FULL, 3.6), kind="apparatus",
        alt="A drawing of all the things for the iodine clock at home. Upper row: a vitamin C tablet of 1000 milligrams, "
            "4.5 millilitres of iodine tincture, 41 millilitres of peroxide, two teaspoons of starch, safety glasses and "
            "gloves. Middle row: the vitamin C stock, the iodine stock, the starch water, a bowl with warm water and a "
            "thermometer, a bowl with ice water. Lower row: cups A and B with 7.5 millilitres each on a tray with white "
            "paper, three syringes of 5 millilitres marked V, I and P, one of 10 millilitres marked W, and a phone.")
def lab_setup(c):
    for y in (UP, MID, LOW):
        c.segment((0, y), (70, y), color="muted", width=0.8, layer=BACK)
    # what you buy
    c.path([(6, UP), (8, UP), (8, UP + 0.8), (6, UP + 0.8)], closed=True, width=0.8, fill=tint(VITC, 0.4))
    names(c, 7, UP, "vitamin C", "1000 mg")
    bottle(c, 20, UP, 1.6, 7, tint(BOTTLE, 0.25))
    names(c, 20, UP, "iodine tincture", "2 \\%, 4.5 mL")
    bottle(c, 34, UP, 2.6, 11.5, tint(BOTTLE, 0.55))
    names(c, 34, UP, "peroxide", "3 \\%, 41 mL")
    c.path([(43.5, UP), (49.5, UP), (49.5, UP + 9), (43.5, UP + 9)], closed=True, width=0.9, fill=tint(CLOUD, 0.86))
    c.path([(43.5, UP + 6.6), (49.5, UP + 6.6)], width=0.6)
    c.path([(51, UP + 0.8), (51.6, UP + 0.2), (53, UP + 0.2), (54, UP + 0.8), (58, UP + 1.6)], width=1.1, smooth=True)
    c.path([(51, UP + 0.8), (54, UP + 0.8)], width=0.8)
    names(c, 48.6, UP, "starch", "2 teaspoons")
    for x in (61.4, 66.4):
        c.rounded_rect(x - 2.2, UP + 7.6, x + 2.2, UP + 10.8, 1.1, width=1.0, fill=tint(WATER, 0.9))
    c.segment((63.6, UP + 9.6), (64.2, UP + 9.6), width=1.2)
    for a, b in ((59.2, 58.4), (68.6, 69.4)):
        c.segment((a, UP + 9.8), (b, UP + 9.4), width=1.2)
    for x in (61.4, 66.4):
        s = 1 if x < 64 else -1
        hand = [(-1.3, 0), (1.3, 0), (1.3, 2.2), (2.3, 3.4), (1.9, 3.9), (1.3, 3.5)]
        for i in range(4):                             # the four fingers from the thumb to the other side
            hand += [(1.3 - 0.65 * i, 5.6 + (0.3, 0.7, 0.5, 0)[i]), (0.75 - 0.65 * i, 5.6 + (0.3, 0.7, 0.5, 0)[i]),
                     (0.7 - 0.65 * i, 3.9)]
        c.path([(x + s * u, UP + v) for u, v in hand], closed=True, width=0.7, fill=tint(WATER, 0.72))
    names(c, 63.9, UP, "safety glasses", "and gloves")
    # what you mix
    jar = [(0, 0), (3.2, 0), (3.2, 9)]
    vessel(c, 7, MID, jar, 200, VITC)
    lid(c, 7, MID + 9, 3.4)
    c.text((7, MID + 3), "V", pos="center")
    names(c, 7, MID, "1 tablet in", "200 mL of water")
    small = [(0, 0), (2.4, 0), (2.4, 5)]
    vessel(c, 20.5, MID, small, 45, IODINE)
    lid(c, 20.5, MID + 5, 2.6)
    c.text((20.5, MID + 1.3), "I", pos="center")
    names(c, 20.5, MID, "4.5 mL tincture,", "40.5 mL water")
    vessel(c, 34, MID, [(0, 0), (2.4, 0), (3.2, 7)], 80, CLOUD)
    names(c, 34, MID, "starch water", "80 mL")
    bowl = [(0, 0), (3.2, 0), (5.0, 1.2), (6.2, 3.2), (6.8, 6.4)]
    vessel(c, 48, MID, bowl, 500, WATER)
    glass.thermometer(c, (50.4, MID + 1.6), length=8.2, reading=0.6)
    names(c, 48, MID, "warm water", "at most 50 °C")
    vessel(c, 63, MID, bowl, 500, WATER)
    top = MID + glass.level(bowl, 500)
    for x, a in ((58.9, 12), (62.2, -8), (65.6, 20)):
        q = [(math.cos(math.radians(a + t)), math.sin(math.radians(a + t))) for t in (45, 135, 225, 315)]
        c.path([(x + 1.5 * u, top - 0.6 + 1.5 * v) for u, v in q], closed=True, width=0.6, color=WATER, fill="white")
    names(c, 63, MID, "cold water", "with ice")
    # what you do
    c.path([(1.5, LOW + 1.4), (2.3, LOW), (26.7, LOW), (27.5, LOW + 1.4)], width=1.6, color="muted")
    c.segment((4, LOW + 0.5), (25, LOW + 0.5), width=2.0, color="light")
    cup = [(0, 0), (1.7, 0), (2.4, 4.5)]
    vessel(c, 8.5, LOW + 0.8, cup, 7.5, CLOUD)
    vessel(c, 20.5, LOW + 0.8, cup, 7.5, CLOUD)
    c.text((8.5, LOW + 7.3), "A", pos="center")
    c.text((20.5, LOW + 7.3), "B", pos="center")
    names(c, 8.5, LOW, "V, I, water", "7.5 mL")
    names(c, 20.5, LOW, "P, starch water", "7.5 mL")
    for i, name in enumerate("VIP"):
        syringe(c, 35, LOW + 7.5 - 2.1 * i, 0.6, 6.5, name, "5 mL")
    syringe(c, 35, LOW + 1.1, 0.75, 8.5, "W", "10 mL")
    names(c, 41, LOW, "a syringe for", "each liquid")
    c.rounded_rect(57.3, LOW, 68.7, LOW + 6.6, 0.9, width=1.0, fill="muted")
    c.path([(58.6, LOW + 0.7), (67.6, LOW + 0.7), (67.6, LOW + 5.9), (58.6, LOW + 5.9)], closed=True, width=0.5, fill="white")
    c.label((63, LOW + 3.3), "0{:}00", pos="center")
    names(c, 63, LOW, "stopwatch")
