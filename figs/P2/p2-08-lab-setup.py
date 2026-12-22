"""P2, Chapter 8, fig:pro-lab-setup. All things of the cabbage ladder at home, on one scale."""

from _p2_08 import CABBAGE
from _p2_08_lab import CUPS, UNKNOWN, shade

from chb.figlib import BACK, FILL, FULL, figure, glass, tint

WATER, CLOUD = "#2F6DB5", "#6B7280"
UP, MID, LOW = 28.3, 14.9, 2.6                         # the floors of the three rows in cm: the drawing has one scale
CUP = [(0, 0), (1.75, 0), (2.3, 6.0)]                  # a small clear cup, about 75 mL


def vessel(c, x, y, outline, liquid=0.0, colour=WATER, strong=False):
    """An open glass with the outline [(radius, height), ...] in cm and its liquid in mL, on the floor y."""
    ring = [(x - r, y + z) for r, z in reversed(outline)] + [(x + r, y + z) for r, z in outline]
    c.path(ring, closed=True, color=None, fill="white", layer=FILL)
    if liquid and strong:                              # the true colour of the juice, not a tint
        top = glass.level(outline, liquid)
        (r0, _), (r1, h) = outline[1], outline[2]
        r = r0 + (r1 - r0) * top / h
        c.path([(x - r0, y), (x + r0, y), (x + r, y + top), (x - r, y + top)], closed=True, color=None, fill=colour)
    elif liquid:
        glass.pour(c, outline, (x, y), glass.level(outline, liquid), colour)
    c.path(ring, width=0.9)


def names(c, x, y, *lines):
    for i, line in enumerate(lines):
        c.text((x, y - 1.5 - 1.8 * i), line, pos="center")


def syringe(c, x, y, r, length, name):
    """A syringe with no needle that lies on the table, its tip on the left, with its letter."""
    c.path([(x - 1.3, y - 0.22), (x, y - 0.22), (x, y + 0.22), (x - 1.3, y + 0.22)], closed=True, width=0.7, fill="white")
    c.path([(x, y - r), (x + length, y - r), (x + length, y + r), (x, y + r)], closed=True, width=0.8, fill="white")
    c.path([(x + 0.9, y - 0.8 * r), (x + 0.9, y + 0.8 * r)], width=2.4, color="muted")
    c.path([(x + 0.9, y), (x + length + 2.4, y)], width=1.3, color="muted")
    c.segment((x + length, y - r - 0.3), (x + length, y + r + 0.3), width=1.2)
    c.segment((x + length + 2.4, y - r), (x + length + 2.4, y + r), width=1.6)
    c.text((x - 1.4, y), name, pos="left", gap=2)


@figure("p2-08-lab-setup", size=(FULL, 3.4), kind="apparatus",
        alt="A drawing of the things for the cabbage ladder. Upper row: a jar of purple juice, a lemon, a bottle of vinegar, an "
            "open cup of sparkling water, safety glasses and gloves. Middle row: three cups with the stocks of citric "
            "acid, baking soda and washing soda, four syringes, a kitchen scale and strips of pH paper. Lower row: "
            "twelve numbered cups from red over purple, blue and green to yellow, and a cup X, in front of a white "
            "sheet.")
def lab_setup(c):
    for y in (UP, MID, LOW):
        c.segment((0, y), (70, y), color="muted", width=0.8, layer=BACK)
    # what you bring
    jar = [(0, 0), (3.2, 0), (3.2, 9)]
    vessel(c, 7, UP, jar, 200, CABBAGE["purple"], strong=True)
    names(c, 7, UP, "cabbage juice", "200 mL")
    lemon = [(17.2, UP + 2.3), (18.0, UP + 2.7), (19.4, UP + 4.2), (21.4, UP + 4.6), (23.4, UP + 4.2), (24.8, UP + 2.7),
             (25.6, UP + 2.3), (24.8, UP + 1.8), (23.4, UP + 0.3), (21.4, UP), (19.4, UP + 0.3), (18.0, UP + 1.8)]
    c.path(lemon, closed=True, smooth=True, width=0.9, fill=tint("#D9BF3C", 0.25))
    names(c, 21.4, UP, "lemon", "10 mL of juice")
    c.path([(33, UP), (38, UP), (38, UP + 7.4), (36.4, UP + 9.2), (34.6, UP + 9.2), (33, UP + 7.4)], closed=True, width=0.9,
           fill=tint(CLOUD, 0.86))
    c.path([(34.4, UP + 9.2), (36.6, UP + 9.2), (36.6, UP + 11), (34.4, UP + 11)], closed=True, width=0.7, fill="muted")
    names(c, 35.5, UP, "vinegar, 5 \\%", "11 mL")
    vessel(c, 49, UP, CUP, 45, WATER)
    for dx, dy in ((-0.9, 0.9), (0.5, 1.6), (-0.3, 2.6), (1.1, 3.0), (-1.2, 2.9)):
        c.circle((49 + dx, UP + dy), 0.17, n=14, color=WATER, width=0.5, fill="white")
    names(c, 49, UP, "sparkling water", "open cup, 45 mL")
    for x in (61.4, 66.4):
        c.rounded_rect(x - 2.2, UP + 7.2, x + 2.2, UP + 10.4, 1.1, width=1.0, fill=tint(WATER, 0.9))
    c.segment((63.6, UP + 9.2), (64.2, UP + 9.2), width=1.2)
    for a, b in ((59.2, 58.4), (68.6, 69.4)):
        c.segment((a, UP + 9.4), (b, UP + 9.0), width=1.2)
    for x in (61.4, 66.4):
        s = 1 if x < 64 else -1
        hand = [(-1.3, 0), (1.3, 0), (1.3, 2.2), (2.3, 3.4), (1.9, 3.9), (1.3, 3.5)]
        for i in range(4):                             # the four fingers from the thumb to the other side
            hand += [(1.3 - 0.65 * i, 5.6 + (0.3, 0.7, 0.5, 0)[i]), (0.75 - 0.65 * i, 5.6 + (0.3, 0.7, 0.5, 0)[i]),
                     (0.7 - 0.65 * i, 3.9)]
        c.path([(x + s * u, UP + v) for u, v in hand], closed=True, width=0.7, fill=tint(WATER, 0.72))
    names(c, 63.9, UP, "safety glasses", "and gloves")
    # what you mix, and what you measure with
    for x, letter, words in ((5, "C", "citric acid"), (15.5, "B", "baking soda"), (26, "W", "washing soda")):
        vessel(c, x, MID, CUP, 50, CLOUD)
        c.text((x, MID + 2.2), letter, pos="center")
        names(c, x, MID, words, "2.5 g in 50 mL")
    for i, name in enumerate("CBWJ"):
        syringe(c, 36, MID + 7.4 - 2.1 * i, 0.75 if name != "J" else 0.6, 7.2 if name != "J" else 5.6, name)
    names(c, 40, MID, "syringes, 10 mL", "and 5 mL (J)")
    c.path([(50.4, MID), (59.6, MID), (59.0, MID + 1.6), (51.0, MID + 1.6)], closed=True, width=0.9, fill=tint(CLOUD, 0.7))
    c.path([(50.0, MID + 1.6), (60.0, MID + 1.6), (60.0, MID + 2.1), (50.0, MID + 2.1)], closed=True, width=0.9, fill="white")
    vessel(c, 55, MID + 2.1, CUP, 45, WATER)
    names(c, 55, MID, "kitchen scale")
    for i, q in enumerate((2.0, 5.0, 8.3, 11.0)):
        x = 63.2 + 1.7 * i
        c.path([(x, MID), (x + 0.7, MID), (x + 0.7, MID + 6), (x, MID + 6)], closed=True, width=0.6, fill="white")
        c.path([(x, MID), (x + 0.7, MID), (x + 0.7, MID + 1.4), (x, MID + 1.4)], closed=True, width=0.6, fill=shade(q))
    names(c, 66, MID, "pH paper")
    # the row
    c.path([(0.6, LOW), (69.4, LOW), (69.4, LOW + 7.4), (0.6, LOW + 7.4)], closed=True, width=0.6, color="muted", fill="white",
           layer=BACK)
    for i in range(13):
        x = 3.4 + 5.2 * i + (0.8 if i == 12 else 0)
        vessel(c, x, LOW, CUP, 50, shade(CUPS[i][1] if i < 12 else UNKNOWN), strong=True)
        c.text((x, LOW - 1.5), str(i + 1) if i < 12 else "X", pos="center")
