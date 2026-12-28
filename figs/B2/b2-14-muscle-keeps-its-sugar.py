"""B2, Chapter 14, muscle keeps its sugar."""

from _b2_14 import BLOOD, CARBON, LIVER_INK, MUSCLE_INK, PHOSPHATE, cross, door, lines, page, panel, sugar, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-14-muscle-keeps-its-sugar", size=(FULL, H), kind="story",
        alt="Two cells side by side. In the liver cell glucose 6-phosphate loses its phosphate, and glucose leaves through a door into the blood. In the muscle cell the phosphate stays, no door fits, and the molecule goes down a stair to pyruvate.")
def f(c):
    page(c, FULL, H)
    panel(c, 0.15, 0.2, 5.0, 6.6, LIVER_INK)
    panel(c, 8.45, 0.2, 13.3, 6.6, MUSCLE_INK)
    panel(c, 5.35, 0.2, 8.1, 6.6, BLOOD, k=0.88)
    for x, t, ink in ((2.57, "liver cell", LIVER_INK), (6.72, "blood", BLOOD), (10.87, "muscle cell", MUSCLE_INK)):
        words(c, x, 6.2, t, ink)
    for x, s in ((1.3, 1), (12.1, -1)):
        for j in range(4):
            sugar(c, x + s * 0.3 * j, 5.35, 0.2)
        words(c, x + s * 0.45, 4.8, "glycogen")
        c.arrow((x, 4.55), (x, 3.75), width=1.2)
        sugar(c, x, 3.3, 0.26, p=1)
    c.arrow((1.8, 3.3), (3.2, 3.3), color="#15803D", width=1.8)
    lines(c, 2.5, 2.7, ["water takes the", "phosphate off"], "#15803D", leading=0.42)
    c.circle((2.5, 1.65), 0.11, fill=PHOSPHATE, color=PHOSPHATE, width=0.6)
    words(c, 2.75, 1.65, "phosphate", PHOSPHATE, pos="right")
    sugar(c, 3.65, 3.3, 0.26)
    door(c, 5.17, 3.3, 0.8)
    c.arrow((4.1, 3.3), (6.1, 3.3), color="ink", width=1.4)
    sugar(c, 6.6, 3.3, 0.26)
    words(c, 6.72, 2.6, "glucose")
    door(c, 8.28, 3.3, 0.8)
    cross(c, 9.2, 3.3, 0.24, width=2.2)
    c.segment((11.6, 3.3), (9.6, 3.3), color="#BE123C", width=1.2, dash="dashed")
    words(c, 10.4, 3.75, "too much charge", "#BE123C")
    stair = [(12.35, 2.85), (12.35, 2.35), (11.75, 2.35), (11.75, 1.85), (11.15, 1.85), (11.15, 1.35), (10.55, 1.35)]
    c.path(stair, color=CARBON, width=1.4)
    c.arrow(stair[-2], stair[-1], color=CARBON, width=1.4)
    words(c, 10.45, 1.35, "pyruvate", pos="left")
    lines(c, 10.55, 2.4, ["glycolysis"], CARBON)
    words(c, 2.57, 0.7, "gives glucose away")
    words(c, 10.87, 0.7, "keeps it")
