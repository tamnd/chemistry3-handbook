"""P2, Chapter 8, fig:pro-lab-setup. All things of the cabbage ladder at home, on one scale."""

from _p2_08 import CABBAGE
from _p2_08_lab import CLOUD, CUP, CUPS, UNKNOWN, WATER, glasses_and_gloves, names, scale, shade, strips, syringe, vessel

from chb.figlib import BACK, FULL, figure, tint

UP, MID, LOW = 28.3, 14.9, 2.6                         # the floors of the three rows in cm: the drawing has one scale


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
    glasses_and_gloves(c, 63.9, UP)
    names(c, 63.9, UP, "safety glasses", "and gloves")
    # what you mix, and what you measure with
    for x, letter, words in ((5, "C", "citric acid"), (15.5, "B", "baking soda"), (26, "W", "washing soda")):
        vessel(c, x, MID, CUP, 50, CLOUD)
        c.text((x, MID + 2.2), letter, pos="center")
        names(c, x, MID, words, "2.5 g in 50 mL")
    for i, name in enumerate("CBWJ"):
        syringe(c, 36, MID + 7.4 - 2.1 * i, 0.75 if name != "J" else 0.6, 7.2 if name != "J" else 5.6, name)
    names(c, 40, MID, "syringes, 10 mL", "and 5 mL (J)")
    scale(c, 55, MID)
    vessel(c, 55, MID + 2.1, CUP, 45, WATER)
    names(c, 55, MID, "kitchen scale")
    strips(c, 63.2, MID, (2.0, 5.0, 8.3, 11.0))
    names(c, 66, MID, "pH paper")
    # the row
    c.path([(0.6, LOW), (69.4, LOW), (69.4, LOW + 7.4), (0.6, LOW + 7.4)], closed=True, width=0.6, color="muted", fill="white",
           layer=BACK)
    for i in range(13):
        x = 3.4 + 5.2 * i + (0.8 if i == 12 else 0)
        vessel(c, x, LOW, CUP, 50, shade(CUPS[i][1] if i < 12 else UNKNOWN), strong=True)
        c.text((x, LOW - 1.5), str(i + 1) if i < 12 else "X", pos="center")
