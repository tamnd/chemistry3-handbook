"""Q1, Chapter 14, fig:mis-one-percent-is-a-bond. The whole energy of N2 with the rest as a strip, and the strip 200 times as high beside the bond."""

from _q1_14 import FULL, HARTREE, INK, KINETIC, TRUE, WALL, bar, page, text

from chb.figlib import figure

H = 3.05
WHOLE, REST, BOND = 2981, 15.0, 9.9                               # eV
assert abs(109.54 * HARTREE - WHOLE) < 1
assert 0.0049 < REST / WHOLE < 0.0051 and 0.0033 < BOND / WHOLE < 0.0034


@figure("q1-14-one-percent-is-a-bond", size=(FULL, H), kind="graph",
        alt="Left a tall grey bar, the whole energy of nitrogen, 2981 electronvolts, with a hair-thin red strip at its top. Two thin lines lead to the right, where the strip is 200 times as high: the rest, 15 electronvolts. Beside it stands the bond with 9.9 electronvolts, clearly shorter.".replace(", clearly shorter", ", two thirds as high"))
def one_percent(c):
    page(c, FULL, H)
    y, h = 0.95, 5.7
    k = h / WHOLE
    bar(c, 2.2, y, 1.7, h, WALL, 0.65)
    bar(c, 2.2, y + h, 1.7, REST * k, KINETIC, 0.2)
    text(c, 2.2, y + h / 2, "2981 eV", INK, size="small")
    text(c, 2.2, 0.45, "the whole energy", INK)
    big = 200 * k
    bar(c, 7.3, y, 1.9, REST * big, KINETIC, 0.6)
    bar(c, 10.6, y, 1.9, BOND * big, TRUE, 0.4)
    for a, b in ((y + h, y), (y + h + REST * k, y + REST * big)):
        c.segment((3.1, a), (6.3, b), color=KINETIC, width=0.8, dash="dashed")
    text(c, 5.25, 5.2, "200 times", KINETIC)
    text(c, 7.3, y + REST * big / 2, "15 eV", INK, size="small")
    text(c, 10.6, y + BOND * big, "9.9 eV", INK, "above", size="small", gap=4)
    text(c, 7.3, 0.45, "the rest", INK)
    text(c, 10.6, 0.45, "the bond", INK)
    text(c, 4.0, y + h + 0.45, "the rest is this thin strip", KINETIC, "right", gap=0)
    c.arrow((3.95, y + h + 0.4), (3.12, y + h + 0.08), color=KINETIC, width=0.9)
