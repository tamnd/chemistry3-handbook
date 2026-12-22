"""P2, Chapter 9, fig:buf-lab-setup. All things of the duel of the cups at home, on one scale."""

from _p2_08 import CABBAGE
from _p2_08_lab import CLOUD, CUP, WATER, glasses_and_gloves, names, scale, shade, strips, syringe, vessel
from _p2_09_lab import PORTIONS, B, C, R, cup, soda_for

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them

UP, MID, LOW = 28.8, 15.4, 3.6                         # the floors of the three rows in cm: the drawing has one scale
SODA = soda_for(6.3)
START = [cup(p * SODA * B / (24 + SODA), p * 24 * C / (24 + SODA)) for p in PORTIONS]
assert [round(p, 1) for p in START] == [7.3, 6.5, 6.4, 6.4] and round(R, 1) == 4.9


@figure("p2-09-lab-setup", size=(FULL, 3.55), kind="apparatus",
        alt="A drawing of the things for the duel. Upper row: a jar of purple juice, a bottle of vinegar, a kitchen scale "
            "with a cup, strips of pH paper, safety glasses and gloves. Middle row: a cup with citric acid, a cup with "
            "baking soda, a large glass with their mixture M and bubbles in it, two large and two small syringes. Lower "
            "row: four violet to blue cups marked 0, 3, 6, 12 for the first player, a pink cup R in the middle, and the "
            "same four cups for the second player.")
def lab_setup(c):
    for y in (UP, MID, LOW):
        c.segment((0, y), (70, y), color="muted", width=0.8, layer=BACK)
    jar = [(0, 0), (3.2, 0), (3.2, 9)]
    vessel(c, 6, UP, jar, 100, CABBAGE["purple"], strong=True)
    names(c, 6, UP, "cabbage juice", "50 mL")
    c.path([(17, UP), (22, UP), (22, UP + 7.4), (20.4, UP + 9.2), (18.6, UP + 9.2), (17, UP + 7.4)], closed=True, width=0.9,
           fill=tint(CLOUD, 0.86))
    c.path([(18.4, UP + 9.2), (20.6, UP + 9.2), (20.6, UP + 11), (18.4, UP + 11)], closed=True, width=0.7, fill="muted")
    names(c, 19.5, UP, "vinegar, 5 \\%", "20 mL")
    scale(c, 34, UP)
    vessel(c, 34, UP + 2.1, CUP, 50, WATER)
    names(c, 34, UP, "kitchen scale")
    strips(c, 46.2, UP, (5.0, 6.3, 8.3))
    names(c, 48.2, UP, "pH paper")
    glasses_and_gloves(c, 61.5, UP)
    names(c, 61.5, UP, "safety glasses", "and gloves")
    for x, letter, words in ((5, "C", "citric acid"), (16.5, "B", "baking soda")):
        vessel(c, x, MID, CUP, 50, CLOUD)
        c.text((x, MID + 2.2), letter, pos="center")
        names(c, x, MID, words, "2.5 g in 50 mL")
    vessel(c, 30.5, MID, [(0, 0), (3.4, 0), (3.7, 10)], 53, CLOUD)
    for dx, dy in ((-2.4, 0.5), (-1.3, 1.0), (1.6, 0.6), (2.5, 1.1), (-2.7, 1.7), (-1.9, 1.75), (-0.9, 1.7), (0.2, 1.75),
                   (1.2, 1.7), (2.1, 1.75), (2.9, 1.7)):
        c.circle((30.5 + dx, MID + dy), 0.24, n=14, color=WATER, width=0.5, fill="white")
    c.text((30.5, MID + 4.2), "M", pos="center")
    names(c, 30.5, MID, "the mixture", "in a large glass")
    for i, (r, n, name) in enumerate(((0.75, 7.2, "C, M"), (0.75, 7.2, "B"), (0.45, 4.6, "V"), (0.45, 4.6, "V"))):
        syringe(c, 50, MID + 7.4 - 2.1 * i, r, n, name)
    names(c, 53, MID, "syringes, 10 mL", "and 2.5 mL (V)")
    xs = [4.2 + 6.6 * i for i in range(4)] + [35.0] + [46.0 + 6.6 * i for i in range(4)]
    for x, ph, word in zip(xs, (*START, R, *START), (*map(str, PORTIONS), "R", *map(str, PORTIONS)), strict=True):
        vessel(c, x, LOW, CUP, 55, shade(ph), strong=True)
        c.text((x, LOW - 1.5), word, pos="center")
    c.text((14.1, LOW - 3.3), "first player", pos="center", color="muted")
    c.text((55.9, LOW - 3.3), "second player", pos="center", color="muted")
